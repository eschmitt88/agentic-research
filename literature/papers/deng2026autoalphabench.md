---
kind: paper
title: "AutoAlphaBench: Can an Agent Find Alpha that Survives the Future?"
authors: ["Kangcheng Deng", "Qixuan Yang", "Hui Cai", "Jiacheng Lu", "Xianwei Li", "Rui Sun", "Beidi Luan", "Jing Li", "Daxin Jiang", "Zuo Bai"]
institutions: ["StepFun", "Fudan University", "Shanghai Jiao Tong University", "FinStep"]
year: 2026
venue: "arXiv 2611.37610 (cs.AI), v1 2026-11-27, preprint (9-page main text, 7-page appendix)"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.37610"
code_url: null    # names only a homepage (https://auto-alpha.trade) and an "HTML release" of task records; no code or harness
citations: null
source: "raw/papers/deng2026autoalphabench.pdf"
added: "2026-12-01"
relevance: 3
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/evolutionary-search-grain]]"
  - "[[concepts/evolutionary-expansion]]"
tags: ["factor-mining", "quant-finance", "hypothesis-selection", "research-allocation", "direction-quotas", "history-access", "quality-diversity", "dev-test-gap", "sealed-holdout", "single-test-window", "rank-reversal", "opus-5.5", "descriptive-only", "author-model-wins"]
---

# AutoAlphaBench: Can an Agent Find Alpha that Survives the Future?

## TL;DR

Agents write executable stock-selection factors (Chinese A-shares; the
portfolio benchmark is the CSI 1000). Each task allows ≤ 5 development
backtests, then the agent commits one factor. A sealed held-out period
scores it as quality q (0–100). Four conditions vary what the agent knows
when it picks a hypothesis:
- **Easy:** a hypothesis is supplied.
- **Undirected:** each of 100 tasks is an independent free pick.
- **Directed:** a quota of 10 tasks for each of 10 directions.
- **Sequential:** tasks run in order, with earlier proposals visible.

Nine models, one batch of about 100 tasks per model and condition. That is
35 batches and 3,495 records. A campaign scores S = Q·√(D/100). Q is mean
quality and D is an evaluator-reported diversity statistic. The paper
prints the formula as "/100" (garbled in extraction?). We recomputed S from
Table 3 with √(D/100), and it matches all nine Undirected cells to 0.01
(our arithmetic).

Four results matter for this graph:

1. **Execution rank does not predict free-selection rank.** Easy scores span
   only 20.17–24.57. Undirected Q spans 5.58–34.37. Opus 5.5 is #1 on Easy
   and #9 on Undirected. Step 5 Preview, the authors' own model, goes from
   #5 to #1. Spearman ρ between the two is −0.217 over 9 models (Obs. 1).
   Easy against Directed gives ρ = 0.03 (our arithmetic). The Easy score
   is on a different scale, so only ranks compare.
2. **Opus 5.5's Undirected failure is one batch with a large dev-to-test
   gap** (Tables 5–6):
   - 75 of 100 proposals were liquidity hypotheses, under only 25 distinct
     idea names. The name HHI was 0.112, the highest of the nine.
   - All 100 submissions passed delivery and audit, and 63 scored q = 0.
   - Mean development Sharpe was 2.22 and test Sharpe −0.06. The gap of
     2.28 is the largest in the table.
   - The same model is #4 under Directed (Q 29.95, 12 zeros) and #1 under
     Sequential (S 16.66).

   "Low-yield hypotheses" therefore means one family in one test window.
   It is not a general allocation deficit.
3. **Assigning directions helped every model, and showing history traded
   quality for diversity.** Undirected → Directed raised S for 9 of 9
   models and Q for 7. The two that lost Q were the two best free
   selectors: DeepSeek fell from 33.86 to 30.06 and Step from 34.37 to
   32.53. Zero-quality tasks fell from 244 to 88 of 900 (our arithmetic).
   Directed → Sequential raised D and lowered Q in all 8 paired models,
   and S rose in only 4. Distinct idea names went to 98–100 per 100.
4. **"Survives the future" is a sealed later period, but it is never
   dated.**
   - The agent sees only development backtests and commits one artifact
     per task. That is HCE's one-look rule at task level.
   - The development and test dates are deferred: "Financial dates … must
     be verified … before a camera-ready description is finalized" (§3.2).
     The only dates given are the portfolio curves, January 2023 to
     September 2026.
   - There is one test window, from before the models' cutoffs. The paper
     lists "suspected training-data exposure" as unverified (App. G).
   - So this is a historical holdout, not post-submission data in
     [[literature/papers/qu2026propose]]'s sense.

## Claims

- Autonomous research has two separable parts: what to investigate and how
  to investigate it. Existing benchmarks measure the second.
- Rankings shift when the research problem is no longer supplied.
- Direction guidance yields "joint improvements in quality and diversity,
  with corresponding gains in downstream portfolio performance" (Obs. 2).
- More diversity, as in Sequential, comes with lower mean quality and
  limited portfolio gains (Obs. 3).
- The useful question is not whether agents repeat ideas, but whether they
  give their investigations to hypotheses with high expected incremental
  value. Repeating a productive family can pay (Step's realised-skewness
  family).

## Methods

- **Task (Eq. 1).** A proposal z ~ π(· | instruction, history), then an
  implementation f from z, development data and ≤ 5 backtest feedbacks,
  then q = V(f; D_test). The paper says Eq. 1 is "a conceptual
  decomposition … not a claim that the current release separately
  identifies the proposal and executor policies."
- **Conditions.** The paper calls them "not strictly nested single-variable
  interventions": prompts, task allocation, chronology and visibility
  change together.
- **Undirected is not one agent allocating a budget.** Each task "selects
  hypotheses independently". The 100 draws do not see each other. Campaign
  "allocation" is the model's sampling distribution over hypotheses.
  Directed stratifies that distribution, and Sequential conditions it on
  history.
- **Models.** Claude Opus 5.5, GPT-6.1 Sol, GPT-5.6 Sol, GPT-6 Astra,
  GLM 5.3, DeepSeek V4.1 Flash, Kimi K3.1 Pro, Step 5 Preview and HY4.
  DeepSeek has no Sequential batch. Hyperparameters, temperatures and
  token budgets are "to be verified".
- **Metrics.**
  - q is the evaluator's per-task score, which "already incorporates
    task-level assessment and validity rules". The paper never defines
    the payoff function.
  - D is "an effective-rank-like" statistic over factor returns. The
    authors say they "do not have the underlying stock-by-day factor-return
    matrices" and cannot recompute it.
  - Name concentration (HHI) uses literal normalised idea-name strings.
- **Statistics.** All cross-model tests are labelled exploratory (8–9
  configurations). There is no replicate batch and no interval on any
  cell.
- **Appendices E–F.** A "separately supplied" candidate-selection analysis
  on four or five models, with up to 10 candidate versions and about 8.5
  backtests each. It is not part of the 3,495-record result.

## Results

- **Medium conditions** (Table 3 and Table 1). Each cell is Q / D, with the
  zero-quality count in brackets.

  | Model | Undirected | Directed | Sequential |
  |---|---|---|---|
  | Opus 5.5 | 6.21 / 5.44 (63) | 29.95 / 21.88 (12) | 21.70 / 58.90 (20) |
  | GPT-6.1 Sol | 16.70 / 9.31 (37) | 29.20 / 20.17 (4) | 19.54 / 68.24 (14) |
  | GPT-5.6 Sol | 5.58 / 12.80 (60) | 21.18 / 29.12 (29) | 17.39 / 71.65 (27) |
  | GPT-6 Astra | 11.02 / 7.36 (25) | 32.27 / 15.05 (4) | 16.25 / 72.47 (15) |
  | GLM 5.3 | 21.77 / 21.29 (11) | 32.16 / 26.96 (6) | 16.41 / 73.15 (16) |
  | DeepSeek V4.1 | 33.86 / 12.68 (5) | 30.06 / 22.40 (5) | — |
  | Kimi K3.1 | 15.68 / 20.00 (23) | 26.73 / 26.27 (6) | 18.74 / 52.62 (14) |
  | Step 5 Preview | 34.37 / 16.38 (6) | 32.53 / 22.92 (2) | 17.99 / 63.85 (15) |
  | HY4 | 24.31 / 13.39 (14) | 24.35 / 32.25 (20) | 20.57 / 42.09 (13) |

- **Development vs test Sharpe, Undirected** (Table 5).
  - Mean development Sharpe was 2.24 and mean test Sharpe 0.81 across the
    nine (our arithmetic).
  - Per-model gaps ran 0.90–2.28.
  - At model level, development Sharpe still ranks test Sharpe
    (ρ = 0.87, our arithmetic). Opus is the outlier: seventh of nine on
    development, eighth on test.
  - The three largest gaps belong to the three most liquidity-concentrated
    campaigns: Opus (75% liquidity, gap 2.28), GPT-6.1 Sol (69%, 1.98) and
    Astra (53%, 1.77). Kimi (50%, 0.91) breaks the pattern (Table 6).
  - Under Directed the gaps shrink: development 2.39, test 1.52 (our
    arithmetic).
- **Concentration vs quality.** Literal-name HHI against Undirected Q gives
  ρ ≈ −0.75 over n = 9 (Fig. 7). Dropping Opus leaves −0.74 (our
  arithmetic), so Opus alone does not carry it.
- **Portfolios** (Table 2, descriptive).
  - Undirected → Directed raised excess return over the CSI 1000 for 8 of
    9 models. HY4 fell from +7.1 to +6.7 pp.
  - Best Directed: Step at Sharpe 0.96 (+20.7 pp) and Opus at 0.94
    (+19.5 pp).
  - The "median return 10.8% → 18.4%" in the text has no table behind it.
- **Candidate selection** (App. E–F, separate analysis).
  - Held-out score rises steadily with the number of development-selected
    versions k. Opus goes 18.78 → 24.68 → 26.16 at k = 1, 5, 10.
  - The best development score rises faster: 31.83 → 47.14. Development
    overstates held-out by 13.1 points at k = 1 and 21.0 at k = 10 (our
    arithmetic).
  - In this analysis Opus scores highest (official 25.93).
  - The k = 5 peak in model separation (mean |t| 2.06; bootstrap-best
    55.3%) is disclaimed by the authors as not evidence of an optimal
    budget.
- **Trajectory cases** (Table 4). mpu_004: development Sharpe 3.59, test
  −0.12, q = 0. volatility_09 (Directed): 4.79 / 4.05, q = 74.

## Critique / open questions

- **Against the digest entry: the full text supports less than the entry
  says.**
  - **"Separate hypothesis choice from execution."** The paper says it
    does not do this. Eq. 1 is "conceptual". The conditions "do not
    isolate proposal selection, execution, and history effects". The fix
    it names, "controlled proposal–executor assignments", was not run. No
    model's proposals were executed by another model.
  - **"Opus 5.5 repeatedly explores low-yield hypotheses."** True of one
    Undirected batch. There, "repeatedly" means independent draws landed
    in one family. No persisting agent chose to come back. The same model
    is #1 on Easy and #1 on Sequential S, and leads the App. F
    selection analysis.
- **Hypothesis choice or execution?** Opus's Undirected zeros come with
  the largest development-to-test gap (2.28). That is equally consistent
  with three readings:
  - weak hypotheses;
  - overfitting the ≤ 5 backtests (an execution failure);
  - a liquidity factor family that decayed in this one test window.

  GPT-6.1 Sol and Astra also concentrated on liquidity and show the next
  two largest gaps. With one undated test window, "alpha that survives the
  future" cannot separate a bad hypothesis from a regime shift against a
  family. The paper itself says that "observed research value depends on
  the evaluation period".
- **The paper reads as drafted from a results dashboard, not the
  backend.**
  - The authors "do not have" the factor-return matrices.
  - Dates and hyperparameters are deferred to camera-ready.
  - Table 4 is "from the source HTML". Fig. 8 omits "the original
    screenshot's additional unlabeled comparison curves".
  - App. E–F are "separately supplied".
  - App. G says mechanistic explanations "in Section 5" are "stated as
    future discriminating experiments". Section 5 contains none.
  - The Fig. 5 caption describes paired ΔD/ΔQ. The figure plots absolute
    Q against D.

  The quality function is never defined, and the diversity statistic is
  taken on trust.
- **Obs. 2 overstates its own table.** "Joint improvements in quality and
  diversity" is 9/9 for D and 7/9 for Q. The Q losses are the two models
  that selected best on their own.
- **Conflict of interest.** Step 5 Preview is StepFun's model, and the
  abstract names it as a productive explorer. On Undirected Q it ties
  DeepSeek (34.37 against 33.86, one batch each).
- **For the hub.** The one robust contrast is Directed against Undirected.
  Stratifying independent picks across 10 directions cut zero-quality
  outputs by about two thirds for every model (our arithmetic: 244 → 88).
  That matches [[literature/papers/karim2026explore]]: changing the choice
  set moves allocation. It also matches the proposal-level attractor in
  [[literature/papers/kanke2026rtaste]] and
  [[literature/papers/gurkan2026mutation]]: a model's unconditioned draws
  pile up in one family. History access (Sequential) is the closest
  analogue to `/propose` reading prior experiments. It bought diversity
  and cost quality, and Opus did best of all models there.

## Trust signals

- **Credibility:** 2.
  - For:
    - StepFun, Fudan and SJTU.
    - Denominators preserved (96- and 99-task batches flagged).
    - Every cross-model test labelled exploratory.
    - Limitations stated plainly: conditions not single-variable, no
      causal attribution.
    - Per-model diagnostics tabulated (Tables 3, 5, 6).
  - Against:
    - Preprint. No code, harness or task data; only a homepage and an
      "HTML release".
    - The quality function q is undefined, and D cannot be recomputed by
      the authors themselves.
    - Data dates, model settings and token budgets are left to
      camera-ready.
    - One batch per cell, no intervals, n = 9 models.
    - The authors' own model is highlighted.
    - Figure–caption mismatch.
  - Not 3: the evaluator is a black box even to the writers. Not 1: named
    labs, and the reporting is candid about its limits.

## Follow-up

- **Relevance:** 3.
  - It is the graph's first multi-model benchmark that varies the
    information available at hypothesis selection while holding a
    per-task execution budget fixed. It has Opus 5.5 data in every cell.
  - The Directed result is a second, independent instance of
    [[concepts/evolutionary-search-grain]]'s "change the choice set"
    finding.
  - It reports per-campaign dev-to-test gaps, which
    [[concepts/hce-evaluation]] keeps asking benchmarks for.
  - Not 4: the paper itself says it does not separate selection from
    execution. All contrasts are confounded condition comparisons, one
    batch each, against one undated test window, in finance.
- **Checks a future reader can run cheaply.**
  - Look at https://auto-alpha.trade for the development and test date
    ranges and a definition of q. Without them the "survives the future"
    title is untestable.
  - Check whether the HTML release gives per-task family labels. If so,
    Opus's liquidity zeros could be split from its non-liquidity ones.
    That is the hypothesis-vs-execution test the paper did not run.
- **Candidates** (cited, not yet in the graph):
  - Zhang, Yang and Meng 2026, Report2Alpha-Bench (arXiv 2611.27635).
    Multi-round hypothesis refinement on broker reports, with held-out
    factor-pool results. The paper calls it "particularly close".
  - Qian et al. 2026, Quant-Arena (arXiv 2610.30113). A frozen
    out-of-sample interval for agent trading strategies.
  - Wang et al. 2026, FactorMiner (arXiv 2602.14670). Experience memory
    across mining iterations.
  - Mo et al. 2026, AgentIdeaBench (arXiv 2609.07611).
