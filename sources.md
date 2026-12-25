# Sources

All sources accessed **25 December 2026**. Vendor-reported figures are labeled in the report; independent Artificial Analysis figures are used for cross-model comparisons.

## Independent benchmarks

| Source | URL | Used for |
|---|---|---|
| Artificial Analysis — LLM Leaderboard | https://artificialanalysis.ai/leaderboards/models | Intelligence Index v5.1.1, context, pricing, speed, cost per task, modality flags, AA-3D Elo |
| Artificial Analysis — Coding Agents | https://artificialanalysis.ai/agents/coding-agents | Coding Agent Index, harness-level FrontierCode / SWE-Atlas-QnA / Terminal-Bench 4.1 |
| Artificial Analysis — MMMU-Pro | https://artificialanalysis.ai/evaluations/mmmu-pro | MMMU-Pro scores for GPT-6.3 Astra, Gemini 4 Carbon, GPT-6.1 Terra, and others |
| Artificial Analysis — AA-3D | https://artificialanalysis.ai/evaluations/aa-3d | AA-3D v2 methodology and Elo ratings |
| Artificial Analysis — model pages | https://artificialanalysis.ai/models | Per-model release dates, pricing, modalities, benchmark detail |

## Primary lab announcements

| Source | URL | Used for |
|---|---|---|
| Anthropic — Introducing Claude Opus 5.6 and Claude Sonnet 5.6 | https://www.anthropic.com/news/claude-opus-5-6 | Opus/Sonnet 5.6 release, pricing, BenchCAD, RoboDojo, safety, 3D Builds, Sonnet design-QA claims |
| Anthropic — Introducing Claude Fable 5.2 and Claude Mythos 5.2 | https://www.anthropic.com/claude-fable-and-mythos-5-2 | Fable 5.2 release, pricing, fast mode, OSWorld, Chartography, AA-Briefcase, FrontierCode, multi-agent OS experiment |
| OpenAI — Introducing GPT-6.3 Astra | https://openai.com/index/introducing-gpt-6-3-astra | Astra release, native audio/video, persistent mode, 24h math/KernelGen results, pricing, Vals Code Migration |
| OpenAI — Introducing GPT-6.2 Astra and Sol | https://openai.com/index/introducing-gpt-6-2-astra-sol/ | Sol positioning, pricing, FrontierCode cost comparison, AA-3D claims |
| OpenAI — Introducing GPT-6.1 Terra | https://openai.com/index/introducing-gpt-6-1-terra | Terra release, computer use, MMMU-Pro, OSWorld, pricing, speed |
| Google — Introducing Gemini 4 Neon | https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/ | Neon release, pricing, thinking levels, coding/cyber/benchmark claims |
| Google — Introducing Gemini 4 Carbon | https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/ | Carbon release, cyber benchmarks, intro/regular pricing, prompt-injection result |
| Google — Introducing Gemini 4 Hydrogen | https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/ | Hydrogen release, pricing, 2.5× speed vs 3.8 Flash, Orchestrator, multimodal claims |
| Google — Gemini Helium: fast AI for high-volume workloads | https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/ | Helium release, pricing, token efficiency, thinking levels, MKA/Video-MME/AutomationBench |
| Google DeepMind — Gemini models | https://deepmind.google/models/gemini/ | Comparison tables for Neon, Carbon, Hydrogen, Helium (Chartography, LVBench, OSWorld, MKA, Video-MME, etc.) |

## Open-weight and regional sources

| Source | URL | Used for |
|---|---|---|
| DeepSeek — DeepSeek V4 explained | https://deepseek.ai/deepseek-v4 | V4/V4.1 architecture, context, MIT licence, pricing, benchmark history |
| Kimi / Moonshot AI — API platform | https://platform.moonshot.cn/ | Kimi K3.1 Pro 2.8T parameters, 1M context, API availability |
| Huxiu — GLM-5.4 open weights | https://www.huxiu.com/article/4916913.html | GLM-5.4 754B parameters, 780GB weights, open-weight release |
| Artificial Analysis — model pages for open-weight leaders | https://artificialanalysis.ai/models/kimi-k3-1-pro · https://artificialanalysis.ai/models/ling-3-3-flash · https://artificialanalysis.ai/models/deepseek-v4-1-flash · https://artificialanalysis.ai/models/glm-5-4 · https://artificialanalysis.ai/models/mistral-5-0-flash | Release dates, scores, pricing, context, open-weight flags |

## Notes on data quality

- **AA Intelligence Index** is a composite and updates frequently (v5.0 → v5.1 → v5.1.1 during December 2026). Scores can shift by 1–3 points across versions.
- **FrontierCode** has both vendor and independent runs. The report uses AA's independent run for cross-model tables; vendor numbers are labeled in profiles.
- **MMMU-Pro** is not reported by AA for every model. Missing entries are shown as `n/a`, not as zero.
- **AA-3D** measures generation of interactive 3D scenes (three.js), not 3D perception.
- **Prices** are list prices in USD per million tokens; introductory, fast-mode, cached, and peak/off-peak rates are noted where relevant.
- **GPT-6.2 Astra** was removed from AA's main leaderboard after GPT-6.3 Astra superseded it; it is therefore not in the top 10 despite launch-time scores around 61.
