---
kind: paper
title: "The Winner's Curse in Recursive Self-Improvement"
authors: ["Erfan Darzi", "Buse Demir"]
institutions: ["Harvard University", "Massachusetts Institute of Technology"]
year: 2026
venue: "arXiv 2612.35155 (cs.AI), v1 2026-12-21, preprint, 23 pages (10 main text with references starting p.10, appendices A–C)"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.35155"
code_url: null    # no code, data or artifact statement anywhere in the paper
citations: null
source: "raw/papers/darzi2026winners.pdf"
added: "2026-12-28"
relevance: 4
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/evolutionary-expansion]]"
  - "[[concepts/budget-as-ceiling]]"
  - "[[concepts/pass-at-k]]"
tags: ["winners-curse", "optimizers-curse", "accept-rule", "cross-fitting", "double-estimation", "single-split-holdout", "reusable-holdout", "self-improving-agent", "scaffold-evolution", "best-of-k", "candidate-fan-out", "keep-precision", "selection-bias", "validation-reuse", "humaneval-plus", "aider-polyglot", "claude-sonnet-4", "gpt-4o", "internal-consistency"]
---

# The Winner's Curse in Recursive Self-Improvement

## TL;DR

A self-improving agent that tries K edits and keeps the top scorer
overstates that edit's value. Double-Checked Acceptance splits the
validation tasks in half, picks a winner on each half, scores it on the
other, and commits on the average. The estimator argument is sound for one
step on fresh tasks. The headline is empirical: **+6.6 to +8.8 points of
held-out solve rate over greedy** after 15 steps, 12 paired runs per setting.

On the two questions asked of this paper:

- **Held-out tasks are unseen by the accept rule.** Each run splits the
  benchmark into 64 validation tasks and 100 or 161 disjoint held-out ones.
  They come from the same benchmark, and the paper does not say what the
  proposer is shown.
- **Each p-value rests on 12 paired runs**, and we reproduce all sixteen K = 8
  tests from the printed counts. The 12 are re-splits of one
  164- or 225-task benchmark, so any two held-out sets share about 61% or 72%
  of their tasks. "48 paired runs" is the four settings pooled.

**Treat the size of the gain as unconfirmed.** The baseline quoted is the
weaker of two greedy arms, the reported greedy figures are hard to reconcile
with each other, and [[literature/papers/hu2026winners]] found no whole-run
gain from select-then-confirm on a reused set.

## Claims

- Greedy acceptance overstates each step by 3.9–4.4 points at K = 8;
  Double-CF stays within [−0.54, +0.23] (Table 1).
- Averaging both halves has lower error than a single split: for equal
  candidates, 0.60–0.68 of its MSE (Proposition 1).
- More candidates hurt greedy and help Double-CF (Table 4).
- Consensus (both halves must pick the same edit) commits a neutral edit with
  probability at most 1/K when all edits are neutral (Theorem 1).

## Methods

- **Loop.** Sonnet 4 and GPT-4o on HumanEval+ (164 tasks) and Aider Polyglot
  (225). Each step proposes K = 8 scaffold edits, scores them on the same 64
  validation tasks, and commits one or none. 15 steps, 12 runs.
- **Rules at equal validation cost.** Greedy with margin 0 or one task
  ("AIDE²"); reusable holdout; a sequential gate; a 50/50 split; Double-CF
  as Argmax (take the better-confirmed winner) or Consensus.
- **Metrics on the held-out split.** Final solve rate; keep-precision (share
  of commits that raise the held-out count); per-step bias, averaged over all
  15 steps before the gate.
- **Tests.** Sign-flip permutation over 12 pairs, Wilcoxon and t-intervals
  (Table 5). Per-run held-out counts at K = 8 are printed (Table 6).

## Results

- **Held-out solve rate, % (Table 1, K = 8).**

  | Rule | HE+ Sonnet 4 | HE+ GPT-4o | Polyglot Sonnet 4 | Polyglot GPT-4o |
  |---|---|---|---|---|
  | Unmodified base | 79.92 | 77.42 | 45.08 | 23.34 |
  | Greedy, margin 0 | 81.08 | 77.67 | 46.84 | 27.85 |
  | Greedy, one-task margin | 79.00 | 75.67 | 46.07 | 22.67 |
  | Reusable holdout | 82.42 | 78.33 | 50.98 | 27.02 |
  | Sequential gate | 83.83 | 80.08 | 50.57 | 27.64 |
  | Single split | 81.17 | 77.50 | 49.90 | 27.17 |
  | Double-CF, Argmax | 86.17 | 84.00 | 52.95 | 30.33 |
  | Double-CF, Consensus | 87.08 | 82.25 | 54.24 | 31.47 |

- **Against a single split (Table 5).** At K = 8 the gain is +3.05 to +6.50.
  Three of eight cells have p < 0.05, none on Polyglot. At K = 16, three of
  eight. Pooled over 48 pairs: +4.83 (Consensus), +4.43 (Argmax).
- **Fan-out (Table 4, mean of the four settings, our average).** Gain over
  base:

  | K | Greedy | Argmax | Consensus |
  |---|---|---|---|
  | 2 | +4.0 | +4.3 | +4.0 |
  | 4 | +3.7 | +5.3 | +5.5 |
  | 8 | −0.6 | +6.9 | +7.3 |
  | 16 | −1.7 | +8.1 | +7.8 |

- **Overfit gap.** Greedy on HE+ with Sonnet raises validation from 81.4% to
  95.2% in 8.42 commits while held-out stays at 79.0% (p.8).
- **Pool size (p.22; Polyglot, Sonnet 4, no tests).** At 128 validation tasks
  the lead over greedy shrinks to +1.4 to +3.8 points, from +6.6 to +9.1 at
  64.

## Critique / open questions

- **The quoted baseline is the weaker greedy arm in all four settings.**
  Against margin-0 greedy the gains are +3.6 to +7.4 (Consensus) and +2.5 to
  +6.3 (Argmax), with no test reported. Against the best non-split rule in
  each column they are +2.0 to +3.9, also untested (our subtraction).
- **The greedy numbers strain against each other.** The paper counts K × m
  executions per step (p.8), so the parent's score is reused, not re-run, and
  the total of 8.96 × 10⁶ matches that count exactly (our check). Validation
  gains then add up along the chain:
  - 13.8 points over 8.42 commits is 1.05 tasks per commit, barely the
    margin. Committed steps overstate by about 1.7 points each on average.
  - The mean over all steps is reported as +4.24. The uncommitted steps would
    then have to overstate by about 7.4 each. Selection noise should do the
    opposite and be largest where the edit was accepted.
  - In our toy simulation of a reused 64-task pool, a mean bias near 4 appears
    only when every edit is harmful, and then greedy commits once or twice,
    not eight times.
  An unstated re-run of the parent would resolve it. Without code this cannot
  be settled.
- **The guarantee does not cover the experiment.** The theory needs fresh
  tasks each step. The runs re-split the same 64 tasks 15 times. The authors
  say so for the method in general (p.9) but not beside the results.
- **"28–51% lower MSE" is Consensus only.** Argmax is 16–50% (Table 4).
- **"12 independent runs" are independent trajectories, not independent
  task samples.** The intervals describe re-splitting these two benchmarks.
  They don't cover new tasks.
- **Nothing shows what was evolved.** No example edit, prompt, base scaffold,
  or cost. The stated 2.5 × 10⁷ executions include about 14 million Sonnet 4
  agent runs (our count). At 1,000 output tokens each that is over $200,000 at
  list price, which the paper does not mention.
- **Best-of-K is the whole setting.** With one candidate per step both halves
  pick the same edit and Consensus is plain greedy with a margin. At K = 2
  there is no gain over greedy.
- **Against the digest entry (item 3).** Its numbers match the abstract.
  "Over 12 independent runs" needs the qualifier above, and "3.1–6.5 over a
  single-split holdout" is significant in three of eight cells.

## Trust signals

- **Credibility:** 2. Two authors with Harvard and MIT affiliations,
  unreviewed, no code or data, no account of cost or of the edits. The proofs
  and the printed per-run counts count in its favour (our recomputed p-values
  match to the digit). The unexplained tension in the greedy arm keeps it from
  a 3.

## Follow-up

- **Relevance:** 4. A cheap accept rule for the best-of-K step, on an active
  question in [[concepts/hce-evaluation]] and
  [[concepts/evolutionary-expansion]]. Not 5: the empirical size is not safe
  to build on, and the diagnosis is already in the hub.
- **For this box (our inference).**
  - What is safe to take is the estimator. If several candidates are scored
    on one per-example validation set, select on one half, score on the other,
    swap, and quote the average. It costs no extra runs.
  - It does not apply to a one-candidate `/iterate` cycle.
  - It does not refresh a reused split. Keep the final claim on data the
    chain never touched.
- **Compare:**
  - [[literature/papers/hu2026winners]]: 20 generations on a reused set, K = 4,
    pre-registered. Select-then-confirm failed to beat greedy over whole runs
    and won only one decision at a time on fresh items. That conflicts with
    this paper's result. Hu's is the better documented of the two.
  - [[literature/papers/zeng2026resolution]]: in-loop gains vanish on
    re-evaluation, and one-rollout selection is at chance.
  - [[literature/papers/jalaian2026measure]]: per-decision error control does
    not make a chain's reported gain trustworthy.
- **What would change this note:** released code, or an independent run of
  Double-CF against margin-0 greedy with fresh tasks at the end.
- **Also cited and in the graph:** [[literature/papers/bertran2026fits]]
  (compression and generalization in ML research agents).
