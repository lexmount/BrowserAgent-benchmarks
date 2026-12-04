# Lexmount Browser Agent — Public Benchmark Results & Trajectories

[English](README.md) · [中文说明](README_zh.md)

This repository publishes the complete, auditable task-level execution traces, official judge verdicts, per-rubric breakdowns, and final viewport screenshots for **Lexmount Browser Agent v1.5** (`c0488386`, model `deepseek-v4.1-flash`, `reasoning_effort=high`) across **6 live web & desktop-browser benchmarks (1,387 tasks total)**.

Every single headline number in our public evaluation report and leaderboard submissions is backed directly by the `result.json`, `trajectory.txt`, and `final.jpg` artifacts in this repository, and can be independently recomputed locally in ~1 second via `python3 scripts/verify_scores.py`.

<p align="center">
  <img src="assets/overview.png" alt="Lexmount Browser Agent v1.5 — 6-Benchmark Dual-Metric Overview" width="100%">
</p>

---

## Summary Scoreboard (1,387 Tasks)

Because live-web benchmarks are run against real production websites, a subset of tasks fail due to verified external blockers outside agent control (strict anti-bot CAPTCHAs / WAF HTTP 403s, expired 2025 benchmark dates on live calendars, retired target sites, or upstream judge content-filter refusals). Following transparent reporting practices, we report **both** metrics side by side for every benchmark:

- **All Executed**: strict score over the entire benchmark denominator (no tasks dropped).
- **Evaluable (Excl. External Factors)**: score after excluding tasks/rubrics with verified, documented external blockers (every excluded item is tagged with `evaluable: false`, `external_factor`, and factual evidence inside its `result.json`).

| Benchmark | Tasks | All Executed | Evaluable (Excl. External) | Median Cost / Task\* | Median Turns | Median Wall Time | Summary & Traces |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Online-Mind2Web** | 300 | **94.00%** (282/300) | **99.65%** (282/283) | $0.0161 | 41.5 | 4m 56s | [`run_summary.json`](online-mind2web/run_summary.json) · [`results/`](online-mind2web/results) |
| **WebVoyager** | 512 | **94.34%** (483/512) | **97.77%** (483/494) | $0.0087 | 24.0 | 2m 25s | [`run_summary.json`](webvoyager/run_summary.json) · [`results/`](webvoyager/results) |
| **BU Bench v1** | 100 | **85.00%** (85/100) | **92.39%** (85/92) | $0.0176 | 32.0 | 6m 15s | [`run_summary.json`](bu-bench-v1/run_summary.json) · [`results/`](bu-bench-v1/results) |
| **BU Bench v2.1** | 200 | **68.95%** (13,791/20,000)\*\* | **83.32%** (13,791/16,551) | $0.0686 | 95.0 | 14m 08s | [`run_summary.json`](bu-bench-v2.1/run_summary.json) · [`results/`](bu-bench-v2.1/results) |
| **OSWorld-Verified-75** | 75 | **82.66%** (61.99/75) | **89.85%** (61.99/69) | $0.0099 | 25.0 | 2m 40s | [`run_summary.json`](osworld-75/run_summary.json) · [`results/`](osworld-75/results) |
| **Odysseys V1** | 200 (1,225 rubrics) | **83.10%** (1,018/1,225) | **90.73%** (1,018/1,122) | $0.0761 | 122.5 | 22m 49s | [`run_summary.json`](odysseys-v1/run_summary.json) · [`results/`](odysseys-v1/results) |

<sub>\* Cost is computed from raw per-task token counts using DeepSeek V4.1 Flash official off-peak pricing ($0.003 / 1M cached input, $0.15 / 1M cache-miss input, $0.60 / 1M output). Full token counts (`input_tokens`, `cached_tokens`, `output_tokens`) are recorded in every task's `result.json`.</sub><br>
<sub>\*\* On BU Bench v2.1, 197 of 200 tasks were judged (judged mean **70.01%**, 56 tasks at 100/100); 3 tasks (`bu2-050`, `bu2-076`, `bu2-106`) triggered upstream judge `content_filter` refusals and were strictly NOT re-graded with an unofficial fallback model.</sub>

---

## Independent Verification (1-Second Audit)

Clone this repository and run the included verification script to recompute every single benchmark score directly from all 1,387 `result.json` files:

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

- **All Executed**: **282 / 300 (94.00%)**
- **Evaluable (Excl. 17 Verified External Blockers)**: **282 / 283 (99.65%)** — only **1** pure agent error across all 300 tasks (`statista.com`, wrong report category selected).
- **External Blockers (17)**: 14 hard anti-bot / WAF HTTP 403/428/429 walls (`united.com`, `carmax.com`, `google.com/shopping`, `store.nba.com`, `apartments.com`, `cars.com` ×2, `petfinder.com`, `raisingcanes.com`, `backcountry.com`, `booking.com`, `bhphotovideo.com`, `ziprecruiter.com`, `stubhub.com`), 2 permanently retired/changed sites (`student.com` UK listings 404, `cboe.com` BEPTEC retired), and 1 regional privacy compliance block (`healthline.com`).
- **Artifacts**: [`online-mind2web/run_summary.json`](online-mind2web/run_summary.json) · [`online-mind2web/results/`](online-mind2web/results)

---

### 2. WebVoyager (512 Tasks · 13 Live Websites)

<p align="center">
  <img src="webvoyager/chart.png" alt="WebVoyager Benchmark Comparison" width="92%">
</p>

- **All Executed**: **483 / 512 (94.34%)** — **5 websites at 100% pass rate** (`Allrecipes`, `BBC News`, `Cambridge Dictionary`, `Coursera`, `Huggingface`, plus `Wolfram Alpha`).
- **Evaluable (Excl. 18 Verified External/Expired Tasks)**: **483 / 494 (97.77%)**.
- **External Blockers (18)**: 6 expired 2025 travel dates (`Booking--8/19/24/30/34`, `Google Flights--32`), 8 `booking.com` anti-bot date-parameter stripping / 0-property degradations, and 4 hard HTTP 403/429/541 blocks (`Apple--9`, `GitHub--40`, `Google Search--15/40`).
- **Artifacts**: [`webvoyager/run_summary.json`](webvoyager/run_summary.json) · [`webvoyager/results/`](webvoyager/results)

---

### 3. BU Bench v1 (100 Tasks)

<p align="center">
  <img src="bu-bench-v1/chart.png" alt="BU Bench v1 Benchmark Comparison" width="92%">
</p>

- **All Executed**: **85 / 100 (85.00%)**
- **Evaluable (Excl. 8 Dual-Network Anti-Bot Blocks)**: **85 / 92 (92.39%)**
- **External Blockers (8)**: `pngtree.com` (#11), `newegg.com` (#16), `zara.com` (#26), `barrons.com` (#41), `streeteasy.com` (#46), `apartments.com` (#61), `vrbo.com` (#76), `mercari.com` (#86).
- **Artifacts**: [`bu-bench-v1/run_summary.json`](bu-bench-v1/run_summary.json) · [`bu-bench-v1/results/`](bu-bench-v1/results) (100/100 trajectories + 100/100 final screenshots)

---

### 4. BU Bench v2.1 (200 Tasks · 20,000 Weighted Rubric Points)

<p align="center">
  <img src="bu-bench-v2.1/chart.png" alt="BU Bench v2.1 Benchmark Comparison" width="92%">
</p>

- **All Executed (200 Tasks)**: **68.95%** (`13,791 / 20,000` weighted rubric points)
- **Judged Mean (197 Judged Tasks)**: **70.01%** — **56 tasks achieved 100/100**.
- **Evaluable (Excl. 3 Unjudgeable + 3,149 Verified External Rubric Weight)**: **83.32%** (`13,791 / 16,551`).
- **Cost Advantage**: Median **$0.0686 / task** (~1/27th the reported cost of frontier closed-weight baselines).
- **Full Transparency**: All 200 tasks include complete task prompts, step-by-step execution traces, full per-rubric weighted judge verdicts, and 200/200 final screenshots.
- **Artifacts**: [`bu-bench-v2.1/run_summary.json`](bu-bench-v2.1/run_summary.json) · [`bu-bench-v2.1/results/`](bu-bench-v2.1/results)

---

### 5. OSWorld-Verified-75 (75 Ubuntu Desktop + Browser Tasks)

<p align="center">
  <img src="osworld-75/chart.png" alt="OSWorld-Verified-75 Benchmark Comparison" width="92%">
</p>

- **All Executed**: **82.66%** (`61.9945 / 75`: **60 full passes** + **2 partial credits** of `0.9988` and `0.9957`, scored 100% by the unmodified official OSWorld evaluator).
- **Evaluable (Excl. 6 Verified External/Evaluator Blockers)**: **89.85%** (`61.9945 / 69`).
- **External/Evaluator Blockers (6)**: 2 hard Akamai/HTTP 403 blocks (`store.nba.com` #12, `kohls.com` #25), 1 evaluator reference-fetch timeout (`scholar.google.com` #51), 2 stale live-web static gold mismatches (`Google Maps` #36, `IMDb Top 30` #50), and 1 known Docx header paragraph-count evaluator quirk (#52).
- **Artifacts**: [`osworld-75/run_summary.json`](osworld-75/run_summary.json) · [`osworld-75/results/`](osworld-75/results) (75/75 trajectories + 75/75 desktop screenshots)

---

### 6. Odysseys V1 (200 Long-Horizon Tasks · 1,225 Rubrics)

<p align="center">
  <img src="odysseys-v1/chart.png" alt="Odysseys V1 Benchmark Comparison" width="92%">
</p>

- **All Executed**: **83.10%** (`1,018 / 1,225` rubrics passed; **95 / 200 tasks** passed 100% of rubrics).
- **Evaluable (Excl. 27 Refused + 76 Verified External Rubrics)**: **90.73%** (`1,018 / 1,122`).
- **Difficulty Breakdown**:
  - `easy` (70 tasks): **83.29%** all / **90.96%** evaluable
  - `medium` (70 tasks): **80.78%** all / **89.03%** evaluable
  - `hard` (60 tasks): **85.56%** all / **92.42%** evaluable
- **Artifacts**: [`odysseys-v1/run_summary.json`](odysseys-v1/run_summary.json) · [`odysseys-v1/results/`](odysseys-v1/results) (200/200 trajectories + 200/200 final screenshots)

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
│       ├── trajectory.txt            # Human-readable thinking, tool calls & outputs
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
| **Agent** | Lexmount Browser Agent v1.5 |
| **Frozen Commit** | `c04883868d2ce82285dd55fc8a5def848636a857` (branch `more-faster-1201`) |
| **Backbone Model** | `deepseek-v4.1-flash` (`reasoning_effort=high`, `mode=default`) |
| **Evaluation Date** | December 2026 |
| **Judge Protocol** | Official benchmark rubrics & evaluators; zero unofficial fallback judges on content-filter refusals |
| **Screenshots** | 1,224 final viewport/desktop thumbnails (`final.jpg`, max 1280px JPEG); 163 rerun tasks from disk-constrained runs omit screenshots (`has_final_screenshot: false`) rather than substituting images from prior runs |
| **Sanitization** | Automated pre-publish scrubbing removes all API keys, tokens, credentials, internal IPs, internal hostnames, and local host filesystem paths while preserving 100% of task prompts, agent reasoning, tool code, outputs, and judge verdicts |

---

## License

Released under the [MIT License](LICENSE). Benchmark task definitions remain the intellectual property of their respective authors (Online-Mind2Web, WebVoyager, Browser Use BU Bench, OSWorld, and Odysseys).
