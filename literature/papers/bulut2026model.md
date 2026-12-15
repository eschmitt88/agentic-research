---
kind: paper
title: "Model or Scaffold? Decomposing the Ability of AI Coding Agents with Explanatory Item Response Theory"
authors: ["Okan Bulut"]
institutions: ["University of Alberta"]
year: 2026
venue: "arXiv 2611.41619 (cs.AI), v1 2026-11-30, preprint, 16 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.41619"
code_url: "https://github.com/okanbulut/mirtverse"    # opened 2026-12-15: R package; scripts and data in paper-agents/
citations: null
source: "raw/papers/bulut2026model.pdf"
added: "2026-12-15"
relevance: 3
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/harness-prescription]]"
tags: ["harness-vs-model", "scaffold", "variance-decomposition", "item-response-theory", "model-scaffold-interaction", "additivity-test", "leaderboard-analysis", "observational", "confounded-design", "adaptive-testing", "swe-bench-verified", "terminal-bench-2", "data-quality"]
---

# Model or Scaffold? Decomposing the Ability of AI Coding Agents with Explanatory Item Response Theory

## TL;DR

A reanalysis of two public leaderboards splits agent ability into model,
scaffold and model–scaffold pair. Where models and scaffolds actually cross,
**the model carries 81–91% of the variance, the scaffold 5–14% and the pair
4–5%**. The pair term is statistically needed on both benchmarks, so the best
scaffold does depend somewhat on the model. The shares describe leaderboards
that span several model generations (GPT-4 to Claude Opus 4.5 in the SWE-bench
core). A spread that wide makes the model look dominant almost by
construction, and says little about how much the harness matters among
today's frontier models.

## Claims

- The model–scaffold split is trustworthy only where the design crosses them
  (§8).
- Ability is not strictly additive, but the departure is small (§6.2, §7).
- Users "should still test a model in the scaffold they will deploy, because
  the pair term is never zero" (§8).
- A short adaptive test places a new run on the leaderboard scale (§6.4).

## Methods

- A cross-classified logistic mixed model: model, scaffold and pair as random
  effects on ability, tasks as random items. Fitted with standard software.
- **SWE-bench Verified:** 166 public runs × 500 tasks. 93 of 111 models appear
  in one scaffold only. The connected core, where both cross, is 35 runs, 10
  models and 10 scaffolds.
- **Terminal-Bench 2.0:** 143 runs, 62,682 attempts; core 98 runs, 26 models,
  18 scaffolds.
- A simulation checks that the variance shares are recoverable.

## Results

- **Shares (Fig. 2).**

  | Data | Model | Scaffold | Pair |
  |---|---|---|---|
  | SWE-bench, all 166 runs (confounded) | 53% | 38% | 9% |
  | SWE-bench, core | 81% [54, 93] | 14% [2, 39] | 5% [2, 14] |
  | Terminal-Bench 2, all runs | 88% [82, 93] | 8% [4, 14] | 4% [2, 6] |
  | Terminal-Bench 2, core | 91% | 5% | 4% |

  In the SWE-bench core the scaffold term alone is not significant (p = .11)
  while the pair term is (p < .001).
- **Prediction.** An unseen pair is predicted within 7.4 points (SWE-bench)
  and 4.1 points (Terminal-Bench) from its model and scaffold. The mean of
  the same model's other runs does about as well (7.2 and 4.9).
- **Reversals.** Two models run in the same two scaffolds swap order in 2 of
  15 comparisons, both with small gaps.
- **Adaptive testing.** 25 chosen tasks recover full-benchmark ability at
  r = .98.
- **Data quality.** Two of 41 checkable runs had broken task files. Left in,
  they inflated the pair variance more than fivefold.

## Critique / open questions

- **The share depends on the range of models.** In the SWE-bench core, cells
  run from 3% (a GPT-4 cell) to 79%. Restrict to models of similar
  strength and the model's share must fall. The paper does not report that
  cut, and it is the one that matters for choosing how to run a strong agent.
- **It cannot see the tier reversal.** The pair term mixes real interaction,
  unrecorded scaffold versions, attempt budgets and run noise, and no term
  links scaffold effect to model strength.
- **Observational.** Teams choose model and scaffold together and submit
  their best. "None of the effects is causal" (§8, the author's words).
- **Scaffold versions are merged into families**, so a rewrite of the same
  scaffold counts as noise.
- **No cost, no research tasks, and no current frontier model in the
  SWE-bench core.** The SWE-bench data stops in September 2026 and the Terminal-Bench
  data in May.
- **Against the digest and the 12-08 decline.** "81–91% of ability variance"
  is right and needs the range caveat. "No research-agent setting" is also
  right, and was not a reason to drop a measurement about harnesses.

## Trust signals

- **Credibility:** 3. A measurement specialist using a standard method, with
  recovery simulations, robustness refits, intervals and scripts plus data
  released. Single author, unreviewed, and the data is observational.

## Follow-up

- **Relevance:** 3. A third, independent method behind "the model sets most of
  the ability" in [[concepts/harness-prescription]]. It shifts no conclusion
  alone.
- **Cheap follow-up:** refit the released Terminal-Bench data on models within
  a narrow ability band, and add scaffold prefix size × model ability as a
  term. That would test the tier reversal on data that already exists.
- **Candidate** (title and abstract only): arXiv 2612.00693 audits the same
  two leaderboards and finds no top-20 entry whose records can certify a
  model-specific harness advantage.
