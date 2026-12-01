---
kind: paper
title: "Letting Models Manage Their Own Context: Where We Stand"
authors: ["Alessio Devoto", "Avinash Vem", "Tara Safavi", "Sanjay Kariyappa", "Yu-Hsuan Tseng", "Paul Furgale", "Ricardo Silveira Cabral"]
institutions: ["NVIDIA"]    # title page gives no per-author affiliations; the report is branded "NVIDIA Technical Report", © 2026 NVIDIA
year: 2026
venue: "arXiv 2611.34147 (cs.AI), v1 2026-11-25, NVIDIA Technical Report (15 pages, no appendix)"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.34147"
code_url: null    # NOOA, the harness, is described as open source (Furgale et al., arXiv 2607.20709) but no repo is linked; the experiment configs and the SGLang suffix-KV prototype are not released
citations: null
source: "raw/papers/devoto2026letting.pdf"
added: "2026-12-01"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/context-eviction-policy]]"
  - "[[concepts/context-proprioception]]"
  - "[[concepts/lossless-context-offload]]"
tags: ["compaction", "model-driven-context", "harness-driven-context", "context-api", "nooa", "context-budget-sweep", "officeqa-pro", "mle-bench-lite", "context-anxiety", "pressure-warning", "timing-instruction", "archive-retrieval", "suffix-kv-reuse", "prefix-cache", "opus-5-5", "gpt-6-1-sol", "model-specific", "figure-only-numbers"]
---

# Letting Models Manage Their Own Context: Where We Stand

## TL;DR

NVIDIA's NOOA harness compares two ways of keeping an agent inside a
hard context budget. **Harness-driven**: at 80% of the budget the harness
summarizes earlier history, keeping the initial instructions and the 10
most recent events. **Model-driven**: the model gets a context API
(`collapse` a range of events into a summary it writes; originals are
archived and retrievable by tag), a live usage indicator, an instruction
to consider compacting only once usage reaches 85%, and a pressure
warning near the limit. Four API models (GPT-6.1 Sol, Kimi K3, DeepSeek
V4 Pro, Claude Opus 5.5) run OfficeQA Pro v2 (90 document-research
questions) and MLE-bench Lite (22 Kaggle tasks) at budgets from 8K to
512K. A separate prototype reuses the KV cache of the unchanged suffix
after an edit, on Qwen3.6-27B in SGLang.

Five results matter for this graph:

1. **The gain belongs to one model on one benchmark.** GPT-6.1 Sol goes
   from 21% to 56% on OfficeQA Pro v2 at 32K (Fig. 3; text). On 90
   questions that is about 19 → 50 (our arithmetic). Kimi gains,
   DeepSeek "shows less improvement", and **Opus 5.5 trails the harness
   baseline at small budgets** until the two converge. On MLE-bench Lite
   the effect is "much smaller and limited to the tightest budgets"
   (Fig. 4). Gains shrink as the budget grows for every model.
2. **Opus 5.5 barely uses the API, and the cause looks like the
   instruction.** Opus compacts in 4% of tasks, against 42–53% for the
   others (Fig. 5). Under the first pressure warning at 64K it returns an
   answer in most episodes (88% read from Fig. 7) instead of compacting.
   With the "only at 85%" instruction removed, Opus "compacts regularly
   and early", at a median 16% of the budget at 128K (Fig. 8). That fits
   [[literature/papers/busch2026ctxagent]], where Opus 5.5 with a
   different guidance paragraph compacted every ~10 turns. Opus's
   accuracy without the instruction is reported only for ≥128K budgets.
3. **Prompt wording sets compaction timing, and early compaction costs
   accuracy for some models.** Without the timing instruction, Kimi's
   median first compaction moves from ~84% to 29% of the budget at 128K,
   and DeepSeek's from 83% to 40% at 256K. At ≥128K those variants score
   "about 8 points below the harness baseline" for Kimi and DeepSeek.
   GPT and Opus show no comparable accuracy change. The paper calls this
   "context anxiety" and ties Kimi's case to RL length penalties in its
   training.
4. **Fewer tokens and higher accuracy come from different models.** Kimi
   at 32K: 36M vs 62M cumulative input tokens (41% fewer; 42% by our
   arithmetic) at 43% vs 41% score, about two questions (our
   arithmetic). Kimi at 64K: 11% fewer tokens at 57% vs 52%. GPT, the
   model with the big accuracy gain, "shows no comparable saving"
   (Section 7).
5. **Suffix KV reuse is not specific to model-driven edits.** Against
   standard prefix caching, it cut prefilled tokens per request by 15.1%
   (model-driven) and 12.6% (harness-driven) on OfficeQA Pro; 5.6% and
   5.3% on MLE-bench Lite; 4.3% and 1.0% on DeepSWE (Fig. 13). Reward
   deltas sit within their error bars, which are ±0.02–0.05. This is one
   open model in a self-hosted engine, measured in prefill tokens, not
   latency or cost.

## Claims

- Models that use the context API effectively reach higher accuracy,
  often with fewer input tokens, especially at tight budgets.
- Models differ in how often they call the API, how much each call
  removes, and when they start; prompt changes shift the timing.
- Some models compact earlier than they need to ("context anxiety").
- Working in a harness that compacts automatically does not teach a
  model when or what to compact. Training may explain GPT's lead; this
  is labelled a conjecture.
- Inference engines can make model-driven edits cheaper by reusing the
  KV cache of the unchanged suffix.
- Model-driven context management should become a standard frontier
  capability, through training plus engines that support KV editing.

## Methods

- **Harness.** NOOA (NVIDIA, Furgale et al. 2026). Context API: list
  events, `collapse(start, end, summary_text)`, retrieve archived events
  by original tag (Listing 2).
- **Arms.** Harness-driven summarizes at 80% of budget and keeps the
  instructions and the last 10 events. Model-driven adds the API, a live
  usage indicator, the 85% instruction, and a pressure warning near the
  limit. A third variant drops the timing instruction (Section 6). There
  is no hybrid arm (model-driven with a harness backstop) and no
  indicator-only arm.
- **Budget enforcement.** Each budget is a hard limit on request size. On
  overflow a fallback removes the oldest events and retries; after three
  failures the run counts as wrong. In the model-driven arm, a model that
  never compacts therefore runs on this fallback.
- **Benchmarks.** OfficeQA Pro v2, 90 questions over a pre-parsed
  corpus of U.S. federal receipts and expenditures; score counts errors
  as failures. MLE-bench Lite, 22 competitions, scored as mean
  leaderboard percentile with missing scores as zero (not medals).
  DeepSWE appears only in the KV experiment.
- **Models.** GPT-6.1 Sol, Kimi K3, DeepSeek V4 Pro, Claude Opus 5.5 for
  Sections 4–6; Qwen3.6-27B at 32K for Section 7.
- **Replication and statistics.** OfficeQA points are "equal-weight
  replicate means" with min–max bars; the replicate count is not stated.
  MLE-bench points average "the verified runs at that budget", count not
  stated. The budget grid is incomplete (no GPT 256K or Opus 512K on
  MLE-bench Lite; Kimi points pool budgets in Fig. 11). Token plots drop
  runs below 95% trace coverage. No significance test appears anywhere.
- **Numbers.** There are no tables. Every number is a figure or a value
  quoted in the text. The episode count behind Fig. 7 and the task count
  behind Fig. 5's 4% are not given.

## Results

- **Accuracy vs budget, OfficeQA Pro v2 (Fig. 3).** GPT-6.1 Sol 21% →
  56% at 32K (text). GPT and Kimi ahead of harness at small budgets; Opus
  behind until convergence; DeepSeek smaller gains. Other cells are
  figure-only.
- **MLE-bench Lite (Fig. 4).** Small effect, tightest budgets only; the
  authors attribute it to the tasks needing far less context.
- **API use (Fig. 5).** Share of tasks with ≥1 compaction: DeepSeek 53%,
  Kimi 45%, GPT 42%, Opus 4% (all budgets pooled).
- **Compression per call (Fig. 6 left, medians).** GPT 3.7×, Kimi 2.1×,
  DeepSeek 1.8×, Opus 1.5×.
- **Archive reopened (Fig. 6 right, lower bound).** GPT 18.6% of
  compaction calls, Opus 14.1% (few calls, noisy), Kimi 6.9%, DeepSeek
  3.5%.
- **Under the first pressure warning, 64K (Fig. 7).** GPT reads the API
  docs before compacting in 69% of episodes; DeepSeek inspects history
  first in 46%; Kimi compacts at once in 49%; Opus mostly returns an
  answer (88% read from the figure). Whether those answers were correct
  is not reported.
- **Timing (Fig. 8).** With the 85% instruction most models wait until
  near 85%. Without it: Kimi ~84% → 29% at 128K, DeepSeek 83% → 40% at
  256K, Opus from almost never to a median 16% at 128K; GPT less
  sensitive.
- **Tokens vs score (Figs. 9–11).** Kimi 32K: 36M vs 62M input tokens,
  43% vs 41%. Kimi 64K: ~11% fewer, 57% vs 52%. GPT: no comparable
  saving. Fig. 9 sits in the "context anxiety" section but its legend does
  not say which instruction variant the model-driven points use.
- **Suffix KV reuse (Fig. 13, Qwen3.6-27B, 32K).** Prefill reduction
  model-driven / harness-driven: OfficeQA 15.1 ± 0.8 / 12.6 ± 0.7%;
  MLE-bench Lite 5.6 ± 1.1 / 5.3 ± 1.2%; DeepSWE 4.3 ± 0.3 / 1.0 ± 0.2%.
  Reward deltas: OfficeQA 0.000 ± 0.02 in both arms; MLE-bench Lite
  −0.011 ± 0.03 and +0.081 ± 0.05; DeepSWE +0.013 ± 0.02 and −0.043 ±
  0.04 (top / bottom bar of each pair, read as model / harness to match
  the left panel). The surviving suffix on OfficeQA is about 10K tokens,
  ~60% of the prompt.

## Critique / open questions

- **Against the digest entry: below.** Each number in it is in the
  paper. What it leaves out decides the reading:
  - **"Models that use the API well score higher, often on fewer input
    tokens"** merges two models. GPT carries the accuracy gain with no
    comparable token saving; Kimi carries the token saving with a gain
    of 2–5 points, about 2–5 questions out of 90 (our arithmetic).
  - **"Tested on document research and MLE tasks"**: on MLE-bench Lite
    the effect is small and confined to the tightest budgets. The ML
    result is close to a null.
  - **Spread across models**: one strong gain (GPT), one moderate
    (Kimi), one weak (DeepSeek), one negative at tight budgets (Opus
    5.5, the hub's own model).
  - **"Cuts prefill by up to 15%"**: on a fifth, open model, and
    harness-driven compaction gets 12.6% from the same trick on the same
    benchmark.
  - **The Why** calls this "the first harness-scale test of
    context-proprioception against the harness-policy view". It is not
    the first: [[literature/papers/busch2026ctxagent]] ran Opus 5.5
    self-managed against Claude Code, and [[literature/papers/li2026acm]]
    ran an agent locus against threshold triggers. It is also not a test
    of proprioception: the model-driven arm bundles the indicator, the
    API, the instruction and the warning, and no arm varies visibility
    alone. In this graph the two concepts are orthogonal (who decides vs
    what the decider sees), not rival views.
- **The Opus result is confounded with the instruction.** Opus was told
  to wait for 85%, then warned near the limit, and it wrapped up rather
  than compact. Without the instruction it compacts early, and its
  accuracy then is reported only at ≥128K. Whether Opus would beat the
  harness at tight budgets with different wording is untested. busch2026ctxagent
  suggests it might.
- **No harness backstop in the model-driven arm.** A model that does not
  compact falls through to oldest-event truncation. The comparison is
  therefore "model decides, else truncation" vs "harness summarizes". A
  hybrid, which is what a deployed harness would run, is not measured.
- **Small n, no statistics, figure-only numbers.** 90 and 22 items,
  replicate counts unstated, no tests. The authors say small differences
  "may not be significant". Only the GPT 32K gap is large enough to read
  without one.
- **Simulated pressure.** Shrinking the budget stands in for longer
  tasks. At 8K–32K this is far below any current deployment window, so
  the regime where model-driven wins is the one this hub rarely reaches.
  [[literature/papers/fan2026empirical]] saw the same shape: context
  management mostly buys overflow prevention, and its value collapses as
  the window grows.
- **"Context anxiety" vs proprioception.** A usage indicator plus no
  threshold produced early compaction in three of four models; the
  instruction, not the indicator, set the timing. This matches
  [[literature/papers/zhang2026judged]] and
  [[literature/papers/wang2026clock]], where legible state became a
  deadline the agent acted on rather than a resource it used well.
- **Draft signs.** "We evaluate four models: We evaluate four models:",
  a "Listing 2" with no Listing 1, and no Figure 2. Harmless, but the
  report was released quickly.
- **Consistent with neighbours.** li2026acm found GPT-5.5 made near-zero
  context-tool calls; here GPT-6.1 Sol is the heaviest and most
  effective user, so the ordering moves across model generations.
  busch2026ctxagent's recall was almost never called; here archived
  content was reopened after 3.5–18.6% of compaction calls, highest for
  the model that compacted hardest.

## Trust signals

- **Credibility:** 3.
  - For:
    - NVIDIA, with the harness's own authors.
    - Same harness, tasks and budgets across arms; four vendors' models.
    - A Limitations section that names the main weaknesses (small
      benchmarks, simulated pressure, unknown training, one KV model).
    - Conjectures marked as conjectures (GPT training, Kimi RL).
  - Against:
    - Not peer reviewed; no code, configs or traces for this study.
    - No tables, no replicate counts, no significance tests.
    - Key cells (Fig. 7, Fig. 9 variant) underspecified.
  - Not 4: nothing released and no statistics. Not 2: a major-lab group
    with a clean matched design and candid limits.

## Follow-up

- **Relevance:** 4.
  - Material new evidence for [[concepts/context-eviction-policy]]'s
    locus question: an agent locus can beat a threshold harness at
    tight budgets, but per model and mostly not on MLE-bench Lite.
  - New evidence for [[concepts/context-proprioception]]: a pressure
    warning produced a stop in Opus rather than a compaction, and the
    threshold instruction, not the indicator, set timing.
  - Not 5: small n, no statistics, an MLE result near null, and the
    hub's model was handicapped by the instruction.
- **Checks a future reader can run cheaply.**
  - If NOOA's repo or the experiment configs appear, read the exact
    pressure-warning and 85% instruction text, and whether the fallback
    protects the task prompt.
  - Find which instruction variant Fig. 9 uses.
- **Candidates** (cited, not yet in the graph):
  - Li et al. 2026, SelfCompact, "Self-compacting language model
    agents" (arXiv 2606.23525). Also listed in busch2026ctxagent and
    salle2026benchmarks.
  - Shao et al. 2026, "Context Language Models" (arXiv 2609.37725):
    live context as an editable file, suffix cache reuse.
  - Kontonis et al. 2026, MEMENTO (arXiv 2604.09852).
  - Igbinedion et al. 2026, "Lost in context: addressing context anxiety
    in LLMs" (arXiv 2607.21616).
  - Kariyappa and Suh 2026, SideQuest (arXiv 2602.22603); Fu et al.
    2026, "Cache engineering for agents" (arXiv 2610.28577).
  - Furgale et al. 2026, NOOA (arXiv 2607.20709), the harness itself.
