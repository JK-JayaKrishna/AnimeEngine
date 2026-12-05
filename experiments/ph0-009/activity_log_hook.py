"""PH0-009 feasibility experiment: Claude Code activity-log hook.

Phase 0 experiment only. Not production code.

Claude Code runs this script after tool calls (PostToolUse, PostToolUseFailure)
and at the end of a turn (Stop). The event arrives as JSON on standard input.
The script keeps ONLY the allow-listed fields below and appends one line to
logs/activity.jsonl. It never writes file contents, command text, tool output,
error text (beyond the "Exit code N" number) or Claude's message text.

Allow-list (every record has exactly these keys; missing values are null):
    ts, event, tool, path, program, status, exit_code, duration_ms

The script always exits with code 0 so that it can never block Claude's work.
Python standard library only.
"""

import datetime
import json
import os
import re
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
# PH0009_LOG_DIR lets offline tests write to a separate folder.
LOG_DIR = os.environ.get("PH0009_LOG_DIR") or os.path.join(HERE, "logs")
LOG_FILE = os.path.join(LOG_DIR, "activity.jsonl")
ERR_FILE = os.path.join(LOG_DIR, "hook_errors.log")
LOCK_FILE = os.path.join(LOG_DIR, "activity.lock")

MAX_STDIN_BYTES = 2 * 1024 * 1024   # ignore anything larger
MAX_LOG_BYTES = 1 * 1024 * 1024     # rotate the log at about 1 MB
MAX_FIELD_CHARS = 200

FIELDS = ("ts", "event", "tool", "path", "program", "status", "exit_code", "duration_ms")
KNOWN_EVENTS = {"PostToolUse", "PostToolUseFailure", "Stop"}
PATH_TOOLS = {"Read", "Edit", "Write", "NotebookEdit", "Glob", "Grep"}
SHELL_TOOLS = {"Bash", "PowerShell"}

# Paths that are hidden even inside the project.
SENSITIVE = re.compile(
    r"(^|[\\/])(\.env[^\\/]*|\.git|\.ssh|id_rsa[^\\/]*|[^\\/]*\.(pem|key|pfx|p12))([\\/]|$)"
    r"|credential|secret|token|password",
    re.IGNORECASE,
)
# Program names that may be recorded. Anything else is recorded only as a
# placeholder, so no command text, argument or value can reach the log
# (fix after independent review: any word that "looked like" a name was accepted).
KNOWN_PROGRAMS = (
    # Python, Blender and media tools
    "python", "py", "pip", "blender", "ffmpeg", "ffprobe", "colmap", "nvidia-smi",
    # Shells and common command-line tools
    "cmd", "powershell", "pwsh", "bash", "sh", "where", "where.exe",
    "ls", "dir", "cat", "type", "grep", "find", "findstr", "sed", "awk", "head", "tail",
    "wc", "sort", "uniq", "cut", "echo", "sleep", "cd", "mkdir", "rm", "cp", "mv",
    "touch", "file", "stat", "du", "df", "tee", "xargs", "exit",
    # PowerShell cmdlets
    "Get-Content", "Set-Content", "Add-Content", "Clear-Content", "Get-ChildItem",
    "Get-Item", "Get-ItemProperty", "Get-FileHash", "Test-Path", "Resolve-Path",
    "Join-Path", "Split-Path", "Copy-Item", "Move-Item", "Remove-Item", "New-Item",
    "Rename-Item", "Select-String", "Select-Object", "Where-Object", "ForEach-Object",
    "Measure-Object", "Sort-Object", "Group-Object", "Format-Table", "Format-List",
    "Out-File", "Out-String", "Write-Output", "Write-Host", "Get-Command", "Get-Process",
    "Stop-Process", "Start-Process", "Get-CimInstance", "Start-Sleep",
    "Test-NetConnection", "Get-NetTCPConnection", "Set-Location", "Get-Location",
    "Get-Date", "ConvertFrom-Json", "ConvertTo-Json", "Compare-Object", "Tee-Object",
)
_KNOWN = {name.lower(): name for name in KNOWN_PROGRAMS}
COMPLEX = "<complex command>"     # first word is not a plain program word
UNLISTED = "<unlisted program>"   # a plain word, but not in KNOWN_PROGRAMS
EXIT_LINE = re.compile(r"^\s*Exit code (-?\d+)")


def now_iso():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


def clip(value):
    if value is None:
        return None
    text = str(value)
    return text[:MAX_FIELD_CHARS]


def safe_path(raw, project_dir):
    """Return a project-relative path, or a placeholder. Never a full outside path."""
    if not isinstance(raw, str) or not raw.strip():
        return None
    try:
        full = os.path.normcase(os.path.abspath(raw))
        root = os.path.normcase(os.path.abspath(project_dir)) if project_dir else None
    except (TypeError, ValueError):
        return "<unreadable path>"
    if not root or not (full == root or full.startswith(root + os.sep)):
        return "<outside project>"
    rel = os.path.relpath(os.path.abspath(raw), os.path.abspath(project_dir))
    if SENSITIVE.search(rel):
        return "<sensitive path hidden>"
    return clip(rel.replace("\\", "/"))


def program_name(command):
    """Name of the program a shell command starts with - only if it is in
    KNOWN_PROGRAMS. Otherwise a fixed placeholder. Never any command text."""
    if not isinstance(command, str):
        return None
    text = command.strip()
    if not text:
        return None
    if text.startswith("&"):                 # PowerShell call operator
        text = text[1:].lstrip()
        if not text:
            return COMPLEX
    if text[0] in "\"'":                     # quoted first word, e.g. "C:\...\blender.exe"
        end = text.find(text[0], 1)
        if end < 0:
            return COMPLEX
        first = text[1:end]
    else:
        first = re.split(r"[\s;|&(){}\[\],<>]", text, maxsplit=1)[0]
    # Variables, assignments and stray quotes are never program names.
    if not first or first.startswith("$") or any(c in first for c in "=\"'`"):
        return COMPLEX
    base = re.split(r"[\\/]", first)[-1]
    base = re.sub(r"\.(exe|cmd|bat|com)$", "", base, flags=re.IGNORECASE)
    # Exact, case-insensitive match against the fixed list. The value written
    # to the log always comes from KNOWN_PROGRAMS, never from the command.
    return _KNOWN.get(base.lower(), UNLISTED)


def as_int(value):
    if isinstance(value, bool):
        return None
    if isinstance(value, int):
        return value
    if isinstance(value, float) and value.is_integer():
        return int(value)
    return None


def build_record(data):
    rec = dict.fromkeys(FIELDS)
    rec["ts"] = now_iso()
    if not isinstance(data, dict):
        rec["event"] = "hook_input_error"
        rec["status"] = "error"
        return rec

    event = data.get("hook_event_name")
    rec["event"] = event if event in KNOWN_EVENTS else "unknown_event"

    tool = data.get("tool_name")
    if isinstance(tool, str):
        rec["tool"] = clip(tool)

    tool_input = data.get("tool_input")
    tool_input = tool_input if isinstance(tool_input, dict) else {}
    project_dir = os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd")

    if tool in PATH_TOOLS:
        raw = tool_input.get("file_path") or tool_input.get("notebook_path") or tool_input.get("path")
        rec["path"] = safe_path(raw, project_dir)
    if tool in SHELL_TOOLS:
        rec["program"] = program_name(tool_input.get("command"))

    rec["duration_ms"] = as_int(data.get("duration_ms"))

    if event == "PostToolUse":
        rec["status"] = "success"
    elif event == "PostToolUseFailure":
        rec["status"] = "interrupted" if data.get("is_interrupt") is True else "failure"
        err = data.get("error")
        if isinstance(err, str):
            first_line = err.splitlines()[0] if err else ""
            match = EXIT_LINE.match(first_line)
            if match:
                rec["exit_code"] = int(match.group(1))
    elif event == "Stop":
        rec["status"] = "turn_end"
    else:
        rec["status"] = "unknown"
    return rec


def acquire_lock():
    """Simple cross-process lock (Windows msvcrt); gives up after ~2 s."""
    try:
        import msvcrt
    except ImportError:
        return None
    handle = open(LOCK_FILE, "a+")
    for _ in range(100):
        try:
            handle.seek(0)
            msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
            return handle
        except OSError:
            time.sleep(0.02)
    handle.close()
    return None


def release_lock(handle):
    if handle is None:
        return
    try:
        import msvcrt
        handle.seek(0)
        msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
    except (ImportError, OSError):
        pass
    handle.close()


def append(rec):
    os.makedirs(LOG_DIR, exist_ok=True)
    line = json.dumps({k: rec.get(k) for k in FIELDS}, ensure_ascii=False) + "\n"
    lock = acquire_lock()
    try:
        if os.path.exists(LOG_FILE) and os.path.getsize(LOG_FILE) > MAX_LOG_BYTES:
            os.replace(LOG_FILE, LOG_FILE + ".1")
        with open(LOG_FILE, "a", encoding="utf-8") as fh:
            fh.write(line)
    finally:
        release_lock(lock)


def note_error(exc):
    """Record only the error type name, never its message (it could hold data)."""
    try:
        os.makedirs(LOG_DIR, exist_ok=True)
        with open(ERR_FILE, "a", encoding="utf-8") as fh:
            fh.write(f"{now_iso()} {type(exc).__name__}\n")
    except OSError:
        pass


def main():
    try:
        raw = sys.stdin.buffer.read(MAX_STDIN_BYTES + 1)
        if len(raw) > MAX_STDIN_BYTES:
            data = None
        else:
            try:
                data = json.loads(raw.decode("utf-8", errors="replace"))
            except ValueError:
                data = None
        append(build_record(data))
    except Exception as exc:  # never let the hook fail Claude's work
        note_error(exc)
    return 0


if __name__ == "__main__":
    sys.exit(main())
