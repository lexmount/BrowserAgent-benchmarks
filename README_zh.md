# Lexmount Browser Agent — 6 大权威基准公开评测结果与全量轨迹

[English](README.md) · [中文说明](README_zh.md)

本仓库完整公开 **Lexmount Browser Agent v1.5**（冻结提交 `c0488386`，底座模型 `deepseek-v4.1-flash`，`reasoning_effort=high`）在 **6 大公网与桌面浏览器权威基准（总计 1,387 题）** 上的逐题执行轨迹、官方 Judge 裁决、逐项细则得分与终态页面截图，供业界研究者、开发者与客户进行完全透明的独立复核与审计。

本仓库内所有 1,387 题的 `result.json`、`trajectory.txt`、`final.jpg` 与对外发布的公开评测报告、Webstone 榜单数值 **100% 逐题一致**；任何读者均可在克隆后运行 `python3 scripts/verify_scores.py`，在 1 秒内基于原始单题文件独立重算并核验全部 6 项基准得分。

<p align="center">
  <img src="assets/overview.png" alt="Lexmount Browser Agent v1.5 六大基准双口径总览" width="100%">
</p>

---

## 一、六大基准总成绩单（1,387 题）

由于公网浏览器基准直接运行在真实线上站点，部分零分来源于不可控的外部因素（如站点硬反爬 CAPTCHA / WAF HTTP 403、历史基准中已过期的 2025 日历日期、目标站点永久下线/改版，或上游裁判模型的内容审核拒判）。为兼顾严谨性与真实能力刻画，本仓库对所有基准统一采用 **双口径披露**：

- **全部执行题得分（All Executed）**：严格按全集分母计分，不做任何删题。
- **排除外部因素后可评价得分（Evaluable）**：剔除经逐题实证确认为外部阻断的题目/细则后的能力得分；每一条被标记为外部因素的记录均在对应 `result.json` 中明文附带 `evaluable: false`、`external_factor` 与事实依据，可供逐条核查。

| 基准名称 | 题量 | 全部执行题得分 | 排除外因后可评价得分 | 单题中位成本\* | 中位模型回合 | 中位单题耗时 | 汇总与逐题轨迹 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Online-Mind2Web** | 300 题 | **94.00%** (282/300) | **99.65%** (282/283) | $0.0161 | 41.5 回合 | 4 分 56 秒 | [`run_summary.json`](online-mind2web/run_summary.json) · [`results/`](online-mind2web/results) |
| **WebVoyager** | 512 题 | **94.34%** (483/512) | **97.77%** (483/494) | $0.0087 | 24.0 回合 | 2 分 25 秒 | [`run_summary.json`](webvoyager/run_summary.json) · [`results/`](webvoyager/results) |
| **BU Bench v1** | 100 题 | **85.00%** (85/100) | **92.39%** (85/92) | $0.0176 | 32.0 回合 | 6 分 15 秒 | [`run_summary.json`](bu-bench-v1/run_summary.json) · [`results/`](bu-bench-v1/results) |
| **BU Bench v2.1** | 200 题 | **68.95%** (13,791/20,000)\*\* | **83.32%** (13,791/16,551) | $0.0686 | 95.0 回合 | 14 分 08 秒 | [`run_summary.json`](bu-bench-v2.1/run_summary.json) · [`results/`](bu-bench-v2.1/results) |
| **OSWorld-Verified-75** | 75 题 | **82.66%** (61.99/75) | **89.85%** (61.99/69) | $0.0099 | 25.0 回合 | 2 分 40 秒 | [`run_summary.json`](osworld-75/run_summary.json) · [`results/`](osworld-75/results) |
| **Odysseys V1** | 200 题（1,225 细则） | **83.10%** (1,018/1,225) | **90.73%** (1,018/1,122) | $0.0761 | 122.5 回合 | 22 分 49 秒 | [`run_summary.json`](odysseys-v1/run_summary.json) · [`results/`](odysseys-v1/results) |

<sub>\* 成本按 DeepSeek V4.1 Flash 官方离峰标准单价（缓存命中 $0.003 / 1M，非缓存输入 $0.15 / 1M，输出 $0.60 / 1M）根据每题真实 Token 消耗计算，完整 Token 字段（`input_tokens`、`cached_tokens`、`output_tokens`）均保存在单题 `result.json` 中。</sub><br>
<sub>\*\* BU Bench v2.1 共 197 题完成官方判分（已判均分 **70.01%**，其中 56 题满分 100/100）；另有 3 题（`bu2-050`、`bu2-076`、`bu2-106`）触发上游裁判内容审核拒判，严格遵守不回退非标裁判原则计为不可判。</sub>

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

- **全部执行**：**282 / 300（94.00%）**；**排除 17 题外因后可评价**：**282 / 283（99.65%）**——全集仅 1 题纯 Agent 失误（`statista.com` 报告分类选择偏差）。
- **外部因素（17 题）**：14 题硬反爬/WAF 403/428/429、2 题目标站点/指数永久下线（`student.com` 英国房源 404、`cboe.com` BEPTEC 退役）、1 题地区隐私策略屏蔽（`healthline.com`）。
- **直达目录**：[`online-mind2web/run_summary.json`](online-mind2web/run_summary.json) · [`online-mind2web/results/`](online-mind2web/results)

---

### 2. WebVoyager（512 题 · 13 个公网网站）

<p align="center">
  <img src="webvoyager/chart.png" alt="WebVoyager 业界对比" width="92%">
</p>

- **全部执行**：**483 / 512（94.34%）**，多个站点拿下 **100% 满分**；**排除 18 题外因/过期日期后可评价**：**483 / 494（97.77%）**。
- **外部因素（18 题）**：6 题 2025 历史过期入住/出行日期、8 题 `booking.com` 反爬丢参降级（0 properties）、4 题硬 403/429/541 拦截。
- **直达目录**：[`webvoyager/run_summary.json`](webvoyager/run_summary.json) · [`webvoyager/results/`](webvoyager/results)

---

### 3. BU Bench v1（100 题）

<p align="center">
  <img src="bu-bench-v1/chart.png" alt="BU Bench v1 业界对比" width="92%">
</p>

- **全部执行**：**85 / 100（85.00%）**；**排除 8 题双端硬反爬后可评价**：**85 / 92（92.39%）**。
- **直达目录**：[`bu-bench-v1/run_summary.json`](bu-bench-v1/run_summary.json) · [`bu-bench-v1/results/`](bu-bench-v1/results)（100/100 完整轨迹 + 100/100 终态截图）

---

### 4. BU Bench v2.1（200 题 · 20,000 加权总分）

<p align="center">
  <img src="bu-bench-v2.1/chart.png" alt="BU Bench v2.1 业界对比" width="92%">
</p>

- **全部执行**：**68.95%**（13,791 / 20,000）；**已判 197 题均分**：**70.01%**（56 题满分 100/100）；**排除外因与 3 题不可判后可评价**：**83.32%**（13,791 / 16,551）。
- **成本优势**：单题中位成本仅 **$0.0686**，约为闭源旗舰方案（$1.92/题）的 **1/27**。
- **完全透明公开**：全部 200 题均包含完整题目、逐步执行轨迹、逐条加权 Rubric 评分明细与 200/200 终态截图。
- **直达目录**：[`bu-bench-v2.1/run_summary.json`](bu-bench-v2.1/run_summary.json) · [`bu-bench-v2.1/results/`](bu-bench-v2.1/results)

---

### 5. OSWorld-Verified-75（75 题 Ubuntu 桌面与浏览器混合任务）

<p align="center">
  <img src="osworld-75/chart.png" alt="OSWorld-Verified-75 业界对比" width="92%">
</p>

- **全部执行**：**82.66%**（`61.9945 / 75`：**60 题满分** + **2 题高部分分** `0.9988` / `0.9957`，全程 100% 使用未改动的官方原评分器）。
- **排除 6 题外因/评估器失效后可评价**：**89.85%**（`61.9945 / 69`）。
- **直达目录**：[`osworld-75/run_summary.json`](osworld-75/run_summary.json) · [`osworld-75/results/`](osworld-75/results)（75/75 完整轨迹 + 75/75 桌面终态截图）

---

### 6. Odysseys V1（200 题超长程多站协作 · 1,225 项细则）

<p align="center">
  <img src="odysseys-v1/chart.png" alt="Odysseys V1 业界对比" width="92%">
</p>

- **全部执行**：**83.10%**（`1,018 / 1,225` 项细则通过；**95 / 200 题**全部细则满分）；**排除 27 项拒判 + 76 项外因细则后可评价**：**90.73%**（`1,018 / 1,122`）。
- **按难度拆解**：`easy` 83.29% / 90.96%；`medium` 80.78% / 89.03%；最难的 `hard`（60 题）高达 **85.56% / 92.42%**。
- **直达目录**：[`odysseys-v1/run_summary.json`](odysseys-v1/run_summary.json) · [`odysseys-v1/results/`](odysseys-v1/results)（200/200 完整轨迹 + 200/200 终态截图）

---

## 四、仓库结构与单题产物格式

每个基准目录下均包含对比图（`chart.png`）、逐题汇总索引（`run_summary.json`）以及按任务 ID 存放的 `results/<task_id>/` 目录：

- **`result.json`**：标准化机器可读结果（题目、最终回答、官方 Judge 裁决与理由、逐项 Rubric 评分、外因归因标记、回合数/耗时/Token 与成本）。
- **`trajectory.txt`**：精简可读的逐步执行轨迹（`[thinking]` 思考、`[tool: python]` 等工具调用代码、`[output]` 截断返回与最终结论），可直接在 GitHub 网页端流畅阅读。
- **`final.jpg`**：终态页面/桌面缩略图（全集共收录 **1,224 张** 清晰 JPEG 截图；另有 163 题在磁盘受限环境复测时未保留原图，如实标注 `has_final_screenshot: false`，绝不拿旧轮次截图冒充）。

---

## 五、脱敏与合规声明

在公开发布前，本仓库已通过全量自动化隐私与密钥扫描（4,000+ 文件零命中），移除了所有 API Key、Token、内网 IP、内部网关域名及本地宿主绝对路径，同时 100% 完整保留题目、Agent 推理与操作轨迹、工具返回、终态截图及官方评分结果。
