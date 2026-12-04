#!/usr/bin/env python3
"""Independent 1-second auditor: recompute all 6 benchmark scores directly
from the 1,387 per-task result.json files in this repository.
"""
from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def load_results(bench: str) -> list[dict]:
    rdir = ROOT / bench / "results"
    out = []
    for p in sorted(rdir.glob("*/result.json")):
        out.append(json.loads(p.read_text(encoding="utf-8")))
    return out


def verify() -> None:
    master = json.loads((ROOT / "summary.json").read_text(encoding="utf-8"))
    total_tasks = 0
    total_shots = 0

    print(f"{'Benchmark':22s} | {'Tasks':>5s} | {'All Executed':>14s} | {'Evaluable':>14s} | {'Shots':>5s} | Status")
    print("-" * 82)

    for bench in ("online-mind2web", "webvoyager", "bu-bench-v1", "bu-bench-v2.1", "osworld-75", "odysseys-v1"):
        rows = load_results(bench)
        n = len(rows)
        shots = sum(1 for r in rows if (ROOT / bench / "results" / r["task_id"] / "final.jpg").exists())
        total_tasks += n
        total_shots += shots

        if bench in ("online-mind2web", "webvoyager", "bu-bench-v1"):
            passed = sum(1 for r in rows if r["score"] == 1)
            eval_den = sum(1 for r in rows if r["evaluable"])
            all_pct = round(passed / n * 100, 2)
            eval_pct = round(passed / eval_den * 100, 2)
        elif bench == "osworld-75":
            ss = sum(r["score"] for r in rows if isinstance(r["score"], (int, float)))
            eval_den = sum(1 for r in rows if r["evaluable"])
            all_pct = round(ss / n * 100, 2)
            eval_pct = round(ss / eval_den * 100, 2)
        elif bench == "bu-bench-v2.1":
            earned = sum(r["score"] for r in rows if isinstance(r["score"], (int, float)))
            eval_wt = sum(r["evaluable_weight"] for r in rows)
            all_pct = round(earned / (n * 100.0) * 100, 2)
            eval_pct = round(earned / eval_wt * 100, 2)
        elif bench == "odysseys-v1":
            rt = sum(r["rubrics_total"] for r in rows)
            rp = sum(r["rubrics_passed"] for r in rows)
            re_ = sum(r["evaluable_rubrics"] for r in rows)
            all_pct = round(rp / rt * 100, 2)
            eval_pct = round(rp / re_ * 100, 2)

        exp = master["benchmarks"][bench]
        ok = (
            n == exp["total_tasks"]
            and abs(all_pct - exp["pass_rate_all_pct"]) <= 0.01
            and abs(eval_pct - exp["pass_rate_evaluable_pct"]) <= 0.01
        )
        status = "PASS" if ok else "MISMATCH"
        print(f"{exp['display_name']:22s} | {n:5d} | {all_pct:13.2f}% | {eval_pct:13.2f}% | {shots:5d} | {status}")
        if not ok:
            sys.exit(1)

    print("-" * 82)
    print(f"Verified {total_tasks} tasks and {total_shots} final screenshots across 6 benchmarks: ALL PASSED!")


if __name__ == "__main__":
    verify()
