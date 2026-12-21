---
kind: paper
title: "SAGE: A Statistical Acceptance Gate for Self-Evolving Agents"
authors: ["Yihao Wang", "Linhan Xia", "Rui Liu", "Zhaofeng Zhang", "Hongyu Wu", "Yang Yang", "Jinglu He", "Yu Guo", "Kai Lei"]
institutions: ["Peking University", "University of Oklahoma", "Imperial College London", "University of Michigan", "Tencent", "University of Edinburgh", "Xunce Technology", "GienTech Technology"]
year: 2026
venue: "arXiv 2609.36043 (cs.AI), v1 2026-09-28, preprint, 10 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2609.36043"
code_url: null    # none named in the paper
citations: null
source: "raw/papers/wang2026sage.pdf"
added: "2026-12-21"
relevance: 3
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/skill-library-lifecycle]]"
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/pass-at-k]]"
tags: ["acceptance-gate", "skill-evolution", "skillopt", "mcnemar", "exact-binomial-test", "paired-evaluation", "regression-rate", "regression-cap", "asymmetric-loss", "optimizers-curse", "validation-reuse", "unreported-hyperparameters", "no-variance-reported", "livemathematicianbench", "officeqa", "spreadsheetbench", "searchqa", "alfworld", "deepseek-v4", "glm-5.2", "minimax-m3", "qwen3.6"]
---

# SAGE: A Statistical Acceptance Gate for Self-Evolving Agents

## TL;DR

SAGE replaces the accept rule in SkillOpt, which keeps a skill edit if the
average validation score rises. SAGE compares old and new item by item. It
keeps the edit only if wins outweigh losses by a set factor, an exact test
finds the wins reliable, and few already-solved items break. The paper reports
a higher final score than SkillOpt in all 20 model-benchmark settings (+8.73
points on average) and no measured regressions in 13 of them.

**The rule is sensible; the evidence for it can't be weighed.** The paper gives
no validation-set size, no values for its three settings, no number of accepted
edits, no seeds and no intervals. It does not say which data the final scores
or regression rates come from. Most of the gain (6.20 of 8.73 points) comes
from the variant *without* the statistical test.

## Claims

- An average can rise while an edit breaks items the skill already solved (§1).
- Picking the best score on a small noisy set is biased upward, the
  "Optimizer's Curse" (§1).
- SAGE "commits only a subset of the baseline's edits" and equals the baseline
  at (λ, α, τ) = (1, 1, 1) (abstract, §3.3).
- Its benefit grows with how often the baseline regresses (§5.1).
- To the authors' knowledge, the accept step "has not been explicitly studied
  under evaluation noise" (§2).

## Methods

- **Ledger.** Run the current skill and the edited skill on the same validation
  items. Count wins w (newly solved) and losses ℓ (newly broken).
- **Accept only if all three hold (Eq. 11):**
  1. w − λℓ > 0, with λ ≥ 1, so a loss costs at least as much as a win;
  2. a one-sided exact binomial test of w out of w + ℓ against λ/(1+λ) gives
     p < α. At λ = 1 this is the exact McNemar test;
  3. broken items are at most a share τ of those the current skill solves.
- **Setup.** The SkillOpt optimizer proposes every edit; only the gate changes.
  Both arms get the same number of proposals and token cost. Five benchmarks,
  four open-weight models.
- **Ablation arm C1.** The paired criterion without the significance test.

## Results

- **Regression rate (Table 1).** Share of already-solved items that an accepted
  edit breaks, baseline → SAGE:

  | Model | LiveMath | Spreadsheet | SearchQA | OfficeQA | ALFWorld |
  |---|---|---|---|---|---|
  | DeepSeek-V4 | 36.5 → 0 | 16.6 → 0 | 4.8 → 3.7 | 42.8 → 0 | 2.5 → 1.9 |
  | GLM-5.2 | 27.5 → 0 | 19.2 → 0 | 2.4 → 2.4 | 38.7 → 0 | 9.6 → 5.1 |
  | MiniMax-M3 | 39.4 → 0 | 13.5 → 0 | 5.9 → 1.3 | 45.6 → 0 | 4.4 → 0 |
  | Qwen3.6 | 35.6 → 0 | 20.2 → 0 | 3.0 → 2.7 | 39.0 → 0 | 7.2 → 4.4 |

- **Final score (Table 2), mean over four models (averages by benchmark are
  ours).**

  | Benchmark | SAGE − SkillOpt | of which C1 | Baseline regression rate |
  |---|---|---|---|
  | LiveMath | +15.4 | +12.3 | 34.8% |
  | OfficeQA | +12.8 | +8.9 | 41.5% |
  | ALFWorld | +6.8 | +4.5 | 5.9% |
  | SearchQA | +6.0 | +3.8 | 4.0% |
  | SpreadsheetBench | +2.6 | +1.4 | 17.4% |
  | All 20 settings | +8.73 | +6.20 | |

- **Largest named example.** DeepSeek-V4 on LiveMath: 34.15 → 46.58 (C1) →
  48.78 (SAGE).
- We checked the 8.73, 6.20 and 2.53 averages against Table 2. They are right.

## What the gate asks for in evaluation runs

- **Every validation item, for every candidate, in a paired run.** No early
  stop and no repeat runs are described. The set's size is not given.
- **Least evidence that passes (computed by us at α = 0.05).** With λ = 1: 5
  wins and 0 losses, then 7-1 or 9-2. With λ = 2: 8-0, then 12-1 or 15-2. With
  λ = 3: 11-0. The paper gives neither λ nor α, so which row applied is
  unknown.
- **The set must hold that many items that change.** On a small validation set
  a strict SAGE rejects nearly everything.
- [[literature/papers/shawn2026pace]] has a table comparing this with PACE and
  VaG.

## Critique / open questions

- **The number of accepted edits is missing, and it is the key number.** A gate
  that accepts nothing has a 0% regression rate. Thirteen exact zeros could
  mean clean edits, very few edits, or a cap τ near zero. The higher final
  scores suggest some edits passed, but the paper does not say how many.
- **A lower regression rate is partly built in.** Condition 3 caps this
  quantity on the validation set. The paper does not say if Table 1 was
  measured there or on test data.
- **The statistical test is the smaller part.** C1 gives 71% of the gain (ours).
  At λ = 1 with no cap, C1 would be the baseline rule, so its gain must come
  from λ or τ. Those are the settings tuned on held-out data. The baseline has
  no matching tuning reported.
- **"Benefit scales with regression risk" does not fit the table.**
  SpreadsheetBench has the third-highest baseline regression rate and the
  smallest gain. SearchQA and ALFWorld regress least and gain more than twice
  as much. The text looks only at DeepSeek-V4, where the pattern is also broken
  by SpreadsheetBench (16.6%, +3.66) against ALFWorld (2.5%, +6.34).
- **One cell breaks the mechanism.** GLM-5.2 on SearchQA has the same
  regression rate under both gates (2.4%), yet SAGE scores 8.37 points higher.
  Fewer regressions can't explain that. Run-to-run noise or a different edit
  path could.
- **No seeds or intervals.** Ranking first in 20 of 20 is unlikely by luck if
  the settings are independent, but no single gap can be judged.
  [[literature/papers/zeng2026resolution]] measured run-to-run SDs of 1.0-3.7
  points on SpreadsheetBench, OfficeQA and ALFWorld. The 2.53-point step from
  C1 to SAGE is in that range.
- **The biggest gains are on benchmarks with known shortcuts.** The same note
  found that the released SkillOpt-Lite setups for LiveMathematicianBench and
  OfficeQA carry shortcuts that a one-sentence rule or a repaired grader
  largely explains. SAGE does not discuss this. We can't tell which graders it
  used.
- **"A subset of the baseline's edits" holds for one decision only.** After the
  first different decision, the two runs hold different skills and see
  different proposals.
- **No error control over the run.** The authors say so: the bound is per
  comparison and the validation set is reused.
- **PACE is not cited.** [[literature/papers/shawn2026pace]] put a paired
  McNemar-style gate at the accept step three months earlier. No other
  statistical gate is compared.

### Held-out against development data

- What the paper calls the "held-out validation set" is the **development
  set**: the gate reads it at every step.
- §3.2 says "the test set is unseen during the whole optimization process". Table
  2 is headed "Final scores" and never says it is the test set. That is the
  likely reading, not a stated one.
- λ, τ and α "are tuned on held-out data only". The paper does not say if this
  is the validation set or a third split.
- No validation score is reported beside a final score. So the paper's central
  claim, that validation gains fail to transfer under the old gate, is **not
  measured**.

### Do the hub's second-hand accounts hold?

[[literature/papers/so2026masked]] lists SAGE among gates that ask whether a
gain is real or the child is safe now. That holds. SAGE also caps broken items,
but only items the validation set contains, so a masked deletion could still
pass (our inference). [[literature/papers/chettupalli2026certifying]] only notes that it had no
hub note.

## Trust signals

- **Credibility:** 2. Known universities and a clean, checkable rule, with some
  limits stated. But no code, seeds, intervals, dataset sizes, hyperparameter
  values or acceptance counts, and one stated trend that its own table does not
  support. The results can't be reproduced from the paper.

## Follow-up

- **Relevance:** 3. On an active theme, and useful for the design of the rule:
  a separate price and a cap for broken items. It moves no concept, because the
  numbers can't be weighed.
- **What would change this note:** accepted-edit counts, validation sizes and
  settings; three or more optimizer runs per cell; PACE or plain McNemar as an
  arm.
- **For this box (our inference).** Worth copying: print wins and losses
  separately for any skill or rule edit, and set the cost of a loss before
  looking. Not worth copying yet: any effect size from this paper.
- **Candidates** (cited, not in the graph): Ni et al. 2026, Trace2Skill (arXiv
  2603.25158); Träuble et al. 2021, backward-compatible prediction updates
  (NeurIPS), an earlier treatment of "do not break what worked".
