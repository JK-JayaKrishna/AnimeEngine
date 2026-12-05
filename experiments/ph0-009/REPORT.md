# PH0-009 – Development Activity Log Feasibility Experiment – Report

**Status:** experiment executed 2026-12-05. **Not marked complete.** Independent review: first review returned Changes Required (program-name privacy defect); the code correction passed ChatGPT's static code review; this report revision awaits review. Owner acceptance: not accepted.

**Important:** the corrected script (section 6.3) has been tested **offline only**. It has **not** been tested with live hooks. Hooks are disabled.

Phase 0 feasibility experiment only. Not production code. Prepared by Claude Code (implementer); all results below are implementer-reported.

---

## 1. Environment

| Item | Value | How verified |
|---|---|---|
| Claude Code | 2.1.335 (`…\Claude-Data\…\claude-code\2.1.335\…\claude.exe`) | Parent process path of the session shell |
| Claude Desktop | 18.35363.2 (Microsoft Store install) | `CLAUDE_CODE_DESKTOP_APP_VERSION`, process path |
| Session type | Local Desktop Code session (`CLAUDE_CODE_ENTRYPOINT=claude-desktop`) | Environment variable |
| OS / hardware | Windows 11, Ryzen 7 4800H, 16 GB RAM (see PH0-002) | Earlier audit |
| Python used by the hook | System Python 3.15.2, `C:\Python315\python.exe`, standard library only | `where.exe python`, `--version` |
| Git Bash | Present (so hooks would default to bash; avoided by exec form) | `Get-Command bash` |
| Hook documentation | https://code.claude.com/docs/en/hooks (read 2026-12-05) | Built-in browser |

## 2. Files created or modified

All inside `D:\Anime App\experiments\ph0-009\` unless stated. None of the six project documents, the blueprint, CLAUDE.md or other docs were modified (T9).

| File | Purpose |
|---|---|
| `activity_log_hook.py` | Hook script (allow-list logger). Modified twice after the live run: first fix after live testing (section 6.2), then the `KNOWN_PROGRAMS` fixed-list correction after independent review (section 6.3). **The live run used the original version.** |
| `viewer.html` | Read-only viewer page |
| `test_offline.py` | Offline tests (synthetic payloads; no hooks). Extended twice: one case after the live run, 29 command-prefix edge cases and two program-value checks after independent review. |
| `measure_resources.py` | Resource measurement (time, CPU, peak memory) |
| `logs/activity.jsonl` | Live activity log from the hook-enabled period (31 lines, includes one deliberate malformed line). **Original evidence, kept unchanged; contains one privacy-defect line (section 6.4).** |
| `sample_activity_log.jsonl` | Unchanged copy of the live log. **Same defect line (section 6.4).** |
| `evidence/T6_offline_test_output.txt` | First offline test run, original script (25/25) |
| `evidence/T6_offline_test_output_after_fix.txt` | Offline test run after the first fix (26/26) |
| `evidence/T6_offline_test_output_review_fix.txt` | Offline test run after the `KNOWN_PROGRAMS` correction (29/29, 49 inputs) – **latest result** |
| `evidence/T7_resource_measurements.txt` | Resource measurements |
| `evidence/T8_viewer_screenshot.jpg` | Viewer screenshot |
| `evidence/T9_file_comparison.txt` | Before/after file comparison |
| `evidence/offline_test_logs/`, `evidence/resource_test_logs/` | Logs written by the offline and resource tests |
| `evidence/test_files/privacy_test.txt`, `evidence/test_files/.env` | Privacy test inputs. Contain only the fake value `FAKE_SECRET_PH0009`. |
| `REPORT.md` | This report |
| `D:\Anime App\.claude\settings.local.json` | **Temporary.** Created 21:31 (approx.), deleted 21:33:57. Content in section 3. |
| `D:\Anime App\.claude\launch.json` | **Temporary.** Viewer server definition for T8. Deleted with the folder. |

## 3. Hook configuration used (exactly as approved)

```json
{
  "hooks": {
    "PostToolUse": [ { "matcher": "*", "hooks": [ { "type": "command", "command": "C:/Python315/python.exe",
        "args": ["-I", "${CLAUDE_PROJECT_DIR}/experiments/ph0-009/activity_log_hook.py"], "async": true } ] } ],
    "PostToolUseFailure": [ { "matcher": "*", "hooks": [ { "type": "command", "command": "C:/Python315/python.exe",
        "args": ["-I", "${CLAUDE_PROJECT_DIR}/experiments/ph0-009/activity_log_hook.py"], "async": true } ] } ],
    "Stop": [ { "hooks": [ { "type": "command", "command": "C:/Python315/python.exe",
        "args": ["-I", "${CLAUDE_PROJECT_DIR}/experiments/ph0-009/activity_log_hook.py"], "async": true } ] } ]
  }
}
```

Validated as JSON with Python before use. No permission, security or trust setting was changed.

## 4. Hook events verified (actual behaviour on this PC)

| Event | Documented | Observed live | Match |
|---|---|---|---|
| PostToolUse | Fires after a tool completes successfully; payload has `tool_name`, `tool_input`, `tool_response`, `duration_ms` | Fired for Read, Write, Edit, Grep, PowerShell, Bash and app (MCP) tools; `tool_name`, `tool_input`, `duration_ms` present | Yes |
| PostToolUseFailure | Fires on a failed tool call; `error` starts with `Exit code N`; `is_interrupt` | `exit 3` → logged as failure, exit code 3; a failing `Test-NetConnection` call → exit code 1 | Yes |
| Stop | Fires when Claude finishes a turn | One `turn_end` record at 21:32:52, when the turn ended | Yes |
| Settings reload mid-session | A change to `.claude/settings.local.json` is reloaded during the session | Hooks started firing on the tool call after the file was created; stopped after the file was deleted | Yes |
| `async: true` | Runs in the background without blocking | No hook output or delay visible to the session; not measured directly (section 7) | Not contradicted |

No hook behaved differently from the documentation.

## 5. Tests executed and results

| # | Test | Executed | Result | Evidence |
|---|---|---|---|---|
| T1 | Hook fires in this Desktop session | Yes | **PASS** | First live lines 21:31:25 (PowerShell) and 21:31:29 (Read `README.md`, 24 ms) |
| T2 | Successful Read, Write, Edit, Grep, command logged | Yes | **PASS** | `logs/activity.jsonl` lines for Write/Edit `privacy_test.txt`, Grep, PowerShell `Get-Content` |
| T3 | Failed command logged as failure with exit code | Yes | **PASS** | `PostToolUseFailure`, PowerShell, program `exit`, `exit_code` 3, 131 ms |
| T4 | Turn end logged | Yes | **PASS** | `Stop`, `turn_end` at 21:32:52 (turn ended deliberately; a background timer resumed the session) |
| T5 | Privacy: fake secret in file content, edit text and command text not logged; `.env` path hidden | Yes (live, original script) | **Defect found – see section 6** | Live: `grep -c FAKE_SECRET` on the live log = 0 and the `.env` write was logged as `<sensitive path hidden>`, but one live line recorded a value fragment (`Anime`) as a program name, and the review probes showed the original rule leaked in 7 of 8 cases. Corrected script: offline 29/29 (section 6.3); **not re-tested live** |
| T6 | Missing/malformed data handled safely | Yes | **PASS** | Offline (original script): 25/25 over 19 inputs (malformed JSON, empty input, JSON array, invalid UTF-8, missing fields, wrong types, unknown event – all exit 0, safe records, no `hook_errors.log`). Latest offline run (corrected script): 29/29 over 49 inputs, `evidence/T6_offline_test_output_review_fix.txt`. Live: a deliberate non-JSON line was appended to the log; the viewer skipped and counted it ("Unreadable lines skipped: 1"); later hook lines were still written correctly |
| T7 | Resource usage | Yes | **Measured** | Section 7 |
| T8 | Viewer displays events | Yes | **PASS** | `evidence/T8_viewer_screenshot.jpg`: 17 events, failure in red with "exit code 3", sensitive path hidden, 1 unreadable line skipped. After the server was stopped the viewer showed "Could not read the log (Failed to fetch). The log file itself is not affected." and the log hash was unchanged by the viewer (viewer is read-only) |
| T9 | Removal stops logging; only expected files changed | Yes | **PASS** | Settings and `launch.json` deleted, `.claude` folder removed; log stayed at 31 lines through later Read, PowerShell and Bash calls; port 8765 closed (no listener); `evidence/T9_file_comparison.txt`: six documents, blueprint, CLAUDE.md and other docs unchanged; all changes inside `experiments/ph0-009/` |

Commands used (exact): `C:\Python315\python.exe -I test_offline.py`; `C:\Python315\python.exe -I measure_resources.py`; PowerShell `exit 3`; `grep -c FAKE_SECRET logs/activity.jsonl`; `Get-FileHash` comparison against a baseline taken before the hooks were enabled.

## 6. Privacy validation

- **Allow-list enforced:** every record has exactly `ts, event, tool, path, program, status, exit_code, duration_ms` (latest offline check over 49 inputs with the corrected script; all 31 live lines from the original script inspected).
- **Not logged (verified):** file contents, Write content, Edit old/new text, tool output, error text after the exit-code line, Claude's final message text, the fake secret (0 occurrences in live and test logs), the Windows user folder name.
- **Paths:** shown relative to the project; outside paths become `<outside project>`; `.env`, `.git`, key files and names containing secret/token/password/credential become `<sensitive path hidden>`.

### 6.1 Original privacy defect (program-name rule)

The original `program_name()` recorded the first word of a shell command if it merely *looked like* a name (a letter followed by letters, digits, `_`, `.` or `-`). Any first word that passed this pattern was copied into the log, whatever it was.

- **Live run (21:33:57):** a PowerShell command beginning `$l="D:\Anime App\…"` was logged with program name `Anime`, a fragment of a variable's value.
- **Independent-review probes (2026-12-05):** eight commands built around the fake value `FAKE_SECRET_PH0009` were passed directly to the original function (no hooks, no log written). **7 of 8 leaked the fake value as the program name:**

| # | Probe command | Original result |
|---|---|---|
| 1 | `"FAKE_SECRET_PH0009"` | `FAKE_SECRET_PH0009` (leak) |
| 2 | `"FAKE_SECRET_PH0009" \| Out-File x` | `FAKE_SECRET_PH0009` (leak) |
| 3 | `'FAKE_SECRET_PH0009'` | `FAKE_SECRET_PH0009` (leak) |
| 4 | `& "C:\x\FAKE_SECRET_PH0009.exe" a` | `FAKE_SECRET_PH0009` (leak) |
| 5 | `FAKE_SECRET_PH0009 --flag` | `FAKE_SECRET_PH0009` (leak) |
| 6 | `C:\tools\FAKE_SECRET_PH0009.exe` | `FAKE_SECRET_PH0009` (leak) |
| 7 | `.\FAKE_SECRET_PH0009.ps1` | `FAKE_SECRET_PH0009` (leak) |
| 8 | `cmd /c FAKE_SECRET_PH0009` | `cmd` (no leak) |

The fake value did not appear in the live log only because no live command happened to start with it. The live `grep` result (0 occurrences) therefore did **not** prove the rule was safe.

### 6.2 First fix (after the live run) – insufficient

A first word starting with `$` or containing `=`, a quote or a backtick was logged as `<complex command>`. This blocked the `Anime` case (offline 26/26) but **not** the quoted, unquoted and path cases in 6.1, because the leaked value was still accepted as a "name".

### 6.3 Correction: `KNOWN_PROGRAMS` fixed list (passed static code review)

- `activity_log_hook.py` now contains a fixed list, `KNOWN_PROGRAMS` (about 80 names: Python, Blender, FFmpeg, COLMAP and NVIDIA tools; common shell tools; common PowerShell cmdlets such as `Get-Content`).
- How the first word is found:
  - A leading PowerShell call operator `&` is skipped. A command that is only `&` → `<complex command>`.
  - **Quoted first word:** if the command starts with `"` or `'`, the text up to the matching closing quote is taken as the first word and checked like any other word (below). Quotes therefore do **not** automatically give `<complex command>`.
  - **Unclosed quote:** if there is no matching closing quote → `<complex command>`.
  - Otherwise the first word ends at the first space or at one of `; | & ( ) { } [ ] , < >`. If the command starts with one of these characters, the first word is empty → `<complex command>`.
- **Variables and assignment prefixes:** if the first word starts with `$` (for example `$x=…`, `$env:TOKEN=…`) or contains `=` (for example `TOKEN=… python`), a quote character or a backtick → `<complex command>`.
- Otherwise the script keeps the last part of any path, removes `.exe`, `.cmd`, `.bat` or `.com`, and looks the result up in the list, ignoring upper/lower case:
  - **In the list** → the list's own (canonical) name is logged. Examples: `& "C:\Program Files\…\blender.exe" --version` → `blender`; `& 'C:\FAKE_SECRET_PH0009\python.exe' -V` → `python` (folder name not logged); `PYTHON.EXE -V` → `python`; `get-content x.txt` → `Get-Content`.
  - **Not in the list** → `<unlisted program>`. Examples: `"FAKE_SECRET_PH0009"`, `'FAKE_SECRET_PH0009'`, `& "C:\x\FAKE_SECRET_PH0009.exe" a`, `FAKE_SECRET_PH0009 --flag`.
- **The value written to the log is always taken from the list or is a fixed placeholder, never from the command.** Arguments are never examined for logging.
- The allow-list of fields, path handling, failure/exit-code handling and all other behaviour are unchanged.

**Latest offline result: 29/29 checks passed over 49 inputs** (`C:\Python315\python.exe -I experiments\ph0-009\test_offline.py`; output in `evidence/T6_offline_test_output_review_fix.txt`). The new checks cover 29 command-prefix edge cases (all eight probes above, plus env prefixes, `$env:` assignments, backticks, unclosed quotes, leading `(`, `{`, `;`, `|`, newlines, known programs with secret arguments, case variants, a Cyrillic lookalike name, a 5,000-character word and non-text input) and confirm that every logged program value comes from the list or is a placeholder.

**The corrected version has not been tested with live hooks.** Hooks were disabled before the correction and remain disabled.

### 6.4 Original evidence and its privacy implications

- `logs/activity.jsonl` and `sample_activity_log.jsonl` were produced by the **original** script. They are kept unchanged as evidence; nothing was overwritten or deleted.
- Line 31 of both files records `"program": "Anime"`, a fragment of a command's variable value (part of the project folder name). No other program value in the live log came from a value: the others are `python`, `Get-Content`, `Add-Content`, `Copy-Item`, `Start-Sleep`, `Test-NetConnection`, `exit`, `grep`, `sleep` and one `<complex command>`.
- The fake value `FAKE_SECRET_PH0009` does not appear in either file (0 occurrences).
- **Implication:** these files show what the original rule could leak. They must not be treated as examples of the corrected output, and should not be shared outside the project without that note. Whether to keep, label or replace them is an owner decision.

### 6.5 Remaining privacy notes

- Tool names and project-relative file paths are logged by design. App (MCP) tool names are logged. Claude Code's own session transcript still holds everything in plaintext (documented); this log does not reduce that.

## 7. Resource measurements (measured on this PC, 2026-12-05)

From `measure_resources.py`, 30 runs with a 20 KB payload (the payload body is not logged):

| Measure | Min | Median | Max |
|---|---|---|---|
| Wall time per hook run, incl. Python start-up | 56.4 ms | 65.5 ms | 73.5 ms |
| CPU time per run (user + kernel) | 15.6 ms | 46.9 ms | 78.1 ms |
| Peak memory per run (peak working set) | 15.2 MB | 15.3 MB | 15.5 MB |
| Log growth | 180 bytes per record | | |

Notes: CPU time on Windows is counted in ~15.6 ms steps, so CPU figures are coarse. Each hook run is a short-lived process; nothing stays running between events. GPU is not used. Free RAM at measurement time was about 7.4 GB. **Not measured:** whether the async hooks delayed Claude's work (the `duration_ms` values in the log are the tools' own durations, not the hook's), behaviour under many simultaneous events, and log rotation at 1 MB.

## 8. Limitations and unresolved issues

1. The tool call that created the settings file was not logged; logging began on the next call. The call that deleted the file was logged (last line, 21:33:57).
2. The corrected program-name rule (`KNOWN_PROGRAMS`, section 6.3) is verified offline only (29/29); **it has not been tested with live hooks.** All live results in section 5 come from the original script.
   - Programs not in `KNOWN_PROGRAMS` appear only as `<unlisted program>`; the list must be maintained by hand. In chained commands (`a; b`, `a | b`) only the first program is recorded.
   - The original live log and sample (section 6.4) contain one leaked value fragment and are kept unchanged as evidence.
3. Not tested: log rotation at 1 MB; many simultaneous hooks (file lock not stress-tested); cancelling a running tool (documented not to fire PostToolUseFailure); subagent tool calls; FileChanged; SSH, WSL and cloud sessions.
4. Records carry no session identifier (not in the allow-list), so events from two sessions open at once would be mixed together.
5. While enabled, the hooks log **every** Claude session in `D:\Anime App`, not only the experiment.
6. No workspace-trust prompt appeared; the folder appears to have been trusted already. This could not be confirmed directly.
7. The viewer needs a local web server; it served the whole `experiments/ph0-009` folder on `127.0.0.1:8765` while running. Access from other computers was not tested (bind address set to `127.0.0.1`).
8. The file lock uses a Windows-only Python module.
9. The `.claude\` and `experiments\` folders sit inside the folder that contains `.git`. No Git operations were performed; `experiments\` will appear to Git as new files (D-011 issue remains open).
10. A small empty lock file is created next to each test log.

## 9. Feasibility conclusion

**Feasible, with the limitations above (Experimental, not production).** On this PC, official Claude Code hooks in a local Desktop session reliably produced a local, allow-listed record of successful tool use, failed tool use (with exit code) and turn ends; a read-only local page displayed it in plain language; malformed data was handled safely; each hook run cost about 65 ms and 15 MB, briefly. Live testing and the independent review found a privacy defect in the original program-name rule (one live leak; 7 of 8 review probes leaked). It was corrected with the `KNOWN_PROGRAMS` fixed list, which passed static code review and 29/29 offline checks but **has not been tested with live hooks**. Feasibility of a privacy-safe live log therefore still depends on a live re-test of the corrected script.

## 10. Proposed documentation updates (not applied – need an approved task)

- **CURRENT_TASK.md / ROADMAP.md / README.md:** record PH0-009 as approved, implementation (experiment) executed 2026-12-05, independent review pending, owner acceptance pending; Phase 0 still In progress, Gate 0 Not passed. (PH0-010 also still awaits review and acceptance.)
- **WORK_LOG.md:** PH0-009 entry summarising sections 4, 5, 6, 8 and 9 of this report, including the temporary settings period (enabled ~21:31, removed 21:33:57).
- **TEST_REPORT.md:** PH0-009 table T1–T9 with evidence paths under `experiments/ph0-009/evidence/`.
- **CHANGELOG.md:** new folder `experiments/ph0-009/`; temporary `.claude/settings.local.json` and `.claude/launch.json` created and removed.
- **OPEN_ISSUES.md (proposal):** new issues for (a) corrected program-name rule verified offline only, and the original live evidence containing one leaked fragment, (b) untested rotation and concurrency, (c) whether hooks should be enabled permanently and at which level, (d) mixed sessions without a session identifier.

## 11. Recommended next step

Independent review of this report and evidence. After that, an owner decision on whether to keep development activity logging at all and, if so, a separately approved task to: re-test the corrected (`KNOWN_PROGRAMS`) script live, decide what to do with the original live evidence (section 6.4), test log rotation and concurrent events, decide the retention period, and synchronise the documentation (PH0-009 and PH0-010 together).
