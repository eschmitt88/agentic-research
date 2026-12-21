---
kind: paper
title: "PACE: Anytime-Valid Acceptance Tests for Self-Evolving Agents"
authors: ["ZayxShawn"]
institutions: ["Independent Researcher"]
year: 2026
venue: "arXiv 2606.08106 (cs.AI), v1 2026-06-06, preprint, 12 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2606.08106"
code_url: null    # none named; the gate is about ten lines (Algorithm 1)
citations: null
source: "raw/papers/shawn2026pace.pdf"
added: "2026-12-21"
relevance: 4
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/skill-library-lifecycle]]"
  - "[[concepts/budget-as-ceiling]]"
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/pass-at-k]]"
tags: ["acceptance-gate", "commit-gate", "e-process", "testing-by-betting", "anytime-valid", "mcnemar", "paired-evaluation", "false-commits", "dev-set-reuse", "prompt-evolution", "greedy-acceptance", "statistical-power", "gsm8k", "svamp", "arc-challenge", "qwen2.5", "small-models"]
---

# PACE: Anytime-Valid Acceptance Tests for Self-Evolving Agents

## TL;DR

A self-improving agent usually keeps an edit if the score on a small, reused
dev set went up. PACE replaces that rule with a sequential paired test. It
runs old and new on the same items, counts only the items where they differ,
and keeps the edit once the evidence passes a threshold. In small
prompt-evolution runs (Qwen2.5, 0.5B-3B), "keep if higher" made **13-21
commits a run when no real gain was available**, 72-100% of them false on a
separate audit set. PACE made 0 to 0.3.

Three things limit it. **A plain fixed-size McNemar test did the same job** in
the main tables. The "0% false" headline is 5 commits per model, all of one
planted, very large fix. And the error bound is per candidate, not per run,
which the paper says plainly.

## Claims

- The accept step is "uncontrolled adaptive multiple testing" on a reused dev
  set (§3).
- PACE keeps each candidate's false-commit probability at or below α at any
  stopping time (§4). It is **not a run-level bound**: expected false commits
  can grow by up to α per candidate.
- The new part is where the test is placed, "not the test itself (which is
  standard)" (§1).
- It works with any proposer or loop that gives paired outcomes. This is
  "argued, not shown" (Table 3).

## Methods

- **Test.** For each dev item where old and new differ, multiply the evidence E
  by 1.5 for a win and 0.5 for a loss (bet λ = 0.5). Commit when E ≥ 1/α = 20.
  Reject if the dev set runs out first. Ties are skipped.
- **Null.** "The candidate is not better": a win is at most as likely as a
  loss. There is **no loss margin**.
- **Data.** Dev n = 40, reused every round. Audit n = 120, disjoint, never seen
  by the accept rule, scored at temperature 0.
- **Labels.** A commit is false if its audit change is ≤ 0 (so "no change"
  counts), harmful if < 0.
- **Two regimes.** *Controlled*: a harmful instruction is planted, and the
  proposer can remove it for a large known gain (5 seeds). *Stochastic*: agent
  sampled at temperature 0.7, no large gain available (3 seeds, 35 steps in
  Fig. 2).
- **Rules compared.** Greedy; a fixed-size paired test; an online-FDR variant
  (stochastic regime, and one mention in §5.3); PACE.

## Results

All accuracy changes (Δ) are on the 120-item audit set.

- **Controlled, GSM8K (Table 1, 5 seeds).**

  | Model | Rule | Commits/run | False | Harmful | Δ |
  |---|---|---|---|---|---|
  | 1.5B | Greedy | 3.4 | 42% | 33% | +0.57 ± .03 |
  | | Fixed-size paired | 1.0 | 0% | 0% | +0.57 ± .04 |
  | | PACE | 1.0 | 0% | 0% | +0.57 ± .04 |
  | 3B | Greedy | 3.0 | 30% | 10% | +0.54 ± .30 |
  | | Fixed-size paired | 1.0 | 0% | 0% | +0.74 ± .04 |
  | | PACE | 1.0 | 0% | 0% | +0.74 ± .04 |

- **Stochastic, GSM8K (Table 2, 3 seeds).**

  | Model | Greedy commits / false / Δ | PACE | Fixed-size paired |
  |---|---|---|---|
  | 0.5B | 20.7 / 82% / −0.05 ± .03 | 0.3 / 33% / 0.00 | 0.3 / 33% / 0.00 |
  | 1.5B | 15.3 / 72% / −0.03 ± .07 | 0.3 / 33% / −0.01 | 0.7 / 67% / 0.00 |
  | 3B | 13.3 / 100% / 0.00 | 0 | 0 |

- **A smaller true gain (§5.1, 1.5B).** With about +0.18 available, PACE got
  +0.14 with 0% false. Greedy got the full +0.18 with 17% false.
- **Other tasks (Table 5, 3 seeds).** Same pattern on SVAMP and ARC-Challenge:
  greedy makes 12-16 commits a run with no gain available, PACE none.
- **Settings (Table 4, 1.5B controlled, 3 seeds).** α from 0.01 to 0.10 and dev
  size from 20 to 80 all give one commit, 0% false.
- **Cost.** About 18% fewer dev evaluations than greedy (1,712 vs 2,080, §5.1).

## What the gate asks for in evaluation runs

Computed by us from the published rule (α = 0.05, λ = 0.5).

- **The least evidence that passes is 8 wins and 0 losses.** Then 10-1, 11-2,
  13-3. A fixed-size exact test at the same α passes at 5-0.
- **At most 40 items per candidate, once in each arm**, so up to 80 runs if the
  incumbent is re-run.
- **Power depends on the win share among items that differ.** With 40 such
  items, the chance of a commit is 23% at a 60% win share, 68% at 70% and 97%
  at 80%. That is the best case here, since the whole dev set is 40 items and
  ties don't count.
- **Below a 63.1% win share, more data does not rescue it.** The bet is too
  large and the evidence shrinks on average. At 60%, even 400 differing items
  give about 45%. So the paper's advice to use "a larger dev budget" for small
  gains (§6) fails at the default bet. A smaller or adaptive λ is needed.

Compared with the two gates noted on the same day:

| | PACE | [[literature/papers/wang2026sage]] (SAGE) | [[literature/papers/shang2026when]] (VaG) |
|---|---|---|---|
| Items | up to 40, can stop early | the full validation set, size not given | 14 tasks × 3 runs |
| Least evidence to pass | 8 wins, 0 losses | 5-0 if λ = 1, 8-0 if λ = 2 (λ not given) | a tie (gate 1), one net extra pass (gate 2) |
| Error bound | per candidate | per comparison | none |
| Across rounds | not controlled | not controlled | not discussed |

## Critique / open questions

- **The sequential part is not shown to matter.** The fixed-size test ties PACE
  in every row of Table 1 and nearly so in Table 2. §4 says PACE "alone" holds
  0% false across the sweep "where the fixed-n and FDR variants degrade", but
  **Table 4 has no fixed-size column**. FDR gets two numbers in the text. The
  fixed-size test's cost is not reported either.
- **PACE's own commits in the noisy regime were false.** 0.3 commits a run over
  3 seeds is one commit, and a 33% rate averaged over runs means that commit
  was false. So 2 of 2 PACE commits in Table 2 were false (our reading). As a
  rate per candidate this is tiny (2 in about 315, if every run has 35 steps)
  and inside α. But "≈0% false" and "holds at baseline" are not exact: in
  Fig. 2b the PACE line ends just below baseline.
- **0 of 5 is weak evidence of zero.** The one-sided 95% upper limit is 45%
  (ours). It is also one easy decision repeated.
- **The 18% saving does not follow from Algorithm 1.** The printed loop stops
  early only on a commit, and PACE commits once a run. That saves at most 32 of
  40 items, against the 368 reported. There may be an unreported rule for
  giving up early.
- **The bound assumes items are fresh for each candidate.** Here the same 40
  items are reused, and earlier results on them chose the incumbent. The paper
  calls this "an empirical matter, not a theoretical claim".
- **The damage from greedy is modest.** Only 0.5B clearly drops (4.9 ± 3.0
  points, about 6 of 120 items, 3 seeds). 1.5B is −3.1 ± 7.0 and 3B is flat. The
  robust result is churn, not lost accuracy.
- **No harmful rate is given for the stochastic regime.** Edits that changed
  nothing count as false, so "72-100% false" is not "72-100% damaging".
- **Scope.** One author's own loop, one model family up to 3B, one unnamed
  proposer, prompt edits only, short single-answer questions.

### Held-out against development data

The split is sound: accuracy and false-commit labels come from the 120-item
audit set. Two cautions. The abstract calls the reused 40-item *dev* set "a
small held-out set", so "held-out" means two things in the paper. And the audit
set is small: one item is 0.8 points, so labels on near-zero edits are noisy.

### Do the hub's second-hand accounts hold?

Mostly yes.

- [[literature/papers/gao2026trustworthy]] and [[concepts/budget-as-ceiling]]:
  "bet 0.5, α = 0.05, no cross-round control" is **right**. Both list PACE's
  null as unreported. That was true of the TRUST paper, and **this paper
  settles it: a superiority null with no margin**. So TRUST's margin was indeed
  not matched by this baseline, unless TRUST's authors changed the null.
- [[literature/papers/hu2026winners]]: "e-process with its published fixed
  bet" is **right**. "Its reported degradation did not replicate" is fair, but
  the original claim is itself limited to the smallest model.
- [[literature/papers/so2026masked]]: gates like PACE "ask whether a gain is
  real" is **right**. PACE has no check on safeguards.
- [[literature/papers/qu2026propose]] calls it a fit for `/iterate` champion
  acceptance. That is **looser than the paper supports**: it needs paired
  per-item outcomes, and training-seed noise is shared by all items.
- The other mentions only list it as a candidate.

## Trust signals

- **Credibility:** 2. One author under a handle, no affiliation, no code, no
  review, 3-5 seeds. Held at 2, not 1: the test is standard and checkable by
  hand, the limits are stated candidly (Table 3), and two other groups have
  since run the rule as a baseline.

## Follow-up

- **Relevance:** 4. The source of a gate that several hub notes and one concept
  cite second-hand. It gives the per-decision rule in its simplest form. Not 5:
  TRUST and hu2026winners test the same rule on more data.
- **Read beside it.** [[literature/papers/hu2026winners]] found that strict
  gates rarely commit and did not improve whole runs. That matches the power
  numbers above. [[literature/papers/chettupalli2026certifying]] prices the
  same kind of test at tens to hundreds of pairs per skill.
- **What would change this note:** PACE against a fixed-size test at equal cost
  on small gains; an adaptive bet; code.
- **For this box (our inference).** If a loop gates edits on per-item outcomes,
  pairing and a pre-set threshold are what matter. An exact McNemar test on a
  fixed item count is the simpler choice, unless stopping early saves real
  money.
