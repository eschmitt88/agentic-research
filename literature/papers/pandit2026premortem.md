---
kind: paper
title: "PreMortem: Predicting the Payoff of Agentic Code Changes"
authors: ["Shrey Pandit", "Yang Li", "Yiran Zhao", "Jiayu Wang", "Shafiq Joty"]
institutions: ["Salesforce AI Research"]
year: 2026
venue: "arXiv 2612.21234 (cs.AI), v1 2026-12-13, preprint, 62 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.21234"
code_url: null    # the text refers to "the released code" but gives no link
citations: null
source: "raw/papers/pandit2026premortem.pdf"
added: "2026-12-21"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/evolutionary-expansion]]"
  - "[[concepts/programmable-evaluator-oracle]]"
  - "[[concepts/structured-world-model]]"
  - "[[concepts/pass-at-k]]"
  - "[[concepts/hce-evaluation]]"
tags: ["outcome-prediction", "pre-execution-screening", "llm-judge", "pairwise-selection", "sibling-sets", "gating", "cost-per-gain", "base-rate", "reviewer-forecast", "task-history", "autoresearchexam", "sol-execbench", "performance-engineering", "calibration", "correctness-failures", "offline-analysis"]
---

# PreMortem: Predicting the Payoff of Agentic Code Changes

## TL;DR

Can an LLM tell, before a change is run, whether it will help? On 448 changes
that one agent proposed and measured, twelve judges reading the plan are
better than chance but modest (within-task AUROC **0.602–0.728**; base rate
of gains 29%). Given only the idea, none beats the score the agent's own
reviewer step already gives. In a cost calculation on recorded times,
ranking five plans or diffs costs more agent time per gain than picking at
random, and gating single candidates helps only if new ideas cost 2–4
minutes, not 10–17.

The most decision-relevant test is missing from the abstract. When ideas are
proposed together from one starting code, eleven of twelve judges pick the
better of two from the plan (**0.594–0.736**), and the agent's own reviewer
does nearly as well as the best (0.675). No judge was ever placed inside a
running loop.

## Claims

- Plans carry usable signal about single changes. Pairs are harder and need
  the diff (§4.1–4.3).
- Judges "systematically favor later changes" that build on accepted ones
  (§1). Task history reduces this, but the authors "do not recommend it as it
  stands" (§5).
- More reasoning, web search and unweighted panels give no significant gain
  in choosing between two changes (§4.4).
- To catch broken changes, run the tests (§5).
- Judging pays only when replacement ideas are cheap (§4.5).

## Methods

- **Data.** A proprietary Salesforce agent, August–October 2026: 13
  open-source performance tasks (78 changes), 45 AutoResearchExam ML tasks
  (332) and 4 SOL-ExecBench GPU tasks (38). Proposers are GPT-6 Astra (310
  changes), GPT-6.1 Sol and GPT-5.6 Sol. 2,552 attempts were filtered to 448
  (Table 3).
- **Labels.** Gain: primary metric up more than 1% over the change's own
  starting code. For 137 changes with no usable relative effect, more than
  0.01 absolute.
- **Judges.** Six proprietary and six open-weight, seeing the idea, idea +
  code, idea + plan, or idea + plan + diff. They answer for one change, two,
  or five.
- **Pairs.** 240 gain-versus-regression pairs. In 96 "built-on" pairs the
  later change starts from code containing the earlier one. The other 144
  are "unrelated", but only 55 share a starting code.
- **Sibling sets (App. L).** A second collection, December 2026, GPT-6.2 Sol,
  ten tasks: 5–8 ideas from one frozen starting code, all planned before any
  is built. 106 pairs with effects at least two points apart, from 31 sets in
  8 tasks.
- **Statistics.** 95% bootstrap resampling tasks. Holm correction for the
  main judge-versus-reviewer tests, not for the many secondary contrasts.

## Results

- **Base rate (Table 1, §2.3).** 124 gains, 212 neutral, 91 regressions, 21
  broken. Gains are 29% of the 427 measured changes and 28% of all 448. By
  source, as shares of all changes: open-source 50%, AutoResearchExam 20%,
  SOL-ExecBench 47%.
- **One change, from the plan (Table 14).**

  | Predictor | AUROC [95% CI] |
  |---|---|
  | Claude Opus 5.5 | 0.728 [0.62, 0.83] |
  | JEV-27B System 2 | 0.724 [0.63, 0.81] |
  | Agent's reviewer score (idea only) | 0.609 [0.52, 0.70] |
  | Proposer's stated confidence (idea only) | 0.514 [0.40, 0.63] |

  The two judges beat the reviewer by 0.12 each (Holm p = 0.043 and 0.011).
  The other ten do not. No judge beats a regression fitted to the reviewer's
  scores (Opus: +0.12 [−0.02, 0.26], Table 35).
- **As a filter (App. R).** Keeping the top 25% by plan score gives 52–54%
  gains against a 28% base rate, for the strongest judges.
- **Two changes.** Accuracy, chance 0.5:

  | Set | From plan | With diff | "Pick the later-planned" |
  |---|---|---|---|
  | 144 unrelated, gain vs regression (Table 14) | 0.438–0.649 | best 0.753 | 0.722 |
  | 462 pairs including near-ties (§4.2) | 0.514–0.575 | best 0.671 | – |
  | 106 sibling pairs (Table 30) | 0.481–0.736 | best 0.750 | 0.528 |

  On siblings the best judge leads the agent's reviewer by 0.06
  [−0.05, 0.20]. The proposer's stated confidence is at chance (0.495).
- **Built-on pairs (Table 14).** All twelve judges fall below 0.5
  (0.141–0.365), ten with intervals that exclude it. They pick the later
  change in 64–86% of pairs, against 38–63% on unrelated pairs (App. K).
- **Task history (Tables 53–56).** On built-on pairs Opus goes from 0.266 to
  0.760, but both GPT judges only reach chance (0.490, 0.500). Accuracy also
  rises on the nine pairs whose history is empty (Opus 0.333 to 0.889). On
  single changes history *lowers* Opus, 0.728 to 0.661 (−0.07 [−0.12,
  −0.02]). On siblings it lowers Opus and Astra by 0.05 and 0.08.
- **Ranking five, agent minutes per gain (Table 2; Astra, 47 lists).**

  | Policy | Minutes | Gain rate | Minutes per gain |
  |---|---|---|---|
  | One at random | 33 | 28% | 117 |
  | Rank ideas, build the top | 36 | 32% | 112 |
  | Rank plans, build the top | 90 | 34% | 265 |
  | Build five, rank diffs, measure the top | 117 | 43% | 275 |
  | Build and measure all five | 165 | 66% | 249 |

- **Gating one at a time (§4.5, Table 51; 448 changes).** With ideas at 10–17
  minutes, the best gate is the agent's own reviewer score: 183 against 209
  minutes per gain (−25 [−76, 11]). Plan gates mostly cost more than no gate.
  With ideas at 2–4 minutes, idea gates on stated confidence (−60) and
  GPT-6.1 Sol (−57) save time.
- **On sibling runs (App. L).** 379 minutes per gain with no judge, 366 with
  the best plan gate, 286 with a perfect judge. Ranking ideas and building
  the top one costs 0.8–0.9× a random choice.
- **Correctness (Table 59).** Plain build-and-test flags 4 of 5 broken
  changes, a judge with tools 3 of 5, the same judge from the prompt 0 of 5.

## Critique / open questions

- **The "later changes" bias is partly a product of how pairs were built.**
  Each built-on pair must hold one gain and one regression, and the earlier
  change counts as a gain because it was accepted. So the later one is always
  the regression, and pairs where both helped are left out. The prompt never
  says that one change builds on the other. What is shown is that judges
  without the code state misread such pairs. How often they would be wrong in
  a real run is not shown. 89 of the 96 pairs come from AutoResearchExam, and
  the pairs cover 11 tasks.
- **The abstract's history claim is too kind.** "Mitigates this bias for the
  three judges tested" leaves out that two only reach chance, that empty
  histories help too, and that history hurts Opus elsewhere.
- **The abstract understates selection.** It reports the weak unrelated-pair
  numbers, which compare changes from different starting codes and times. The
  sibling result, which the authors call "the choice that a judge inside the
  agent's loop would face", is absent. The later-planned rule beats every
  plan-level judge on unrelated pairs and is at chance on siblings.
- **"Neither surpasses it when given the same information" holds for single
  changes.** On unrelated pairs both GPT judges beat the reviewer from the
  idea alone (+0.20 and +0.22, Table 35), because its scores drift down over
  a run and mislead across rounds (App. K).
- **The ranking cost table is small and has no intervals.** It rests on one
  judge and 47 lists (21, 21 and 5 by source). 28% to 34% is about three
  lists (our arithmetic). Costs are sums of stage medians, "a stylized
  calculation and not a replay" (App. R). The direction for plans and diffs
  is safe, since making five plans costs far more than the gain. The
  idea-ranking result is a tie.
- **"Build all five" looks worse than it is.** Table 2 credits it with one
  gain per list. Counting every gain, it costs the same per gain as random
  (App. R).
- **Costs are for quick experiments.** Measurement takes 7–18 minutes
  (Table 52). The authors say judging may pay more when measurement
  dominates, which is the usual case in ML training. Not tested.
- **Gating saves time only under one of two cost estimates.** Several gates
  were tried under each with no correction, and the two intervals only just
  exclude zero ([−112, −8] and [−110, −1]).
- **Labels are noisy.** 206 AutoResearchExam changes have one sample. A
  comment-only edit measured five times ranged from −1.17% to +2.21%
  (App. Q), wider than the 1% threshold. Re-measuring 29 open-source changes
  kept 79% of classes. Dropping effects under 5% barely moves the top AUROCs.
- **The conclusion depends on the label.** If "accepted by the agent" also
  counts as a gain, no judge beats the reviewer on single changes (Table 13).
- **One agent, one proposer family.** Three quarters of the changes come from
  one benchmark. The GPU part is 4 tasks.

## Trust signals

- **Credibility:** 3. A major industry lab, very full appendices,
  task-clustered intervals, leakage and diff-swap controls, and limits stated
  in the body. Held at 3: unreviewed, the changes come from a proprietary
  agent, and no link to the "released code" is given.

## Follow-up

- **Relevance:** 4. Material new evidence on whether an agent should screen
  its own proposals before running them, with costs. It touches
  [[concepts/evolutionary-expansion]] most directly.
- **Beside earlier notes.**
  - [[literature/papers/kanke2026rtaste]] found a proposer's ranking of its
    own ideas close to write order. Here stated confidence is also at
    chance, but a separate reviewer step by the same model is informative
    within one batch.
  - [[literature/papers/wang2026language]] found same-environment records the
    largest lever for ranking. Here a short history (title, change, accepted
    or not) helps some pairwise choices and hurts one judge on single
    changes. That paper gave full records with diffs, so the two do not
    directly conflict.
- **For this box (our inference).** Rank a batch at the idea stage, using a
  separate reviewer call, and build the top one. Do not write five full plans
  in order to rank them. Run the tests to find broken changes. Compare scores
  only within one batch.
- **What would change this note:** a judge inside a live loop; the same cost
  table where one measurement takes hours; released data.
- **Candidates** (cited, not in the graph): Zheng et al. 2026 (FOREAGENT,
  arXiv 2601.05930); Foster et al. 2026 (AI Research Preference Models, arXiv
  2608.13940); Wen et al. 2025 (arXiv 2506.00794).
