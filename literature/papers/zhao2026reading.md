---
kind: paper
title: "Reading the Tea Leaves, Again: Can Large Language Models Predict Language Model Training Runs?"
authors: ["Xinran Zhao", "Xiang Li", "Tong Chen", "Jinchuan Tian", "Zichun Yu", "Tongshuang Wu"]
institutions: ["Carnegie Mellon University", "University of Illinois Urbana-Champaign", "University of Washington"]
year: 2026
venue: "arXiv 2611.30141 (cs.CL), v1 2026-11-23, preprint (14-page main text, 63 pages with appendices A–M; a supplementary document S1–S9 is an arXiv ancillary file)"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.30141"
code_url: "https://github.com/colinzhaoust/read-tea-leaves"   # benchmark, scorer, trained reader adapters and their training data; raw model answers and the run database "will follow"
citations: null
source: "raw/papers/zhao2026reading.pdf"
added: "2026-12-01"
relevance: 4
credibility: 4
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/budget-as-ceiling]]"
  - "[[concepts/spend-forecast-calibration]]"
  - "[[concepts/selective-memory-retrieval]]"
  - "[[concepts/context-proprioception]]"
  - "[[concepts/pass-at-k]]"
tags: ["training-run-forecasting", "learning-curve-extrapolation", "early-stopping", "persistence-baseline", "skill-score", "failure-monitoring", "run-database", "retrieval", "research-progress-curves", "headroom-ranking", "successive-halving", "lc-pfn", "trained-reader", "agent-vs-single-call", "logging-density"]
---

# Reading the Tea Leaves, Again: Can Large Language Models Predict Language Model Training Runs?

## TL;DR

TEA LEAVES is 682 public LM training runs: 150 pretraining, 150
fine-tuning, 150 RL and 232 sparsely logged Hugging Face community runs.
A forecaster sees the first 20% of a run with its configuration,
description and code excerpt. It predicts three quantiles at eight later
points. Skill S is 1 minus the geometric-mean error ratio against
repeating the last observed value ("persistence"). The comparison is 11
LLMs against 8 non-LLM forecasters. Test sets were frozen with content
hashes before any model ran.

Five results matter for this graph:

1. **Persistence is the bar for decisions, and LLM forecasts rarely
   clear it.** In the historical replay (keep the m runs forecast best
   at 20%), 26 forecaster–group comparisons beat persistence, 366 tie
   and 141 lose. "No forecaster is significantly better than persistence
   in any pool" (App. K.2). Successive halving by persistence alone has
   regret ≤ 0.0068 nats on pretraining and fine-tuning. The abstract's
   33.5% / 42.6% budget saving is GPT-5.6 Sol on 6 Marin and 4 DCLM
   pretraining sweeps, as retrospective point estimates. Claude Opus 5
   keeping one run on the same Marin sweeps had regret 0.193 of the
   range, against 0.044 for persistence (Table 26).
2. **What the LLM adds is a described change that acts after the
   cutoff.** In a 72-run sweep, both models ordered all 36 pairs that
   differ by a post-cutoff code change. A rule that just avoids any
   described change also scored 36/36, because that change always hurt.
   A second sweep with changes of both signs removes that confound:
   GPT-5.6 Sol 36/36 and Opus 5 35/36 with descriptions, chance without
   (App. K.7). One mechanism (freezing embeddings) on one 124M model,
   with large effects.
3. **Failing runs are not caught in advance, by LLMs or anything else.**
   At a 10%-wide window 2% of the budget before failure, AUROC is 0.73
   for Opus 5 and Sol, and 0.72 for boosted trees on curve statistics.
   Online, at one false alarm per five healthy runs, the best monitor
   (boosted trees) caught 0.41 of failures and the LLMs 0.22–0.36.
   Adding the LLM's probability to the trees' features moved AUROC
   +0.013 / +0.018, both n.s. (Tables 18–19).
4. **On research-agent progress curves, one run is not forecastable and
   a task is.** On a single run, S is −0.11 (Sol), −0.05 (Opus 5) and
   −0.08 (LC-PFN), all intervals spanning 0, over 47 test tasks. Read
   as a fleet of runs on one task, the forecast orders 100 test tasks
   by remaining median gain at Spearman 0.72 (Sol) and 0.69 (Opus 5).
   ExtraTrees reaches 0.54, with no paired test. On stretches where the
   running best never moved again, the LLMs forecast a gain in 81–85%
   of answers, LC-PFN in 25% (App. M).
5. **Related runs help, tools don't.** Adding three runs retrieved by
   configuration from a 1,726-run database cut GPT-5.6 Sol's error to
   0.61× (the "39%"). Random runs gave 0.97×. FT-PFN, a numeric
   forecaster, given the same three neighbours reached S = 0.82 against
   0.80 for the LLM. A sandbox and literature search cost 2–18× a single
   call and moved skill by at most 0.11. In the pilot, no agent revised
   a written forecast in 250 attempts (Table 24).

## Claims

- The strongest LLMs match or exceed the best curve fitter on smooth
  loss curves (S 0.66 vs 0.62) and lead on noisy RL rewards (0.43 vs
  0.13).
- What the log carries bounds every forecaster. On sparse community
  logs all methods lose most of their skill, and none reliably flags a
  failing run in advance.
- Information helps and effort does not. Related runs in the prompt cut
  loss-curve error 39%. Tools add little.
- Knowledge of training dynamics lets the strongest LLMs order runs that
  differ by a described code change, which the early curves do not
  separate.
- The knowledge is learnable: a 2B or 9B model trained on public runs
  matches the best LLM on loss curves.
- On research-agent progress curves the reading ranks tasks by remaining
  headroom. For a single agent run it does not beat the last value.
- Recommendation for research agents: log runs densely and store them
  with configuration, code and lineage. Spend the forecast on runs whose
  early curve does not already give the answer.

## Methods

- **Data.** Runs come from public experiment trackers (Marin, DCLM,
  OLMoE, Open-R1), 20+ RL repositories and Hugging Face trainer-state
  files. 682 test runs × 8 query points = 5,456 targets (Table 1). Test
  sweeps need controlled variation (LR, size, batch, budget, data,
  checkpoint). Whole lineage components go to one split. Training pools
  drop every test sweep family. 1,463 strict-pool IDs remain of 17,805
  collected records (Table 5). Marin holds 67% of pretraining and 67% of
  fine-tuning test runs (App. L.4).
- **Input.** Ten window means over the first 20% (RL: the raw or dense
  prefix), the numeric configuration, a task description with source
  facts, and project-level code excerpts. LLMs answer once, zero-shot,
  provider-default decoding, 4,096-token cap.
- **Metric.** Per-run MAE ratio to persistence, geometric mean within
  stage × source cells, then across cells. 95% intervals resample
  lineage components (RL: runs; wild: owners). Invalid answers are
  dropped, not scored as failures. Absurd forecasts (median outside the
  prefix range ±5 ranges) are removed: 40 of 14,278 (App. A.3).
  Counting every invalid or absurd answer as persistence moves the top
  five models by ≤ 0.01.
- **Baselines.** Persistence, power law, AIC ensemble, LC-PFN, FT-PFN,
  Chronos-2, TimesFM-2.5, NeuNeu-NoLoss, NCPL retrained on the pool,
  plus kNN and mean-shape regressors. The retrained NCPL with the test
  sweep seen scores 0.79. Held out, it scores 0.28 (App. D.8).
- **Sub-studies.** These are observed share 0–50% and input window
  (100 and 86 questions), and failure monitoring (100 failed vs 200
  matched healthy runs; failure = KL blow-up, reward collapse,
  unrecovered loss jump or NaN). Then a trained reader (Qwen3.5-2B/9B
  LoRA, ~1.2 GPU-hours) and run retrieval (125 questions). Then an
  agent study (Opus 5 and Sol, ≤ 20 turns, 250 questions). Then two
  decision pilots: a replay of the benchmark's sweeps, and two trained
  72-run sweeps. Last, research-progress curves from 13 public sources
  of agent runs, 9 in the totals.
- **Research-agent curves (App. M).** The running best score over hours,
  dollars, generations or iterations. Sources are the OpenRSI Index,
  Evo-LLM, Autoresearch Bench, EdgeBench, Solo-vs-forum, EvoTrace
  ([[literature/papers/pelleriti2026evolutionary]]), Gome traces on
  MLE-bench ([[literature/papers/chan2024mle]]), OpenEvolve on
  KernelBench, and AlgoTune. MLGym and MLAgentBench were scored but
  excluded: test scores leaked to the agent, or the logs predate the
  models. Tasks are split 70/30 by name hash. Views whose running best
  never moves after the cut have no error ratio and are left out of S.
- **Models.** GPT-5.6 Sol and Luna, Claude Opus 5 and Haiku 4.5,
  Gemini 3.1 Pro and 3.8 Flash, Kimi K3, Qwen3-Next-80B, DeepSeek-V3.2,
  Muse-Glimmer-30B, Qwen3.5 (0.8–9B).

## Results

- **Benchmark, FULL context (Tables 10–11).**

  | Forecaster | PT+FT S | RL S |
  |---|---|---|
  | GPT-5.6 Sol | 0.657 | 0.346 |
  | Claude Opus 5 | 0.648 | 0.427 |
  | GPT-5.6 Luna | 0.632 | 0.259 |
  | Gemini 3.1 Pro | 0.610 | −0.154 |
  | LC-PFN (curve only) | 0.621 | 0.133 |
  | Power-law fit | 0.437 | 0.037 |
  | NCPL retrained, sweep held out | 0.279 | −0.053 |
  | TeaReader 2B (trained) | 0.675 | −0.311 |

  Paired against LC-PFN, only Sol on fine-tuning (+0.10 [0.05, 0.16])
  and both on RL (Opus +0.29 [0.18, 0.41], Sol +0.21) exclude zero.
  Opus PT +0.03 and FT +0.008 do not (Table 7). On the 282 views every
  core model answered, only **Opus 5 with the curve alone** beats LC-PFN
  (+0.083). Its FULL-context score is lower (0.646, Table 12). An
  exponential fit reaches 0.14 on RL, level with LC-PFN (App. D.6).
- **Semantics.** For Opus 5, FULL minus curve-only is +0.01 PT, **−0.19
  FT** [−0.29, −0.10] and +0.08 RL. The FT loss sits on Open-R1
  multi-epoch runs. Told the epoch count, Opus predicted 2.71× the real
  loss decline, and 43 of 47 explanations cited memorization (App. L.8).
  A placebo context from another run of the same source changed
  Sol/Luna error by 0.98 / 1.03×. With curve and config fixed, the
  description and the code each moved error by 0.94–1.07× (App. E.1,
  L.3). Real descriptions are largely templates: 6 distinct texts for
  150 pretraining runs.
- **Community runs (App. D.7).** Opus 5 0.31, Sol 0.30, LC-PFN 0.07,
  NCPL −0.17. The 92 RL runs carry the drop (error ratio 0.96–1.04 for
  the LLMs). Stripping or enriching metadata moved error ≤ 4%. Thinning
  curated curves to community density (7 vs 59 raw points per window)
  and adding matching noise reproduced 95% of the hindsight-fit floor
  gap.
- **Observed share (Table 17).** Opus 5 and Sol reach 0.51–0.54 from
  10% of the budget and 0.61–0.62 at 20%. LC-PFN is negative at 5%.
- **Matching (Table 16).** Five models match two settings to two
  completed curves at 0.82–0.86. Haiku 4.5, DeepSeek-V3.2 and
  Qwen3-Next-80B are at chance. Matching via their own forecasts is at
  chance (Sol 0.49, Opus 0.47).
- **Failure monitoring (Tables 18–19).** Lead-time AUROC for Opus 5, Sol
  and Luna is 0.73–0.74 at g = 2% and 0.61–0.67 at 10%. LC-PFN and NCPL
  sit at 0.43–0.48. Online at a 1-in-5 false-alarm rate:

  | Monitor | Caught | Median lead | Healthy budget stopped |
  |---|---|---|---|
  | Loss spike > kσ | 0.17 | 0.08 | 0.12 |
  | Gradient-norm rule | 0.30 | 0.17 | 0.16 |
  | Boosted trees, curve stats | 0.41 | 0.60 | 0.17 |
  | GPT-5.6 Sol, FULL | 0.36 | 0.09 | 0.15 |
  | Claude Opus 5, FULL | 0.29 | 0.08 | 0.16 |

  Beyond g = 0.15 the best detector's AUROC is flat. KL blow-ups fall to
  chance beyond a 10% lead. False LLM alarms cite the configuration in
  77% of cases, correct alarms 50% (App. F.2).
- **Trained reader (§4.3, Table 21).** The 2B reader on 918 runs gives PT
  0.69, FT 0.61, RL −0.33. The 9B on 8,727 runs with semantics gives PT
  0.73 and FT 0.71. Every trained reader is below persistence on RL, and
  more public runs made the 9B worse there (−0.08 → −0.64). The recipe
  was chosen after test scores were seen (App. G.2). On 129 later runs
  from new owners, the 2B reader scores 0.72, Sol and Opus 0.74, and an
  ExtraTrees on the training split 0.76 (Table 32).
- **Run database (Tables 9, 23, 33).** Sol error ratio by database
  size: 17 runs 0.90 [0.78, 1.04], 431 runs 0.71, 1,726 runs 0.61
  [0.47, 0.76]. k = 1 gives 0.75 and k = 5 gives 0.63. BM25 gives 0.58,
  prefix-shape kNN 0.62, random runs 0.97. For Luna, random runs gave
  0.77. In the bottom similarity quartile ΔMAE was +0.003. 11–16% of
  questions became more than twice as bad. A similarity threshold
  chosen on half the questions did not help the other half. With the
  own sweep family allowed, the ratio is 0.19. FT-PFN with the same
  neighbours and an explicit config encoding reached 0.82 vs 0.80
  (better on FT, worse on PT).
- **Agent vs single call (Table 8, App. I).** Opus 5 gained +0.09 (local
  tools) and +0.11 (plus search) on FT only, ≤ 0.07 elsewhere. Sol
  gained nothing (FT −0.06). In the pilot, related curves alone cut
  error 24% (Opus) and 44% (Sol). An agent holding the same curves
  changed it by +0.002. 0 of 250 pilot attempts changed a written
  forecast.
- **Decision pilots (App. K).**
  - Replay (Tables 25–26): 26 / 366 / 141 win / tie / loss against
    persistence over forecaster–group cells, i.e. 4.9% wins and 26.5%
    losses (our arithmetic). The pooled sign tests show none
    significant in any pool. Selecting by Sol's best-run probability
    found the best run in 15 of 33 groups, persistence in 23. Promoting
    by the optimistic quantile was worse than persistence (5/12/16,
    p = 0.027). Yet Sol's 80% intervals covered 0.80 of final values
    (308 runs).
  - Skill vs saving: the pooled Spearman across LLM forecasters is 0.23
    [0.08, 0.49]. A simulation shows that an error shared by a whole
    sweep lowers skill without changing the order of its runs. Real
    forecasters sit on the independent-error curve in 118 of 137 cells.
  - Controlled sweep 1: S is 0.86–0.90 for every LLM condition, yet no
    promotion beats persistence in all six blocks. Keeping three runs,
    every LLM condition has regret ≥ persistence's 0.004 nats.
    "Exclude described change, then persistence" scores 0.015 against
    Sol C+D's 0.027.
  - Direct pairwise on 24 historical groups (pre-specified): regret 0.050
    for keeping the leader, 0.033 (Sol) and 0.027 (Opus 5), sign test
    p = 0.45 and 0.18. No move to a worse run in the 21 cells with
    headroom. 4 wrong switches in 51 cells without.
- **Research-agent curves (Tables 39–40).** On single runs, the context
  raised Sol's error 27% [18, 41]. A config from another task did as
  well as the true one. Gome and Solo-vs-forum are positive for every
  model; Evo-LLM and AlgoTune are negative. Without Gome, whose axis is
  known only after the run, the totals fall to −0.22 / −0.15. For a
  fleet, the median S is Sol 0.33, Opus 0.34 and order statistics 0.33.
  For the best of the fleet no forecaster beats the current best
  (−0.07, 0.03). Ordering by median gain: ρ 0.42 with two runs shown,
  0.63 with eight, 0.72 with all. From the task text alone, error is
  4.4–4.9× larger and ρ = −0.15. Another task's statement gave ρ 0.65 /
  0.68. Failure and stagnation monitors were at chance (AUROC 0.49–0.57)
  and logistic regression reached 0.62.

## Critique / open questions

- **Against the digest entry: at.** Every number in the Summary is in
  the paper, and the entry keeps both negative halves. Three things the
  full text changes:
  - **"Match ... (0.66 vs 0.62)"** is right, and the gap is not
    significant for Opus 5. The one significant win on common views is
    Opus 5 *without* the description and code. On loss curves the
    "semantics of the experiment" add nothing consistent.
  - **"Lead on noisy RL rewards"** holds for two models. Gemini 3.1 Pro
    is at −0.15 and Haiku 4.5 at 0.06. On community RL runs the LLMs
    have no skill (0.96–1.04).
  - **The Why's "early-kill from a partial curve is not yet reliable"**
    conflates two findings. Forecasting *failure* (divergence,
    collapse) ahead of time is unreliable. Choosing which healthy runs
    to *continue* at 20% is the opposite case: ranking by the last
    value is strong (successive-halving regret ≤ 0.0068 nats), and the
    LLM rarely improves on it. The halt rule and the keep rule need
    separate evidence. This paper backs keeping the box's pattern halt
    rule only indirectly: no monitor, LLM or not, warned early.
- **The abstract's decision claims need the appendix.** "Order all 36
  pairs ... which the early curves do not separate" was matched by a
  trivial rule in the first sweep. Only K.7 makes it a real result, and
  K.7 tests one mechanism. "33.5% and 42.6% less budget" is GPT-5.6 Sol
  only, on 10 pretraining sweeps, retrospective. On fine-tuning and RL,
  and for Opus 5 on Marin, forecasts did not beat the leader. The paper
  says most of this itself (§5.2 "scratches the surface", K.2 "no
  forecaster is significantly better").
- **Skill is not decision value.** S 0.86–0.90 in the controlled sweep
  still lost to persistence when keeping three runs. Pooled skill–regret
  Spearman is 0.23. A forecasting benchmark scored by S says little
  about a stop/continue policy. The authors' own conclusion is that a
  decision benchmark must report run order beside S. Their proposed
  whole-loop benchmark is the experiment to want.
- **The research-agent extension is thin.** It uses three models.
  Single-run test tasks number 47, from 2–16 per source, and fleet tasks
  are 85% EdgeBench and AlgoTune. Views with a flat future are dropped
  from S, which favours forecasters that predict gains. Even so, no
  LLM beat persistence. The task ordering is not paired-tested, and
  at a 10% cutoff ExtraTrees ties Opus 5 (0.65 vs 0.66). A wrong task
  statement served as well as the right one, so the ordering is read
  from the curves.
- **Retrieval gain is the store, not the reader.** FT-PFN with the same
  three neighbours matched the LLM. Random runs gave Sol nothing. The
  agent added nothing over a single call holding the same curves. What
  the paper shows is the value of a run database queried by
  configuration. That is close to [[literature/papers/wang2026language]],
  where in-environment records raised Opus 5's intervention ranking
  from Spearman 0.506 to 0.774.
- **Researcher degrees of freedom are disclosed, not removed.** The
  reader recipe was picked after test scores were seen. The agent
  question set was cut from a planned 447 after runs began. Contrasts
  are unadjusted for multiplicity. Invalid answers are dropped, so
  Opus 5 is scored on 822 strict / 1,181 lenient answers of 1,200. The
  matching, RL and community releases were not scanned for exposure.
  Each is stated in the appendix. None is likely to move the headline
  comparisons, given the D.3 check.
- **Consistent with neighbours.**
  [[literature/papers/srinivasan2026continue]] found coding-agent
  attempts unforecastable at 20k tokens within a task, while task
  difficulty is known before the run. App. M finds the same split on
  ML-research progress curves, which that note's limits flagged as
  untested. [[literature/papers/kanke2026rtaste]] found Opus 5.5
  under-confident on its own experiment outcomes. Here Opus 5
  forecast gains on 85% of flat stretches: optimistic on a different
  object.

## Trust signals

- **Credibility:** 4.
  - For:
    - CMU (corresponding), UIUC and UW.
    - Benchmark, scorer, trained adapters and training data released.
    - Test sets frozen by content hash before any model ran.
    - Lineage-clustered paired intervals throughout. Pre-specified
      tests and stop rules in the decision pilots.
    - Unusually complete self-criticism: exposure scope, recipe
      selection on test, the trivial-rule confound fixed by a second
      sweep, and a cleaned reader rerun.
  - Against:
    - Not peer reviewed.
    - Raw model answers and the run database are promised, not yet
      released.
    - Many sub-studies are small (6 + 4 sweeps, 47 agent test tasks, one
      mechanism in K.7) with unadjusted CIs.
    - Marin dominates pretraining and fine-tuning.
    - The authors thank Google DeepMind mentors, with no disclosed
      Google affiliation.
  - Not 5: preprint, partial artifact release, no independent
    replication. Not 3: the release and the design discipline are well
    above a typical preprint.

## Follow-up

- **Relevance:** 4.
  - This is the first direct measurement in the graph of whether an LLM
    can read a training run, or a research agent's progress curve, early
    enough to decide on compute. It bears on the keep/stop half of
    [[concepts/budget-as-ceiling]] and on
    [[concepts/spend-forecast-calibration]] (outcome forecasts at run
    vs task level).
  - Not 5: the decision evidence is retrospective and small, and the
    loop it argues for (launch, stop, continue under a budget) is
    proposed, not tested.
- **For this box (our inference).**
  - For a multi-run sweep, "keep the leader at 20%" or successive
    halving is the free default any LLM-judged early stop must beat.
  - Telling the reader what changed and when it acts is the input
    that paid.
  - Log densely, and keep runs with config, code and lineage. Sparse
    logs cost every method, and a database of past runs is what cut
    error.
- **Checks a future reader can run cheaply.**
  - When the raw answers ship, recompute Table 26's Marin regret for
    Opus 5 at m = 1 (0.193) against Sol's 0.010. Six sweeps decide it.
  - Check whether the fleet ordering's 0.72 vs ExtraTrees' 0.54 holds
    in a paired bootstrap over tasks.
- **Not in raw/.** The supplementary document (S1–S9: ablation tables,
  per-project RL errors, failure-detector extension, agent
  instructions) is an arXiv ancillary file. This note does not rely on
  it.
- **Candidates** (cited, not yet in the graph):
  - Meng et al. 2026, SLDBench v2: active scaling-law discovery
    (arXiv 2610.16297). Agents choosing which small runs to train
    extrapolate worse than when given all results upfront.
  - Hu et al. 2026, Neural neural scaling laws / NeuNeu
    (arXiv 2601.19831). The 20%-prefix protocol this paper follows.
  - Huang et al. 2026, Mechanism-driven monitors for preemptive
    detection of LLM training instability (arXiv 2606.28116).
  - OpenRSI Index (OpenRSI Foundation, 2026). Public research-agent
    self-improvement runs.
