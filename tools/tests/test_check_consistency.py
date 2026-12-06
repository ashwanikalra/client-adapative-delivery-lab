"""Tests for tools/check-consistency.py and .githooks/pre-commit.

Every test works in a temporary clone of this repository. The new tooling files are
copied from the working tree into the clone and committed there only. Edits to
delivery artifacts inside the clone are marked TEST-ONLY PERTURBATION; nothing is
written to, committed in, or pushed from the real repository.

Run from the repository root:  python -m unittest discover -s tools/tests -v
"""

import importlib.util
import json
import os
import pathlib
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest

REPO = pathlib.Path(__file__).resolve().parents[2]
TOOLING = ["tools/check-consistency.py", "config/delivery-workflow.yaml", ".githooks/pre-commit",
           ".gitattributes", "requirements.txt"]
CR = "CR-2026-0147"
D = "delivery/%s" % CR
REQ, CS, TS = D + "/requirements", D + "/current-state", D + "/solution-design"
MARK = "TEST-ONLY PERTURBATION (temporary clone; not client content)"
NOTE = "TEST-ONLY attestation inside a temporary clone"


def load_module():
    spec = importlib.util.spec_from_file_location("check_consistency", REPO / "tools" / "check-consistency.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _rm_readonly(func, path, _):
    os.chmod(path, stat.S_IWRITE)
    func(path)


class Lab:
    """A temporary clone with the tooling committed (test-only) inside it."""

    def __init__(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp(prefix="ccheck-"))
        self.root = self.tmp / "lab"
        subprocess.run(["git", "clone", "--quiet", "--no-hardlinks", str(REPO), str(self.root)], check=True)
        self.git("config", "user.name", "consistency-test")
        self.git("config", "user.email", "consistency-test@example.invalid")
        self.git("config", "core.autocrlf", "true")
        for rel in TOOLING:
            dst = self.root / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(REPO / rel, dst)
        self.git("add", *TOOLING)
        self.git("add", "--chmod=+x", ".githooks/pre-commit")
        self.git("commit", "--quiet", "--no-verify", "-m", "test-only: add consistency tooling to temporary clone")

    def close(self):
        shutil.rmtree(self.tmp, onerror=_rm_readonly)

    def env(self, **extra):
        env = {k: v for k, v in os.environ.items() if k not in ("SKIP_CONSISTENCY_HOOK", "CONSISTENCY_HOOK_PYTHON")}
        env.update(extra)
        return env

    def git(self, *args, env=None, check=True):
        return subprocess.run(["git", *args], cwd=str(self.root), capture_output=True, text=True,
                              encoding="utf-8", errors="replace", env=env or self.env(), check=check)

    def checker(self, *args, env=None):
        return subprocess.run([sys.executable, str(self.root / "tools" / "check-consistency.py"), *args],
                              cwd=str(self.root), capture_output=True, text=True, encoding="utf-8",
                              errors="replace", env=env or self.env())

    def check(self, *args):
        proc = self.checker("check", "--format", "json", *args)
        try:
            report = json.loads(proc.stdout)
        except ValueError:
            raise AssertionError("no JSON (exit %d): %s %s" % (proc.returncode, proc.stdout, proc.stderr))
        return proc.returncode, report

    def record(self, family, basis, note=NOTE, authorized=True):
        args = ["record-baseline", "--cr", CR, "--family", family, "--basis", basis]
        if note is not None:
            args += ["--note", note]
        if authorized:
            args.append("--user-authorized")
        return self.checker(*args)

    def attest_all(self, commit=False):
        for fam in ("current-state", "target-state"):
            proc = self.record(fam, "attested-existing")
            assert proc.returncode == 0, proc.stderr
        if commit:
            self.git("add", D + "/baselines")
            self.git("commit", "--quiet", "--no-verify", "-m", "test-only: baselines")

    # edits (preserve the file's line endings)
    def _rw(self, rel, fn):
        p = self.root / rel
        data = p.read_bytes()
        nl = b"\r\n" if b"\r\n" in data else b"\n"
        p.write_bytes(fn(data, nl))

    def insert_before(self, rel, line_regex, text):
        def fn(data, nl):
            lines = data.split(nl)
            for i, line in enumerate(lines):
                if re.match(line_regex, line.decode("utf-8")):
                    lines[i:i] = [t.encode("utf-8") for t in text.split("\n")] + [b""]
                    return nl.join(lines)
            raise AssertionError("anchor %r not found in %s" % (line_regex, rel))
        self._rw(rel, fn)

    def append(self, rel, text):
        self._rw(rel, lambda data, nl: data.rstrip(nl) + nl + text.encode("utf-8") + nl)

    def replace(self, rel, old, new):
        def fn(data, nl):
            assert old.encode("utf-8") in data, old
            return data.replace(old.encode("utf-8"), new.encode("utf-8"), 1)
        self._rw(rel, fn)

    def commit(self, *paths, env=None, message="test-only commit"):
        self.git("add", *paths)
        proc = self.git("commit", "-m", message, env=env, check=False)
        return proc.returncode, proc.stdout + proc.stderr


def find(report, check=None, result=None, family=None, upstream=None):
    return [r for r in report["results"]
            if (check is None or r["check"] == check) and (result is None or r["result"] == result)
            and (family is None or r["family"] == family) and (upstream is None or r["upstream"] == upstream)]


def freshness(report):
    return {(r["family"], r["upstream"]): r["result"] for r in report["results"] if r["check"] == "freshness"}


class LabTestCase(unittest.TestCase):
    def setUp(self):
        self.lab = Lab()
        self.addCleanup(self.lab.close)


# ------------------------------------------------------------------ unit tests

class HashingTests(unittest.TestCase):
    mod = load_module()
    rules = {"ignore_sections": ["History"], "ignore_lines": [r"^\*\*Last updated:\*\*"]}

    def test_12_crlf_and_lf_hash_identically(self):
        lf = b"# T\n\n- **BR-01 x:** y\n"
        self.assertEqual(self.mod.hash_pair(lf, self.rules), self.mod.hash_pair(lf.replace(b"\n", b"\r\n"), self.rules))
        self.assertEqual(self.mod.hash_pair(lf, self.rules), self.mod.hash_pair(b"\xef\xbb\xbf" + lf, self.rules))

    def test_substantive_hash_ignores_history_and_last_updated_only(self):
        base = "# T\n**Last updated:** 2026-01-01\n## A\nbody\n### History\n- old\n## B\nmore\n## 9. History\n- x\n"
        a = self.mod.hash_pair(base.encode(), self.rules)
        b = self.mod.hash_pair(base.replace("2026-01-01", "2099-01-01").replace("- old", "- new").replace("- x", "- y").encode(), self.rules)
        c = self.mod.hash_pair(base.replace("more", "changed").encode(), self.rules)
        self.assertNotEqual(a["full"], b["full"])
        self.assertEqual(a["substantive"], b["substantive"])
        self.assertNotEqual(a["substantive"], c["substantive"])


# ------------------------------------------------------- configuration tests

class ConfigurationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lab = Lab()

    @classmethod
    def tearDownClass(cls):
        cls.lab.close()

    def bad_config(self, transform):
        text = (self.lab.root / "config" / "delivery-workflow.yaml").read_text(encoding="utf-8")
        path = self.lab.tmp / "bad-config.yaml"
        path.write_text(transform(text), encoding="utf-8")
        return self.lab.check("--config", str(path))

    def test_01_valid_configuration(self):
        code, report = self.lab.check()
        self.assertEqual(code, 0)
        self.assertEqual(len(find(report, "configuration", "PASS")), 1)
        for key in ("tool", "schema_version", "executed_at", "content_source", "config", "git_head", "summary", "results"):
            self.assertIn(key, report)
        self.assertEqual(report["summary"]["exit_code"], 0)
        for r in report["results"]:
            for key in ("change_id", "family", "check", "result", "severity", "artifact", "upstream", "evidence", "follow_up"):
                self.assertIn(key, r)

    def test_02_dependency_cycle_is_invalid(self):
        code, report = self.bad_config(lambda t: t.replace(
            "producer: requirements-elaboration\n    depends_on: []",
            "producer: requirements-elaboration\n    depends_on: [target-state]"))
        self.assertEqual(code, 2)
        msgs = [r["message"] for r in find(report, "configuration", "INVALID_CONFIGURATION")]
        self.assertTrue(any("cycle" in m for m in msgs), msgs)

    def test_02_unknown_dependency_bad_regex_unknown_key(self):
        code, report = self.bad_config(lambda t: t.replace("depends_on: [requirements]", "depends_on: [requirementz]")
                                       .replace("pattern: 'CSG-\\d{3}'", "pattern: 'CSG-(\\d{3}'")
                                       .replace("schema_version: 1", "schema_version: 1\nextra_key: true"))
        self.assertEqual(code, 2)
        msgs = " | ".join(r["message"] for r in report["results"])
        self.assertIn("unknown family 'requirementz'", msgs)
        self.assertIn("pattern invalid", msgs)
        self.assertIn("unknown top-level key: extra_key", msgs)

    def test_06_initial_state_is_unbaselined(self):
        code, report = self.lab.check()
        self.assertEqual(code, 0, "warnings must not produce a nonzero exit code")
        self.assertEqual(freshness(report), {("current-state", "requirements"): "UNBASELINED",
                                             ("target-state", "requirements"): "UNBASELINED",
                                             ("target-state", "current-state"): "UNBASELINED"})
        for r in find(report, "freshness"):
            self.assertEqual(r["severity"], "warning")
            self.assertIn("git_context", r["evidence"])
        self.assertEqual(len(find(report, "presence", "NOT_STARTED")), 3)  # CR-2026-0193
        self.assertFalse([r for r in report["results"] if r["severity"] == "error"])


# --------------------------------------------------------------- check tests

class CheckTests(LabTestCase):
    def test_03_missing_required_artifact(self):
        (self.lab.root / CS / "current-state-readiness.md").unlink()
        code, report = self.lab.check("--cr", CR)
        self.assertEqual(code, 1)
        missing = find(report, "presence", "MISSING_ARTIFACT", "current-state")
        self.assertEqual([r["artifact"] for r in missing], [CS + "/current-state-readiness.md"])
        self.assertEqual(missing[0]["follow_up"]["capability"], "current-state-impact")

    def test_04_broken_link(self):
        self.lab.insert_before(REQ + "/feature.md", r"## Dependencies", "- %s: [missing](test-only-missing.md)" % MARK)
        code, report = self.lab.check("--cr", CR)
        self.assertEqual(code, 1)
        broken = find(report, "links", "BROKEN_REFERENCE")
        self.assertEqual(len(broken), 1)
        self.assertEqual(broken[0]["artifact"], REQ + "/feature.md")
        self.assertEqual(broken[0]["severity"], "error")

    def test_04_broken_id_reference(self):
        self.lab.insert_before(CS + "/current-state-assessment.md", r"## 2\. Source and evidence register",
                               "%s refers to F01-S01-AC99." % MARK)
        code, report = self.lab.check("--cr", CR)
        self.assertEqual(code, 1)
        broken = find(report, "id-reference", "BROKEN_REFERENCE")
        self.assertEqual([(r["evidence"]["id"], r["family"], r["upstream"]) for r in broken],
                         [("F01-S01-AC99", "current-state", "requirements")])

    def test_05_duplicate_id(self):
        self.lab.insert_before(REQ + "/requirements-discovery-log.md", r"## RD-02:",
                               "## RD-01: %s duplicate heading" % MARK)
        code, report = self.lab.check("--cr", CR)
        self.assertEqual(code, 1)
        dups = find(report, "id-definition", "DUPLICATE_ID")
        self.assertEqual([r["evidence"]["id"] for r in dups], ["RD-01"])

    def test_superseded_id_defined_only_in_history_resolves(self):
        code, report = self.lab.check("--cr", CR)
        iface = [r for r in find(report, "ids", "PASS", "current-state") if r["evidence"]["id_family"] == "interface"]
        self.assertIn("IF-04", iface[0]["evidence"]["defined_only_in_history_or_quotes"])

    def test_07_attested_existing_baseline_and_guards(self):
        lab = self.lab
        self.assertEqual(lab.record("current-state", "attested-existing", authorized=False).returncode, 1)
        self.assertEqual(lab.record("current-state", "attested-existing", note="").returncode, 1)
        self.assertEqual(lab.record("current-state", "refreshed").returncode, 1, "no refresh evidence vs HEAD")
        self.assertEqual(lab.record("requirements", "attested-existing").returncode, 3)
        lab.attest_all()
        b = json.loads((lab.root / D / "baselines" / "current-state.json").read_text(encoding="utf-8"))
        self.assertEqual((b["schema_version"], b["change_id"], b["family"], b["basis"]),
                         (1, CR, "current-state", "attested-existing"))
        self.assertIn("not proof of historical synchronization", b["statement"])
        self.assertTrue(b["user_authorized"])
        self.assertIn("head", b["git"])
        self.assertIn("uncommitted_paths", b["git"])
        some = next(iter(b["upstream"]["requirements"]["files"].values()))
        self.assertEqual(set(some), {"full", "substantive"})
        self.assertEqual(len(b["upstream"]["requirements"]["files"]), 5, "whole requirements family (D7)")
        self.assertEqual(lab.record("current-state", "attested-existing").returncode, 1, "one-time only")
        self.assertEqual(lab.record("current-state", "refreshed").returncode, 1, "unchanged since baseline")
        self.assertEqual(lab.record("current-state", "reviewed-no-change", note="").returncode, 1)
        code, report = lab.check("--cr", CR)
        self.assertEqual(code, 0)
        self.assertEqual(set(freshness(report).values()), {"PASS"})
        self.assertTrue(all("baseline_note" in r["evidence"] for r in find(report, "freshness")))

    def test_08_to_10_freshness_lifecycle(self):
        lab = self.lab
        lab.attest_all()
        # 8. requirements change -> current-state and target-state STALE
        lab.insert_before(REQ + "/user-stories.md", r"### Related feature", "- %s: requirements edit." % MARK)
        code, report = lab.check("--cr", CR)
        self.assertEqual(code, 0, "STALE is a warning")
        self.assertEqual(freshness(report), {("current-state", "requirements"): "STALE",
                                             ("target-state", "requirements"): "STALE",
                                             ("target-state", "current-state"): "PASS"})
        cs = find(report, "freshness", "STALE", "current-state")[0]
        self.assertEqual(cs["evidence"]["changed"], [{"path": REQ + "/user-stories.md", "change": "modified", "scope": "substantive"}])
        self.assertEqual(cs["follow_up"]["capability"], "current-state-impact")
        self.assertEqual(find(report, "freshness", "STALE", "target-state")[0]["follow_up"]["capability"],
                         "target-state-solution-design")
        self.assertTrue(find(report, "freshness", "PASS", "target-state", "current-state")[0]["evidence"]["upstream_family_stale"])
        # 9. current-state refresh clears its own staleness; target-state remains STALE
        lab.insert_before(CS + "/current-state-assessment.md", r"## 2\. Source and evidence register",
                          "%s: simulated current-state refresh." % MARK)
        proc = lab.record("current-state", "refreshed")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        code, report = lab.check("--cr", CR)
        self.assertEqual(freshness(report), {("current-state", "requirements"): "PASS",
                                             ("target-state", "requirements"): "STALE",
                                             ("target-state", "current-state"): "STALE"})
        self.assertFalse(find(report, "freshness", family="requirements"), "requirements has no upstream")
        # 10. target-state refresh restores PASS
        lab.insert_before(TS + "/solution-design.md", r"## 3\. Business context and objectives",
                          "%s: simulated target-state refresh." % MARK)
        proc = lab.record("target-state", "refreshed")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        code, report = lab.check("--cr", CR)
        self.assertEqual(code, 0)
        self.assertEqual(set(freshness(report).values()), {"PASS"})

    def test_downstream_change_alone_is_not_stale(self):
        self.lab.attest_all()
        self.lab.insert_before(TS + "/solution-design.md", r"## 3\. Business context and objectives", "%s." % MARK)
        code, report = self.lab.check("--cr", CR)
        self.assertEqual(set(freshness(report).values()), {"PASS"})
        self.assertIn("downstream_changed_since_baseline", find(report, "freshness", family="target-state")[0]["evidence"])

    def test_reviewed_no_change_clears_stale_with_note(self):
        self.lab.attest_all()
        self.lab.insert_before(REQ + "/feature.md", r"## Dependencies", "- %s." % MARK)
        self.assertEqual(self.lab.record("current-state", "reviewed-no-change", note="TEST-ONLY review").returncode, 0)
        code, report = self.lab.check("--cr", CR)
        self.assertEqual(freshness(report)[("current-state", "requirements")], "PASS")
        self.assertEqual(freshness(report)[("target-state", "requirements")], "STALE")

    def test_11_history_only_change_is_pass_with_note(self):
        self.lab.attest_all()
        self.lab.append(REQ + "/feature.md", "- %s: history-only line." % MARK)
        self.lab.replace(REQ + "/feature.md", "**Last updated:** 2026-12-03", "**Last updated:** 2099-01-01")
        code, report = self.lab.check("--cr", CR)
        self.assertEqual(code, 0)
        self.assertEqual(set(freshness(report).values()), {"PASS"})
        r = find(report, "freshness", family="current-state", upstream="requirements")[0]
        self.assertEqual(r["evidence"]["bookkeeping_only_changes"],
                         [{"path": REQ + "/feature.md", "change": "modified", "scope": "bookkeeping-only"}])

    def test_12_line_ending_change_is_not_stale(self):
        self.lab.attest_all()
        for rel in (REQ + "/user-stories.md", CS + "/current-state-components.md"):
            p = self.lab.root / rel
            data = p.read_bytes()
            p.write_bytes(data.replace(b"\r\n", b"\n") if b"\r\n" in data else data.replace(b"\n", b"\r\n"))
        code, report = self.lab.check("--cr", CR)
        self.assertEqual(set(freshness(report).values()), {"PASS"})
        self.assertFalse(any("bookkeeping_only_changes" in r["evidence"] for r in find(report, "freshness")))

    def test_13_index_source_ignores_unstaged_edits(self):
        self.lab.attest_all(commit=True)
        self.lab.insert_before(REQ + "/user-stories.md", r"### Related feature", "- %s: unstaged." % MARK)
        self.lab.insert_before(REQ + "/feature.md", r"## Dependencies", "- %s: [missing](test-only-missing.md)" % MARK)
        code, report = self.lab.check("--cr", CR, "--source", "index")
        self.assertEqual(code, 0)
        self.assertEqual(report["content_source"], "index")
        self.assertEqual(set(freshness(report).values()), {"PASS"})
        code, report = self.lab.check("--cr", CR, "--source", "worktree")
        self.assertEqual(code, 1)
        self.assertEqual(freshness(report)[("current-state", "requirements")], "STALE")


# ---------------------------------------------------------------- hook tests

class HookTests(LabTestCase):
    def setUp(self):
        super().setUp()
        self.lab.git("config", "core.hooksPath", ".githooks")  # temporary clone only
        self.lab.attest_all(commit=True)

    def test_14_16_requirements_change_triggers_and_stale_warns_but_commits(self):
        self.lab.insert_before(REQ + "/user-stories.md", r"### Related feature", "- %s." % MARK)
        code, out = self.lab.commit(REQ + "/user-stories.md")
        self.assertEqual(code, 0, out)
        self.assertIn("staged requirements changes in: %s" % CR, out)
        self.assertIn("STALE", out)
        self.assertIn("/current-state-impact %s" % CR, out)

    def test_15_unrelated_changes_skip(self):
        for rel, anchor in ((TS + "/solution-design.md", r"## 3\. Business context"),
                            (CS + "/current-state-assessment.md", r"## 2\. Source and evidence register"),
                            (D + "/requirements-reviews/independent-review-001.md", r"#"),
                            (D + "/requirements-change-verification/soi-03-package-comparison.md", r"#")):
            self.lab.insert_before(rel, anchor, "%s." % MARK)
            code, out = self.lab.commit(rel)
            self.assertEqual(code, 0, out)
            self.assertNotIn("consistency", out, rel)
        (self.lab.root / "README.md").write_text("%s\n" % MARK, encoding="utf-8")
        code, out = self.lab.commit("README.md")
        self.assertEqual(code, 0, out)
        self.assertNotIn("consistency", out)

    def test_multiple_changes_are_each_checked(self):
        other = self.lab.root / "delivery" / "CR-2026-0193" / "requirements"
        other.mkdir()
        (other / "feature.md").write_text("# %s\n" % MARK, encoding="utf-8")
        self.lab.insert_before(REQ + "/user-stories.md", r"### Related feature", "- %s." % MARK)
        code, out = self.lab.commit(REQ + "/user-stories.md", "delivery/CR-2026-0193/requirements/feature.md")
        self.assertIn("CR-2026-0147 CR-2026-0193", out)
        # CR-2026-0193's other required files are absent, not staged: reported as errors, but they do not block.
        self.assertIn("ERROR MISSING_ARTIFACT", out)
        self.assertEqual(code, 0, out)

    def test_17_error_in_staged_requirements_blocks(self):
        self.lab.insert_before(REQ + "/feature.md", r"## Dependencies", "- %s: [missing](test-only-missing.md)" % MARK)
        code, out = self.lab.commit(REQ + "/feature.md")
        self.assertNotEqual(code, 0, out)
        self.assertIn("BLOCK", out)
        self.assertIn("commit blocked", out)
        self.assertIn("feature.md", self.lab.git("diff", "--cached", "--name-only").stdout)

    def test_17_error_in_unstaged_downstream_only_warns(self):
        self.lab.insert_before(CS + "/current-state-readiness.md", r"## 8\. History",
                               "%s: [missing](test-only-missing.md)" % MARK)
        code, out = self.lab.commit(CS + "/current-state-readiness.md", message="test-only: downstream error")
        self.assertEqual(code, 0, out)  # current-state commits do not trigger the hook
        self.lab.insert_before(REQ + "/user-stories.md", r"### Related feature", "- %s." % MARK)
        code, out = self.lab.commit(REQ + "/user-stories.md")
        self.assertEqual(code, 0, out)
        self.assertIn("ERROR BROKEN_REFERENCE", out)
        self.assertNotIn("BLOCK", out)

    def test_17_invalid_configuration_blocks(self):
        self.lab.replace("config/delivery-workflow.yaml", "depends_on: [requirements]", "depends_on: [requirementz]")
        self.lab.insert_before(REQ + "/user-stories.md", r"### Related feature", "- %s." % MARK)
        code, out = self.lab.commit("config/delivery-workflow.yaml", REQ + "/user-stories.md")
        self.assertNotEqual(code, 0, out)
        self.assertIn("invalid configuration", out)

    def test_18_missing_python_fails_open(self):
        self.lab.insert_before(REQ + "/user-stories.md", r"### Related feature", "- %s." % MARK)
        env = self.lab.env(CONSISTENCY_HOOK_PYTHON="test-only-no-such-python")
        code, out = self.lab.commit(REQ + "/user-stories.md", env=env)
        self.assertEqual(code, 0, out)
        self.assertIn("no working Python 3 found", out)

    def test_18_missing_pyyaml_fails_open(self):
        stub = self.lab.tmp / "no-yaml"
        stub.mkdir()
        (stub / "yaml.py").write_text("raise ImportError('TEST-ONLY: PyYAML unavailable')\n", encoding="utf-8")
        self.lab.insert_before(REQ + "/user-stories.md", r"### Related feature", "- %s." % MARK)
        code, out = self.lab.commit(REQ + "/user-stories.md", env=self.lab.env(PYTHONPATH=str(stub)))
        self.assertEqual(code, 0, out)
        self.assertIn("PyYAML is not installed", out)
        self.assertIn("commit allowed", out)

    def test_skip_variable_bypasses(self):
        self.lab.insert_before(REQ + "/feature.md", r"## Dependencies", "- %s: [missing](test-only-missing.md)" % MARK)
        code, out = self.lab.commit(REQ + "/feature.md", env=self.lab.env(SKIP_CONSISTENCY_HOOK="1"))
        self.assertEqual(code, 0, out)


if __name__ == "__main__":
    unittest.main()
