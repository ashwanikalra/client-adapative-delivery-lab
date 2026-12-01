# PreToolUse write guard for the requirements-reviewer subagent.
# Declared only in .claude/agents/requirements-reviewer.md frontmatter; not a global hook.
# Allows exactly one thing: the Write tool creating a NEW file at
#   delivery/<CR-id>/requirements-reviews/independent-review-NNN.md
# for a change that has an enterprise-inputs/changes/<CR-id>/ folder.
# Everything else, including any input it cannot verify, is blocked (exit 2).

$ErrorActionPreference = 'Stop'

function Deny([string]$msg) {
    [Console]::Error.WriteLine("requirements-reviewer write guard: $msg")
    exit 2
}

try {
    $raw = [Console]::In.ReadToEnd()
    if ([string]::IsNullOrWhiteSpace($raw)) { Deny 'no hook input received; blocking by default.' }
    $in = $raw | ConvertFrom-Json

    # Identity: fail closed unless the caller is established as requirements-reviewer.
    # Exact, case-sensitive match (-cne); PowerShell's -ne ignores case.
    if ($in.agent_type -cne 'requirements-reviewer') {
        Deny "caller could not be established as requirements-reviewer (agent_type: '$($in.agent_type)'); blocking by default."
    }

    if ($in.tool_name -cne 'Write') {
        Deny "only the Write tool may create a review report (got '$($in.tool_name)')."
    }

    if ([string]::IsNullOrWhiteSpace($env:CLAUDE_PROJECT_DIR)) { Deny 'CLAUDE_PROJECT_DIR is not set; blocking by default.' }
    $filePath = [string]$in.tool_input.file_path
    if ([string]::IsNullOrWhiteSpace($filePath)) { Deny 'no target file_path supplied.' }
    if (-not [IO.Path]::IsPathRooted($filePath)) { Deny "target '$filePath' is not an absolute path." }

    $root   = [IO.Path]::GetFullPath($env:CLAUDE_PROJECT_DIR).TrimEnd('\', '/')
    $target = [IO.Path]::GetFullPath($filePath)   # resolves '.' and '..' segments

    if (-not $target.StartsWith($root + '\', [StringComparison]::OrdinalIgnoreCase)) {
        Deny "target '$target' is outside the repository."
    }
    $rel = $target.Substring($root.Length + 1) -replace '\\', '/'

    if ($rel -cnotmatch '^delivery/([^/]+)/requirements-reviews/independent-review-[0-9]{3}\.md\z') {
        Deny "may only create delivery/<CR-id>/requirements-reviews/independent-review-NNN.md (got '$rel')."
    }
    $crId = $Matches[1]

    if (-not (Test-Path -LiteralPath (Join-Path $root "enterprise-inputs/changes/$crId") -PathType Container)) {
        Deny "no enterprise-inputs/changes/$crId folder exists for that change ID."
    }

    if (Test-Path -LiteralPath $target) {
        Deny "'$rel' already exists; review reports are never overwritten."
    }

    exit 0
}
catch {
    Deny "could not validate the request ($($_.Exception.Message)); blocking by default."
}
