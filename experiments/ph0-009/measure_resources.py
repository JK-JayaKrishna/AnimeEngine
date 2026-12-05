"""PH0-009 resource measurement for activity_log_hook.py (Windows only).

Runs the hook N times with a typical PostToolUse payload, writing to a separate
measurement log folder, and records for each run: wall-clock time, CPU time and
peak memory (peak working set) of the hook process.
Run:  python -I measure_resources.py
"""

import ctypes
import ctypes.wintypes as wt
import json
import os
import shutil
import statistics
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.abspath(os.path.join(HERE, "..", ".."))
HOOK = os.path.join(HERE, "activity_log_hook.py")
OUT_DIR = os.path.join(HERE, "evidence", "resource_test_logs")
RUNS = 30


class PMC(ctypes.Structure):
    _fields_ = [("cb", wt.DWORD), ("PageFaultCount", wt.DWORD), ("PeakWorkingSetSize", ctypes.c_size_t),
                ("WorkingSetSize", ctypes.c_size_t), ("QuotaPeakPagedPoolUsage", ctypes.c_size_t),
                ("QuotaPagedPoolUsage", ctypes.c_size_t), ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t),
                ("QuotaNonPagedPoolUsage", ctypes.c_size_t), ("PagefileUsage", ctypes.c_size_t),
                ("PeakPagefileUsage", ctypes.c_size_t)]


def proc_stats(handle):
    pmc = PMC()
    pmc.cb = ctypes.sizeof(PMC)
    ctypes.windll.psapi.GetProcessMemoryInfo(handle, ctypes.byref(pmc), pmc.cb)
    c, e, k, u = (wt.FILETIME() for _ in range(4))
    ctypes.windll.kernel32.GetProcessTimes(handle, ctypes.byref(c), ctypes.byref(e), ctypes.byref(k), ctypes.byref(u))
    ft = lambda f: ((f.dwHighDateTime << 32) | f.dwLowDateTime) / 10_000  # 100 ns -> ms
    return pmc.PeakWorkingSetSize / (1024 * 1024), ft(k) + ft(u)


def main():
    shutil.rmtree(OUT_DIR, ignore_errors=True)
    payload = json.dumps({"hook_event_name": "PostToolUse", "tool_name": "Read", "cwd": PROJECT,
                          "tool_input": {"file_path": os.path.join(PROJECT, "docs", "ROADMAP.md")},
                          "tool_response": {"content": "x" * 20000}, "duration_ms": 10}).encode()
    env = dict(os.environ, PH0009_LOG_DIR=OUT_DIR, CLAUDE_PROJECT_DIR=PROJECT)
    walls, cpus, peaks = [], [], []
    for _ in range(RUNS):
        t0 = time.perf_counter()
        p = subprocess.Popen([sys.executable, "-I", HOOK], stdin=subprocess.PIPE, env=env)
        p.communicate(payload)
        walls.append((time.perf_counter() - t0) * 1000)
        peak, cpu = proc_stats(int(p._handle))
        peaks.append(peak)
        cpus.append(cpu)
    size = os.path.getsize(os.path.join(OUT_DIR, "activity.jsonl"))
    fmt = lambda xs: f"min {min(xs):.1f}, median {statistics.median(xs):.1f}, max {max(xs):.1f}"
    print(f"Runs: {RUNS} (payload {len(payload)} bytes, includes a 20 KB tool_response that is NOT logged)")
    print(f"Wall time per run (ms, incl. Python start-up): {fmt(walls)}")
    print(f"CPU time per run (ms, user+kernel): {fmt(cpus)}")
    print(f"Peak memory per run (MB, peak working set): {fmt(peaks)}")
    print(f"Log growth: {size} bytes for {RUNS} records = {size / RUNS:.0f} bytes per record")
    print(f"Python: {sys.version.split()[0]}")


if __name__ == "__main__":
    main()
