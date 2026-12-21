---
kind: paper
title: "Controlling False Discoveries via Auditing Scientific Agents"
authors: ["Ziang Liu", "Ryan Ye", "Yuan Sui", "Lauren Hyoseo Yoon", "Adriane Otopalik", "Yisong Yue", "Kristin Branson", "Jennifer J. Sun"]
institutions: ["Cornell University", "California Institute of Technology", "HHMI Janelia Research Campus"]
year: 2026
venue: "arXiv 2612.23740 (cs.AI), v1 2026-12-15, preprint, 39 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.23740"
code_url: null    # none named in the paper
citations: null
source: "raw/papers/liu2026controlling.pdf"
added: "2026-12-21"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/typed-claim-partition]]"
tags: ["false-discovery-rate", "multiple-testing", "benjamini-yekutieli", "benjamini-hochberg", "e-values", "holdout", "sample-splitting", "claim-registration", "confirmation-stage", "data-driven-discovery", "claude-code", "shinkaevolve", "autodiscovery", "antigravity", "popper", "plasmode", "synthetic-ground-truth", "permutation-test", "clustered-data", "expert-rating", "opus-5.5", "sonnet-5", "own-method-evaluated"]
---

# Controlling False Discoveries via Auditing Scientific Agents

## TL;DR

Five agent systems search a 50-column table for relationships and mark which
ones they would report. The truth is known, because the data are simulated
or have effects planted in them. **18–66% of what the agents report is
false.** The fix is old statistics applied outside the agent. The agent
registers a fixed list of 300 claims, and code tests each one once on data
the agent never saw, with a correction for the number of claims. False
claims fall to at most 1.3%.

The most reusable result is a two-by-two (Table 2). Unseen data without a
correction leaves 24–49% false. A correction without unseen data leaves
2–51%. **Only the two together get every agent under 5%.**

The price is lost true claims, 5.5–35% fewer for four of five agents. The
guarantee needs three things: data to set aside, claims in a form code can
test, and the right test. An ML experiment loop with a few seeds per arm
lacks most of this (see "Does it fit an ML loop?" below).

## Claims

- Agents find many true relationships but choose badly what to report
  (§5.1).
- "Controlling false discoveries requires both valid evidence and FDR
  correction" (§1). FDR is the false discovery rate, the expected share of
  reported claims that are false.
- An agent-designed validator does not supply valid evidence, even with a
  correction on top (§5.2).
- At equal FDR the audit reports the most true claims, and better explorers
  gain more, "so its value should grow as agents improve" (§5.3). The first
  half is measured. The second extrapolates from five agents.
- "Experts agree with the audit" on real data (§5.4).

## Methods

- **Protocol (§3, App. A).** The agent explores 500 rows. It submits exactly
  300 distinct claims, ranked, with a cutoff for what it would report. The
  list is then frozen. A separate program tests all 300 on 500 other rows
  and selects with Benjamini–Yekutieli (BY) at 5%, a correction that holds
  under any dependence between tests. The agent gets no result back.
- **Claim format (App. A.2).** Eleven types, such as correlation, group
  difference, interaction, trend. A claim names a type, variables, a
  direction and an optional filter or adjusters. Each type has one test
  fixed in advance. Only associations can be stated, not causes.
- **Tests (App. A.3).** Mostly permutation tests that shuffle the correct
  unit: the row, the cluster or the whole panel. A claim with fewer than 25
  units, or in a two-group test fewer than 10 in either group, counts as
  untestable and gets p = 1.
- **Truth.** Five synthetic settings, and eight "plasmodes" (real tables
  from fly neurons, health, galaxies and superconductors with effects
  planted). A claim counts as true if its population effect clears a very
  small floor.
- **Agents.** Claude Code with Opus 5.5 and with Sonnet 5, Antigravity
  (Gemini 3.8 Flash), ShinkaEvolve and AutoDiscovery (both GPT-5.4-mini).
  13 settings × 3 datasets × 3 runs, one run for AutoDiscovery: 507 runs.
  Another 39 runs put ShinkaEvolve on Gemini.
- **Intervals.** 95% bootstrap over the three datasets per setting, with
  settings held fixed.

## Results

- **Own report against audit (Table 1 for FDR, over 20 holdout draws; Table
  16 for true claims per run, on one holdout).**

  | Agent | FDR, own | FDR, audited | True, own | True, audited | Change (ours) |
  |---|---|---|---|---|---|
  | Claude Code, Opus 5.5 | 17.9% | 0.49% | 77.7 | 73.4 | −5.5% |
  | Claude Code, Sonnet 5 | 44.8% | 0.46% | 63.4 | 55.9 | −12% |
  | Antigravity | 63.5% | 0.57% | 64.1 | 41.5 | −35% |
  | ShinkaEvolve | 45.0% | 0.53% | 22.3 | 36.4 | +63% |
  | AutoDiscovery | 66.3% | 0.36% | 19.0 | 14.2 | −25% |

- **Which half does the work (Table 2; FDR in %).**

  | Agent | Seen data, p ≤ .05 | Seen data, BY | Unseen data, p ≤ .05 | Unseen data, BY |
  |---|---|---|---|---|
  | Opus | 62.4 | 51.2 | 24.4 | 1.0 |
  | Sonnet | 63.3 | 35.7 | 29.5 | 0.7 |
  | Antigravity | 72.8 | 38.5 | 35.9 | 0.4 |
  | ShinkaEvolve | 60.8 | 10.3 | 39.8 | 1.3 |
  | AutoDiscovery | 56.1 | 2.3 | 49.1 | 0.9 |

- **BY is stricter than it needs to be here.** Plain Benjamini–Hochberg (BH)
  on the same unseen data gives 2.5–5.0% FDR and 2–8 more true claims per run
  (Table 16). It has no guarantee under arbitrary dependence.
- **Agents compute corrections and then ignore them (App. E.2, Table 15).**
  Corrected p-values enter the cutoff rule in 119 of 534 runs and decide the
  reported set in 2. In the 109 runs where the model listed them and then
  picked its own cutoff, 48.5% of reported claims were false.
- **Handing the agent the holdout can make it worse (App. E.6, Table 21).**
  On three clustered datasets, one run each, Opus went from 25.0% to 72.1%
  false. Sonnet did not change (86.7% to 81.4%).
- **Following the right procedure with the wrong test still fails (same
  table).** Told to fix the list, test once and apply BY, Opus did so and
  reported 38.9% false. It tested rows as if independent when they came in
  clusters of ten.
- **An agent as validator (Table 3, Table 18).** POPPER, whose tests are
  written by GPT-5.4-mini, leaves 44.0% false, and 39.1% after correction. On
  the same claims a fixed permutation test with the same correction leaves
  0.4%. On data with no effects POPPER accepted 37 of 203 claims.
- **Holdout size buys yield, not safety (Table 20).** The share of true
  candidates confirmed goes from 24% at 100 rows to 75% at 500 and 93% at
  2,000 in one setting, and 8%, 39% and 67% in another. FDR stays below 0.8%.
- **Free-form claims, first try (App. E.7).** The agent writes its own test
  as code. The audit ranks its result on the holdout against its results on
  shuffled copies. On 12 synthetic datasets Opus stays below 1% false. For
  Haiku 5.5, which ignored the repeated measurements in all 83 tests, this
  cut FDR from 10.9% to 0.8%.
- **Real fly data (Table 4, App. F).** Three neuroscientists rated 110 claims
  from Sonnet runs, blind to the holdout. They believed 57% ± 15 of
  audit-kept claims, 21% ± 9 of those passing only the single test, and 13%
  ± 7 of those failing it. On a reserve split 84%, 51% and 12% reached the
  stated effect size.

## Does it fit an ML loop?

This section is our inference. The paper tests no ML experiment, and its
unit is always a data row, cluster or panel.

- **What the audit needs, and what a loop has.**

  | Needed | Here | ML loop with few runs |
  |---|---|---|
  | Unseen units | 500 fresh rows, free | seeds cost a training run each; test items are plentiful |
  | A frozen list of claims | 300 | often one "best" config, or tens of comparisons |
  | A test matched to the unit | fixed per claim type | must choose seeds, items or tasks |
  | No feedback | the audit runs once, at the end | the next experiment depends on the last result |

- **With seeds as the unit, it would report almost nothing.** The tester
  refuses groups under 10. Without that floor, the smallest possible
  one-sided p for 3 against 3 seeds is 1/20, and for 5 against 5 it is 1/252
  = 0.0040. With 10 registered claims, a lone real win needs p ≤ 0.0017
  under BY or 0.005 under BH (our arithmetic). So 3 seeds can never pass
  alone, and 5 can pass only under BH and only if the arms do not overlap.
  Tests that assume a distribution need fewer seeds but rest on that
  assumption.
- **With test items as the unit, it works and says less.** A paired test
  over a thousand items has power. It shows that *this trained artifact*
  beats that one, not that the method does.
- **What carries over.** At the end of a chain, register every claim that
  will be reported, not just the best score. Test the list once on `test/`,
  in code, with one correction across the list. That extends the existing
  final pass. It does not support testing inside the loop.

## Critique / open questions

- **The audit uses twice the data, and no arm controls for that.** The agent
  sees 500 rows and the audit adds 500 more. "Matched FDR" compares the audit
  with a correction on the 500 explored rows. No arm gives the agent all
  1,000. The false-claim result does not depend on this, since own reports
  stay bad at 2,000 rows (Table 19; ShinkaEvolve and scripted agents only).
  The yield advantage may.
- **The matched comparison is chosen with the answer key.** Each rule gets
  its best threshold "after the fact" using the true labels (App. D). The
  body says "in hindsight" and the abstract does not. The gain is at
  most 26% more true claims per run (Opus 84.8 against 69.0, §5.3). Measured
  as a share of the true candidates found, it is 15–16% for the Claude agents
  and under 4% for ShinkaEvolve and AutoDiscovery. AutoDiscovery's interval
  includes zero (Fig. 5, read from the plot).
- **Two of the five "own reports" are partly the authors' construction.**
  ShinkaEvolve and AutoDiscovery have no cutoff of their own. The authors
  wrote ShinkaEvolve a fitness function that rewards an uncorrected 5%
  cutoff on seen data, and treated AutoDiscovery's "surprising" flag as a
  report (App. C.3). So 45% and 66% describe those wrappers too. The one
  agent that gains true claims (+63%) is ShinkaEvolve, whose cutoff kept only
  34% of what it found.
- **The averages hide a wide range (Table 14).** Own reports run from 0.4%
  false (Opus, where nearly everything is related) to 95.1% (Antigravity).
  The mean over agents on clustered data is 81%. The paper does not say
  whether agents were told that rows were clustered. If not, that number is
  partly missing information. The 18–66% is a property of this mix of
  settings and of asking for 300 claims.
- **The agents were not told an error target** in the main runs. The only
  test of telling them is Opus on three datasets, where it did not help
  (25.0% to 32.1%).
- **The yield cost is concentrated where real data are dense.** On dense
  superconductor data Antigravity falls from 116.1 to 28.7 true claims (Table
  14). The mean loss understates this.
- **Expert agreement is weaker evidence than it sounds.** Raters saw the
  exploration p-value, and its median was 0.095, 0.0025 and 0.000025 across
  the three classes, so ratings and audit may both track that. Agreement
  between raters on belief is κ = 0.33. They knew the source study. They left
  43% of audit-kept claims unbelieved. The step from "fails" to "passes one
  test" is not significant for belief.
- **The holdout is spent after one audit.** The agent cannot learn from the
  result. The authors suggest a reusable holdout and do not test one. For an
  iterating loop this is the main obstacle.
- **The guarantee is an average.** One run can exceed 5%. It is only
  approximate for the claim types with asymptotic tests (App. A.4).
- **Small samples in the side studies.** POPPER is one list per setting, on a
  weaker model than the one that wrote the claims. The holdout-access test is
  six datasets with one run per condition.
- **Next to the hub's other notes on this.**
  [[literature/papers/gunsilius2026inference]] corrects one claim after
  selection by replaying the agent. This paper avoids the problem by setting
  data aside. [[literature/papers/eldridge2026multiplicity]] found that a
  procedural prompt cut false reports for frontier models when the tool
  supplied or named the right statistic. Here Opus followed the procedure and
  failed because its own test was wrong. Both point the same way: let code
  supply the test.

## Trust signals

- **Credibility:** 3. Reputable groups, exact ground truth, a tester whose
  error rate was measured in 166 settings, a simulated p-hacker and an
  all-null control, and stated limits. Held at 3: unreviewed, no code or data
  named as released, and the authors evaluate their own protocol.

## Follow-up

- **Relevance:** 4. It isolates the two halves of the rule in
  [[concepts/hce-evaluation]] (unseen data, and a correction for the number
  of looks) against known truth, on Claude Code. Not 5: the task is
  association mining in tables, and transfer to ML experiments is our
  inference.
- **What would change this note:** an arm that explores all 1,000 rows; an
  audit over ML claims with seeds or tasks as units; a reusable holdout
  inside a loop.
- **Candidates** (cited, not in the graph):
  - Miao, Pritchard and Zou 2026, "The agentic garden of forking paths"
    (arXiv 2607.01507), on agents picking the best-looking tests.
  - Huang et al. 2025, POPPER, the agentic validator tested here.
