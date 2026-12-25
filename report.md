# The 2026 Frontier AI Model Report

**Top 10 models, compared across reasoning, coding, multimodal capability, cost, and fit**

> **Snapshot:** 25 December 2026 · **Primary ranking:** Artificial Analysis Intelligence Index v5.1.1 (best reasoning setting per model) · **Currency:** USD, per million tokens unless stated otherwise.

---

## Executive summary

The 2026 frontier is a three-lab race. Anthropic, OpenAI, and Google account for all ten places in the top 10; every one is proprietary, every one accepts images, and every one offers a 1M-token context window. The differentiator is no longer raw scale. It is **how well a model turns intelligence into completed work** — agentic coding, computer use, long-horizon autonomy, multimodal perception, and cost per task.

1. **Claude Opus 5.6 is the new overall leader** at **65.2** on the Artificial Analysis Intelligence Index. It also posts the best independent coding scores in the group: **73.7%** on Terminal-Bench 4.1 and **50.9%** on FrontierCode-AA 2.0. At **$11.54** per AA task it is roughly **2.8× cheaper** than Claude Fable 5.2 for a higher composite score.
2. **Claude Fable 5.2 is the specialist, not the default.** It has the highest HLE-Diamond score in the top 10 (**80.2%**) and the strongest computer-use result (**89.3%** on OSWorld 2.1), but costs **$32.67** per AA task. It is built for the hardest open-ended technical work, not routine coding.
3. **GPT-6.3 Astra is the multimodal and long-horizon agent standout.** It adds native audio and video understanding, scores **88.5%** on MMMU-Pro and **1360 Elo** on AA-3D, and introduces a **persistent mode** that can work independently for hours or more than a day. The trade-off is speed: **47 tokens/s**, the slowest of the top 10.
4. **Google wins the cost-performance portfolio.** Gemini 4 Neon delivers **59.4** at **$7.54** per task; Gemini Helium delivers **55.3** at **$3.80** per task and **230 tokens/s**. Carbon is the long-horizon and cyber specialist; Hydrogen is the cheap, fast worker.
5. **Coding leadership depends on the harness as much as the model.** On AA's Coding Agent Index, two orchestrated systems edge out every single-model setup: **Perplexity CLI (Gemini 4 Carbon + Claude Opus 5.5 critic)** at **60.2** and **GitHub Copilot Fusion** at **60.1**. The best single-model run is **Claude Code with Opus 5.6 at 59.8**.
6. **Multimodal is four different skills, not one score.** GPT-6.3 Astra and Gemini 4 Carbon lead academic visual reasoning (MMMU-Pro **88.5–89.2%**); Claude Fable 5.2 leads desktop/computer use (OSWorld **89.3%**); Claude Opus 5.6 leads hardware CAD (BenchCAD **91.4**); Gemini 4 Neon leads long-video and agentic visual knowledge work (LVBench **89.0%**, MKA **56.5%**).
7. **Open weights are close on specific tasks, but not on the overall frontier.** The best open-weight model, **Kimi K3.1 Pro**, scores **43.2**, about **3.9 points** behind the top-10 cutoff. It is much closer on agentic coding: **69.2%** on Terminal-Bench 4.1, versus **73.7%** for Opus 5.6. DeepSeek V4.1 Flash 1214 is the price disruptor at **$0.30/$1.20** per million tokens.
8. **“Best” depends on the job.** Choose Opus 5.6 for hard coding and visual/3D work; Fable 5.2 for open-ended R&D and multi-day agent programs; GPT-6.3 Astra for audio/video and persistent engineering; Gemini 4 Neon or Helium for production value at scale; Sonnet 5.6 for high-volume coding and design QA; GPT-6.1 Terra for cheap desktop automation.

---

## 1. How we ranked

The primary ranking is the **Artificial Analysis Intelligence Index v5.1.1**, an independent composite of nine evaluations spanning knowledge work, agentic coding, scientific research, reasoning, and professional deliverables: AA-Briefcase, AutomationBench-AA, Terminal-Bench 4.1, FrontierCode-AA 2.0, Omniscience, GDP.pdf, HLE-Diamond, FrontierPhysics, and Terminal-Bench-Science 0.1.[^aa]

We took each model at its **best reasoning setting**, then deduplicated model families. Batch variants, custom-tool variants, “persistent” variants, and fused multi-model systems are excluded from the top 10. Ties within 0.1 points are treated as statistical ties.

Three cautions:

- **A single index is a lens, not a verdict.** It rewards a particular mix of coding, knowledge work, science, and reasoning. A model can be the best choice for your workload and rank lower here.
- **Coding numbers are harness-dependent.** Vendor-reported FrontierCode scores are often several points above independent AA runs because of effort settings, tool access, and grading. We use AA's numbers for cross-model comparison and label vendor figures when they add unique evidence.
- **Multimodal evidence is incomplete.** AA has MMMU-Pro results for only three of the top 10. For the rest we use vendor-reported OSWorld, Chartography, LVBench, MKA, Video-MME, and BenchCAD results, and we label them as such. AA-3D measures the ability to *build* interactive 3D scenes, not to *understand* 3D input.

**Cost per task** is AA's Intelligence Index cost per task, which captures token efficiency and caching as well as list price. It is a better buying signal than dollars per million tokens alone.

---

## 2. The top 10 at a glance

| # | Model | Lab | Released | AA II | Context | Inputs | $/M in | $/M out | Cost/task | Speed |
|---:|---|---|---|---:|---:|---|---:|---:|---:|---:|
| 1 | **Claude Opus 5.6** | Anthropic | 21 Dec 2026 | **65.2** | 1M | T, I | $4 | $20 | $11.54 | 126 t/s |
| 2 | **Claude Fable 5.2** | Anthropic | 9 Nov 2026 | **61.9** | 1M | T, I | $8 | $40 | $32.67 | 108 t/s |
| 3 | **GPT-6.3 Astra** | OpenAI | 11 Dec 2026 | **61.5** | 1M | T, I, A, V | $8 | $40 | $8.71 | 47 t/s |
| 4 | **Gemini 4 Neon** | Google | 18 Nov 2026 | **59.4** | 1M | T, I, A, V | $3 | $15 | $7.54 | 127 t/s |
| 5 | **Claude Sonnet 5.6** | Anthropic | 21 Dec 2026 | **59.3** | 1M | T, I | $2 | $10 | $7.96 | 169 t/s |
| 6 | **Gemini 4 Carbon** | Google | 28 Oct 2026 | **55.3** | 1M | T, I, A, V | $4 | $20 | $8.75 | 78 t/s |
| 7 | **Gemini Helium** | Google | 18 Dec 2026 | **55.3** | 1M | T, I, A, V | $1.50 | $7.50 | $3.80 | 230 t/s |
| 8 | **GPT-6.2 Sol** | OpenAI | 17 Nov 2026 | **53.8** | 1M | T, I | $2 | $10 | $1.14 | 65 t/s |
| 9 | **Gemini 4 Hydrogen** | Google | 12 Nov 2026 | **50.9** | 1M | T, I, A, V | $1.50 | $7.50 | $3.74 | 206 t/s |
| 10 | **GPT-6.1 Terra** | OpenAI | 26 Oct 2026 | **47.1** | 1M | T, I | $1 | $5 | $1.08 | 64 t/s |

*T = text, I = image, A = audio, V = video. Carbon is shown at its regular $4/$20 price; an introductory $2/$10 applied at launch. Speed is AA's measured output speed and will vary by provider and load. Carbon and Helium are separated by 0.004 index points — a statistical tie.*

**What stands out:**

- **All ten are 1M-context, image-capable, proprietary models.** Five also accept audio and video natively.
- **Four of the ten shipped in December 2026**, including the new #1 and #5 in the final ten days of the year.
- **The average top-10 score is 57.0**, and the average AA cost per task is **$8.69**. The median is lower: four models cost under $4 per task.
- **The top-10 cutoff is 47.1.** The best open-weight model, Kimi K3.1 Pro, is 3.9 points below that cutoff — but only 4.5 points behind Opus 5.6 on Terminal-Bench 4.1.

---

## 3. What the data says

### 3.1 The frontier is a three-lab race — and the gap between #1 and #10 is 18 points

Anthropic holds three places, OpenAI three, Google four. The top five are separated by only **5.9 points**, but the distance from #1 to #10 is **18.2 points**. That is a meaningful capability gap, not noise: the bottom half of the top 10 is composed of cost-optimized models that trade ceiling for speed and price.

There is also a clear **portfolio strategy** at each lab:

- **Anthropic** sells a ladder: Sonnet for volume, Opus for hard work, Fable for the hardest open-ended technical work, and Mythos for vetted cyber and life-science organizations.
- **OpenAI** sells a ladder: Terra for computer use and high-volume visual work, Sol for everyday coding and agents, Astra for frontier reasoning and long-running engineering.
- **Google** sells a matrix: Carbon for long-horizon and cyber, Neon for balanced frontier work, Hydrogen for fast execution, Helium for high-volume and parallel subagents.

The practical consequence: **do not default to the most expensive model**. The best model for 80% of work is often #5 or #7, not #1.

### 3.2 Claude Opus 5.6 is the new default; Fable 5.2 is the specialist

Opus 5.6 is the first model in the 2026 cycle to combine **top-tier overall intelligence, top-tier agentic coding, strong visual/spatial reasoning, and a mid-frontier price**. It leads Terminal-Bench 4.1 (73.7%) and FrontierCode-AA 2.0 (50.9%), and posts the best hardware-CAD score in the group (BenchCAD 2.1 **91.4**, vendor) alongside an AA-3D score of **1245.8**. Its AA cost per task is **$11.54** — not cheap, but 2.8× cheaper than Fable 5.2.

Fable 5.2 is **not** a replacement for Opus 5.6. It is a separate, higher tier that shares an underlying model with the restricted Mythos 5.2. It wins on the hardest reasoning and long-horizon work: **80.2%** on HLE-Diamond, **89.3%** on OSWorld 2.1, **73.4%** on Chartography, and **1785 Elo** on AA-Briefcase. It can coordinate **1,000+ subagents for eight days** and formalized Fermat's Last Theorem in **30 hours**. But at **$32.67** per AA task, it is a scalpel, not a daily driver.

### 3.3 GPT-6.3 Astra bets on time and senses

GPT-6.3 Astra's differentiators are **native audio/video perception** and **persistent mode**:

- It processes sound directly as tokens, picks up tone and background audio, and encodes video frames jointly rather than extracting stills.
- In persistent mode, it can work independently for hours or more than a day. On OpenAI's internal open-math benchmark it scored **78.5%** with up to 24 hours per problem, versus **67.3%** at max effort; on KernelGen it scored **76.5%** versus **60.8%**.
- It is the top model on AA-3D (**1360 Elo**) and scores **88.5%** on MMMU-Pro.

The cost is latency. At **47 tokens/s**, Astra is the slowest model in the top 10 — slower than a human reading pace. It is built for tasks where **waiting is cheaper than being wrong**, not for chat.

### 3.4 Google's four-model portfolio wins on cost-performance

Google's advantage is not that any single model beats Opus 5.6. It is that **the Gemini 4 family covers more of the price-performance frontier**:

- **Neon**: 59.4 at $7.54/task — the best “frontier enough” value in the top five.
- **Helium**: 55.3 at $3.80/task and 230 t/s — the best high-volume worker.
- **Hydrogen**: 50.9 at $3.74/task and 206 t/s — the cheap fast execution tier.
- **Carbon**: 55.3 at $8.75/task — the long-horizon, cyber, and deep-research specialist.

Google also reports that **Neon cuts cost per task 32% versus Carbon** at default high effort, and that **Helium uses 40%+ fewer output tokens than Hydrogen** at its default setting. Those token-efficiency gains matter more than list price for agentic workloads that burn millions of input tokens.

### 3.5 Coding: the harness is now part of the model

On AA's **Coding Agent Index**, which measures the full agent harness on FrontierCode 2.0, SWE-Atlas-QnA, and Terminal-Bench 4.1:

| Rank | Agent + model | Index |
|---:|---|---:|
| 1 | Perplexity CLI — Gemini 4 Carbon (high) + Claude Opus 5.5 critic (max) | **60.2** |
| 2 | GitHub Copilot — Copilot Fusion (max) | **60.1** |
| 3 | Claude Code — Claude Opus 5.6 (Xhigh) | **59.8** |
| 4 | Claude Code — Claude Opus 5.6 (High) | **58.7** |
| 5 | Claude Code — Claude Fable 5.2 (Xhigh) | **58.5** |

The top two systems are **not single models**. They route, critique, and fuse outputs. The best single-model setup is Claude Code with Opus 5.6, just 0.5 points behind the best fusion system. For teams building coding agents, this is the most important finding in the report: **orchestration can close a model gap, and a better harness can beat a better model**.

On model-only coding metrics, Opus 5.6 leads both dimensions: **73.7%** on Terminal-Bench 4.1 and **50.9%** on FrontierCode 2.0. Claude Sonnet 5.6 is surprisingly close on FrontierCode (48.9%) at one-fifth the output price, while GPT-6.3 Astra is stronger on Terminal-Bench (66.2%) than FrontierCode (48.4%). That pattern — high command-line competence but lower “would a maintainer merge this?” quality — is a useful signal for teams doing repo-level work.

### 3.6 Multimodal: four different skills

There is no single multimodal leader. The top 10 split into four profiles:

| Capability | Leader | Evidence |
|---|---|---|
| Academic visual reasoning | Gemini 4 Carbon / GPT-6.3 Astra | MMMU-Pro **89.2%** (Carbon, Medium) / **88.5%** (Astra, Max) |
| Desktop and computer use | Claude Fable 5.2 | OSWorld 2.1 **89.3%** |
| Hardware / CAD / 3D generation | Claude Opus 5.6 / GPT-6.3 Astra | BenchCAD 2.1 **91.4** (Opus) / AA-3D **1360** (Astra) |
| Long video and visual knowledge work | Gemini 4 Neon | LVBench **89.0%**, MKA **56.5%**, Chartography **73.5%** |

Two caveats are important. First, **MMMU-Pro is missing for most Claude and Gemini models** in AA's public data; the 89.2% and 88.5% figures should not be read as “Claude is worse at vision.” Claude's strength shows up on OSWorld, Chartography, BenchCAD, and AA-3D instead. Second, **AA-3D is a generation benchmark**, not a perception benchmark. It measures whether a model can build an interactive three.js scene from a brief; it is not a test of understanding a photograph.

### 3.7 The open-weight gap is narrowing — but not closed

The best open-weight model, **Kimi K3.1 Pro**, scores **43.2** — 3.9 points below the top-10 cutoff. That is a large gap in composite capability, but a much smaller one in specific jobs:

- **Terminal-Bench 4.1:** Kimi K3.1 Pro **69.2%** vs. Opus 5.6 **73.7%** — a 4.5-point gap.
- **MMMU-Pro:** Kimi K3.1 Pro **83.9%** vs. Carbon **89.2%** and Astra **88.5%**.
- **Price:** Kimi K3.1 Pro is **$2/$10**; DeepSeek V4.1 Flash 1214 is **$0.30/$1.20** and GLM-5.4 is **$1.40/$4.40**.

For sovereign AI, on-prem deployment, fine-tuning, and price-sensitive high-volume work, open weights are now a credible choice. For the absolute frontier — especially long-horizon autonomy, computer use, and the hardest coding — the proprietary top 10 still lead.

---

## 4. Model-by-model profiles

### 1. Claude Opus 5.6 — Anthropic

**Thesis:** The best all-round model in the world as of late December 2026, and the new default for hard knowledge work.

**Technical characteristics:** 1M-token context; text and image input; multiple effort levels; computer use; Claude 3D Builds; fast mode at $8/$40 with up to 2.5× speed. Anthropic delayed the broad release to strengthen biological and cybersecurity safeguards, which can redirect high-risk requests to earlier models. Proprietary architecture; no parameter count disclosed.

**Coding and multimodal:** AA Terminal-Bench 4.1 **73.7%**, FrontierCode 2.0 **50.9%**, HLE-Diamond **75.9%**. Vendor-reported BenchCAD 2.1 **91.4**, RoboDojo Sim **82.2**, AA-3D **1245.8**. Strong at dense charts, front-end work, simulations, and 3D model generation.

**Best fit:** Repo-wide refactors, hard debugging, coding agents, front-end and 3D/CAD work, finance and legal analysis, computer-use tasks where quality matters more than cost.

**Watch-outs:** Max effort is token-heavy; safety classifiers can redirect legitimate bio/cyber/AI-research requests; $11.54 per AA task is mid-range, not cheap.

---

### 2. Claude Fable 5.2 — Anthropic

**Thesis:** The “hardest problems” model — the highest ceiling for open-ended technical work, at the highest price.

**Technical characteristics:** 1M-token context; text and image input; multiple effort levels; fast mode at $16/$80 with up to 2.5× speed. Shares an underlying model with Mythos 5.2, which is restricted to vetted cyber and life-science organizations. Designed for long-horizon agent orchestration: Anthropic demonstrated **1,000+ subagents working eight days** to produce a bootable OS prototype, and a **30-hour formalization of Fermat's Last Theorem**.

**Coding and multimodal:** AA HLE-Diamond **80.2%** (highest in the top 10); AA-3D **1208.4**. Vendor-reported OSWorld 2.1 **89.3%**, Chartography **73.4%**, AA-Briefcase **1785 Elo**, FrontierCode **49.1%** (Xhigh), Terminal-Bench-Science **74.6%**. Strong in robotics (RoboDojo **64.9%**).

**Best fit:** Open-ended R&D, multi-day multi-agent programs, science and mathematics, security audits, robotics, and problems where a 3× cost premium is justified by a higher success ceiling.

**Watch-outs:** **$32.67** per AA task — 2.8× Opus 5.6; overkill for routine coding; slower than Opus (108 t/s); safety restrictions apply.

---

### 3. GPT-6.3 Astra — OpenAI

**Thesis:** The first OpenAI model that hears and sees motion natively — and the first with a mode built to work for a day.

**Technical characteristics:** 1M-token context; text, image, audio, and video input; native audio tokens and joint video-frame encoding; persistent mode in Codex and the Responses API; 25% faster serving than GPT-6.2 Astra; $8/$40 with $0.40 cached input. Proprietary architecture.

**Coding and multimodal:** AA Terminal-Bench 4.1 **66.2%**, FrontierCode **48.4%**, MMMU-Pro **88.5%**, AA-3D **1360.3** (top score). Vendor-reported Vals Code Migration **89.6%**, Terminal-Bench 4.1 **67.3%**, Terminal-Bench-Science **78.9%**. Persistent mode: **78.5%** on open math problems vs. 67.3% at max effort; **76.5%** on KernelGen vs. 60.8%.

**Best fit:** Long-running engineering (hours to >24 hours), audio/video-native analysis, visual design, hardware/PCB and 3D engineering, creative video workflows, and tasks where a 24-hour agent loop is acceptable.

**Watch-outs:** **47 t/s** — slowest in the top 10; persistent runs need supervision and budget caps; $8.71 per AA task; lower FrontierCode than Opus 5.6.

---

### 4. Gemini 4 Neon — Google

**Thesis:** The best “frontier enough” model for production — strong coding and cyber at a mid-tier price.

**Technical characteristics:** 1M-token context; text, image, audio, and video input; four thinking levels (low, medium, high, xhigh); $3/$15 with $0.15 cached input; 127 t/s. Designed for long-running agent workflows, context compaction, parallel Hydrogen subagents, and cyber defense. Proprietary.

**Coding and multimodal:** AA Terminal-Bench 4.1 **65.2%**, FrontierCode **44.4%**, HLE-Diamond **71.3%**, AA-3D **1219.1**. Vendor-reported LVBench **89.0%**, MKA **56.5%**, Chartography **73.5%**, CursorBench **65.4%**, SEC-bench Pro **90.5%**. Google reported #1 on AA's Coding Agent Index at launch (**58.6**); the live index now shows **55.3** after methodology updates.

**Best fit:** Production coding agents, cyber defense, enterprise analytics, scientific workflows, and any workload that needs frontier-level reasoning at a lower cost per task than Opus 5.6 or Fable 5.2.

**Watch-outs:** No independent MMMU-Pro entry; much of the multimodal evidence is vendor-reported; availability is strongest inside Google Cloud/AI Studio/Antigravity.

---

### 5. Claude Sonnet 5.6 — Anthropic

**Thesis:** The best price-performance model in the top five — and the new default for Claude's free tier.

**Technical characteristics:** 1M-token context; text and image input; multiple effort levels; $2/$10; 169 t/s. Strong visual design and document understanding; Anthropic reports it fixed **34% more design bugs** than Sonnet 5.5 and got **1,048 of 1,048** slide edits correct in an internal test.

**Coding and multimodal:** AA Terminal-Bench 4.1 **62.6%**, FrontierCode **48.9%**, HLE-Diamond **65.7%**, AA-3D **1259.2**. Vendor-reported BenchCAD **82.0**, OSWorld-style design QA, and document-audit accuracy of **94%** on 540 pages (vs. 65% for Sonnet 5.5).

**Best fit:** High-volume coding, UI/design QA, document audits, customer-facing assistants, and “Sonnet at medium effort” as a daily driver for teams that do not need Opus-level reasoning.

**Watch-outs:** Less headroom on the hardest tasks; max effort can erase its price advantage; no native audio/video.

---

### 6. Gemini 4 Carbon — Google

**Thesis:** The long-horizon and cybersecurity specialist of the Gemini 4 family.

**Technical characteristics:** 1M-token context; text, image, audio, and video input; three thinking levels; regular price $4/$20 (introductory $2/$10 at launch); 78 t/s. Built for sustained agentic workflows that can run for days, with strong prompt-injection resistance (Google reports **0.0%** attack success on Gray Swan's IPI benchmark).

**Coding and multimodal:** AA Terminal-Bench 4.1 **66.7%**, FrontierCode **40.6%**, HLE-Diamond **69.1%**, MMMU-Pro **89.2%** (Medium), AA-3D **1174.2**. Vendor-reported OSWorld 2.1 **81.5%**, Chartography **72.5%**, Blueprint-Bench 2 **58.6%**, SEC-bench Pro **88.2%**, ExploitGym **54.8%**, CWE-bench **71.0%**.

**Best fit:** Long-horizon cyber defense, vulnerability research and patching, deep research, CAD/blueprint interpretation, and visual document work where a 3D or security dimension matters.

**Watch-outs:** Regular price doubles after the intro; 78 t/s; MMMU-Pro peak is at Medium effort, not High; no audio/video-native reasoning claims as strong as Neon/Astra.

---

### 7. Gemini Helium — Google

**Thesis:** The high-volume workhorse — near-frontier intelligence at the lowest cost per task in the top 10.

**Technical characteristics:** 1M-token context; text, image, audio, and video input; five thinking levels (minimal, low, medium, high, xhigh); $1.50/$7.50; **230 t/s** — the fastest model in the top 10. Google says it uses **40%+ fewer output tokens** than Hydrogen at default setting and cuts live coding costs 20–30% at medium effort. It drops the “4” from the name and becomes the default model for Gemini's agent.

**Coding and multimodal:** AA Terminal-Bench 4.1 **62.1%**, FrontierCode **40.2%**, HLE-Diamond **64.7%**, AA-3D not scored. Vendor-reported MKA **53.8%**, Video-MME-v2 **64.6%**, AutomationBench **52.0%**, SWE-sweep **9.1%** (mini-SWE) / **18.9%** (Antigravity).

**Best fit:** High-volume and parallel subagents, live coding iteration, workflow automation, latency-sensitive production, and as the worker tier under a stronger orchestrator such as Neon.

**Watch-outs:** Lower ceiling than frontier models; no AA-3D score; not the right choice for the hardest reasoning or long-horizon autonomous work.

---

### 8. GPT-6.2 Sol — OpenAI

**Thesis:** OpenAI's cost-efficient everyday model — the best dollar-per-task value in the top 10.

**Technical characteristics:** 1M-token context; text and image input; five reasoning levels; $2/$10 with $0.10 cached input; 65 t/s. Positioned for multi-step agent workflows, code writing, and everyday knowledge work; supports Ultrafast mode on higher Pro tiers. Proprietary.

**Coding and multimodal:** AA Terminal-Bench 4.1 **60.1%**, FrontierCode **44.4%**, HLE-Diamond **64.0%**, AA-3D **1281.4** (second-best in the top 10). Vendor-reported FrontierCode within **0.5 points** of GPT-6.2 Astra at about one-fifth the cost; strong visual reasoning and computer use for 3D/browser experiences.

**Best fit:** Everyday coding and agent workflows in the OpenAI/Codex stack, high-volume API workloads, and teams that want strong visual/3D front-end output at a low cost per task.

**Watch-outs:** No audio/video input; lower ceiling than Astra; 65 t/s; not for the hardest research or long-horizon tasks.

---

### 9. Gemini 4 Hydrogen — Google

**Thesis:** The cheap, fast execution tier — built to be a subagent, not the orchestrator.

**Technical characteristics:** 1M-token context; text, image, audio, and video input; four thinking levels; $1.50/$7.50; 206 t/s. Google says it is **2.5× faster** than Gemini 3.8 Flash at high setting, cuts fabricated claims by 5×, and supports the Orchestrator that dynamically switches between Carbon and Hydrogen in the same session.

**Coding and multimodal:** AA Terminal-Bench 4.1 **56.1%**, FrontierCode **39.0%**, HLE-Diamond **58.8%**, AA-3D **1119.1**. Vendor-reported OSWorld 2.1 **77.6%**, Chartography **66.6%**, MKA **53.4%**, Video-MME-v2 **64.1%**.

**Best fit:** High-throughput everyday coding, Search and Gemini app tasks, computer-use workers, and parallel subagents under Carbon or Neon.

**Watch-outs:** Not for the hardest coding or reasoning; 56% on Terminal-Bench 4.1; lower ceiling than Helium and Neon.

---

### 10. GPT-6.1 Terra — OpenAI

**Thesis:** The computer-use specialist — cheap, fast, and built for repetitive visual/desktop work.

**Technical characteristics:** 1M-token context; text and image input; five reasoning levels; $1/$5 with $0.05 cached input; 64 t/s. OpenAI says it is **50% cheaper** than GPT-5.6 Terra and GPT-6.1 Sol, over **3× faster** than GPT-6 Astra and GPT-6.1 Sol, and designed for high-volume computer use, forms, invoices, technical drawings, and video editing. Proprietary.

**Coding and multimodal:** AA Terminal-Bench 4.1 **56.6%**, FrontierCode **42.1%**, HLE-Diamond **47.3%**, MMMU-Pro **84.7%**. Vendor-reported computer-use gains on Agents' Last Exam and OSWorld 2.1; MMMU-Pro beats GPT-5.6 Terra at every reasoning setting and approaches GPT-6 Astra at much lower cost.

**Best fit:** Desktop automation, invoice and form processing, OCR and technical-drawing interpretation, video editing, and high-volume computer-use agents where cost per action matters.

**Watch-outs:** Text and image only; not a frontier reasoning model; 47.3% HLE-Diamond; 64 t/s.

---

## 5. Decision guide

| If the job is… | Pick | Why | Alternative |
|---|---|---|---|
| Hard agentic coding, repo-wide refactors | **Claude Opus 5.6** | Best TB 4.1 (73.7%) and FrontierCode (50.9%); best single-model coding agent | Claude Sonnet 5.6 for 80% of the quality at 40% of the output price |
| Open-ended R&D, science, multi-day agent programs | **Claude Fable 5.2** | Highest HLE-Diamond (80.2%), OSWorld (89.3%), 1,000-subagent orchestration | Opus 5.6 if the task is hard but not open-ended |
| Audio/video analysis or >12-hour autonomous engineering | **GPT-6.3 Astra** | Native audio/video; persistent mode; top AA-3D (1360) | Gemini 4 Neon for long-video benchmarks and lower cost |
| Production coding at frontier quality per dollar | **Gemini 4 Neon** | 59.4 at $7.54/task; strong cyber and enterprise stack | Claude Sonnet 5.6 if you need Claude-style design QA |
| High-volume coding, design QA, document audits | **Claude Sonnet 5.6** | 59.3 at $7.96/task; 169 t/s; strong visual design | Gemini Helium for higher throughput |
| High-volume / parallel subagents | **Gemini Helium** | 55.3 at $3.80/task; 230 t/s; 40% fewer output tokens | Gemini 4 Hydrogen for even cheaper execution |
| Everyday OpenAI coding and agents | **GPT-6.2 Sol** | $1.14/task; 53.8; strong visual/3D front-end | GPT-6.1 Terra for computer use |
| Desktop automation, invoices, forms, OCR | **GPT-6.1 Terra** | $1.08/task; built for computer use; MMMU-Pro 84.7 | Claude Opus 5.6 for high-stakes computer use |
| Long-horizon cyber, vulnerability research | **Gemini 4 Carbon** | 0.0% prompt-injection success; 88.2% SEC-bench Pro; 71.0% CWE-bench | Claude Fable 5.2 / Mythos 5.2 for vetted security teams |
| Open weights, on-prem, fine-tuning | **Kimi K3.1 Pro** | Best open-weight overall (43.2); 69.2% TB 4.1; 1M context | DeepSeek V4.1 Flash 1214 for lowest cost; GLM-5.4 for multimodal |

---

## 6. Open-weight and global challengers

### 6.1 Open-weight leaders

| Model | Lab | AA II | Architecture / size | Context | $/M in–out | TB 4.1 | MMMU-Pro |
|---|---|---:|---|---:|---:|---:|---:|
| **Kimi K3.1 Pro** | Kimi (Moonshot AI) | **43.2** | ~2.8T params; open weights | 1M | $2 / $10 | **69.2%** | 83.9% |
| **Ling 3.3 Flash** | InclusionAI (Ant Group) | **41.1** | Open weights | 1M | n/a | 61.1% | n/a |
| **DeepSeek V4.1 Flash 1214** | DeepSeek | **39.6** | 552B total / ~8B active + Engram memory; MIT | 1M | $0.30 / $1.20 | 55.6% | n/a |
| **GLM-5.4** | Z.ai (Zhipu AI) | **37.2** | 754B total / ~32B active; Loop Transformer; open weights | 1M | $1.40 / $4.40 | 46.5% | 79.4% |
| **Mistral 5 Flash** | Mistral AI | **36.7** | Open weights | 1M | $0.21 / $0.60 | 44.4% | 81.7% |

Kimi K3.1 Pro is the clear open-weight leader. Its 69.2% Terminal-Bench 4.1 score is within 4.5 points of Opus 5.6 and ahead of GPT-6.1 Terra and Gemini 4 Hydrogen. DeepSeek V4.1 Flash 1214 is the price leader; GLM-5.4 is the most architecturally distinctive (Loop Transformer) and natively multimodal; Mistral 5 Flash is the best European open option.

### 6.2 Global snapshot

| Region / lab | Best 2026 model | AA II | Note |
|---|---|---:|---|
| US — Anthropic | Claude Opus 5.6 | **65.2** | Overall leader; three of the top 10 |
| US — OpenAI | GPT-6.3 Astra | **61.5** | Multimodal + persistent-mode leader |
| US — Google | Gemini 4 Neon | **59.4** | Best frontier value; four of the top 10 |
| US — Meta | Muse Wonder Full | 46.5 | Just outside the top 10 |
| China — Kimi | Kimi K3.2 Flash | 43.7 | Best Chinese model overall; proprietary |
| China — open weights | Kimi K3.1 Pro | 43.2 | Best open-weight model globally |
| China — DeepSeek | DeepSeek V4.1 Flash 1214 | 39.6 | Price disruptor; MIT licence |
| Europe — Mistral | Mistral 5 Flash | 36.7 | Best European open-weight option |
| xAI | Grok 4.7 | 34.4 | 500K context; lags the frontier on AA II |

The **US–China gap on the composite index is about 4 points at the open-weight frontier and 21 points at the absolute frontier**. On coding-specific tasks, the gap is much narrower. That is the central strategic fact of 2026: **the US leads on general capability and long-horizon autonomy; China leads on open-weight price-performance and deployment flexibility.**

---

## 7. Limitations and what would change the ranking

1. **Benchmark version churn.** AA's index moved from v5.0 to v5.1.1 during December; several scores shifted by 1–3 points. Treat rank differences under 2 points as fragile.
2. **Vendor vs. independent gaps.** Anthropic reports Opus 5.6 FrontierCode at 57.6% (Xhigh); AA's independent run shows 50.9%. The ranking is broadly stable, but absolute numbers are not interchangeable.
3. **Missing multimodal data.** MMMU-Pro is absent for Opus 5.6, Sonnet 5.6, Fable 5.2, Neon, Helium, Hydrogen, and Sol. A model that looks weak on this table may be strong on OSWorld, Chartography, or AA-3D.
4. **Cost volatility.** Prices change quickly: Carbon's $2/$10 intro price, DeepSeek's peak/off-peak rates, and Anthropic's fast modes all alter the cost calculus. Re-check before committing.
5. **Deprecation.** GPT-6.2 Astra was a top-three model at launch but is no longer scored on AA's main board after GPT-6.3 Astra replaced it 24 days later. Model lifetimes can be shorter than procurement cycles.
6. **Restricted models.** Gemini Titanium (cyber), Claude Mythos 5.2 (vetted cyber/life sciences), and OpenAI's cyber variants are not in the public ranking. They could change the picture for specialized security work.
7. **Agent harnesses.** A model's effective capability depends heavily on the harness. A team with a strong orchestrator can outperform a team with a stronger raw model but a weaker agent loop.

**What to watch next:** Gemini Titanium's public benchmarks; a GPT-6.3 successor or GPT-6.4; Claude Opus 5.6 adoption in coding agents; open-weight 3T-class models (Kimi, DeepSeek, GLM) closing the agentic gap; and price cuts from all three US labs as inference efficiency improves.

---

## 8. Sources

[^aa]: Artificial Analysis, *LLM Leaderboard* (Intelligence Index v5.1.1), accessed 25 Dec 2026. https://artificialanalysis.ai/leaderboards/models

[aa]: https://artificialanalysis.ai/leaderboards/models
[ca]: https://artificialanalysis.ai/agents/coding-agents
[mmmu]: https://artificialanalysis.ai/evaluations/mmmu-pro
[aa3d]: https://artificialanalysis.ai/evaluations/aa-3d
[opus]: https://www.anthropic.com/news/claude-opus-5-6
[fable]: https://www.anthropic.com/claude-fable-and-mythos-5-2
[astra]: https://openai.com/index/introducing-gpt-6-3-astra
[gpt62]: https://openai.com/index/introducing-gpt-6-2-astra-sol/
[terra]: https://openai.com/index/introducing-gpt-6-1-terra
[neon]: https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/
[carbon]: https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/
[hydrogen]: https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/
[helium]: https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/
[gemini]: https://deepmind.google/models/gemini/
[deepseek]: https://deepseek.ai/deepseek-v4
[glm]: https://www.huxiu.com/article/4916913.html
[kimi]: https://platform.moonshot.cn/

1. **Artificial Analysis** — LLM Leaderboard, Coding Agent Index, MMMU-Pro, AA-3D. [Leaderboard][aa] · [Coding agents][ca] · [MMMU-Pro][mmmu] · [AA-3D][aa3d]
2. **Anthropic** — *Introducing Claude Opus 5.6 and Claude Sonnet 5.6*, 21 Dec 2026. [Link][opus]
3. **Anthropic** — *Introducing Claude Fable 5.2 and Claude Mythos 5.2*, 9 Nov 2026. [Link][fable]
4. **OpenAI** — *Introducing GPT-6.3 Astra*, 11 Dec 2026. [Link][astra]
5. **OpenAI** — *Introducing GPT-6.2 Astra and Sol*, 17 Nov 2026. [Link][gpt62]
6. **OpenAI** — *Introducing GPT-6.1 Terra*, 26 Oct 2026. [Link][terra]
7. **Google** — *Introducing Gemini 4 Neon*, 18 Nov 2026. [Link][neon]
8. **Google** — *Introducing Gemini 4 Carbon*, 28 Oct 2026. [Link][carbon]
9. **Google** — *Introducing Gemini 4 Hydrogen for Agentic Workflows*, 12 Nov 2026. [Link][hydrogen]
10. **Google** — *Gemini Helium: fast AI for high-volume workloads*, 18 Dec 2026. [Link][helium]
11. **Google DeepMind** — *Gemini models* performance tables. [Link][gemini]
12. **DeepSeek** — *DeepSeek V4 explained: V4-Pro, V4-Flash and V4.1*. [Link][deepseek]
13. **Kimi / Moonshot AI** — API platform and Kimi K3.1 Pro model information. [Link][kimi]
14. **Huxiu** — *GLM-5.4 open weights: 754B parameters, Loop Transformer*, 24 Dec 2026. [Link][glm]

*All figures were checked against the sources above on 25 December 2026. Where vendor-reported and independent figures differ, the report uses the independent Artificial Analysis figure for cross-model comparison and labels vendor claims explicitly.*

---

**License:** CC BY 4.0 for the text and charts; source data remains subject to the terms of the cited providers.
