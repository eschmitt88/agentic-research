---
kind: paper
title: "Rules, Not Roles: Evolving Mechanisms for Collective Search in Multi-Agent MLE"
authors: ["Jie Wu", "Qian Li", "Yixiong Zou", "Cong Xiang", "Yangru Huang", "Xun Liu", "Xin Xu", "Haibin Lv", "Jianyong Wang", "Jun Zhang", "Jie Jiang"]
institutions: ["Tencent", "Huazhong University of Science and Technology", "Tsinghua University"]
year: 2026
venue: "arXiv 2612.28492 (cs.MA), v1 2026-12-16, preprint, 16 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.28492"
code_url: null    # no code or artifact link in the PDF
citations: null
source: "raw/papers/wu2026rules.pdf"
added: "2026-12-22"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/async-worker-pool]]"
  - "[[concepts/hierarchical-delegation]]"
  - "[[concepts/evolutionary-expansion]]"
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/shared-substrate-contagion]]"
  - "[[concepts/harness-prescription]]"
tags: ["multi-agent-search", "mechanism-design", "worker-scaling", "coordinator", "allocation", "citation-credit", "private-audit", "four-way-split", "clawback", "kuairec", "mle-bench-lite", "one-task-controlled", "no-equal-compute-single-agent", "five-seeds", "own-system-evaluated", "claude-opus-4.6", "gemini-3-pro"]
---

# Rules, Not Roles: Evolving Mechanisms for Collective Search in Multi-Agent MLE

## TL;DR

AMMA puts a "Mechanism Agent" over a pool of LLM workers. Each round it
commits five rule sets before the workers act: what they may propose, who
gets execution slots, how reward is weighted, what they can see, and how
credit flows back to cited earlier work. After the round it updates the
rules from audit results. On one recommendation dataset (KuaiRec), at 72
agent executions (six workers × 12 rounds), it beat the same pool without
the rule layer by **1.73 AUC points** (86.68 ± 0.10 against 84.95 ± 0.07,
five runs, Table 2, p. 6). The other controlled comparisons are also on
KuaiRec.

The worker-scaling claim is real but narrow. Without the rule layer, test
AUC went from 0.8632 at two workers to 0.8513 at eight. With it, AUC rose
to 0.8737 (Fig. 5, p. 7). Total compute was **not** held fixed. Tokens
grew roughly fivefold with worker count (read from the plot). **No single
agent was run at equal compute.** In the only single-agent curve, over 24
rounds, it ends within about 0.004 audit AUC of AMMA on about a seventh of
the tokens (Fig. 5 bottom, read from the plot, one curve). The text
describes this agent as plateauing early.

The hub's most useful part is the evaluation design: train and val
visible to workers, a private audit set, and a test set read once.
Appendix C's logged round shows the audit catching a leaky top proposal.

## Claims

- Adding workers to a shared-reward pool collapses diversity, and
  last-submitter credit encourages hoarding. So without a mechanism layer
  "performance degrades as Workers increase" (abstract; §1, p. 1–2).
- Evolving the environment's rules instead of the agents is a
  complementary, "system-side" direction. The authors say they are the
  first to do this for MLE (§1, p. 2).
- "Budget-aligned comparisons attribute consistent gains in ranking,
  diversity, sharing efficiency, and scaling to the mechanism layer"
  (abstract).
- The gains come mainly from the payoff facets (allocation, reward,
  credit). Proposal rules and disclosure act as process safeguards (§4.4,
  p. 7).
- Mechanism rules "turn additional Workers into complementary rather than
  redundant search" (§4.5, p. 7).

## Methods

- **Task split (§3.2, p. 3).** Train, visible validation, a private audit
  set and an untouched test set. Workers use only train and val. The
  audit scores each frozen artifact and returns only coarse risk buckets
  (low, medium, high) to the worker (App. B.3, p. 12). The Mechanism Agent
  sees full audit scores. The final artifact is the one with the best
  cumulative private-audit AUC by round 12, scored once on test (App. B.6,
  p. 13).
- **Round protocol (Eq. 1, p. 4).** The rules have a public part and a
  private part (exact audit thresholds, trust state). Both are frozen and
  logged before proposals arrive. Workers submit structured JSON proposals
  (direction, method, expected gain and risk, resource request, citations,
  an integrity declaration). A greedy scheduler picks the execution set by
  utility, a similarity penalty and direction coverage (Eq. 4, p. 12).
  Rewards are a weighted sum with floors on protected objectives (Eq. 6).
  Credit flows to cited ancestors with decay by graph distance, and audit
  clawbacks flow back the same way (Eqs. 8–9).
- **Rule updates.** An LLM proposes the next round's rules from
  population-level diagnostics. A schema validator checks them and falls
  back to a safe template on repeated failure (App. A.2, B.1). The
  appendix "proofs" are sketches under a stylised model. The authors say
  they are not convergence or equilibrium guarantees (App. A, p. 10–11).
- **Workers** have a private memory and read a shared append-only memory.
  They also carry roles: the logged prompt gives "specialization:
  fast_iteration_generalist, risk_preference: 0.43" (App. C.2, p. 15).
- **Budget alignment (§4.1, p. 5).** On KuaiRec, 72 agent executions:
  "single-agent: 72 sequential turns; multi-agent: six Workers for 12
  rounds". Budgets and token counts are "whole-system". No budget is
  stated for MLE-Bench-Lite, and no wall-clock, GPU or dollar cost is
  given anywhere.
- **Controls.** AAR is the same multi-worker system with the mechanism
  layer removed (shared memory kept). Best-of-N runs independent
  single-round trials at the same budget and selects by audit.
  AMMA-fixed-schedule keeps the five facets but swaps LLM-deliberated
  updates for "a hand-tuned fixed stage schedule". The authors call only
  AMMA against AAR a strict control. The rest is "performance context"
  (§4.1, p. 5).
- **Seeds.** Five runs per in-house cell, mean ± std. Fig. 5 top shows
  95% CIs. The facet ablation (Fig. 4) gives no spread. Backbones are
  Claude Opus 4.6, plus Gemini-3-Pro as a transfer check.

## Results

- **KuaiRec, Claude Opus 4.6, 72 executions (Table 2, p. 6).**

  | Arm | AUC | GAUC | R@50 | Cov@50 |
  |---|---|---|---|---|
  | AMMA | **86.68** ± 0.10 | 80.42 ± 0.11 | 64.44 ± 0.28 | **60.57** ± 0.15 |
  | AAR (no mechanism) | 84.95 ± 0.07 | 78.67 ± 0.23 | 61.73 ± 0.15 | 57.28 ± 0.11 |
  | AMMA-fixed-schedule | 84.99 ± 0.12 | 80.21 ± 0.09 | 63.38 ± 0.16 | 59.87 ± 0.08 |
  | Best-of-N | 82.13 ± 0.21 | 78.51 ± 0.13 | **64.90** ± 0.23 | 51.26 ± 0.16 |
  | AIDE (single agent) | 85.98 ± 0.17 | 79.94 ± 0.35 | 63.23 ± 0.23 | 48.70 ± 0.13 |
  | MLEvolve | 85.57 ± 0.08 | 80.19 ± 0.21 | 63.69 ± 0.27 | 45.96 ± 0.28 |
  | MARS | 82.72 ± 0.09 | **80.67** ± 0.17 | 64.39 ± 0.22 | 53.10 ± 0.13 |

  AMMA against AAR: +1.73, +1.75, +2.71, +3.29 points (p. 5). With
  Gemini-3-Pro, AMMA scores AUC 85.12 and R@50 66.06. There is no Gemini
  AAR on KuaiRec.
- **MLE-Bench-Lite (Table 2, Any Medal %).** AMMA scores 77.27 ± 1.4 with
  Claude and 80.30 ± 1.6 with Gemini-3-Pro. Fixed-schedule (Claude):
  61.79. Gemini-3-Pro rows: MLEvolve 80.30, MARS 74.24 (Gold 53.03
  against AMMA's 41.82 and 46.36), Best-of-N 64.85, AAR 55.00.
  ML-Master 2.0 (DeepSeek-V3.2-S) scores 75.76. The text counts +15.48
  over fixed-schedule and +15.45 over Best-of-N (p. 6). The second pairs
  AMMA-Gemini with Best-of-N-Gemini. The text does not mention AMMA-Gemini
  against AAR-Gemini, +25.30 (our arithmetic).
- **Facet ablation (Fig. 4, p. 7; full AUC 0.8668).** Equal-quota
  allocation −0.0097. No dynamic reward −0.0059. No credit graph −0.0059.
  Worker-chosen directions −0.0033. Full disclosure −0.0018. No spreads.
- **Worker scaling (Fig. 5 top, p. 7).** AAR: 0.8632 at 2 workers, about
  0.863 at 4, about 0.850 at 6, 0.8513 at 8. AMMA: 0.8637 at 2, 0.8737 at
  8. Relative gaps: +0.06%, +0.01%, +2.04%, +2.63%. CIs overlap at 2–4
  workers. Tokens rise from about 0.6M to about 3.4M for both (read from
  the plot).
- **Round scaling (Fig. 5 bottom, 24 rounds, read from the plot).**
  Cumulative-best audit AUC (App. B.6), with no bands. AMMA leads early
  (about 0.863 by round 3). By round 24, AAR and MARS end at about 0.865
  and the single agent at about 0.864, against AMMA's about 0.868. The
  single agent sits at 0.80 until round 12, then jumps, and uses about
  0.6M tokens against about 4.5M for AMMA and AAR.
- **Behaviour (Fig. 3, §4.3, p. 5–6).** Proposal Jaccard similarity: 0.246
  against AAR's 0.268. The authors call this an association, "rather than
  an independently identified causal effect". Citation ratio: 91.43%
  against 91.67%. Unique cited objects: 29 against 23. Experiment success:
  62.86% against 51.39%. Successful experiments per million tokens: 42.38
  against 31.87. Tokens: 1.04M against 1.16M.
- **Logged round 5 (Table 3, p. 16).** The proposal with the round's best
  validation AUC (0.8702) scored 0.7676 on the private audit. The gap of
  0.1026 broke the committed threshold of 0.0549 and the worker's own
  declared gap of under 2.5%. Its reward fell from 0.8130 to 0.6176, with
  an author clawback of −0.3816 and −0.1431 to each of three cited
  contributors. The next round lowered the public AUC weight from 0.64 to
  0.59.

## Critique / open questions

- **No single agent at equal compute.** The setup defines a 72-turn single
  agent (p. 5), but Table 2 has no "single agent" row. The single-agent
  systems in it (AIDE, ML-Master 2.0, R&D-Agent) are labelled context, not
  controls. Even so, AIDE (85.98) beats every multi-agent arm except AMMA
  on AUC, including AAR, MLEvolve and MARS. AMMA's lead over AIDE is 0.70
  AUC (ours). The one plotted single agent ran 24 rounds on about a
  seventh of AMMA's tokens and ended about 0.004 below it. This fits
  [[literature/papers/luyten2026what]] and
  [[literature/papers/shi2026decentralized]]: one agent is hard to beat
  once compute is counted.
- **The scaling claim does not hold compute fixed.** "Degrades as Workers
  increase" means AAR given four times the executions (eight workers against
  two, rounds presumably fixed) ended 0.012 AUC
  lower, on one dataset, with a flat 2–4 range and a drop at 6. That is a
  real and useful negative for an unregulated pool. It says nothing about
  a fixed budget split more or fewer ways.
- **At 12 rounds the gain looks like speed more than ceiling.** The 1.73
  AUC gap in Table 2 is about 0.003 by round 24 in Fig. 5's curves (our
  reading, one curve per arm, audit not test). The text's "AAR … stays
  slightly below in AUC" agrees. Its "single agent … plateaus early" does
  not match the plot.
- **The ablation and the fixed-schedule control disagree.** Removing any
  one facet costs at most 0.0097 AUC. Keeping all five but fixing their
  schedule costs 0.0169 and lands at AAR's AUC. So either the LLM's
  per-round updates carry most of the gain, or the "hand-tuned" schedule
  was weak. The schedule is not described. Fixed-schedule still beats AAR
  on GAUC, R@50 and Cov@50.
- **"Consistent gains" is too strong.** AMMA trails MARS on GAUC and
  Best-of-N on R@50. On MLE-Bench-Lite with Claude it is below MLEvolve
  (80.30) on Any Medal and below MARS on Gold. Those rows use
  other backbones, and the paper says so. The MLE-Bench-Lite budget is
  not stated, and neither is whether the Gemini AAR and Best-of-N rows
  are in-house.
- **One dataset carries every controlled result.** The ablation,
  scaling, behaviour and trace results are all KuaiRec, with fixed
  splits. Its 0.1–0.2 AUC-point spreads are small, so the 1.73 gap is far
  outside noise. But five runs on one split say nothing about other tasks.
- **Token counts do not reconcile.** Fig. 3b gives 1.04M (AMMA) and 1.16M
  (AAR). Fig. 5 shows about 2.1M and 2.3M at six workers, and about 2.2M
  at round 12 in the round plot. These are our readings. The text does
  not say which count is "whole-system".
- **The audit set is a selection set.** The Mechanism Agent adapts its
  rules to full audit scores and picks the final artifact by max audit
  AUC over the run. That is legitimate because test is read once, but the
  audit-curve numbers in Fig. 5 are optimistic by construction. Workers
  also get coarse audit feedback, so the audit is not blind to them.
- **"Rules, not roles" is rules on top of roles.** Workers keep
  specializations and risk preferences (App. C.2). No arm removes them.
- **The theory is decorative.** The appendix propositions hold for the
  stylised model the authors chose, and they say so. Nothing in the
  experiments tests the honesty condition.

## Trust signals

- **Credibility:** 3. Tencent, with HUST and Tsinghua; five seeds with
  spreads; a clean same-system control (AAR); a strict four-way split
  with a verbatim logged round; and caveats stated in the text. Held at
  3 because it is an unreviewed preprint with no code, every controlled
  result is on one dataset, there is no equal-compute single agent, token
  figures do not reconcile, and the text misdescribes its own
  single-agent curve.

## Follow-up

- **Relevance:** 4. Material new evidence for
  [[concepts/async-worker-pool]] and [[concepts/hierarchical-delegation]]:
  an unregulated worker pool gets *worse* with more workers on an ML task,
  and a coordinator that sets allocation, reward and credit rules, not
  roles, reverses that. It also gives [[concepts/hce-evaluation]] a worked
  four-way split inside a multi-agent loop. Not 5: one task, no
  equal-compute single agent, and a gain that narrows with more rounds.
- **Against [[literature/papers/tang2026polyphonic]].** Both find that
  more parallel workers do not pay by themselves. Tang needed assigned
  directions plus exchange. Here the largest single facet is allocation
  by score, and letting workers pick their own directions cost only
  0.0033. Neither runs an equal-compute single agent that is tuned.
- **Against [[literature/papers/shi2026decentralized]].** Shi's swarms
  beat a one-worker swarm but a plain agent less often, and lost at equal
  GPU budget. This paper's single agent nearly matches at a seventh of the
  tokens. Same direction.
- **For this box (our inference).** If a chain runs a worker pool on an
  ML task, cap execution slots by an audited score rather than giving
  equal quotas. Hold back an audit split the workers only see as buckets,
  and claw back credit when the audit disagrees with validation. Run a
  single agent at equal tokens before believing the pool pays.
- **What would change this note:** an equal-token single agent and a
  tuned single agent on KuaiRec; a second and third MLE task with the
  AAR control; worker scaling at a fixed total budget; the fixed schedule
  written out.
- **Candidates** (cited, no note in the graph): Chen et al. 2026, MARS
  (arXiv 2602.02660); Zhou, Leonardis and Feng 2026, Agora auction-based
  allocation (arXiv 2607.09600); Hua et al. 2025, Shapley-Coop (arXiv
  2506.07388); Liang et al. 2025, MAC-SPGG public-goods incentives (arXiv
  2508.02076).
