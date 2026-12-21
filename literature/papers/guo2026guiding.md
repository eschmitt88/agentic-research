---
kind: paper
title: "Effect Preconception: Guiding ML Research Agents through Effect Prediction and Observation"
authors: ["Han Guo", "Peijia Qin", "Ruiyi Zhang", "Pengtao Xie"]
institutions: ["UC San Diego"]
year: 2026
venue: "arXiv 2612.30312 (cs.LG), v1 2026-12-18, preprint, 45 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.30312"
code_url: null    # none named in the paper
citations: null
source: "raw/papers/guo2026guiding.pdf"
added: "2026-12-21"
relevance: 4
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/structured-world-model]]"
  - "[[concepts/evolutionary-expansion]]"
  - "[[concepts/programmable-evaluator-oracle]]"
  - "[[concepts/pass-at-k]]"
  - "[[concepts/hce-evaluation]]"
tags: ["effect-prediction", "evidence-ledger", "reconciliation", "preregistration", "failed-experiments", "autoresearch", "mle-bench-lite", "mlevolve", "posttrainbench", "scorepred", "foreagent", "llambo", "bco", "design-sweep-confound", "three-runs", "search-on-test-set", "own-harness-evaluated"]
---

# Effect Preconception: Guiding ML Research Agents through Effect Prediction and Observation

## TL;DR

Before each edit runs, the agent writes down a measurable effect it expects
(for example "the gates move away from 1"). A probe measures it, a separate
check marks it held or refuted without seeing the score, and the result goes
into a ledger that is summarised before every later proposal, discarded edits
included. Mean results over three runs favour the method: validation bits per
byte (BPB) **0.9404 against 0.9501** on Autoresearch with Sonnet 5, and
**65.2% against 56.1%** gold medals on MLE-bench Lite with Opus 5.

The idea is sensible and the evidence is thin. There are three runs per arm.
The headline Autoresearch baseline lacks a scripted design sweep that the
method has. Autoresearch gains are on the validation score being searched,
and PostTrainBench searches on the test set. On MLE-bench with Opus 5, total
medals rise by one in 66. The best evidence is a Sonnet 5 control with the
sweep and a matched number of extra calls: 0.0065 BPB [0.0007, 0.0123].

## Claims

- A score alone cannot separate "the edit did not do what I meant" from "it
  did, and that did not help". The two call for different next steps (§1).
- Checking predicted effects gives "substantially better guidance" than
  score-only feedback or direct score prediction (abstract).
- Predictions add value beyond keeping measured history (§4.5).

## Methods

- **Effect prediction.** Either a registered card (one of 20 observables,
  with a direction and optional size) or a free-form prediction with a
  measurement-only probe written by a separate call.
- **Outcome relation.** Where history allows, a fitted map from effect to
  expected score change, fixed before the run.
- **Reconciliation.** Held, refuted or not observable. Mechanical for cards,
  an LLM for free-form predictions.
- **Selection is unchanged.** The base harness still keeps or drops
  candidates by score. Only the proposer's context changes.
- **Settings and budgets.**

  | Setting | Budget per arm | Repeats | Reported score |
  |---|---|---|---|
  | Autoresearch, Sonnet 5 and Opus 5 | 100 nodes × 1,200 s | 3 | best validation BPB, used for selection |
  | MLE-bench Lite, 22 tasks, in MLEvolve | 12 h per task | 3 | medals on hidden test |
  | PostTrainBench, 7 benchmarks × 4 models | 25 × 1,200 s | none stated | best score on the test set, used for selection |

- **Baselines.** Plain Autoresearch or MLEvolve; ScorePred (predict the
  score, not the effect); the authors' adaptations of LLAMBO, FOREAGENT and
  BCO.

## Results

- **Autoresearch (Tables 1 and 12).** Final BPB, mean ± SD, and the method's
  lead with a Welch 95% interval. Lower BPB is better.

  | Arm | Sweep? | Sonnet 5 | Lead | Opus 5 | Lead |
  |---|---|---|---|---|---|
  | EffectPreconception | yes | 0.9404 ± 0.0024 | – | 0.9368 ± 0.0043 | – |
  | Autoresearch | no | 0.9501 ± 0.0013 | 0.0097 [0.0049, 0.0145] | 0.9483 ± 0.0007 | 0.0115 [0.0010, 0.0219] |
  | ScorePred | yes | 0.9480 ± 0.0013 | 0.0077 [0.0028, 0.0125] | 0.9450 ± 0.0013 | 0.0082 [−0.0016, 0.0180] |
  | FOREAGENT | no | 0.9456 ± 0.0028 | 0.0052 [−0.0007, 0.0111] | 0.9486 ± 0.0009 | 0.0118 [0.0016, 0.0220] |
  | BCO | no | 0.9539 ± 0.0028 | 0.0135 [0.0075, 0.0195] | 0.9452 ± 0.0042 | 0.0084, no test reported |

- **Controls, Sonnet 5 only (App. C.3).** Arm A keeps measurements and a
  ledger but no predictions, verdicts or outcome relations: behind by 0.0068
  [0.0018, 0.0118]. Arm B adds generic reflection calls to match the extra
  calls: behind by 0.0065 [0.0007, 0.0123]. Both have the sweep.
- **Without effect predictions (Fig. 4c).** 0.9465 against 0.9404, keeping
  history and outcome relations. No interval or test in the text.
- **Removing one kind of feedback (Table 13, Sonnet 5).** Ledger 0.9488,
  outcome relations 0.9470, reconciliation 0.9436, against 0.9404.
- **MLE-bench Lite (Table 2).** Medal counts are ours, from the percentages,
  out of 66 task-runs.

  | Model | Arm | Any medal | Gold |
  |---|---|---|---|
  | Opus 5 | MLEvolve | 77.3 ± 4.5 (51) | 56.1 ± 2.6 (37) |
  | | EffectPreconception | 78.8 ± 5.2 (52) | 65.2 ± 5.2 (43) |
  | DeepSeek V4 Flash | MLEvolve | 51.5 ± 2.6 (34) | 40.9 ± 4.5 (27) |
  | | EffectPreconception | 63.6 ± 4.5 (42) | 43.9 ± 5.2 (29) |

- **PostTrainBench (Table 3).** Weighted score 39.29 against 38.26. Of 20
  comparisons without an LLM judge: 14 higher, five ties, one lower.
- **Held-out tasks (Table 4).** Selected configurations for two of the four
  models, each retrained once: 53.10 against 51.71, ahead on 11 of 14 cells
  (our count).
- **Proposal keep rate (Fig. 4a).** Higher than greedy from two architecture
  starts (42.7% vs 14.7% and 26.7%). Lower from a learning-rate start (21.3%
  vs 33.3%) and level from a momentum start (38.7% vs 40.0%).
- **How often predictions hold (Table 11; AIME only).** 32–50% of assessable
  effect predictions, against 9–24% of score predictions.
- **Extra cost (App. D).** About 0.81M auxiliary tokens per 100-node search,
  against 21.6M for FOREAGENT and 273.1M for LLAMBO. Estimated at four
  characters per token from single archived searches. It leaves out the
  ledger text the proposer reads.

## Critique / open questions

- **The baseline did not get equal treatment.** Nodes and training seconds
  match, but only EffectPreconception and ScorePred use the scripted sweep
  over architecture and training settings (Table 1 caption). At node 20 with
  Sonnet 5, plain Autoresearch is at 0.9689, ScorePred at 0.9499 and the
  method at 0.9478. So most of the early lead, which §4.2 credits to the
  method, is matched by the other arm with the sweep. ScorePred and Arms A
  and B are the fair comparisons: 0.0065–0.0082, not 0.0097–0.0115.
- **The tests are uncorrected.** Table 12 has eleven comparisons at three
  runs each. After a Holm correction only BCO on Sonnet 5 survives (our
  calculation). The missing BCO row for Opus 5 would give p ≈ 0.07 by the
  same test (ours). Even uncorrected, the lead over ScorePred on Opus 5 and
  over FOREAGENT on Sonnet 5 includes zero, which the abstract's claim of
  better guidance than "direct score prediction" does not say.
- **Autoresearch gains are on the search metric.** Every arm reports its best
  of 100 on the validation set used to keep edits. No separate test BPB is
  given. The bias applies to all arms, so the ranking may stand, but the size
  is not a held-out gain.
- **Noise is only partly measured.** Five same-seed repeats of the template
  have an SD of about 0.0003 BPB (App. A.4.4). Variation across training
  seeds is not reported.
- **The abstract picks the medal that moved.** With Opus 5, golds rise by six
  while any-medal rises by one, so it is mostly a shift from silver and bronze to
  gold. With DeepSeek it is the reverse: eight more medals, two more golds. No test is
  reported. Ours gives p ≈ 0.07 for the Opus gold gap and p ≈ 0.02 for the
  DeepSeek any-medal gap, uncorrected.
- **MLE-bench is the cleanest outcome.** Medals come from the hidden test set
  and the wall clock is matched. The paper does not say whether the added
  calls and probes count inside the 12 hours.
- **PostTrainBench feeds test scores back into the search.** The evaluator
  scores each candidate "on the full test set" and those scores decide what
  is kept (App. A.6.1). Figure 1's AIME gain of 8.34 to 10.00 is one more
  problem solved on each of two models (our reading: 30 problems, 3.33 points
  each). Six of the 14 wins are under the 1.0 point the authors call the
  smallest reliable change (our count). The held-out check is the right
  repair, but it is one retrain per cell.
- **The component removals are weak.** Two of the three ran on a changed
  harness, and the full method was not rerun on it (App. C.5). The
  reconciliation gap, the step the paper is about, is 0.0032 (p ≈ 0.13, our
  test). The authors say their evaluation "does not fully isolate" the parts
  (App. F).
- **The diagnosis test is close to circular.** The "right" action is a rule
  on whether the effect occurred, and the reconciliation arm is given that
  verdict (App. B.2). 65% to 73% is therefore a small gain. The 2.97% floor
  is produced by the prompt.
- **The executed recovery test is the better one,** 15.67% to 21.00% over
  three batches of 100 (Fig. 4d), but it has no interval.
- **The H100 comparison shows nothing.** One run each, ending 0.0047 apart
  after starting 0.0052 apart (App. C.2).

## Trust signals

- **Credibility:** 2. A known university group that reports SDs, matched-call
  controls, mixed results and limits. Held at 2: unreviewed, no code or logs
  named, the authors' own method against their own adaptations of rivals, and
  a headline contrast that includes an extra component.

## Follow-up

- **Relevance:** 4. New evidence for [[concepts/structured-world-model]]: a
  research ledger that records what each edit was expected to do and what it
  did, with discarded edits kept, compared against a ledger without
  predictions at full search length.
- **Beside earlier notes.**
  - [[literature/papers/wang2026language]] argued that failed experiments
    belong in the record. This paper acts on that in a live loop, but no arm
    drops only the discarded edits.
  - [[literature/papers/pandit2026premortem]] finds score forecasts weak
    before a run. Here the forecast is used to learn from the run afterwards,
    not to choose what to run.
  - [[literature/papers/brilliantov2026how]] reran MLEvolve independently and
    found it behind a plain long session on strong models. Beating MLEvolve
    is a modest bar with Opus 5.
- **For this box (our inference).** Cheap to copy: one line in each proposal
  naming an observable other than the metric, with a direction, and one line
  in Diagnostics saying held, refuted or not measured. The no-op edit in
  App. E.6 (a sixth optimiser step that never ran, yet was kept on a 0.00005
  gain) shows the failure this catches.
- **What would change this note:** the sweep given to every arm; ten or more
  runs; a test-set BPB; released code.
- **Candidates** (cited, not in the graph): Chen et al. 2026 (Belief-Calibrated
  Optimization, arXiv 2609.01861), the nearest prior method; Rank et al. 2026
  (PostTrainBench, arXiv 2603.08640); Zheng et al. 2026 (FOREAGENT, arXiv
  2601.05930).
