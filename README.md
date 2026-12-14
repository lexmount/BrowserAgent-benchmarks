# Lexmount Browser Agent v2 — Public Benchmark Results & Trajectories

[English](README.md) · [中文说明](README_zh.md)

This repository publishes the complete, auditable task-level execution traces, official judge verdicts, per-rubric breakdowns, and final viewport screenshots for **Lexmount Browser Agent v2** (frozen commit `e26c48d2`, branch `converted-to-js`, native TypeScript kernel on `@browser_use/pi@1f91927b` + Python co-processor, model `deepseek-v4.1-flash`, `reasoning_effort=high`) across **6 live web & desktop-browser benchmarks (1,387 tasks total)**.

Every single headline number in our public evaluation report and leaderboard submissions is backed directly by the `result.json`, `trajectory.txt`, and `final.jpg` artifacts in this repository, and can be independently recomputed locally in ~1 second via `python3 scripts/verify_scores.py`.

> **Historical Archive**: Looking for the previous **v1.5 (`c0488386`)** 1,387-task release? See branch [`v1.5-benchmarks`](https://github.com/lexmount/BrowserAgent-benchmarks/tree/v1.5-benchmarks) / tag [`v1.5`](https://github.com/lexmount/BrowserAgent-benchmarks/tree/v1.5).

<p align="center">
  <img src="assets/overview.png" alt="Lexmount Browser Agent v2 — 6-Benchmark Dual-Metric Overview" width="100%">
</p>

---

## Summary Scoreboard (1,387 Tasks)

Because live-web benchmarks execute directly against real production websites, a subset of tasks fail due to verified external blockers outside agent control (strict anti-bot CAPTCHAs / WAF HTTP 403s, expired 2025 benchmark dates on live calendars, static gold drift / evaluator defects, or upstream judge content-filter refusals). Following transparent reporting practices, we report **both** metrics side by side for every benchmark:

- **All Executed (`X/Y`)**: strict score over the entire benchmark denominator (no tasks dropped).
- **Evaluable (`X/Z`, Excl. External Factors)**: score after excluding tasks/rubrics with verified, documented external blockers (every excluded item is tagged with `evaluable: false`, `external_factor`, and factual evidence inside its `result.json`).

| Benchmark | Tasks | All Executed (`X/Y`) | Evaluable (`X/Z`) | Median Cost / Task\* | Median Turns | Median Wall Time | Summary & Traces |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Online-Mind2Web** | 300 | **98.33%** (295/300) | **99.66%** (295/296) | $0.0152 | 35.0 | 4m 55s | [`run_summary.json`](online-mind2web/run_summary.json) · [`results/`](online-mind2web/results) |
| **WebVoyager** | 512 | **96.68%** (495/512) | **99.20%** (495/499) | $0.0082 | 20.0 | 2m 10s | [`run_summary.json`](webvoyager/run_summary.json) · [`results/`](webvoyager/results) |
| **BU Bench v1** | 100 | **89.00%** (89/100) | **97.80%** (89/91) | $0.0170 | 27.5 | 4m 00s | [`run_summary.json`](bu-bench-v1/run_summary.json) · [`results/`](bu-bench-v1/results) |
| **BU Bench v2.1** | 200 | **75.15%** (15,030/20,000)\*\* | **84.67%** (15,030/17,752) | $0.0568 | 71.5 | 12m 32s | [`run_summary.json`](bu-bench-v2.1/run_summary.json) · [`results/`](bu-bench-v2.1/results) |
| **OSWorld-Verified-75** | 75 | **79.99%** (59.99/75) | **84.50%** (59.99/71) | $0.0102 | 22.0 | 2m 15s | [`run_summary.json`](osworld-75/run_summary.json) · [`results/`](osworld-75/results) |
| **Odysseys V1** | 200 (1,225 rubrics) | **87.92%** (1,077/1,225) | **93.90%** (1,077/1,147) | $0.0603 | 88.0 | 19m 33s | [`run_summary.json`](odysseys-v1/run_summary.json) · [`results/`](odysseys-v1/results) |

<sub>\* Total cost across all **1,387 tasks** is **$43.56** (`$0.0314` mean / `$0.0159` median per task, **-18.8%** vs v1.5's `$53.67`), computed from raw per-task token counts using DeepSeek V4.1 Flash official off-peak pricing ($0.003 / 1M cached input, $0.15 / 1M cache-miss input, $0.60 / 1M output). Overall prompt cache hit rate is **94.66%**. Full token counts (`input_tokens`, `cached_tokens`, `output_tokens`) are recorded in every task's `result.json`.</sub><br>
<sub>\*\* On BU Bench v2.1, 199 of 200 tasks were judged (judged mean **75.53%**, **60 tasks** at 100/100); only 1 task (`bu2-076`) triggered an upstream judge `content_filter` refusal and was strictly NOT re-graded with an unofficial fallback model.</sub>

---

## Independent Verification (1-Second Audit)

Clone this repository and run the included zero-dependency verification script to recompute every single benchmark score directly from all 1,387 `result.json` files:

```bash
git clone https://github.com/lexmount/BrowserAgent-benchmarks.git
cd BrowserAgent-benchmarks
python3 scripts/verify_scores.py
```

---

## Benchmark-by-Benchmark Results

### 1. Online-Mind2Web (300 Tasks)

<p align="center">
  <img src="online-mind2web/chart.png" alt="Online-Mind2Web Benchmark Comparison" width="92%">
</p>

- **All Executed (`X/Y`)**: **295 / 300 (98.33%)** (`+4.33 pp` vs v1.5)
- **Evaluable (`X/Z`, Excl. 4 Verified External Blockers)**: **295 / 296 (99.66%)** — only **1** non-external failure across all 300 tasks.
- **Efficiency**: Median **35.0 turns** (`-15.7%` vs v1.5) · Median **$0.0152 / task** (`$0.0216` mean, `-16.6%` vs v1.5).
- **Artifacts**: [`online-mind2web/run_summary.json`](online-mind2web/run_summary.json) · [`online-mind2web/results/`](online-mind2web/results)

---

### 2. WebVoyager (512 Tasks · 13 Live Websites)

<p align="center">
  <img src="webvoyager/chart.png" alt="WebVoyager Benchmark Comparison" width="92%">
</p>

- **All Executed (`X/Y`)**: **495 / 512 (96.68%)** (`+2.34 pp` / `+12` tasks vs v1.5) — **7 websites at 100% raw pass rate** (`Amazon` 38/38, `BBC News` 32/32, `Coursera` 40/40, `ESPN` 37/37, `Google Search` 43/43, `Huggingface` 37/37, `Wolfram Alpha` 46/46) and **10 of 13 websites at 100% evaluable pass rate**.
- **Evaluable (`X/Z`, Excl. 13 Verified External/Expired Tasks)**: **495 / 499 (99.20%)** (`+1.43 pp` vs v1.5) at **$0.0082 median cost** (~1/166th of frontier closed-weight baselines).
- **External Blockers (13)**: 5 expired/out-of-window dates (`Booking--8/19/21/24` 2025 calendar dates + `Google Flights--3` Dec 1 out-of-window date), 6 `booking.com` anti-bot search/availability funnel degradations (`0 properties` / AWS WAF HTTP 202 / server-side date stripping), and 2 hard HTTP 403/541 blocks (`Apple--9`, `GitHub--40`).
- **Artifacts**: [`webvoyager/run_summary.json`](webvoyager/run_summary.json) · [`webvoyager/results/`](webvoyager/results)

---

### 3. BU Bench v1 (100 Tasks)

<p align="center">
  <img src="bu-bench-v1/chart.png" alt="BU Bench v1 Benchmark Comparison" width="92%">
</p>

- **All Executed (`X/Y`)**: **89 / 100 (89.00%)** (`+4.00 pp` vs v1.5)
- **Evaluable (`X/Z`, Excl. 9 Verified External Blockers)**: **89 / 91 (97.80%)** (`+5.41 pp` vs v1.5 — only **2** pure agent errors across 100 tasks).
- **Speed & Cost**: Median **4m 00s** (`-36.0%` faster than v1.5's 6m 15s) · Median **27.5 turns** (`-14.1%`) · Median **$0.0170 / task**.
- **Artifacts**: [`bu-bench-v1/run_summary.json`](bu-bench-v1/run_summary.json) · [`bu-bench-v1/results/`](bu-bench-v1/results)

---

### 4. BU Bench v2.1 (200 Tasks · 20,000 Weighted Rubric Points)

<p align="center">
  <img src="bu-bench-v2.1/chart.png" alt="BU Bench v2.1 Benchmark Comparison" width="92%">
</p>

- **All Executed (`X/Y`, 200 Tasks)**: **75.15%** (`15,030 / 20,000` weighted rubric points, **`+6.20 pp` / `+1,239` rubric points vs v1.5**).
- **Judged Mean (199 Judged Tasks)**: **75.53%** — **60 tasks achieved 100/100** (surpassing `BrowserCode + Claude Opus 5.5` at `75.00%` even before external-factor adjustment).
- **Evaluable (`X/Z`, Excl. 100 Unjudgeable + 2,148 Verified External/Non-Assessable Weight)**: **84.67%** (`15,030 / 17,752`), ranking **#1** above `BrowserCode + GPT-6.1 Sol` (`81.30%`) at **1/34th the cost** (`$0.0568` median vs `$1.92`).
- **Subset Breakdown**: `Core55` **75.11%** all / **82.50%** evaluable (`+12.22 pp` all vs v1.5); `Ext145` **75.17%** all / **85.52%** evaluable.
- **Artifacts**: [`bu-bench-v2.1/run_summary.json`](bu-bench-v2.1/run_summary.json) · [`bu-bench-v2.1/results/`](bu-bench-v2.1/results)

---

### 5. OSWorld-Verified-75 (75 Ubuntu Desktop + Browser Tasks)

<p align="center">
  <img src="osworld-75/chart.png" alt="OSWorld-Verified-75 Benchmark Comparison" width="92%">
</p>

- **All Executed (`X/Y`)**: **79.99%** (`59.9945 / 75`: **58 full passes** + **2 high partial credits**, scored 100% by the unmodified official OSWorld evaluator).
- **Evaluable (`X/Z`, Excl. 4 Verified External/Evaluator Blockers)**: **84.50%** (`59.9945 / 71`).
- **Category Breakdown**: `local_file` **91.64%** (`21.99 / 24`); `browser_file` **88.89%** (`24.0 / 27`, `+7.41 pp` vs v1.5); `web` **58.33%** (`14.0 / 24`).
- **Speed**: Median **2m 15s** (`-15.5%` vs v1.5), mean **3m 22s** (`-30.2%` vs v1.5).
- **Artifacts**: [`osworld-75/run_summary.json`](osworld-75/run_summary.json) · [`osworld-75/results/`](osworld-75/results)

---

### 6. Odysseys V1 (200 Long-Horizon Tasks · 1,225 Rubrics)

<p align="center">
  <img src="odysseys-v1/chart.png" alt="Odysseys V1 Benchmark Comparison" width="92%">
</p>

- **All Executed (`X/Y`)**: **87.92%** (`1,077 / 1,225` rubrics passed, **`+4.82 pp` / `+59` rubrics vs v1.5**; **0** refused rubrics; **98 / 200 tasks** passed 100% of rubrics; **198 / 200 [99.0%]** tasks scored ≥ 0.5).
- **Evaluable (`X/Z`, Excl. 78 Verified Single-Cause External Rubrics)**: **93.90%** (`1,077 / 1,147`, **`+3.17 pp` vs v1.5**).
- **Difficulty Breakdown**:
  - `easy` (60 tasks / 306 rubrics): **86.60%** all / **98.15%** evaluable
  - `medium` (80 tasks / 523 rubrics): **84.13%** all / **90.53%** evaluable
  - `hard` (60 tasks / 396 rubrics): **93.94%** all / **95.14%** evaluable
- **Efficiency**: Median **88.0 turns** (`-28.2%` vs v1.5's 122.5 turns) · Median **19m 33s** (`-14.3%`) · Median **$0.0603 / task** (`-20.8%` vs v1.5).
- **Artifacts**: [`odysseys-v1/run_summary.json`](odysseys-v1/run_summary.json) · [`odysseys-v1/results/`](odysseys-v1/results)

---

## Repository Structure

```text
BrowserAgent-benchmarks/
├── README.md                         # English overview & methodology (this file)
├── README_zh.md                      # Chinese documentation (中文说明)
├── LICENSE                           # MIT License
├── summary.json                      # Machine-readable 6-benchmark aggregate metrics
├── assets/
│   └── overview.png                  # 6-benchmark dual-metric overview chart
├── scripts/
│   └── verify_scores.py              # Zero-dependency 1-second local score auditor
├── online-mind2web/                  # 300 tasks
│   ├── chart.png
│   ├── run_summary.json
│   └── results/<task_id>/
│       ├── result.json               # Task metadata, metrics, official verdict & reasoning
│       ├── trajectory.txt            # Human-readable thinking, JS/Python tool calls & outputs
│       └── final.jpg                 # Compressed final viewport screenshot (when captured)
├── webvoyager/                       # 512 tasks
├── bu-bench-v1/                      # 100 tasks
├── bu-bench-v2.1/                    # 200 tasks
├── osworld-75/                       # 75 tasks
└── odysseys-v1/                      # 200 tasks (1,225 rubrics)
```

---

## Evaluation Configuration & Sanitization Policy

| Parameter | Value |
| :--- | :--- |
| **Agent** | Lexmount Browser Agent v2 |
| **Frozen Commit** | `e26c48d20c721f713e4c8db52199ee487c866c54` (branch `converted-to-js`) |
| **Kernel Architecture** | Native TypeScript Kernel (`@browser_use/pi@1f91927b` fork, Style A Browser JS API + V8 AST Top-Level Rebinding + `await py()` Co-Processor) |
| **Backbone Model** | `deepseek-v4.1-flash` (`reasoning_effort=high`, `mode=default`) |
| **Evaluation Date** | December 14, 2026 |
| **Judge Protocol** | Official benchmark rubrics & evaluators; zero unofficial fallback judges on content-filter refusals |
| **Screenshots** | 1,059 final viewport/desktop thumbnails (`final.jpg`, max 1280px JPEG); disk-constrained rerun tasks omit raw screenshots (`has_final_screenshot: false`) rather than substituting images from prior runs |
| **Sanitization** | Automated pre-publish scrubbing removes all API keys, tokens, credentials, internal IPs, internal hostnames, and local host filesystem paths (verified 0 hits across 2,780+ text/JSON files) while preserving 100% of task prompts, agent reasoning, tool code, outputs, and judge verdicts |

---

## License

Released under the [MIT License](LICENSE). Benchmark task definitions remain the intellectual property of their respective authors (Online-Mind2Web, WebVoyager, Browser Use BU Bench, OSWorld, and Odysseys).
