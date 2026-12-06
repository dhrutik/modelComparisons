# How AI Models Change Across Versions

As of 2026-12-01

## The three axes of change

Models differ along three separate axes: generation, tier and effort setting. Each one answers a different question, so read them separately.

| Axis | Example | What changes | What it costs you | Where it shows up in your data |
| --- | --- | --- | --- | --- |
| Generation | Opus 4.8 → Opus 5.5 | What the model can do at all: harder and longer multi-step work, more reliable tool use, fewer hallucinations, larger context, newer knowledge | Often the same list price; sometimes fewer tokens per task | Pass rate and edit time on hard tasks |
| Tier | Haiku / Sonnet / Opus / Fable | Capability vs. price within one generation | Roughly 2–80× price spread between the smallest and largest tier | Cost per success: the cheapest tier that still passes |
| Effort setting | Low → Max | How many reasoning tokens the same model spends | Higher cost and latency, often steeply | Wall time and output tokens per run |

Two patterns repeat across generations:

- **The bar moves down the ladder.** A new generation's mid tier often matches the previous generation's flagship at a fraction of the price.
- **Benchmarks shift to keep up.** Leaderboards replace saturated evals with harder, more agentic ones, so scores from different index versions are not on the same scale. Artificial Analysis moved to agentic workloads in its v4.1 index in June 2026 and is now on v5 ([source](https://artificialanalysis.ai/es/articles/artificial-analysis-intelligence-index-v4-1)).

## Model families at a glance

All three major labs shipped a new generation between September and November 2026, and most releases cut price or tokens per task rather than only raising scores.

**Current tier ladders** (ordered by AA Intelligence Index within each lab):

| Lab | Top tier | Upper-mid | Mid | Small and cheap |
| --- | --- | --- | --- | --- |
| Anthropic | Fable 5.2 | Opus 5.5 | Sonnet 5.5 | Haiku 5.5 |
| OpenAI | GPT-6.2 Astra | GPT-6.2 Sol | GPT-6.1 Terra | GPT-6 Luna |
| Google | Gemini 4 Carbon (Argon still in the API) | Gemini 4 Neon | | Gemini 4 Hydrogen |

**Recent releases, newest first** (what each lab claimed changed; check it against your own runs):

| Date | Model | Replaces | What changed (lab's claim) |
| --- | --- | --- | --- |
| Nov 18, 2026 | [Gemini 4 Neon](https://9to5google.com/2026/11/18/gemini-4-neon/) | New middle tier | Sits between Hydrogen and Carbon at $3/$15; Google says about 32% lower cost per task than Carbon at high reasoning ([source](https://mezha.ua/en/news/google-gemini-4-neon-317371/)) |
| Nov 17, 2026 | [GPT-6.2 Astra](https://openai.com/index/introducing-gpt-6-2-astra-sol) | GPT-6 Astra (6.1 Astra was cancelled) | +6.2 points on GDPval v2 with 22% fewer output tokens; prices 20% lower |
| Nov 17, 2026 | [GPT-6.2 Sol](https://openai.com/index/introducing-gpt-6-2-astra-sol) | GPT-6.1 Sol | +5.3 points at the same price; within 0.5 points of Astra on FrontierCode 2.0 at about a fifth of the cost |
| Nov 12, 2026 | [Gemini 4 Hydrogen](https://cryptobriefing.com/google-gemini-4-carbon-neon-hydrogen/) | Gemini Flash line | Fast everyday tier, $1.50/$7.50 |
| Nov 10, 2026 | [Gemini 4 Carbon](https://cryptobriefing.com/google-gemini-4-carbon-neon-hydrogen/) | Gemini 3.1 Pro | Heaviest tier for long-horizon work; intro price $2/$10 rose to $4/$20 on Dec 1 |
| Nov 9, 2026 | [Claude Fable 5.2](https://claudelog.com/faqs/fable-5-1-vs-fable-5-2/) | Fable 5.1 | Price cut from $10/$50 to $8/$40, output up to 30% faster, fewer tokens per task at Medium effort |
| Oct 13, 2026 | [Gemini 4 Argon](https://blog.google/intl/en-mena/company-news/technology/gemini-4-argon-our-next-era-of-frontier-intelligence/) | Gemini 3.1 Pro | First Gemini 4 model, focused on software engineering, knowledge work and cybersecurity; limited release Oct 1 |
| Oct 2026 | [Claude Haiku 5.5](https://www.deeplearning.ai/the-batch/claude-fills-out-its-model-family/) | Haiku 4.5 (Oct 2025) | First Haiku update in a year; 1M-token context |
| Sep 28, 2026 | [Claude Sonnet 5.5](https://thenewstack.io/claude-sonnet-55-launch/) | Sonnet 5 | Same price, 30% faster output, up to 30% lower cost per task; Terminal-Bench 4.0 at 70.6% vs. 10.3% |
| Sep 22, 2026 | [Claude Opus 5.5](https://sdtimes.com/?p=61245) | Opus 5 | Performs at Fable 5.1 level on most work and costs about 40% less to run than Opus 5 |

Open question: the exact Haiku 5.5 release day. Its model ID suggests October 7, but no announcement page confirmed it.

## Turning version differences into use-case decisions

Pick the axis that matches the failure, and re-test every time a lab ships.

- **Treat each release as a regression test.** Re-run your task set on the new version and compare with the old one. Better on average can still mean worse on your task.
- **Check one tier down after every release.** The biggest savings come from a cheaper tier newly clearing your bar. Sonnet 5.5 at low or medium effort beat Sonnet 5's best score for about a tenth of the cost per task, by Anthropic's account.
- **Model fails because the task is hard** → move up a tier or a generation.
- **Model is sloppy or inconsistent** → raise the effort setting first; it is cheaper than switching models.
- **Model passes but is slow or expensive** → try a lower effort setting or a lower tier, and check whether cached input applies.
- **Trust release notes as hypotheses.** Lab benchmarks use their own tools and effort settings. Your runs decide.

## Measuring it yourself

The [Model Comparison & Task Eval Tracker](https://claude.ai/artifact/WVwi7PxHUSbNoYhSTyuFv7) turns these comparisons into your own numbers.

1. Add your recurring tasks to **Tasks**, with success criteria and your time without AI.
2. When a new version ships, add it to **Models** with its price and source.
3. Run the same tasks on the old and new version and log each one in **Runs**, including why you picked the model.
4. Compare the two on **Scorecard**: pass rate, cost per success and minutes saved per dollar, by category.

Caveat: AA scores from different index versions are not comparable, so compare generations with your own runs or same-version scores only.
