#!/usr/bin/env python3
"""Deterministic cross-artifact consistency checker for delivery artifacts.

Reads config/delivery-workflow.yaml and checks, per change request:
artifact presence, relative links, selected workflow-ID definitions and
references, duplicate IDs, and upstream/downstream freshness against recorded
baselines. It never modifies delivery artifacts. The only file it writes is a
baseline (record-baseline) or a report (--output).

A PASS means the configured deterministic conditions hold. It is not evidence
that any artifact is semantically correct, that business acceptance remains
valid, or that a downstream artifact correctly incorporated its upstream inputs.

Exit codes
  check:            0 no blocking errors; 1 errors within the blocking scope;
                    2 invalid configuration; 3 environment or usage failure
  record-baseline:  0 recorded; 1 refused (preconditions not met);
                    2 invalid configuration; 3 environment or usage failure
"""

import argparse
import datetime
import fnmatch
import hashlib
import json
import pathlib
import re
import subprocess
import sys

TOOL = "check-consistency"
TOOL_VERSION = "1.0.0"
SCHEMA_VERSION = 1
BASELINE_SCHEMA_VERSION = 1

EXIT_OK, EXIT_ERRORS, EXIT_CONFIG, EXIT_ENV = 0, 1, 2, 3

KNOWN_CHECKS = ("presence", "links", "ids", "freshness")
BASES = ("refreshed", "reviewed-no-change", "attested-existing")

BASIS_STATEMENTS = {
    "refreshed": (
        "Recorded after the downstream family was refreshed. The hashes show which upstream "
        "content was present at recording time; they do not prove the refresh incorporated it correctly."
    ),
    "reviewed-no-change": (
        "Upstream content changed and, with user authorization, the downstream family was reviewed "
        "and judged not to need a refresh. The judgment is recorded in the note; the checker cannot verify it."
    ),
    "attested-existing": (
        "ATTESTATION, not proof of historical synchronization. Records the content present at recording "
        "time as an authorized starting point for future change detection. It does not show that the "
        "downstream family was produced from, or is consistent with, this upstream content."
    ),
}

LIMITATIONS = [
    "PASS means configured deterministic conditions hold; it is not proof of business or architecture correctness.",
    "A matching baseline shows recorded upstream content is unchanged, not that the downstream artifact incorporated it correctly.",
    "enterprise-inputs/ is not tracked: new authoritative client evidence is not detected by this checker.",
    "Only configured, fully qualified workflow IDs are checked; short forms (for example 'AC16') and client identifiers are not.",
]

LINK_RE = re.compile(r"\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
HTML_ANCHOR_RE = re.compile(r"<a\s+(?:id|name)=\"([^\"]+)\"", re.I)
FENCE_RE = re.compile(r"^\s*(```|~~~)")
SCHEME_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")


class ConfigError(Exception):
    def __init__(self, problems):
        super().__init__("; ".join(problems))
        self.problems = problems


class EnvError(Exception):
    pass


class Refused(Exception):
    pass


# --------------------------------------------------------------------------- git

def run_git(root, args, check=True, binary=False):
    try:
        proc = subprocess.run(["git", *args], cwd=str(root), capture_output=True)
    except FileNotFoundError:
        raise EnvError("git is not available on PATH")
    if check and proc.returncode != 0:
        raise EnvError("git %s failed: %s" % (" ".join(args), proc.stderr.decode("utf-8", "replace").strip()))
    if proc.returncode != 0:
        return None
    return proc.stdout if binary else proc.stdout.decode("utf-8", "replace")


def git_head(root):
    try:
        out = run_git(root, ["rev-parse", "HEAD"], check=False)
    except EnvError:
        return None
    return out.strip() if out else None


def staged_paths(root):
    out = run_git(root, ["diff", "--cached", "--name-only", "--no-renames", "-z"])
    return {p for p in out.split("\0") if p}


# ---------------------------------------------------------------- content sources

class WorktreeSource:
    name = "worktree"

    def __init__(self, root):
        self.root = root

    def exists(self, rel):
        return (self.root / rel).exists()

    def is_dir(self, rel):
        return (self.root / rel).is_dir()

    def list_dir(self, rel):
        d = self.root / rel
        if not d.is_dir():
            return []
        return sorted(p.name for p in d.iterdir() if p.is_file())

    def list_subdirs(self, rel):
        d = self.root / rel
        if not d.is_dir():
            return []
        return sorted(p.name for p in d.iterdir() if p.is_dir())

    def read_bytes(self, rel):
        p = self.root / rel
        return p.read_bytes() if p.is_file() else None


class IndexSource:
    """Reads staged content (the Git index), so unstaged edits do not affect results."""

    name = "index"

    def __init__(self, root):
        self.root = root
        out = run_git(root, ["ls-files", "-s", "-z"])
        self.blobs = {}
        for entry in out.split("\0"):
            if not entry:
                continue
            meta, path = entry.split("\t", 1)
            self.blobs[path] = meta.split()[1]
        self.dirs = set()
        for path in self.blobs:
            parts = path.split("/")
            for i in range(1, len(parts)):
                self.dirs.add("/".join(parts[:i]))
        self.cache = {}

    def exists(self, rel):
        return rel in self.blobs or rel in self.dirs

    def is_dir(self, rel):
        return rel in self.dirs

    def list_dir(self, rel):
        prefix = rel.rstrip("/") + "/"
        return sorted(p[len(prefix):] for p in self.blobs if p.startswith(prefix) and "/" not in p[len(prefix):])

    def list_subdirs(self, rel):
        prefix = rel.rstrip("/") + "/"
        return sorted({d[len(prefix):] for d in self.dirs if d.startswith(prefix) and "/" not in d[len(prefix):]})

    def read_bytes(self, rel):
        if rel not in self.blobs:
            return None
        if rel not in self.cache:
            self.cache[rel] = run_git(self.root, ["cat-file", "blob", self.blobs[rel]], binary=True)
        return self.cache[rel]


def norm_rel(path):
    """Repository-relative POSIX path with '.' and '..' resolved; None if it leaves the repository."""
    parts = []
    for part in path.replace("\\", "/").split("/"):
        if part in ("", "."):
            continue
        if part == "..":
            if not parts:
                return None
            parts.pop()
        else:
            parts.append(part)
    return "/".join(parts)


# ------------------------------------------------------------------------ hashing

def normalize_text(data):
    """Decode UTF-8 (dropping a BOM) and convert CRLF and CR line endings to LF."""
    text = data.decode("utf-8-sig", errors="replace")
    return text.replace("\r\n", "\n").replace("\r", "\n")


def heading_title(text):
    return re.sub(r"^\d+(?:\.\d+)*\.?\s+", "", text.strip()).strip()


def substantive_lines(text, rules):
    sections = {s.lower() for s in rules.get("ignore_sections", [])}
    line_res = [re.compile(p) for p in rules.get("ignore_lines", [])]
    out, skip_level, in_fence = [], None, False
    for line in text.split("\n"):
        if FENCE_RE.match(line):
            in_fence = not in_fence
        m = None if in_fence else HEADING_RE.match(line)
        if m:
            level = len(m.group(1))
            if skip_level is not None and level <= skip_level:
                skip_level = None
            if skip_level is None and heading_title(m.group(2)).lower() in sections:
                skip_level = level
                continue
        if skip_level is not None:
            continue
        if any(r.search(line) for r in line_res):
            continue
        out.append(line)
    return out


def sha256(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def hash_pair(data, rules):
    text = normalize_text(data)
    return {"full": sha256(text), "substantive": sha256("\n".join(substantive_lines(text, rules)))}


# ------------------------------------------------------------------ configuration

def load_config(path, text=None):
    try:
        import yaml
    except ImportError:
        raise EnvError("PyYAML is not installed (pip install -r requirements.txt)")
    if text is None:
        if not path.is_file():
            raise ConfigError(["configuration file not found: %s" % path])
        text = path.read_text(encoding="utf-8")
    try:
        data = yaml.safe_load(text)
    except yaml.YAMLError as exc:
        raise ConfigError(["YAML parse error: %s" % exc])
    validate_config(data)
    return data


def _relpath_ok(value):
    return isinstance(value, str) and value and not value.startswith(("/", "\\")) and not SCHEME_RE.match(value) \
        and norm_rel(value) == value.replace("\\", "/").strip("/") and ".." not in value.split("/")


def validate_config(cfg):
    p = []
    if not isinstance(cfg, dict):
        raise ConfigError(["top level must be a mapping"])
    allowed = {"schema_version", "change_root", "change_id_pattern", "baseline_dir", "substantive_hash", "families"}
    for key in sorted(set(cfg) - allowed):
        p.append("unknown top-level key: %s" % key)
    if cfg.get("schema_version") != SCHEMA_VERSION:
        p.append("schema_version must be %d" % SCHEMA_VERSION)
    if not _relpath_ok(cfg.get("change_root")):
        p.append("change_root must be a relative path inside the repository")
    try:
        re.compile(cfg.get("change_id_pattern") or "")
        if not cfg.get("change_id_pattern"):
            p.append("change_id_pattern is required")
    except re.error as exc:
        p.append("change_id_pattern is not a valid regex: %s" % exc)
    bdir = cfg.get("baseline_dir")
    if not (isinstance(bdir, str) and re.fullmatch(r"[A-Za-z0-9._-]+", bdir or "")):
        p.append("baseline_dir must be a single folder name")
    sh = cfg.get("substantive_hash", {})
    if not isinstance(sh, dict) or set(sh) - {"ignore_sections", "ignore_lines"}:
        p.append("substantive_hash may contain only ignore_sections and ignore_lines")
    else:
        if not all(isinstance(s, str) for s in sh.get("ignore_sections", [])):
            p.append("substantive_hash.ignore_sections must be a list of strings")
        for pat in sh.get("ignore_lines", []):
            try:
                re.compile(pat)
            except (re.error, TypeError) as exc:
                p.append("substantive_hash.ignore_lines: invalid regex %r: %s" % (pat, exc))
    fams = cfg.get("families")
    if not isinstance(fams, dict) or not fams:
        p.append("families must be a non-empty mapping")
        raise ConfigError(p)
    paths = {}
    fam_keys = {"path", "producer", "depends_on", "checks", "required", "optional", "ids"}
    for name, fam in fams.items():
        where = "families.%s" % name
        if not isinstance(fam, dict):
            p.append("%s must be a mapping" % where)
            continue
        for key in sorted(set(fam) - fam_keys):
            p.append("%s: unknown key %s" % (where, key))
        path = fam.get("path")
        if not (isinstance(path, str) and re.fullmatch(r"[A-Za-z0-9._-]+", path or "")):
            p.append("%s.path must be a single folder name" % where)
        elif path in paths:
            p.append("%s.path duplicates the path of families.%s" % (where, paths[path]))
        else:
            paths[path] = name
        if path == bdir:
            p.append("%s.path must differ from baseline_dir" % where)
        if not isinstance(fam.get("producer"), str) or not fam.get("producer"):
            p.append("%s.producer is required" % where)
        deps = fam.get("depends_on", [])
        if not isinstance(deps, list):
            p.append("%s.depends_on must be a list" % where)
            deps = []
        for dep in deps:
            if dep == name:
                p.append("%s depends on itself" % where)
            elif dep not in fams:
                p.append("%s depends on unknown family %r" % (where, dep))
        checks = fam.get("checks", [])
        if not isinstance(checks, list) or set(checks) - set(KNOWN_CHECKS):
            p.append("%s.checks must be a subset of %s" % (where, ", ".join(KNOWN_CHECKS)))
        if "freshness" in (checks or []) and not deps:
            p.append("%s: freshness check needs at least one dependency" % where)
        required = fam.get("required", [])
        optional = fam.get("optional", []) or []
        for label, files in (("required", required), ("optional", optional)):
            if not isinstance(files, list) or not all(isinstance(f, str) and f and "/" not in f and "\\" not in f for f in files):
                p.append("%s.%s must be a list of file names" % (where, label))
        if not required:
            p.append("%s.required must list at least one file" % where)
        for i, spec in enumerate(fam.get("ids", []) or []):
            sw = "%s.ids[%d]" % (where, i)
            if not isinstance(spec, dict) or set(spec) != {"name", "pattern", "defined_in", "definition"}:
                p.append("%s must have exactly name, pattern, defined_in, definition" % sw)
                continue
            try:
                re.compile(spec["pattern"])
            except (re.error, TypeError) as exc:
                p.append("%s.pattern invalid: %s" % (sw, exc))
                continue
            if "{id}" not in str(spec["definition"]):
                p.append("%s.definition must contain {id}" % sw)
            else:
                try:
                    re.compile(spec["definition"].replace("{id}", "(%s)" % spec["pattern"]))
                except re.error as exc:
                    p.append("%s.definition invalid: %s" % (sw, exc))
            if spec["defined_in"] not in (required if isinstance(required, list) else []) and \
                    spec["defined_in"] not in (optional if isinstance(optional, list) else []):
                p.append("%s.defined_in must be one of the family's files" % sw)
    # cycle detection
    state = {}

    def visit(n, stack):
        state[n] = "active"
        for d in (fams.get(n) or {}).get("depends_on", []) or []:
            if d not in fams:
                continue
            if state.get(d) == "active":
                p.append("dependency cycle: %s" % " -> ".join(stack + [n, d]))
            elif d not in state:
                visit(d, stack + [n])
        state[n] = "done"

    for n in fams:
        if n not in state:
            visit(n, [])
    if p:
        raise ConfigError(p)


def topo_order(fams):
    order, seen = [], set()

    def visit(n):
        if n in seen:
            return
        seen.add(n)
        for d in fams[n].get("depends_on", []) or []:
            visit(d)
        order.append(n)

    for n in fams:
        visit(n)
    return order


def downstream_closure(fams, name):
    """The family itself plus every family that depends on it, directly or transitively."""
    out, changed = {name}, True
    while changed:
        changed = False
        for n, f in fams.items():
            if n not in out and set(f.get("depends_on", []) or []) & out:
                out.add(n)
                changed = True
    return out


# ---------------------------------------------------------------------- checker

class Checker:
    def __init__(self, root, cfg, cfg_rel, source):
        self.root, self.cfg, self.cfg_rel, self.src = root, cfg, cfg_rel, source
        self.fams = cfg["families"]
        self.rules = cfg.get("substantive_hash", {}) or {}
        self.results = []
        self._anchor_cache = {}

    # helpers
    def change_dir(self, cr):
        return "%s/%s" % (self.cfg["change_root"], cr)

    def fam_dir(self, cr, fam):
        return "%s/%s" % (self.change_dir(cr), self.fams[fam]["path"])

    def baseline_path(self, cr, fam):
        return "%s/%s/%s.json" % (self.change_dir(cr), self.cfg["baseline_dir"], fam)

    def family_files(self, cr, fam):
        """Required files plus existing optional files. Returns (present, missing_required, unconfigured)."""
        f = self.fams[fam]
        names = self.src.list_dir(self.fam_dir(cr, fam))
        required = f.get("required", [])
        optional = f.get("optional", []) or []
        present = [n for n in required if n in names]
        present += [n for n in names if n not in required and any(fnmatch.fnmatchcase(n, pat) for pat in optional)]
        missing = [n for n in required if n not in names]
        unconfigured = [n for n in names if n not in present]
        return sorted(present), missing, unconfigured

    def text(self, rel):
        data = self.src.read_bytes(rel)
        return None if data is None else normalize_text(data)

    def family_hashes(self, cr, fam):
        present, _, _ = self.family_files(cr, fam)
        out = {}
        for n in present:
            rel = "%s/%s" % (self.fam_dir(cr, fam), n)
            out[rel] = hash_pair(self.src.read_bytes(rel), self.rules)
        return out

    def add(self, cr, fam, check, result, severity, artifact, message, upstream=None, evidence=None, follow_up=None):
        self.results.append({
            "change_id": cr, "family": fam, "check": check, "result": result, "severity": severity,
            "artifact": artifact, "upstream": upstream, "message": message,
            "evidence": evidence or {}, "follow_up": follow_up,
        })

    def discover_changes(self):
        pat = re.compile(self.cfg["change_id_pattern"])
        return [d for d in self.src.list_subdirs(self.cfg["change_root"]) if pat.search(d)]

    # presence
    def check_presence(self, cr, fam):
        d = self.fam_dir(cr, fam)
        if not self.src.is_dir(d):
            self.add(cr, fam, "presence", "NOT_STARTED", "info", d + "/",
                     "Family folder does not exist; the activity has not produced artifacts for this change.")
            return False
        present, missing, unconfigured = self.family_files(cr, fam)
        for n in missing:
            self.add(cr, fam, "presence", "MISSING_ARTIFACT", "error", "%s/%s" % (d, n),
                     "Required file is missing.",
                     follow_up={"action": "rerun-capability", "capability": self.fams[fam]["producer"],
                                "command": "/%s %s" % (self.fams[fam]["producer"], cr)})
        if not missing:
            ev = {"files": present}
            if unconfigured:
                ev["unconfigured_files"] = unconfigured
            self.add(cr, fam, "presence", "PASS", "info", d + "/",
                     "All required files present." + (" Unconfigured files are not tracked: %s." % ", ".join(unconfigured) if unconfigured else ""),
                     evidence=ev)
        return True

    # links
    def anchors(self, rel):
        if rel not in self._anchor_cache:
            found, counts, in_fence = set(), {}, False
            for line in (self.text(rel) or "").split("\n"):
                if FENCE_RE.match(line):
                    in_fence = not in_fence
                    continue
                if in_fence:
                    continue
                found.update(a.lower() for a in HTML_ANCHOR_RE.findall(line))
                m = HEADING_RE.match(line)
                if m:
                    slug = github_slug(m.group(2))
                    n = counts.get(slug, 0)
                    counts[slug] = n + 1
                    found.add(slug if n == 0 else "%s-%d" % (slug, n))
            self._anchor_cache[rel] = found
        return self._anchor_cache[rel]

    def check_links(self, cr, fam):
        present, _, _ = self.family_files(cr, fam)
        checked = broken = 0
        for n in present:
            rel = "%s/%s" % (self.fam_dir(cr, fam), n)
            base = rel.rsplit("/", 1)[0]
            in_fence = False
            for lineno, line in enumerate(self.text(rel).split("\n"), 1):
                if FENCE_RE.match(line):
                    in_fence = not in_fence
                    continue
                if in_fence:
                    continue
                for target in LINK_RE.findall(line):
                    if SCHEME_RE.match(target):
                        continue
                    checked += 1
                    path, _, frag = target.partition("#")
                    tgt = rel if not path else norm_rel("%s/%s" % (base, path))
                    if tgt is None or not self.src.exists(tgt):
                        broken += 1
                        self.add(cr, fam, "links", "BROKEN_REFERENCE", "error", rel,
                                 "Link target does not exist: %s" % target,
                                 evidence={"line": lineno, "target": target, "resolved": tgt})
                    elif frag and tgt.endswith(".md") and not self.src.is_dir(tgt) and frag.lower() not in self.anchors(tgt):
                        broken += 1
                        self.add(cr, fam, "links", "BROKEN_REFERENCE", "warning", rel,
                                 "Link anchor not found in target: %s" % target,
                                 evidence={"line": lineno, "target": target, "resolved": tgt, "anchor": frag,
                                           "note": "Anchors are derived with GitHub-style heading slugs; treat as a warning."})
        if not broken:
            self.add(cr, fam, "links", "PASS", "info", self.fam_dir(cr, fam) + "/",
                     "All %d relative links resolve." % checked, evidence={"links_checked": checked})

    # ids
    def id_definitions(self, cr, fam, spec):
        """Returns (live: {id: [lines]}, quoted: set of ids defined only in History or quoted)."""
        rel = "%s/%s" % (self.fam_dir(cr, fam), spec["defined_in"])
        text = self.text(rel)
        if text is None:
            return None, None, rel
        def_re = re.compile(spec["definition"].replace("{id}", "(%s)" % spec["pattern"]))
        ignore = {s.lower() for s in self.rules.get("ignore_sections", [])}
        live, quoted, skip_level, in_fence = {}, set(), None, False
        for lineno, line in enumerate(text.split("\n"), 1):
            if FENCE_RE.match(line):
                in_fence = not in_fence
            m = None if in_fence else HEADING_RE.match(line)
            if m:
                level = len(m.group(1))
                if skip_level is not None and level <= skip_level:
                    skip_level = None
                if skip_level is None and heading_title(m.group(2)).lower() in ignore:
                    skip_level = level
            unquoted = re.sub(r"^(\s*>\s?)+", "", line)
            dm = def_re.search(unquoted)
            if not dm:
                continue
            if skip_level is None and unquoted == line:
                live.setdefault(dm.group(1), []).append(lineno)
            else:
                quoted.add(dm.group(1))
        return live, quoted, rel

    def check_ids(self, cr, fam):
        for spec in self.fams[fam].get("ids", []) or []:
            live, quoted, def_rel = self.id_definitions(cr, fam, spec)
            if live is None:
                continue  # missing defining file is reported by presence
            dups = {k: v for k, v in live.items() if len(v) > 1}
            for k, lines in sorted(dups.items()):
                self.add(cr, fam, "id-definition", "DUPLICATE_ID", "error", def_rel,
                         "%s is defined %d times." % (k, len(lines)),
                         evidence={"id": k, "id_family": spec["name"], "lines": lines})
            defined = set(live) | quoted
            ref_re = re.compile(r"(?<![\w-])(%s)(?![\w])" % spec["pattern"])
            scanned, refs, broken = [], 0, {}
            for scan_fam in sorted(downstream_closure(self.fams, fam)):
                if not self.src.is_dir(self.fam_dir(cr, scan_fam)):
                    continue
                present, _, _ = self.family_files(cr, scan_fam)
                for n in present:
                    rel = "%s/%s" % (self.fam_dir(cr, scan_fam), n)
                    scanned.append(rel)
                    for lineno, line in enumerate(self.text(rel).split("\n"), 1):
                        for ref in ref_re.findall(line):
                            refs += 1
                            if ref not in defined:
                                broken.setdefault((rel, scan_fam, ref), []).append(lineno)
            for (rel, scan_fam, ref), lines in sorted(broken.items()):
                self.add(cr, scan_fam, "id-reference", "BROKEN_REFERENCE", "error", rel,
                         "%s is referenced but not defined in %s." % (ref, def_rel),
                         upstream=fam if scan_fam != fam else None,
                         evidence={"id": ref, "id_family": spec["name"], "defined_in": def_rel, "lines": lines})
            if not dups and not broken:
                superseded = sorted(quoted - set(live))
                ev = {"id_family": spec["name"], "defined_in": def_rel, "definitions": len(live),
                      "references_checked": refs, "files_scanned": len(scanned)}
                if superseded:
                    ev["defined_only_in_history_or_quotes"] = superseded
                self.add(cr, fam, "ids", "PASS", "info", def_rel,
                         "%s: %d definitions, no duplicates, %d references resolve." % (spec["name"], len(live), refs),
                         evidence=ev)

    # freshness
    def load_baseline(self, cr, fam):
        rel = self.baseline_path(cr, fam)
        data = self.src.read_bytes(rel)
        if data is None:
            return rel, None, None
        try:
            b = json.loads(normalize_text(data))
        except ValueError as exc:
            return rel, None, "baseline is not valid JSON: %s" % exc
        problems = []
        if b.get("schema_version") != BASELINE_SCHEMA_VERSION:
            problems.append("unsupported schema_version")
        if b.get("change_id") != cr or b.get("family") != fam:
            problems.append("change_id/family do not match the file location")
        if b.get("basis") not in BASES:
            problems.append("unknown basis")
        if not isinstance(b.get("upstream"), dict) or not isinstance(b.get("artifact"), dict):
            problems.append("missing artifact or upstream hashes")
        return rel, (None if problems else b), ("; ".join(problems) if problems else None)

    def git_context(self, cr, fams):
        ctx = {}
        for f in fams:
            try:
                out = run_git(self.root, ["log", "-1", "--format=%h %cI", "--", self.fam_dir(cr, f)], check=False)
            except EnvError:
                out = None
            ctx[f] = out.strip() if out else None
        return {"last_commit_touching": ctx,
                "note": "Context only. Commit order is not used to decide freshness."}

    def check_freshness(self, cr, fam, stale_families):
        f = self.fams[fam]
        producer = f["producer"]
        rerun = {"action": "rerun-capability", "capability": producer, "command": "/%s %s" % (producer, cr),
                 "then": "After the refresh and with user authorization: record-baseline --basis refreshed",
                 "requires_user_authorization": True}
        brel, baseline, berror = self.load_baseline(cr, fam)
        if berror:
            self.add(cr, fam, "baseline", "INVALID_CONFIGURATION", "error", brel,
                     "Baseline file is unusable: %s" % berror,
                     evidence={"baseline": brel})
            return
        current_artifact = self.family_hashes(cr, fam)
        for up in f.get("depends_on", []) or []:
            up_dir = self.fam_dir(cr, up)
            if not self.src.is_dir(up_dir):
                self.add(cr, fam, "freshness", "MISSING_ARTIFACT", "error", self.fam_dir(cr, fam) + "/",
                         "Upstream family %s has no artifacts for this change." % up, upstream=up,
                         evidence={"upstream_path": up_dir + "/"})
                continue
            if baseline is None or up not in baseline.get("upstream", {}):
                self.add(cr, fam, "freshness", "UNBASELINED", "warning", self.fam_dir(cr, fam) + "/",
                         "No recorded baseline for this dependency; freshness cannot be determined.",
                         upstream=up,
                         evidence={"baseline": brel, "baseline_exists": baseline is not None,
                                   "git_context": self.git_context(cr, [fam, up])},
                         follow_up={"action": "record-baseline", "requires_user_authorization": True,
                                    "options": ["attested-existing (one-time starting point for existing artifacts)",
                                                "refreshed (after rerunning %s)" % producer]})
                continue
            recorded = baseline["upstream"][up].get("files", {})
            current = self.family_hashes(cr, up)
            same_rules = baseline.get("substantive_rules") == {
                "ignore_sections": list(self.rules.get("ignore_sections", [])),
                "ignore_lines": list(self.rules.get("ignore_lines", []))}
            substantive, bookkeeping = [], []
            for path in sorted(set(recorded) | set(current)):
                if path not in current:
                    substantive.append({"path": path, "change": "removed", "scope": "substantive"})
                elif path not in recorded:
                    substantive.append({"path": path, "change": "added", "scope": "substantive"})
                elif recorded[path].get("full") != current[path]["full"]:
                    if same_rules and recorded[path].get("substantive") == current[path]["substantive"]:
                        bookkeeping.append({"path": path, "change": "modified", "scope": "bookkeeping-only"})
                    else:
                        substantive.append({"path": path, "change": "modified", "scope": "substantive"})
            ev = {"baseline": brel, "baseline_basis": baseline["basis"],
                  "baseline_recorded_at": baseline.get("recorded_at")}
            if baseline["basis"] == "attested-existing":
                ev["baseline_note"] = "Baseline is an attestation of a starting point, not proof of historical synchronization."
            if not same_rules:
                ev["substantive_rules_changed"] = "Substantive exclusions changed since recording; any change is treated as substantive."
            artifact_changed = sorted(p for p in set(current_artifact) | set(baseline["artifact"].get("files", {}))
                                      if current_artifact.get(p, {}).get("full") !=
                                      baseline["artifact"].get("files", {}).get(p, {}).get("full"))
            if artifact_changed:
                ev["downstream_changed_since_baseline"] = artifact_changed
            if substantive:
                ev["changed"] = substantive + bookkeeping
                if artifact_changed:
                    ev["hint"] = "Downstream files also changed since the baseline. If this was the refresh, record a new baseline with user authorization."
                stale_families.add(fam)
                self.add(cr, fam, "freshness", "STALE", "warning", self.fam_dir(cr, fam) + "/",
                         "Upstream %s changed substantively since the baseline (%d file(s))." % (up, len(substantive)),
                         upstream=up, evidence=ev, follow_up=rerun)
            else:
                msg = "Upstream %s content matches the baseline." % up
                if bookkeeping:
                    ev["bookkeeping_only_changes"] = bookkeeping
                    msg += " Bookkeeping-only differences (History / Last updated) in %d file(s)." % len(bookkeeping)
                if up in stale_families:
                    ev["upstream_family_stale"] = True
                    msg += " Note: %s is itself STALE against its own upstream." % up
                self.add(cr, fam, "freshness", "PASS", "info", self.fam_dir(cr, fam) + "/", msg,
                         upstream=up, evidence=ev)

    def run(self, crs, families):
        stale = {}
        for cr in crs:
            stale[cr] = set()
            started = {}
            for fam in topo_order(self.fams):
                started[fam] = self.src.is_dir(self.fam_dir(cr, fam))
            for fam in topo_order(self.fams):
                if families and fam not in families:
                    continue
                checks = self.fams[fam].get("checks", [])
                if "presence" in checks:
                    self.check_presence(cr, fam)
                if not started[fam]:
                    continue
                if "links" in checks:
                    self.check_links(cr, fam)
                if "ids" in checks:
                    self.check_ids(cr, fam)
            for fam in topo_order(self.fams):
                if (families and fam not in families) or not started[fam]:
                    continue
                if "freshness" in self.fams[fam].get("checks", []):
                    self.check_freshness(cr, fam, stale[cr])
        return self.results


def github_slug(heading):
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading)
    text = re.sub(r"<[^>]+>", "", text).strip().lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


# ------------------------------------------------------------------------ output

def iso_now():
    return datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def mark_blocking(results, block_on, staged):
    blocking = 0
    for r in results:
        b = False
        if r["severity"] == "error":
            if block_on == "all":
                b = True
            elif block_on == "staged":
                b = r["artifact"] in staged
        r["blocking"] = b
        blocking += b
    return blocking


def build_report(results, crs, source, cfg_rel, root, block_on, exit_code):
    by_result, by_sev = {}, {"error": 0, "warning": 0, "info": 0}
    for r in results:
        by_result[r["result"]] = by_result.get(r["result"], 0) + 1
        by_sev[r["severity"]] = by_sev.get(r["severity"], 0) + 1
    return {
        "tool": TOOL, "tool_version": TOOL_VERSION, "schema_version": SCHEMA_VERSION,
        "executed_at": iso_now(), "content_source": source, "config": cfg_rel,
        "git_head": git_head(root), "changes": crs, "block_on": block_on,
        "summary": {"by_result": by_result, "by_severity": by_sev,
                    "blocking_errors": sum(1 for r in results if r.get("blocking")), "exit_code": exit_code},
        "limitations": LIMITATIONS,
        "results": results,
    }


def render_summary(report):
    lines = ["check-consistency %s | source: %s | changes: %s" % (
        report["tool_version"], report["content_source"], ", ".join(report["changes"]) or "(none)")]
    shown = [r for r in report["results"] if r["severity"] != "info" or r["result"] == "NOT_STARTED"
             or r["evidence"].get("bookkeeping_only_changes") or r["evidence"].get("upstream_family_stale")]
    for r in shown:
        tag = {"error": "BLOCK" if r.get("blocking") else "ERROR", "warning": "WARN", "info": "INFO"}[r["severity"]]
        edge = r["family"] or "-"
        if r.get("upstream"):
            edge = "%s <- %s" % (r["family"], r["upstream"])
        line = "  %-5s %-21s %s %s: %s" % (tag, r["result"], r["change_id"] or "", edge, r["message"])
        loc = r["artifact"]
        if r["evidence"].get("line"):
            loc = "%s:%s" % (loc, r["evidence"]["line"])
        elif r["evidence"].get("lines"):
            loc = "%s:%s" % (loc, ",".join(str(x) for x in r["evidence"]["lines"][:5]))
        lines.append(line)
        lines.append("        at %s" % loc)
        for c in r["evidence"].get("changed", []):
            lines.append("        %s %s (%s)" % (c["change"], c["path"], c["scope"]))
        if r.get("follow_up") and r["follow_up"].get("command"):
            lines.append("        follow-up: %s (requires user authorization)" % r["follow_up"]["command"])
    s = report["summary"]
    counts = ", ".join("%d %s" % (v, k) for k, v in sorted(s["by_result"].items()))
    lines.append("Summary: %s | errors %d (blocking %d), warnings %d | exit %d" % (
        counts or "no results", s["by_severity"]["error"], s["blocking_errors"], s["by_severity"]["warning"], s["exit_code"]))
    lines.append("PASS is deterministic only; it does not establish semantic correctness. enterprise-inputs/ is not tracked.")
    return "\n".join(lines)


def write_json(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(obj, fh, indent=2, ensure_ascii=False)
        fh.write("\n")


# ---------------------------------------------------------------------- commands

def cmd_check(args, root, cfg_path):
    inside = cfg_path.is_relative_to(root)
    cfg_rel = cfg_path.relative_to(root).as_posix() if inside else cfg_path.name
    source = IndexSource(root) if args.source == "index" else WorktreeSource(root)
    cfg_text = None
    if args.source == "index" and inside:
        staged_cfg = source.read_bytes(cfg_rel)  # validate the configuration being committed
        cfg_text = None if staged_cfg is None else normalize_text(staged_cfg)
    try:
        cfg = load_config(cfg_path, cfg_text)
    except ConfigError as exc:
        results = [{"change_id": None, "family": None, "check": "configuration", "result": "INVALID_CONFIGURATION",
                    "severity": "error", "artifact": cfg_rel, "upstream": None,
                    "message": problem, "evidence": {}, "follow_up": None, "blocking": True}
                   for problem in exc.problems]
        report = build_report(results, args.cr or [], args.source, cfg_rel, root, args.block_on, EXIT_CONFIG)
        emit(args, report)
        return EXIT_CONFIG
    checker = Checker(root, cfg, cfg_rel, source)
    pat = re.compile(cfg["change_id_pattern"])
    for cr in args.cr or []:
        if not pat.search(cr):
            raise EnvError("change ID %r does not match change_id_pattern" % cr)
        if not source.is_dir(checker.change_dir(cr)):
            raise EnvError("no folder %s in the %s" % (checker.change_dir(cr), args.source))
    for fam in args.family or []:
        if fam not in cfg["families"]:
            raise EnvError("unknown family %r (configured: %s)" % (fam, ", ".join(cfg["families"])))
    crs = args.cr or checker.discover_changes()
    checker.add(None, None, "configuration", "PASS", "info", cfg_rel, "Configuration is valid.",
                evidence={"families": list(cfg["families"])})
    results = checker.run(crs, set(args.family or []))
    staged = staged_paths(root) if args.block_on == "staged" else set()
    blocking = mark_blocking(results, args.block_on, staged)
    code = EXIT_ERRORS if blocking else EXIT_OK
    report = build_report(results, crs, args.source, cfg_rel, root, args.block_on, code)
    emit(args, report)
    return code


def emit(args, report):
    if args.output:
        write_json(pathlib.Path(args.output), report)
    if args.format in ("summary", "both"):
        print(render_summary(report))
    if args.format == "json" or (args.format == "both" and not args.output):
        print(json.dumps(report, indent=2, ensure_ascii=False))


def committed_hashes(root, paths, rules):
    out = {}
    for p in paths:
        data = run_git(root, ["show", "HEAD:%s" % p], check=False, binary=True)
        out[p] = None if data is None else hash_pair(data, rules)
    return out


def cmd_record(args, root, cfg_path):
    cfg = load_config(cfg_path)
    fams = cfg["families"]
    if args.family not in fams:
        raise EnvError("unknown family %r" % args.family)
    if not fams[args.family].get("depends_on"):
        raise EnvError("family %r has no upstream dependencies; a baseline is not meaningful" % args.family)
    if not re.search(cfg["change_id_pattern"], args.cr):
        raise EnvError("change ID %r does not match change_id_pattern" % args.cr)
    if not args.user_authorized:
        raise Refused("recording a baseline requires explicit user authorization (--user-authorized)")
    note = (args.note or "").strip()
    if args.basis in ("reviewed-no-change", "attested-existing") and not note:
        raise Refused("--note is required for basis %s" % args.basis)

    src = WorktreeSource(root)
    checker = Checker(root, cfg, "", src)
    fam = args.family
    if not src.is_dir(checker.fam_dir(args.cr, fam)):
        raise Refused("%s has no artifacts at %s" % (fam, checker.fam_dir(args.cr, fam)))
    _, missing, _ = checker.family_files(args.cr, fam)
    if missing:
        raise Refused("required files missing in %s: %s" % (fam, ", ".join(missing)))
    upstream = {}
    for up in fams[fam]["depends_on"]:
        if not src.is_dir(checker.fam_dir(args.cr, up)):
            raise Refused("upstream family %s has no artifacts" % up)
        _, up_missing, _ = checker.family_files(args.cr, up)
        if up_missing:
            raise Refused("required files missing in upstream %s: %s" % (up, ", ".join(up_missing)))
        upstream[up] = {"path": checker.fam_dir(args.cr, up), "files": checker.family_hashes(args.cr, up)}
    artifact = checker.family_hashes(args.cr, fam)

    brel, prior, berror = checker.load_baseline(args.cr, fam)
    if berror:
        raise Refused("existing baseline %s is unusable (%s); resolve it before recording" % (brel, berror))
    if args.basis == "attested-existing" and prior is not None:
        raise Refused("a baseline already exists (%s, basis %s); attested-existing is a one-time starting point"
                      % (prior.get("recorded_at"), prior.get("basis")))
    if args.basis == "reviewed-no-change" and prior is None:
        raise Refused("no prior baseline exists; reviewed-no-change applies only after a recorded baseline")
    if args.basis == "refreshed":
        if prior is not None:
            before = {p: h.get("substantive") for p, h in prior["artifact"].get("files", {}).items()}
            reference = "the previous baseline"
        else:
            before = {p: (h or {}).get("substantive") for p, h in committed_hashes(root, list(artifact), checker.rules).items()}
            reference = "the committed version (HEAD)"
        now = {p: h["substantive"] for p, h in artifact.items()}
        if before == now:
            raise Refused("basis 'refreshed' needs evidence of a refresh: %s content is substantively unchanged "
                          "since %s" % (fam, reference))

    tracked = [checker.fam_dir(args.cr, f) for f in [fam] + list(upstream)]
    uncommitted = []
    try:
        out = run_git(root, ["status", "--porcelain", "-z", "--untracked-files=all", "--", *tracked], check=False)
        uncommitted = sorted({e[3:] for e in (out or "").split("\0") if len(e) > 3})
    except EnvError:
        uncommitted = None
    record = {
        "schema_version": BASELINE_SCHEMA_VERSION,
        "kind": "delivery-workflow-baseline",
        "change_id": args.cr,
        "family": fam,
        "recorded_at": iso_now(),
        "basis": args.basis,
        "statement": BASIS_STATEMENTS[args.basis],
        "note": note,
        "user_authorized": True,
        "recorded_by": "%s %s record-baseline" % (TOOL, TOOL_VERSION),
        "hash_algorithm": "sha256 of UTF-8 text with CRLF/CR normalized to LF",
        "substantive_rules": {"ignore_sections": list(checker.rules.get("ignore_sections", [])),
                              "ignore_lines": list(checker.rules.get("ignore_lines", []))},
        "git": {"head": git_head(root), "uncommitted_paths": uncommitted,
                "note": "Context only. Freshness is decided by content hashes."},
        "artifact": {"path": checker.fam_dir(args.cr, fam), "files": artifact},
        "upstream": upstream,
        "supersedes": None if prior is None else {"recorded_at": prior.get("recorded_at"), "basis": prior.get("basis")},
    }
    write_json(root / brel, record)
    print("Recorded %s baseline for %s %s at %s." % (args.basis, args.cr, fam, brel))
    if args.basis == "attested-existing":
        print("This is an attestation of a starting point, not proof of historical synchronization.")
    if uncommitted:
        print("Note: %d tracked path(s) were uncommitted at recording time; commit the baseline with them." % len(uncommitted))
    return EXIT_OK


def main(argv=None):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    common = argparse.ArgumentParser(add_help=False)  # accepted before or after the subcommand
    common.add_argument("--root", default=argparse.SUPPRESS, help="repository root (default: parent of tools/)")
    common.add_argument("--config", default=argparse.SUPPRESS,
                        help="configuration file (default: config/delivery-workflow.yaml)")
    parser = argparse.ArgumentParser(prog="check-consistency.py", description=__doc__.split("\n\n")[0],
                                     parents=[common])
    sub = parser.add_subparsers(dest="command", required=True)
    c = sub.add_parser("check", help="run deterministic checks", parents=[common])
    c.add_argument("--cr", action="append", help="change ID (repeatable; default: all changes)")
    c.add_argument("--family", action="append", help="limit to a family (repeatable)")
    c.add_argument("--source", choices=["worktree", "index"], default="worktree")
    c.add_argument("--format", choices=["summary", "json", "both"], default="summary")
    c.add_argument("--output", help="also write the JSON report to this path")
    c.add_argument("--block-on", choices=["staged", "all", "none"], default="all",
                   help="which errors produce exit 1 (default: all)")
    r = sub.add_parser("record-baseline", help="record a downstream family's upstream baseline", parents=[common])
    r.add_argument("--cr", required=True)
    r.add_argument("--family", required=True)
    r.add_argument("--basis", required=True, choices=BASES)
    r.add_argument("--note", default="")
    r.add_argument("--user-authorized", action="store_true",
                   help="confirms the user explicitly authorized this baseline")
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return EXIT_ENV if exc.code else EXIT_OK
    root_arg, config_arg = getattr(args, "root", None), getattr(args, "config", None)
    root = pathlib.Path(root_arg).resolve() if root_arg else pathlib.Path(__file__).resolve().parents[1]
    cfg_path = pathlib.Path(config_arg).resolve() if config_arg else root / "config" / "delivery-workflow.yaml"
    try:
        if args.command == "check":
            return cmd_check(args, root, cfg_path)
        return cmd_record(args, root, cfg_path)
    except ConfigError as exc:
        print("check-consistency: invalid configuration: %s" % exc, file=sys.stderr)
        return EXIT_CONFIG
    except Refused as exc:
        print("check-consistency: refused: %s" % exc, file=sys.stderr)
        return EXIT_ERRORS
    except EnvError as exc:
        print("check-consistency: %s" % exc, file=sys.stderr)
        return EXIT_ENV


if __name__ == "__main__":
    sys.exit(main())
