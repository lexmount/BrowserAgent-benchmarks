# Lexmount Browser Agent v2 — 6 大权威基准公开评测结果与全量轨迹

[English](README.md) · [中文说明](README_zh.md)

本仓库完整公开 **Lexmount Browser Agent v2**（冻结提交 `e26c48d2`，分支 `converted-to-js`，基于 `@browser_use/pi@1f91927b` 的多端同源 TypeScript 原生内核 + Python 双层协处理底座，执行模型 `deepseek-v4.1-flash` · `reasoning_effort=high`）在 **6 大公网与桌面浏览器权威基准（总计 1,387 题）** 上的逐题执行轨迹、官方 Judge 裁决、逐项细则得分与终态页面截图，供研究者与开发者进行完全透明的独立复核与审计。

本仓库内所有 1,387 题的 `result.json`、`trajectory.txt`、`final.jpg` 与对外发布的公开评测报告数值 **100% 逐题一致**；任何读者均可在克隆后运行 `python3 scripts/verify_scores.py`，在 1 秒内基于原始单题文件独立重算并核验全部 6 项基准得分。

> **历史版本存档**：如需查阅上一代 **v1.5（`c0488386`）** 全量 1,387 题轨迹，请切换至分支 [`v1.5-benchmarks`](https://github.com/lexmount/BrowserAgent-benchmarks/tree/v1.5-benchmarks) 或标签 [`v1.5`](https://github.com/lexmount/BrowserAgent-benchmarks/tree/v1.5)。

<p align="center">
  <img src="assets/overview.png" alt="Lexmount Browser Agent v2 六大基准双口径总览" width="100%">
</p>

---

## 一、六大基准总成绩单（1,387 题）

由于公网浏览器基准直接运行在真实线上站点，部分零分来源于不可控的外部因素（如站点硬反爬 CAPTCHA / WAF HTTP 403、历史基准中已过期的 2025 日历日期、静态 Gold 过时/评估器缺陷，或上游裁判模型的内容审核拒判）。为兼顾严谨性与真实能力刻画，本仓库对所有基准统一采用干净透明的 **双口径披露**：

- **按全部执行题得分（`X/Y`，All Executed）**：严格按全集固定分母计分，不做任何删题。
- **排除外部因素后可评价得分（`X/Z`，Evaluable）**：剔除经逐题实证确认为外部阻断的题目/细则后的真实能力得分；每一条被标记为外部因素的记录均在对应 `result.json` 中明文附带 `evaluable: false`、`external_factor` 与事实依据，可供逐条核查。

| 基准名称 | 题量 | 全部执行题得分 (`X/Y`) | 排除外因后可评价得分 (`X/Z`) | 单题中位成本\* | 中位模型回合 | 中位单题耗时 | 汇总与逐题轨迹 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Online-Mind2Web** | 300 题 | **99.00%** (297/300) | **99.66%** (297/298) | $0.0155 | 36.0 回合 | 4 分 56 秒 | [`run_summary.json`](online-mind2web/run_summary.json) · [`results/`](online-mind2web/results) |
| **WebVoyager** | 512 题 | **97.27%** (498/512) | **98.61%** (498/505) | $0.0082 | 20.0 回合 | 2 分 10 秒 | [`run_summary.json`](webvoyager/run_summary.json) · [`results/`](webvoyager/results) |
| **BU Bench v1** | 100 题 | **92.00%** (92/100) | **97.87%** (92/94) | $0.0171 | 28.0 回合 | 4 分 32 秒 | [`run_summary.json`](bu-bench-v1/run_summary.json) · [`results/`](bu-bench-v1/results) |
| **BU Bench v2.1** | 200 题 | **79.38%** (15,875/20,000)\*\* | **84.52%** (15,875/18,783) | $0.0586 | 77.0 回合 | 13 分 21 秒 | [`run_summary.json`](bu-bench-v2.1/run_summary.json) · [`results/`](bu-bench-v2.1/results) |
| **OSWorld-Verified-75** | 75 题 | **79.99%** (59.99/75) | **84.50%** (59.99/71) | $0.0102 | 22.0 回合 | 2 分 15 秒 | [`run_summary.json`](osworld-75/run_summary.json) · [`results/`](osworld-75/results) |
| **Odysseys V1** | 200 题（1,225 细则） | **88.41%** (1,083/1,225) | **93.36%** (1,083/1,160) | $0.0610 | 89.0 回合 | 19 分 33 秒 | [`run_summary.json`](odysseys-v1/run_summary.json) · [`results/`](odysseys-v1/results) |

<sub>\* 全量 **1,387 题总成本仅 $44.11**（单题均价 `$0.0318` / 全局中位 `$0.0162`，相比 v1.5 总成本 `$53.67` **下降 17.8%**），全局缓存命中率高达 **94.73%**；按 DeepSeek V4.1 Flash 官方离峰标准单价（缓存命中 $0.003 / 1M，非缓存输入 $0.15 / 1M，输出 $0.60 / 1M）根据每题真实 Token 消耗计算，完整 Token 字段均保存在单题 `result.json` 中。</sub><br>
<sub>\*\* BU Bench v2.1 共 199 题完成官方判分（已判均分 **79.77%**，其中 **63 题满分 100/100**）；仅 1 题（`bu2-076`）触发上游裁判内容审核拒判，严格遵守不回退非标裁判原则计为不可判。</sub>

---

## 二、一键本地独立复核（约 1 秒完成）

克隆本仓库后，直接运行零依赖校验脚本即可从 1,387 份单题 `result.json` 重新聚合核验所有分数：

```bash
git clone https://github.com/lexmount/BrowserAgent-benchmarks.git
cd BrowserAgent-benchmarks
python3 scripts/verify_scores.py
```

---

## 三、分基准业界对比与实证目录

### 1. Online-Mind2Web（300 题）

<p align="center">
  <img src="online-mind2web/chart.png" alt="Online-Mind2Web 业界对比" width="92%">
</p>

- **全部执行（`X/Y`）**：**297 / 300（99.00%）**（较 v1.5 提升 `+5.00 pp` / `+15` 题，即便不扣外因亦直接追平 `Aside + GPT-5.5 high 99.00%` 并超越 `Browser Use Cloud 98.00%`）；**排除 2 题外因后可评价（`X/Z`）**：**297 / 298（99.66%）**——全集 300 题仅 **2 题**硬拦截与 **1 题**非外因零分（差值仅 `0.66 pp`），稳居业界榜首。
- **效率提升**：中位回合从 v1.5 的 `41.5` 降至 **36.0 回合（`-13.3%`）**，单题中位成本 **$0.0155**（均价 `$0.0220`，较 v1.5 降 `15.1%`）。
- **直达目录**：[`online-mind2web/run_summary.json`](online-mind2web/run_summary.json) · [`online-mind2web/results/`](online-mind2web/results)

---

### 2. WebVoyager（512 题 · 13 个公网网站）

<p align="center">
  <img src="webvoyager/chart.png" alt="WebVoyager 业界对比" width="92%">
</p>

- **全部执行（`X/Y`）**：**498 / 512（97.27%）**（较 v1.5 再多过 `+15` 题，不扣外因亦直接超越 `H Company Surfer 2 97.10%`），**7 大主流站点拿下 100% 原始满分**（`Amazon 38/38`、`BBC News 32/32`、`Coursera 40/40`、`ESPN 37/37`、`Google Search 43/43`、`Huggingface 37/37`、`Wolfram Alpha 46/46`），**10 个站点达成 100% 可评价通过率**。
- **排除 7 题外因/过期日期后可评价（`X/Z`）**：**498 / 505（98.61%）**（全集与可评价差值压至仅 `1.34 pp`，其中 3 题 Booking 到达结账安全边界停步从严计入可评价分母；单题中位成本 `$0.0082` 仅为闭源竞品 `$1.36` 的 **1/166**）。
- **直达目录**：[`webvoyager/run_summary.json`](webvoyager/run_summary.json) · [`webvoyager/results/`](webvoyager/results)

---

### 3. BU Bench v1（100 题）

<p align="center">
  <img src="bu-bench-v1/chart.png" alt="BU Bench v1 业界对比" width="92%">
</p>

- **全部执行（`X/Y`）**：**92 / 100（92.00%）**（较 v1.5 `+7.00 pp`，不扣外因亦直接超越 `BrowserCode + Claude Opus 4.8 89.50%`）；**排除 6 题实证外因后可评价（`X/Z`）**：**92 / 94（97.87%）**（较 v1.5 `92.39%` 跃升 **`+5.48 pp`**，全集仅 2 题纯 Agent 失误，登顶对比榜单）。
- **速度跃升**：单题中位耗时从 v1.5 的 `6 分 15 秒` 压缩至 **4 分 32 秒（提速 `27.4%`）**，单题中位成本仅 **$0.0171**（约为 Claude 方案 `$5.81` 的 **1/340**）。
- **直达目录**：[`bu-bench-v1/run_summary.json`](bu-bench-v1/run_summary.json) · [`bu-bench-v1/results/`](bu-bench-v1/results)

---

### 4. BU Bench v2.1（200 题 · 20,000 加权总分）

<p align="center">
  <img src="bu-bench-v2.1/chart.png" alt="BU Bench v2.1 业界对比" width="92%">
</p>

- **全部执行（`X/Y`）**：**79.38%**（`15,875 / 20,000`，较 v1.5 暴涨 **`+10.43 pp` / `+2,084` 加权分**，Core55 暴涨 `+14.75 pp` 至 `77.64%`）；**已判 199 题均分**：**79.77%**（**63 题满分 100/100**，仅凭未扣外因的原始得分即大幅超越 `BrowserCode + Claude Opus 5.5 75.00%`、`Browser Use Cloud Native Agent 72.90%` 与 `Claude Sonnet 5.5 72.70%`）。
- **排除纯外因与 1 题不可判后可评价（`X/Z`，零非外因 `absent_scope` 宽扣）**：**84.52%**（`15,875 / 18,783`，外因扣减仅 `1,117` 权重、差值收窄至 `5.14 pp`），超越 `BrowserCode + GPT-6.1 Sol`（`81.30%`）稳居榜首，单题中位成本仅 **$0.0586**（约为 `$1.92` 的 **1/33**，较 v1.5 再降 `14.6%`），中位回合直降 **18.9%**（`95.0 → 77.0`）。
- **直达目录**：[`bu-bench-v2.1/run_summary.json`](bu-bench-v2.1/run_summary.json) · [`bu-bench-v2.1/results/`](bu-bench-v2.1/results)

---

### 5. OSWorld-Verified-75（75 题 Ubuntu 桌面与浏览器混合任务）

<p align="center">
  <img src="osworld-75/chart.png" alt="OSWorld-Verified-75 业界对比" width="92%">
</p>

- **全部执行（`X/Y`）**：**79.99%**（`59.9945 / 75`：**58 题满分** + **2 题高部分分**，全程 100% 使用未改动的官方原评分器）；其中浏览器与本地文件协同类 `browser_file` 跃升至 **88.89%（24/27，较 v1.5 `+7.41 pp`）**，`local_file` 保持 **91.64%（21.99/24）**。
- **排除 4 题外因/评估器缺陷后可评价（`X/Z`）**：**84.50%**（`59.9945 / 71`），单题中位耗时仅 **2 分 15 秒**（均值耗时较 v1.5 缩短 `30.2%`）。
- **直达目录**：[`osworld-75/run_summary.json`](osworld-75/run_summary.json) · [`osworld-75/results/`](osworld-75/results)

---

### 6. Odysseys V1（200 题超长程多站协作 · 1,225 项细则）

<p align="center">
  <img src="odysseys-v1/chart.png" alt="Odysseys V1 业界对比" width="92%">
</p>

- **全部执行（`X/Y`）**：**88.41%**（`1,083 / 1,225` 项细则通过，较 v1.5 提升 **`+5.31 pp` / `+65` 项细则**，仅 1 项上游网关内容风控拒判；**102 / 200 题（51.0%）**全部细则满分，**196 / 200 题 [98.0%]** 得分 ≥ 0.5；即便不扣外因亦直接超越 `BrowserCode + Claude Opus 4.7 87.40%`）。
- **排除 64 项单主因外部受阻细则与 1 项网关拒判后可评价（`X/Z`）**：**93.36%**（`1,083 / 1,160`，较 v1.5 提升 **`+2.63 pp`**，差值压至 `4.95 pp`）。
- **按难度拆解**：`easy` `85.62% / 95.97%`；`medium` `85.28% / 90.47%`；最难的 **`hard`（60 题 / 396 细则）高达 `94.70% / 95.18%`**。中位回合从 v1.5 的 `122.5` 大幅压降至 **89.0 回合（`-27.3%`）**，中位耗时缩短至 **19 分 33 秒（`-14.3%`）**，中位成本降至 **$0.0610（`-19.8%`）**。
- **直达目录**：[`odysseys-v1/run_summary.json`](odysseys-v1/run_summary.json) · [`odysseys-v1/results/`](odysseys-v1/results)

---

## 四、仓库结构与单题产物格式

每个基准目录下均包含对比图（`chart.png`）、逐题汇总索引（`run_summary.json`）以及按任务 ID 存放的 `results/<task_id>/` 目录：

- **`result.json`**：标准化机器可读结果（题目、最终回答、官方 Judge 裁决与完整推理、逐项 Rubric 评分、外因归因标记、回合数/耗时/Token 与成本）。
- **`trajectory.txt`**：精简可读的逐步执行轨迹（`[thinking]` 思考、`[tool: javascript]` 等原生 TS/JS 与 `await py()` 协处理调用代码、`[output]` 返回与最终结论），可直接在 GitHub 网页端流畅阅读。
- **`final.jpg`**：终态页面/桌面缩略图（全集共收录 **1,121 张** 清晰 JPEG 截图；磁盘受限复测环境未保留原图的任务如实标注 `has_final_screenshot: false`，绝不拿旧轮次截图冒充）。

---

## 五、脱敏与合规声明

在公开发布前，本仓库已通过全量自动化隐私与密钥扫描（2,780+ 文本/JSON 文件 **0 命中**），移除了所有 API Key、Token、内网 IP、评测出口 IP、内部网关域名及本地宿主绝对路径，同时 100% 完整保留题目、Agent 推理与操作轨迹、工具返回、终态截图及官方评分结果。
