---
kind: paper
title: "The Economics of LLM-Driven Program Search: What Model, Method, and Budget Achieve"
authors: ["Tuyen (Harry) Tran", "Raffay Hamid"]
institutions: ["Meta"]
year: 2026
venue: "arXiv 2612.04951 (cs.AI), v1 2026-12-03, preprint (28-page main text, 41 pages with appendices A–F)"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.04951"
code_url: null    # No release named for this study. It runs the public OpenEvolve 0.3.2, CodeEvolve 0.3.1 and ShinkaEvolve 0.0.5 (App. F footnotes); its own controls, tasks, evaluators and run logs are not released.
citations: null
source: "raw/papers/tran2026economics.pdf"
added: "2026-12-07"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/evolutionary-expansion]]"
  - "[[concepts/evolutionary-search-grain]]"
  - "[[concepts/hybrid-model-backends]]"
  - "[[concepts/budget-as-ceiling]]"
tags: ["compute-matching", "token-accounting", "net-tokens", "token-rate-units", "evolutionary-search", "greedy-search", "parallel-greedy", "independent-sampling", "best-parent", "openevolve", "shinkaevolve", "codeevolve", "headroom-screen", "task-saturation", "shared-scoring-environment", "model-vs-method", "bradley-terry", "strong-first-handoff", "model-cascade", "backtracking", "restarts", "diminishing-returns", "held-out-tasks", "claude", "codex", "qwen", "ale-bench-lite", "nanogpt-recipe"]
---

# The Economics of LLM-Driven Program Search: What Model, Method, and Budget Achieve

## TL;DR

A controlled grid of model × search method × compute budget for LLM
program search. It uses 20 tasks in six domains, three published
evolutionary systems (OpenEvolve, ShinkaEvolve, CodeEvolve, run from
their released code) against four simple controls (Independent Sampling,
Random-Parent, Greedy, Parallel Greedy), and nine models in three
families (Claude, Codex, Qwen). Every proposal comes from a coding-agent
CLI, and every program is re-scored in one shared environment. Cost is
counted three ways: attempts, net tokens (fixed tool prompt removed) and
TRU (list-price-weighted tokens).

Four results matter for this graph:

1. **Half the tasks cannot rank methods.** A headroom rule fixed in
   advance classes 10 of 20 tasks as saturated, circle packing among
   them. On those, a Friedman test separates no methods.
2. **The cost unit decides the leader, and at equal tokens the archive
   machinery buys nothing clear.** Per attempt, an evolutionary system
   leads for Codex (CodeEvolve) and Qwen (ShinkaEvolve). ShinkaEvolve
   and CodeEvolve use 1.6–4.3× the median net tokens per run. At equal
   net tokens no published system is clearly better than Greedy or
   Parallel Greedy in any family (18 pairings: 10 favour a greedy method
   clearly, 8 level).
3. **Building on the best program does pay over fresh sampling.**
   Greedy clearly beats Independent Sampling for Claude and Codex in all
   three units (net win +0.42 to +0.47). Qwen shows no clear difference.
   **This is the opposite of [[literature/papers/oved2026llm]]'s "a fresh
   sample is almost as good"**, so the two papers agree that archive-heavy
   evolution is over-credited but disagree about whether search beats
   sampling.
4. **Model before method, and a cheap model can finish what a strong one
   starts.** Per net token, the strongest-vs-weakest model gap (77–95%
   win chance) exceeds the best-method-vs-sampling gap (66–82%) for
   Claude and Qwen, and matches it for Codex. Strong-first handoff
   (Opus 5.5 for 30 attempts, then Haiku 4.5) kept quality at 0.41× the
   TRU. Its net tokens were level and its total tokens 1.44× higher, so
   the saving is a price ratio, not less work.

## Claims

- "At equal computational cost, no evolutionary system is clearly better
  than Greedy Search and Parallel Greedy Search" (abstract, §4.2).
- "The computational cost unit decides which method leads." With Codex,
  CodeEvolve ranks first per attempt and Parallel Greedy first per token
  (§1, §4.1).
- "On headroom tasks and with stronger models, search earns its
  computational cost": Greedy beats Independent Sampling for Claude and
  Codex. The earlier null results (Gideoni et al. 2026; Li 2026) used
  one model at a small budget, or small open models at matched calls
  (§4.2).
- "A stronger model achieves more than a better search method for Claude
  and Qwen, and about as much for Codex" (§5.2).
- "A larger compute budget gives diminishing returns": 1,000 → 3,000
  attempts tripled cost "with no clear improvement" (§6.1).
- Restarts "never beat one 300-attempt run" (§6.2).
- BG beats Greedy on unseen tasks. SFG "keeps the strong model's quality
  at less than half the computational cost". SFPG "matches the quality of
  Parallel Greedy Search and the open systems at 0.16–0.70 times their
  price-weighted computational cost" (abstract, §7).
- Practitioner order: "model first, a simple greedy loop second, compute
  budget last" (abstract, §8).

## Methods

- **Methods (Table 2, Table 20).** All seven run 300 attempts per run. An
  attempt means a coding agent proposes a program, the evaluator scores
  it, and the method picks the next parent.
  - *Independent Sampling*: always from the seed program, no scores, no
    history.
  - *Random-Parent*: a uniformly random earlier valid program, with its
    scores and feedback.
  - *Greedy*: the best program so far, replaced only on a strictly
    higher score.
  - *Parallel Greedy*: four greedy chains of 75 attempts. Every 10
    attempts the overall best is copied into the weakest chain.
  - *OpenEvolve 0.3.2*: MAP-Elites with 5 islands; parent, 3 top,
    2 diverse and 2 inspiration programs in the prompt; 1 call per
    attempt.
  - *CodeEvolve 0.3.1*: 5 islands (10 on three tasks per its paper),
    tournament selection, inspiration crossover, prompt rewriting.
  - *ShinkaEvolve 0.0.5*: weighted archive of 40, crossover at 20%,
    meta-recommendations.
  - Controls reply with a full program. The published systems mostly
    reply with diffs. Their extra calls (prompt rewriting,
    recommendations) are billed.
- **Proposers (§3.3, App. F).** Claude (Haiku 4.5, Sonnet 4.6, Opus 4.7,
  Opus 5.5), Codex (GPT-5.6 Luna, Sol), Qwen (3.5-9B, 3.6-27B, 3.8-27B,
  self-hosted). One coding tool per family, held fixed. **Claude models
  run "with thinking off, low reasoning effort"** and 16,384 output
  tokens. Codex and Qwen get 32,768. No temperature is set. A call may
  take up to 840 s, an attempt 2,700 s, an evaluation 360 s (900 s for
  ALE-Bench Lite).
- **Tasks (§3.2, App. C).** 20 tasks in six groups: math constructions,
  performance engineering, ML design (NanoGPT Recipe, NAS-Bench-201,
  Optimizer Search), control, black-box optimization, programming.
  13 of 20 are re-created with the authors' own instances, data or
  simulator, partly against memorization. Seed programs are 20–119 lines.
- **Headroom screen (§3.5).** All four Claude models × all 7 methods,
  1 seed (28 runs per task). A task is saturated when at least half its
  runs end within max(2 × repeat noise, 1%) of the seed-to-best range of
  the best run. The rule was fixed in advance. An exact sign test (Holm
  over 20) never contradicts it but cannot decide four tasks.
- **Design (Table 4).** The second stage runs 6 headroom tasks (ALE-Bench
  Lite, Autocorrelation 1 and 2, Eigenvalues, NanoGPT Recipe, Topology
  Optimisation) × 9 models × 7 methods × 5 seeds. That would be 1,890
  runs, and §5.1 cites 1,887 (our arithmetic). Side tests:
  - strong start (5 tasks, Sonnet and Opus 5.5);
  - compute budget (3 tasks, Sonnet, up to 3,000 attempts);
  - restarts (3 development tasks, Sonnet);
  - unseen-task tests of BG, SFG and SFPG (6 tasks, 8 seeds; 4 tasks,
    5 seeds for SFPG).
- **Cost units (§3.4, App. D).**
  - Net tokens: Σ(I − F + O), where F is the coding tool's fixed prompt,
    measured once per model. Input is 86–95% of net tokens, so net
    tokens "mainly measure how much context a method sends".
  - TRU: list price at 2026-10-11 relative to 1,000 Haiku 4.5 input
    tokens, full input rate, no cache discount. Prices in TRU per 1k
    input / output: Haiku 1/5, Sonnet 3/15, Opus 4.7 5/25, Opus 5.5 4/20,
    Luna 0.2/1.2, Sol 4/20. Qwen has no TRU.
  - Matched cost: every run in a task × model × seed group is read at the
    total cost of the group's cheapest run. The expensive methods are
    therefore read part-way through their runs.
- **Statistics (§3.4).**
  - Relative advantage z: a method's distance from the group mean in
    group SDs, averaged over groups.
  - Net win: share of paired wins minus losses.
  - "Clear" means the 95% intervals of both the mean difference and the
    net win exclude zero.
  - Intervals: 2,000 bootstrap resamples of whole tasks.
  - Model vs method effects: an additive Bradley-Terry fit on run-level
    contests within a task. It assumes a method's effect is the same for
    every model in a family.
- **Shared scoring environment (App. A).** Each published system's
  evaluator loaded its own NumPy 2.5.2 and thread settings (ShinkaEvolve
  192 threads). The controls used NumPy 2.0.2 and one thread. On
  Eigenvalues, a timing task, the same seed program scored 0.119, 0.097
  or 0.081 depending on which method evaluated it. All 188,838 Eigenvalues
  programs from 539 runs were re-scored post hoc. ALE-Bench Lite and both
  autocorrelation tasks were re-scored too, with a largest change of
  0.15%, inside repeat noise.
- **Refinements (§7).**
  - *BG*: Greedy until 20 attempts bring no new best, then up to four
    side lines from other top programs. With strong models every prompt
    also asks for a structural change, so the two changes are confounded.
  - *SFG*: Opus 5.5 for attempts 1–30, Haiku 4.5 for the other 270.
  - *SFPG*: the same handoff in each of Parallel Greedy's four chains, so
    120 of 300 attempts use the strong model. Pairs Opus 5.5 → Haiku 4.5
    and Sol → Luna.
  - All settings were frozen on development tasks before the unseen-task
    runs. **Four of the six "unseen" tasks are also second-stage grid
    tasks**, so "unseen" means unseen by the refinements' design, not by
    the choice of Parallel Greedy as SFPG's base.

## Results

- **Saturation (Table 3, Table 16, App. B).**
  - Saturated: Cartpole, Circle Packing, Coding Exercises, LABS, Min-Max
    Distance, NAS-Bench-201, Reward Function Search, Software Repair,
    Sorting Network, TSP. On them 64–89% of runs tie the best run.
  - On five of them, a Friedman test separates models on all five and
    methods on none, and the model separation disappears without Haiku.
  - Even on headroom tasks, one seed separates methods only on ALE-Bench
    Lite (Holm p 0.024). Ranking needs several seeds.
- **Cost per run (§4.1, Table 5, Figures 4–5).**

  | Family | Method | Net tokens (× group median) | Score at 300 attempts | Score at 1× median net tokens |
  |---|---|---|---|---|
  | Claude | ShinkaEvolve | 3.24× | 0.883 | 0.865 |
  | Claude | CodeEvolve | 2.41× | 0.878 | 0.866 |
  | Claude | OpenEvolve | 1.00× | 0.823 | 0.821 |
  | Claude | Greedy | 1.00× | 0.869 | 0.869 |
  | Claude | Parallel Greedy | 0.98× | **0.892** | **0.892** |
  | Codex | ShinkaEvolve | 4.27× | 0.868 | 0.796 |
  | Codex | CodeEvolve | 2.90× | **0.885** | **0.855** |
  | Codex | OpenEvolve | 2.30× | 0.793 | 0.762 |
  | Codex | Greedy | 0.99× | 0.838 | 0.838 |
  | Codex | Parallel Greedy | 0.98× | 0.829 | 0.829 |
  | Qwen | ShinkaEvolve | 3.95× | **0.809** | 0.740 |
  | Qwen | CodeEvolve | 1.61× | 0.764 | 0.746 |
  | Qwen | OpenEvolve | 1.29× | 0.767 | 0.744 |
  | Qwen | Greedy | 0.98× | 0.787 | 0.783 |
  | Qwen | Parallel Greedy | 0.94× | 0.792 | **0.792** |

  - Score is share of the task range, from 0 (median seed program) to 1
    (the family's best run). Independent Sampling and Random-Parent are
    not in the table.
  - With Claude, the median run uses 16.3M net tokens (ShinkaEvolve),
    11.2M (CodeEvolve) and 4.6M (Parallel Greedy), or 82,600 / 55,860 /
    33,200 TRU. Parallel Greedy is about 15k net tokens per attempt (our
    arithmetic).
  - When the group's cheapest run ends, ShinkaEvolve has made a median
    107 (Claude) and 111 (Codex) of its 300 attempts, CodeEvolve 127 and
    145, Parallel Greedy 216 and 264. With Qwen it is ShinkaEvolve 69
    against Parallel Greedy 206.
  - Pooled at 300 attempts, ShinkaEvolve is +0.022 ± 0.019 of task range
    above Greedy. It needs 2.37× the net tokens to reach Parallel
    Greedy's final score (95% from 1.07×, no upper bound: 10.7% of
    resamples never reach it). OpenEvolve never reaches either greedy
    method's final score.
- **Ranking by unit (Figure 3, Table 17).**
  - Per attempt: Parallel Greedy leads for Claude (+0.44 z; ShinkaEvolve
    and CodeEvolve +0.33), CodeEvolve for Codex (+0.64), ShinkaEvolve
    for Qwen (+0.35, not clear).
  - Per net token: Parallel Greedy first in all three families (+0.59,
    +0.49, +0.40), with intervals above zero.
  - Per TRU: Parallel Greedy first for Claude (+0.50), and level with
    CodeEvolve for Codex (+0.42 vs +0.40).
  - With Codex at cache prices (Table 15), CodeEvolve falls to +0.24 and
    Greedy rises to +0.34. No clear result changes. Independent Sampling
    is last per TRU at −0.61 [−1.12, −0.20]. Claude cannot be re-priced,
    because most of its adapters logged total input only.
- **Greedy vs the published systems and vs sampling (Table 6), per net
  token:**
  - Parallel Greedy over ShinkaEvolve / CodeEvolve / OpenEvolve:
    - Claude +0.28 / +0.36 / +0.39 (the latter two clear);
    - Codex +0.27 / +0.30 / +0.43 (OpenEvolve clear);
    - Qwen +0.40 / +0.46 / +0.52 (all clear).
  - Greedy over Independent Sampling: Claude +0.43 ± 0.17, Codex
    +0.47 ± 0.20, Qwen +0.18 ± 0.47 (not clear). Per attempt: +0.45,
    +0.47, +0.36.
  - Per attempt, no published system has a clear net win over Greedy in
    any family.
  - Per-task picture (Figure 6): at equal cost, Parallel Greedy has the
    highest mean on 4 of 6 tasks with Claude and 3 of 6 with Codex. "On
    several tasks the leading methods lie within 0.01 of the task range."
- **Best parent (§4.3, Figure 7, Table 18).**
  - Attempts on the current best raise the best score 3.48× [1.82, 7.11]
    (Codex) and 3.10× [2.27, 4.36] (Qwen) as much per net token as
    attempts on another parent, from the same 10-attempt window. Claude
    gives 3.83× [0.99, 9.91].
  - n = 16,744 / 26,909 attempts, 62% / 61% on the best parent.
  - The ratio favours the best parent by construction. The authors read
    it as practical benefit, not as a causal effect.
- **Strong start (Figure 8).** From programs that had already closed
  about 90% of the headroom (100 pairs, 200 runs), 83% of runs still
  improve above noise (median +0.063 of task range). The first rewrite
  delivers 75% of the final gain from the weak seed and 18% from the
  strong start, so the large first step is repair of a weak seed.
- **Parallel chains (Figure 9, Table 18).**
  - Claude: Parallel Greedy minus Greedy +0.021 [+0.012, +0.035] of the
    task range, clear in every unit.
  - Codex: −0.009 ± 0.029 in the grid. In the separate matched-token
    test (30 task-seed clusters) it is +0.055 ± 0.044 of headroom,
    p 0.017.
  - Qwen: no clear gain.
- **Model vs method (Table 7, Table 8, Table 19), win chance per net
  token:**

  | Family | Strongest vs weakest model (both Independent Sampling) | Parallel Greedy vs Independent Sampling | Average method vs Independent Sampling |
  |---|---|---|---|
  | Claude (Opus 5.5 vs Haiku) | 95% [84, 99] | 82% [79, 88] | 75% [69, 82] |
  | Codex (Sol vs Luna) | 77% [57, 94] | 75% [61, 88] | 62% [49, 78] |
  | Qwen (3.6-27B vs 3.5-9B) | 91% [86, 97] | 66% [43, 84] | 53% [34, 72] |

  - Parallel Greedy was named best after the results, so the authors
    call its column an upper estimate of the method effect.
  - Claude first stage (15 tasks, 1 seed, 420 runs): the model leads in
    every unit. Per TRU it is 91% [84, 96] against Parallel Greedy's 74%.
  - **Per TRU, Codex's cheaper model is level with the stronger one**
    (Sol −0.12 z, Luna +0.12 z). For Codex, "model first" holds per net
    token but not per unit of list price.
- **Budget (Table 9).** Sonnet, 3 tasks, Greedy and BG, 5 seeds (4 for
  one cell).
  - 1,000 → 3,000 attempts roughly triples TRU (e.g. NanoGPT Greedy
    66k → 199k) with no clear gain. Topology Optimisation BG went from
    150k to 624k TRU for +0.014 ± 0.016.
  - 300 → 1,000: of six steps, only NanoGPT BG's +0.007 ± 0.006 has an
    interval that excludes zero (our reading of Table 9).
  - A 3,000-attempt run took 1.07–2.42 days.
- **Restarts (§6.2, Figure 13).** Sonnet, Greedy, BBOB, HPO Surrogate and
  Optimizer Search, 5 seeds.
  - Splitting 300 attempts into 3 × 100 or 6 × 50 cold restarts never
    beat one run. On Optimizer Search, 3 × 100 ends clearly below it.
  - Pooled final quality is level. Area under the cost-return curve is
    clearly worse for 3 × 100 (−0.078 ± 0.036 of headroom, 15 groups).
- **BG (§7.1).** Sonnet, 6 unseen tasks, 8 seeds (48 runs per method):
  +0.029 ± 0.019 of headroom over Greedy at equal cost, finishing at
  0.968 vs 0.937. The Codex transfer rests on one group. Without it the
  net win is +0.28 ± 0.28, not clear. Qwen shows no clear difference.
- **SFG (§7.2, Table 10).** 4 unseen tasks × 8 seeds; Sorting Network
  and LABS finish before the handoff.

  | Measure | Opus 5.5 alone | SFG | Ratio [95% CI] |
  |---|---|---|---|
  | Mean final share of headroom closed | 0.954 | 0.981 | 1.028 [1.010, 1.049] |
  | Median net tokens per run | 3.22M | 2.97M | 0.92 [0.86, 1.12] |
  | Median TRU per run | 25,120 | 10,320 | 0.41 [0.39, 0.46] |
  | Total tokens incl. fixed prompt | – | – | 1.44 [1.41, 1.53] |

  - A Haiku call averages 22,614 input and 2,038 output tokens, against
    13,831 and 1,462 for an Opus 5.5 call. Haiku's tool sends a larger
    fixed prompt and Haiku writes more.
  - **The quality edge is mostly one task.** NanoGPT Recipe 0.868 →
    0.980. The other three are 0.991 → 0.996, 0.998 → 0.998 and
    0.950 → 0.961 (Figure 16).
- **SFPG (§7.3, Table 11, Figure 17).** 4 unseen tasks, 5 seeds,
  20 groups per family.
  - Rank: first in every unit with Opus 5.5 → Haiku (+0.93 z per TRU).
    With Sol → Luna it is first per TRU and per net token, and second
    per attempt behind CodeEvolve (+0.65).
  - At equal TRU it leads Parallel Greedy and each published system by
    0.4–3.7 points of headroom. **No interval of the mean difference
    excludes zero.** At end of run the differences are −0.5 to +2.4
    points.
  - Cost ratios (SFPG / other, median TRU): 0.63 and 0.42 against
    Parallel Greedy; 0.15–0.64 against the published systems in
    Table 11. The abstract's "0.16–0.70" does not exactly match Table 11.
  - "Most of the advantage comes from the number of attempts per TRU":
    when the first run ends, SFPG has made 282 / 271 attempts against
    CodeEvolve's 87 / 74 and ShinkaEvolve's 78 / 56.
  - NanoGPT Recipe: the cheaper model is the better proposer. Haiku
    reaches 0.94–0.95 in 30 attempts and Luna 0.97. Opus 5.5 reaches
    0.87–0.90 after 120 attempts and stops improving by attempt 34 in
    9 of 10 runs.

## Critique / open questions

- **Against the candidates-file entry (item 5): at on the summary,
  below on the "Why".**
  - Correct: 20 tasks, 6 domains, 7 methods (3 + 4), 9 models, half the
    tasks saturated, "no evolutionary system is clearly better than
    Greedy or Parallel Greedy" at equal cost, "up to 4.3×" (ShinkaEvolve
    with Codex, 4.27×), model over method for Claude and Qwen, and
    diminishing returns.
  - Small errors: "Authors: 3" is wrong. There are two, and the PDF
    metadata splits "Tuyen; Tran". "Per attempt, an evolutionary system
    leads" holds for Codex and Qwen only. For Claude, Parallel Greedy
    leads per attempt too.
  - The "Why" overstates. It calls this "the second independent source
    for 2610.23977". On the shared narrow claim, that archive-heavy
    evolution is over-credited when compared per proposal, it is. On
    2610.23977's sharper claim, that fresh sampling is nearly as good as
    evolution, **it disagrees**. Greedy clearly beats Independent Sampling
    for Claude and Codex, and Independent Sampling is last per TRU for
    Codex. So it is not a second source that "evolution's advantage
    vanishes". It is a source that the *extra machinery over a
    one-parent hill climber* buys nothing clear.
  - The "Why"'s budget-split answer for hybrid-model-backends ("spend on
    the model before the method") holds per net token. Per TRU it fails
    for Codex (Sol and Luna level), and Claude ran with thinking off at
    low effort.
  - Missing from the entry: SFG/SFPG (the paper's own method), the
    shared-environment re-scoring, the restart null, and the absence of
    code.
- **Independence from [[literature/papers/oved2026llm]] (2610.23977).**
  - The author lists are disjoint: Meta (2) against IBM Research (4).
  - The systems differ. Here the published OpenEvolve, ShinkaEvolve and
    CodeEvolve run from their own code, with coding-agent CLI proposers.
    Oved re-implements OpenEvolve, EvoX and AdaEvolve in SkyDiscover with
    single-call API proposals.
  - The overlap is OpenEvolve (different implementations), Haiku 4.5,
    and circle packing. Circle packing is classed saturated here and
    excluded from method ranking. Oved's other four tasks (PRISM,
    Cloudcast, transaction scheduling, Heilbronn) are absent.
  - This paper cites the same authors' companion 2609.19799 ("Evolution
    or illusion?") in related work and Table 1. It does not cite
    2610.23977, and no data or code is shared. The two are independent
    evidence from the same research conversation.
- **Agreement and disagreement on mechanism.**
  - *Agree, cost side.* An evolve prompt carries archive programs, and
    that context is the cost. Oved found 4.6–7.2× per proposal over a
    fresh sample. Here ShinkaEvolve and CodeEvolve use 1.6–4.3× the group
    median net tokens per run, and input is 86–95% of net tokens. Both
    conclude that per-proposal comparisons flatter archive-heavy methods.
  - *Disagree, value side.* Oved: on gpt-5-mini, evolution ≈ fresh
    sampling on 4 of 5 tasks at equal tokens. Here: building on the best
    program beats fresh sampling for 2 of 3 families, about 3× per net
    token per attempt.
  - *Disagree, size of the currency effect.* In Oved, token matching
    moved the mean ratio by 0.02, because sampling had saturated, and the
    scorer audit did the work. Here the unit reverses the Codex ranking,
    because the cheap comparator (Greedy) is itself iterative and has not
    saturated.
  - *Different scorer corrections.* Oved removes exploits by
    re-execution. This paper fixes library and thread differences
    between evaluators and runs no exploit audit.
  - *A tempting reconciliation fails.* "Coding-agent operators here,
    single calls there" does not explain the gap. At about 15k net
    tokens per Parallel Greedy attempt (our arithmetic) the attempts here
    are shallow, near Oved's proposal size and far below
    [[literature/papers/ishibashi2026effective]]'s 54K–465K per
    individual. Task headroom is the better candidate (our inference).
    This paper screens for it, and Oved's sampling arm saturating on four
    tasks suggests little of it there. Untested.
- **Both papers judge the expensive arm early.** Matched cost here
  means reading every run at the cheapest run's total. ShinkaEvolve is
  scored at a median 107–111 of its 300 attempts, Oved at about a fifth
  of each run. Neither shows evolution at its full budget against a
  cheap method extended to the same cost. The budget test (Greedy
  1,000 → 3,000 flat) suggests greedy would not gain much from the
  extension, so ShinkaEvolve's +0.022 at 300 attempts may be real, at
  2.4× the tokens.
- **The scores are selection scores.** The best evaluator score is both
  the selection signal and the reported outcome, as in Oved. No task
  has a held-out re-score except where the evaluator itself hides tests
  (Software Repair, saturated). No exploit audit is reported, and on
  timing tasks the environment re-scoring is the only check.
- **Claude is a low-effort backend here.** "Thinking off, low reasoning
  effort" for all Claude models. The hub's effort sections (see
  [[concepts/hybrid-model-backends]]) found effort can move rankings more
  than the model. "Opus 5.5 beats Haiku by 95%" is a statement about
  both at low effort with thinking off. The model-vs-method ordering at
  effort settings people actually run is unmeasured.
- **The additive Bradley-Terry fit hides an interaction it cannot
  test.** The model effect is measured with Independent Sampling, the
  method effect on the weakest model, and the fit assumes no
  model × method interaction. The parallel-chains result (helps Claude
  and Codex, not Qwen) and the Greedy-vs-sampling result (clear for two
  families, not Qwen) are exactly such interactions. The authors say the
  method column is an upper estimate because Parallel Greedy was chosen
  post hoc.
- **SFG's quality gain is one task, and its saving is a price ratio.**
  The 1.028 quality ratio is mostly NanoGPT Recipe, where Haiku is
  simply a better proposer than Opus 5.5 under Greedy. Net tokens are
  level and total tokens are 1.44× higher. The 0.41× is the 4:1 Opus:Haiku
  list price applied to similar work. Under cache pricing or a
  subscription plan, the saving would be re-sized (the paper says the
  TRU results could move; it re-prices only Codex).
- **SFPG is "matches at lower cost", not "beats".** Every interval of the
  lead includes zero at equal TRU and at the end of the run. Its base,
  Parallel Greedy, was chosen on the second-stage grid, and four of its
  four evaluation tasks are grid tasks.
- **Saturation is a useful screen with a coarse instrument.** The rule
  is pre-fixed and principled. But it is applied to 28 single-seed runs
  per task, cannot decide four tasks by sign test, and "headroom" is
  relative to the best run among those 28, not to a known optimum.
  Circle packing is labelled saturated against a reference that
  [[literature/papers/ishibashi2026effective]] exceeded. That is
  saturated for this budget and harness, not for the problem.
- **The environment finding is the cleanest new result for evaluation
  practice.** The same seed program scored 0.119, 0.097 or 0.081
  depending on which method's evaluator process ran it. Our inference:
  any arm comparison whose arms each run their own evaluator process is
  confounded on timing tasks until scores are recomputed in one
  environment. This is the environment-side counterpart to Oved's
  exploit audit.
- **Not shown.**
  - ML-research loops with GPU training per evaluation. The ML-design
    tasks here are CPU-scale (a one-block NumPy transformer on 400k
    tokens).
  - Exploit rates.
  - Variance of the archive systems at their full budgets.
  - Restarts beyond one model, one method and three development tasks.
  - Any released artifact.

## Trust signals

- **Credibility:** 3. Two Meta authors and an unreviewed preprint four
  days old, with no released code, logs or task suite. The design is
  unusually careful, but none of it can be re-derived.
  - For:
    - A large grid (about 1,887 second-stage runs plus first-stage and
      side tests) over three model families, with the published systems
      run from their released code, not re-implemented.
    - Pre-fixed headroom rule. Refinements frozen before unseen-task runs.
    - A dual "clear" criterion (mean difference and net win). Task-level
      bootstrap that keeps seeds and models together.
    - Three cost units reported side by side. Codex re-priced at cache
      rates.
    - All 188,838 Eigenvalues programs re-scored in one environment.
    - Negative and narrow results reported as such: restarts, SFPG's
      zero-including intervals, the fragile Codex BG result, Claude's R
      interval reaching 1, Parallel Greedy named best after the fact.
  - Against:
    - No code, tasks, evaluators or logs. 13 of 20 tasks are re-created
      by the authors.
    - Claude runs at low effort with thinking off.
    - The main comparison rests on six tasks. The intervals on net wins
      are about ±0.3, so "level" is weak evidence of equality, as the
      authors say.
    - Selection scores only; no exploit audit.
    - Small inconsistencies: the abstract's 0.16–0.70 against Table 11's
      0.15–0.64; Figures 8a/8b are cited in §5.1 for what Figure 10
      shows.
  - Not 4: no code or artifacts, and not peer reviewed. Not 2: a major
    lab, a large controlled design, and a limitations section that
    names most of the caveats above.

## Follow-up

- **Relevance:** 4. It is the broadest controlled comparison in the graph
  of model, method and budget for LLM program search. It adds material
  evidence to [[concepts/evolutionary-expansion]] (archive machinery shows
  no clear gain over a one-parent hill climber at equal tokens, while
  hill climbing clearly beats fresh sampling for two of three families),
  [[concepts/evolutionary-search-grain]] (a second measure of the
  context price, plus the best-parent ratio),
  [[concepts/hybrid-model-backends]] (model before method per net token;
  strong-first handoff saves list price, not work) and
  [[concepts/budget-as-ceiling]] (more attempts and cold restarts did not
  pay; the unit decides the leader). Not 5: no ML-research loop with
  GPU-bound evaluation, Claude at low effort, and no artifacts.
- **Cheap checks a future reader could run if artifacts appear.**
  - Re-read the archive systems at full budget against Greedy extended
    to the same tokens.
  - Run an exploit audit on the best programs of the timing tasks.
  - Rerun the Claude model-vs-method grid at medium or high effort.
- **For the hub's pairing with oved2026llm.** Treat it as two sources for
  "per-proposal comparisons over-credit archive-heavy evolution", and as
  conflicting sources on "fresh sampling is nearly as good as search".
- **Candidates** (cited, not yet in the graph):
  - Gideoni, Risi, Gal 2026, "Simple baselines are competitive with code
    evolution" (arXiv 2602.16805). Independent Sampling and Random-Parent
    match ShinkaEvolve on nine math-bound problems.
  - Li 2026, "Dictionaries, not Darwin" (arXiv 2607.04108). Evolution no
    better than sampling for equation discovery at matched calls.
  - Gupta et al. 2026, "Automated discovery has no universally superior
    harness" (arXiv 2607.18235).
  - Chen et al. 2026, FrugalEvo (arXiv 2610.03675), a strong planner with
    a cheap implementer; and Luo et al. 2026, RelayEvolve (arXiv
    2608.05651), a cheap-to-strong population handoff. Both run the
    handoff opposite to SFG.
  - Tanveer 2026, LEVI. Search design standing in for a larger model.
  - Oved et al. 2026, "Evolution or illusion?" (arXiv 2609.19799), the
    work this paper actually cites from the Oved group.
