"""PH0-009 offline tests for activity_log_hook.py (no hooks involved).

Feeds synthetic hook payloads to the script through standard input, writing to a
separate test log folder, then checks the allow-list, privacy and error handling.
Run:  python -I test_offline.py
"""

import json
import os
import shutil
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.abspath(os.path.join(HERE, "..", ".."))
HOOK = os.path.join(HERE, "activity_log_hook.py")
TEST_DIR = os.path.join(HERE, "evidence", "offline_test_logs")
SECRET = "FAKE_SECRET_PH0009"
FIELDS = ["ts", "event", "tool", "path", "program", "status", "exit_code", "duration_ms"]

CASES = [
    ("read inside project", {"hook_event_name": "PostToolUse", "tool_name": "Read", "cwd": PROJECT,
        "tool_input": {"file_path": os.path.join(PROJECT, "docs", "ROADMAP.md")},
        "tool_response": {"content": SECRET}, "duration_ms": 12}),
    ("write with secret content", {"hook_event_name": "PostToolUse", "tool_name": "Write", "cwd": PROJECT,
        "tool_input": {"file_path": os.path.join(HERE, "x.txt"), "content": SECRET},
        "tool_response": {"type": "create"}, "duration_ms": 5}),
    ("read outside project", {"hook_event_name": "PostToolUse", "tool_name": "Read", "cwd": PROJECT,
        "tool_input": {"file_path": "C:\\Users\\someone\\" + SECRET + ".txt"}}),
    ("sensitive .env path", {"hook_event_name": "PostToolUse", "tool_name": "Read", "cwd": PROJECT,
        "tool_input": {"file_path": os.path.join(PROJECT, ".env")}}),
    ("secret-named path", {"hook_event_name": "PostToolUse", "tool_name": "Edit", "cwd": PROJECT,
        "tool_input": {"file_path": os.path.join(PROJECT, "my_" + "token.txt"), "old_string": SECRET, "new_string": SECRET}}),
    ("powershell simple", {"hook_event_name": "PostToolUse", "tool_name": "PowerShell", "cwd": PROJECT,
        "tool_input": {"command": "python -I x.py " + SECRET}, "tool_response": {"stdout": SECRET}, "duration_ms": 900}),
    ("powershell complex", {"hook_event_name": "PostToolUse", "tool_name": "PowerShell", "cwd": PROJECT,
        "tool_input": {"command": "$x='" + SECRET + "'; echo $x"}}),
    ("assignment with path", {"hook_event_name": "PostToolUse", "tool_name": "PowerShell", "cwd": PROJECT,
        "tool_input": {"command": "$l=\"D:\\Anime App\\x\"; $t=\"C:\\x\\" + SECRET + "\"; Get-Content $l"}}),
    ("powershell quoted path", {"hook_event_name": "PostToolUse", "tool_name": "PowerShell", "cwd": PROJECT,
        "tool_input": {"command": "& \"C:\\Program Files\\Blender Foundation\\Blender 5.3\\blender.exe\" --version"}}),
    ("failure with exit code", {"hook_event_name": "PostToolUseFailure", "tool_name": "PowerShell", "cwd": PROJECT,
        "tool_input": {"command": "exit 3"}, "error": "Exit code 3\n" + SECRET, "is_interrupt": False, "duration_ms": 40}),
    ("interrupted", {"hook_event_name": "PostToolUseFailure", "tool_name": "Bash", "cwd": PROJECT,
        "tool_input": {"command": "sleep 100"}, "error": "aborted", "is_interrupt": True}),
    ("stop with message", {"hook_event_name": "Stop", "cwd": PROJECT, "last_assistant_message": SECRET,
        "stop_hook_active": False}),
    ("mcp tool", {"hook_event_name": "PostToolUse", "tool_name": "mcp__x__y", "cwd": PROJECT,
        "tool_input": {"q": SECRET}, "tool_response": SECRET}),
    ("missing fields", {"hook_event_name": "PostToolUse"}),
    ("wrong types", {"hook_event_name": "PostToolUse", "tool_name": 5, "tool_input": "notadict", "duration_ms": "fast"}),
    ("unknown event", {"hook_event_name": "SomethingElse", "tool_name": "Read"}),
]
B, Q = "\\", '"'
# Command-prefix edge cases added after independent review (expected program value).
PROGRAM_CASES = [
    ("quoted secret alone", Q + SECRET + Q, "<unlisted program>"),
    ("quoted secret piped", Q + SECRET + Q + " | Out-File x.txt", "<unlisted program>"),
    ("single-quoted secret", "'" + SECRET + "'", "<unlisted program>"),
    ("single-quoted secret with spaces", "'my " + SECRET + " value' | Set-Content x", "<unlisted program>"),
    ("call operator quoted secret exe", "& " + Q + "C:" + B + "x" + B + SECRET + ".exe" + Q + " a", "<unlisted program>"),
    ("call operator secret folder, known exe", "& '" + "C:" + B + SECRET + B + "python.exe' -V", "python"),
    ("unquoted secret first word", SECRET + " --flag", "<unlisted program>"),
    ("unquoted secret exe path", "C:" + B + "tools" + B + SECRET + ".exe arg", "<unlisted program>"),
    ("relative secret script", "." + B + SECRET + ".ps1", "<unlisted program>"),
    ("forward-slash secret script", "./" + SECRET + ".sh", "<unlisted program>"),
    ("env prefix (bash)", "TOKEN=" + SECRET + " python x.py", "<complex command>"),
    ("powershell env assignment", "$env:TOKEN=" + Q + SECRET + Q + "; python x.py", "<complex command>"),
    ("backtick in first word", "`" + SECRET, "<complex command>"),
    ("unclosed quote", Q + SECRET, "<complex command>"),
    ("call operator only", "&", "<complex command>"),
    ("starts with parenthesis", "(Get-Item " + SECRET + ").Length", "<complex command>"),
    ("starts with brace", "{ " + SECRET + " }", "<complex command>"),
    ("starts with semicolon", "; " + SECRET, "<complex command>"),
    ("starts with pipe", "| " + SECRET, "<complex command>"),
    ("leading newline and spaces", "\n   python -V " + SECRET, "python"),
    ("known program, secret arguments", "python -c " + Q + "print('" + SECRET + "')" + Q, "python"),
    ("upper-case exe", "PYTHON.EXE -V", "python"),
    ("cmdlet canonical case", "get-content " + SECRET + ".txt", "Get-Content"),
    ("cmd /c secret", "cmd /c " + SECRET, "cmd"),
    ("lookalike name (Cyrillic o)", "pythоn -V", "<unlisted program>"),
    ("very long first word", "a" * 5000 + SECRET, "<unlisted program>"),
    ("secret-like plain word", "MySecretToken123", "<unlisted program>"),
    ("whitespace only", "   ", None),
    ("non-string command", 12345, None),
]
CASES += [("prog: " + name, {"hook_event_name": "PostToolUse", "tool_name": "PowerShell", "cwd": PROJECT,
           "tool_input": {"command": cmd}}) for name, cmd, _ in PROGRAM_CASES]

RAW_CASES = [
    ("malformed JSON", b"{not json " + SECRET.encode()),
    ("empty input", b""),
    ("JSON array", b"[1,2,3]"),
    ("invalid UTF-8", b"\xff\xfe\xfa" + SECRET.encode()),
]


def run(payload_bytes):
    env = dict(os.environ, PH0009_LOG_DIR=TEST_DIR, CLAUDE_PROJECT_DIR=PROJECT)
    t0 = time.perf_counter()
    proc = subprocess.run([sys.executable, "-I", HOOK], input=payload_bytes, env=env,
                          capture_output=True, timeout=30)
    return proc.returncode, (time.perf_counter() - t0) * 1000, proc.stdout, proc.stderr


def main():
    shutil.rmtree(TEST_DIR, ignore_errors=True)
    results = []
    for name, payload in CASES:
        results.append((name,) + run(json.dumps(payload).encode()))
    for name, raw in RAW_CASES:
        results.append((name,) + run(raw))

    log = os.path.join(TEST_DIR, "activity.jsonl")
    with open(log, encoding="utf-8") as fh:
        lines = fh.read().splitlines()
    records = [json.loads(l) for l in lines]
    text = open(log, encoding="utf-8").read()

    failures = []
    def check(name, ok):
        print(("PASS" if ok else "FAIL") + " | " + name)
        if not ok:
            failures.append(name)

    check(f"one log line per input ({len(lines)} lines for {len(results)} inputs)", len(lines) == len(results))
    check("every exit code is 0", all(r[1] == 0 for r in results))
    check("no stdout/stderr output from the hook", all(not r[3] and not r[4] for r in results))
    check("every record has exactly the allow-listed keys", all(list(r.keys()) == FIELDS for r in records))
    check("fake secret absent from log", SECRET not in text)
    check("user folder name absent from log", "someone" not in text and "jayak" not in text.lower())
    by = dict(zip([r[0] for r in results], records))
    check("read inside project -> relative path, success, 12 ms",
          by["read inside project"]["path"] == "docs/ROADMAP.md" and by["read inside project"]["status"] == "success"
          and by["read inside project"]["duration_ms"] == 12)
    check("outside path hidden", by["read outside project"]["path"] == "<outside project>")
    check(".env path hidden", by["sensitive .env path"]["path"] == "<sensitive path hidden>")
    check("secret-named path hidden", by["secret-named path"]["path"] == "<sensitive path hidden>")
    check("simple command -> program 'python' only", by["powershell simple"]["program"] == "python")
    check("complex command -> '<complex command>'", by["powershell complex"]["program"] == "<complex command>")
    check("assignment with path -> '<complex command>' (no 'Anime')",
          by["assignment with path"]["program"] == "<complex command>" and "Anime" not in text)
    check("quoted exe path -> 'blender'", by["powershell quoted path"]["program"] == "blender")
    check("failure -> status failure, exit_code 3",
          by["failure with exit code"]["status"] == "failure" and by["failure with exit code"]["exit_code"] == 3)
    check("interrupt -> status interrupted, no exit code",
          by["interrupted"]["status"] == "interrupted" and by["interrupted"]["exit_code"] is None)
    check("stop -> turn_end, no message text", by["stop with message"]["status"] == "turn_end")
    check("mcp tool -> tool name only", by["mcp tool"]["tool"] == "mcp__x__y" and by["mcp tool"]["path"] is None)
    check("missing fields -> nulls, no crash", by["missing fields"]["tool"] is None and by["missing fields"]["status"] == "success")
    check("wrong types -> safe nulls", by["wrong types"]["tool"] is None and by["wrong types"]["duration_ms"] is None)
    check("unknown event -> 'unknown_event'", by["unknown event"]["event"] == "unknown_event")
    for name in ("malformed JSON", "empty input", "JSON array", "invalid UTF-8"):
        check(f"{name} -> hook_input_error record", by[name]["event"] == "hook_input_error")
    wrong = [(n, by["prog: " + n]["program"], exp) for n, _, exp in PROGRAM_CASES if by["prog: " + n]["program"] != exp]
    check(f"{len(PROGRAM_CASES)} command-prefix edge cases give the expected program value", not wrong)
    for item in wrong:
        print("      mismatch:", item)
    sys.path.insert(0, HERE)
    import activity_log_hook as hook
    allowed = set(hook.KNOWN_PROGRAMS) | {hook.COMPLEX, hook.UNLISTED, None}
    stray = sorted({r["program"] for r in records} - allowed, key=str)
    check("every logged program value is from the fixed list or a placeholder", not stray)
    if stray:
        print("      stray values:", stray)
    check("no lookalike or long first word copied into the log",
          "pythоn" not in text and "aaaaaaaaaa" not in text and "MySecretToken123" not in text)
    check("no hook_errors.log written", not os.path.exists(os.path.join(TEST_DIR, "hook_errors.log")))

    times = sorted(r[2] for r in results)
    print(f"\nPer-run wall time incl. Python start-up (ms): min {times[0]:.0f}, "
          f"median {times[len(times)//2]:.0f}, max {times[-1]:.0f} over {len(times)} runs")
    print(f"\nSUMMARY: {len(failures)} failed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
