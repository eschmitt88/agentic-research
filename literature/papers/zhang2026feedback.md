---
kind: paper
title: "Feedback Is Not a Free Lunch: The Exploration Cost of Auxiliary Information in Agentic Algorithm Discovery"
authors: ["Shuhan Zhang", "Yiyang Lu", "Lu Wang", "Shuang Li", "Chaoyun Zhang", "Qingwei Lin", "Hongyuan Zha"]
institutions: ["Georgia Institute of Technology", "Microsoft Research", "The Chinese University of Hong Kong, Shenzhen"]
year: 2026
venue: "arXiv 2612.36306 (cs.AI), v1 2026-12-22, preprint, 28 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.36306"
code_url: null    # p.11 says code and traces for the data-center experiments are provided; no link in the PDF
citations: null
source: "raw/papers/zhang2026feedback.pdf"
added: "2026-12-28"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/programmable-evaluator-oracle]]"
  - "[[concepts/evolutionary-expansion]]"
  - "[[concepts/evolutionary-search-grain]]"
  - "[[concepts/pass-at-k]]"
tags: ["auxiliary-feedback", "diagnostics", "exploration-exploitation", "algorithm-discovery", "best-of-n", "max-over-runs", "feedback-frequency", "placebo-control", "frontier-cs", "frontier-eng", "data-center-control", "bayesian-optimization", "opencode", "run-variance"]
---

# Feedback Is Not a Free Lunch: The Exploration Cost of Auxiliary Information in Agentic Algorithm Discovery

## TL;DR

A coding agent improves a program over many scored submissions. One arm sees
the usual evaluation response; the other also sees truthful diagnostics about
the program's behaviour. Comparing the **best run of each arm**, diagnostics
score higher on 5 of 15 tasks, lower on 8 and level on 2 (Table 1, p.5).

That tally depends on taking the maximum. On the **means** of the same runs,
which the appendix prints, diagnostics are higher on 8 tasks, lower on 5 and
level on 1, with one task not comparable (our count from Tables 6, 8 and 13).
Arms have 3, 5 or 8 runs, so the paper supports "mixed, mostly within run
noise", not "usually hurts". The better evidence is the follow-up: from one
shared history, **dropping the diagnostics beat keeping them on 7 of 8 tasks**
(Table 4, p.10), and showing them every 3–5 submissions beat showing them
every time on data-center control (31.72 against 32.57–32.61, p.6–7).

## Claims

- Truthful extra feedback can lower the best solution found (§4.1).
- The cost is exploration: diagnostics keep the agent tuning what they
  describe, and it tries fewer new action–information links (§4.2).
- Strength of guidance matters, not truth: in a toy Bayesian optimisation the
  same signal helps at moderate weight and hurts at high weight (§5).
- Removing diagnostics part-way, with the history kept, restores progress (§6).

## Methods

- **Tasks.** Ten Frontier-CS algorithmic tasks with GPT-5.5, five hours per
  run; five Frontier-Eng tasks with DeepSeek V4 Pro, 100 submissions per run.
  OpenCode harness, same workspace, prompt and evaluator in both arms (p.4).
- **Baseline.** Score-only on Frontier-CS. On Frontier-Eng it keeps the
  benchmark's own feedback, so there the contrast is "some" against "more"
  (p.4).
- **Runs per arm.** Three per Frontier-CS task, eight for data-center control,
  five for the other four Frontier-Eng tasks (p.4). One exception: OgreSort
  has one baseline and two diagnostic runs (Table 6, p.16).
- **Statistic.** Maximum over runs of each run's best score (p.4). No interval
  or test is given for any agent comparison of scores.
- **Cross-model check.** Polyomino Packing and data-center control on GPT-5.5,
  Gemini 3.8 Flash, Grok 4.6 and GPT-5.6 Sol, three runs per arm (Table 9;
  Table 13 has eight for Sol).
- **Trace measures** (data-center only). Share of submissions that retune
  carbon-intensity rules (R), and distinct new action–information pairs (Q),
  from static analysis of 100 submissions per run (p.19).
- **Placebo.** Panels of random numbers matching the diagnostics in length and
  format; five tasks, GPT-5.6 Sol, three runs per arm (p.17–18).
- **Continuations.** The diagnostic run with the best score at the switch
  point is continued for 50 more submissions with or without diagnostics;
  GPT-5.6 Sol, three continuations per arm, one starting history per task
  (p.9).

## Results

- **Best against mean.** Tests are ours: exact two-sided permutation on run
  scores.

  | Task (runs per arm) | Best run, Δ | Mean, Δ | p |
  |---|---|---|---|
  | UAV inspection (5) | +27.26 | +15.04 | 0.02 |
  | Topology optimization (5) | −1.21 | −0.68 | 0.05 |
  | Graph 3-Coloring (3) | +288 | +290 | 0.10 |
  | Polyomino Packing (3) | +4,053 | +3,983 | 0.30 |
  | Data-center, DeepSeek (8) | −1.31 | **+0.19** | 0.97 |
  | Beacon String (3) | −969 | **+353** | 1.0 |
  | Defensive Lineup (3) | −63 | **+7** | 1.0 |

  Bold marks a sign flip. Of the eight "lower" tasks, three flip and one
  (topology) comes near 0.05 before any correction for 15 tasks. With three
  runs per arm the smallest possible p is 0.10.
- **Equal submissions.** Cut to a common submission count, Frontier-CS gives
  4 higher, 4 lower, 2 level; Max-3-SAT changes sign (Table 7, p.17).
- **Data-center control, five models.** The best diagnostic run is lower for
  all five (Table 1, Table 2b). The mean is *higher* for DeepSeek (22.45
  against 22.25) and Grok (25.99 against 24.80), and lower for GPT-5.5, Gemini
  and Sol (Table 13, p.19). Single runs range from 9.6 to 33.2.
- **Exploration.** The best diagnostic run has fewer new pairs for all five
  models, from 110 against 42 (DeepSeek) to 69 against 67 (Gemini) (Table 2b).
  Median Q over all runs falls for three models, ties for Grok and rises for
  Gemini, 50 to 57 (Table 14, p.20).
- **Tuning against breadth.** ρ = −0.82 pooled; within models −0.50, 95% CI
  [−0.82, 0.07] (p.20). The main text gives the point estimate and calls it
  "consistent with a trade-off"; the interval is only in the appendix.
- **Packing goes the other way** for all four models tested, on best and on
  mean (Tables 1b and 9).
- **Placebo.** Judged on best runs, random numbers score *above* truthful
  diagnostics on all five tasks and below score-only on all five (Table 11,
  p.18). On means the placebo beats diagnostics on three of five (Table 12).
- **Frequency** (data-center, Sol, five runs per condition). Never 32.01, every
  submission 31.72, every second 31.67, every third to fifth 32.57–32.61
  (Table 15; the every-second mean is ours). Against every submission, each of
  the three sparse schedules has p = 0.02–0.05 (ours, uncorrected); against
  never, 0.17–0.26.
- **Dropping diagnostics.** Higher best on 7 of 8 tasks (Table 4), and also a
  higher mean on 7 of 8 (ours, Table 18). Beacon String is the exception both
  times. All three "removed" runs beat all three "kept" runs on Max-Cut,
  Defensive Lineup and data-center control (33.71–33.86 against 32.17–32.45,
  p.27). Cascading Flip Schedule differs by 3 points in 77,000.
- **Toy optimisation** (48 paired replicates). Best score 1.013 without
  guidance, 1.124 at weight 10, 0.895 at weight 1000; both directions repeat
  in 48 new replicates (p.8–9, Table 16).

## Critique / open questions

- **Is best against best confounded by run count?** Not by unequal counts:
  arms match on 14 of 15 tasks, and the exception is a tie at the score
  ceiling. The problem is the statistic. A maximum over three to eight runs
  rewards spread as well as level and rests on one run per arm. On
  data-center control with DeepSeek the arms have near-equal means and the
  "decline" is one run of 31.49 against one of 30.18. The authors defend the
  maximum as what discovery cares about (p.3). That is fair for a user who
  will run eight and keep one, but then the gap needs an interval.
- **The abstract's five-model sentence is literally true and reads stronger
  than it is.** It describes ten selected runs. It does not say that mean
  scores favour diagnostics for two of the five models.
- **The frequency study does not independently "reproduce the decline"
  (p.6).** The never arm reuses the first five Sol baseline runs in Table 13,
  three of them from the original comparison; the every-submission arm is the
  five new runs. The five *new* baseline runs average 31.58, below the
  every-submission mean of 31.72 (ours). The claim that survives is that
  sparse diagnostics beat constant ones.
- **The placebo result deserves more than a table.** The authors added it to
  test whether reading load explains the losses (p.17) and draw no conclusion
  in the text. On best runs, random panels cost something on every task, so
  part of the loss may be load or distraction. Three runs per arm cannot
  split the two.
- **The continuation study is the cleanest agent evidence and still small.**
  Same history, same model, only the diagnostics differ. But there is one
  history per task, picked as the best at the switch, and no placebo arm.
- **The toy model is built to show the effect.** Its signal weighs a broad
  poor basin and a narrow good one equally, so strong guidance must favour the
  broad one. It shows the mechanism is possible, not that agents work so.
- **Diagnostics differ in kind.** Several Frontier-CS panels are descriptive
  statistics with no link to the score (label-transition rates, letter
  entropy; Table 5). UAV inspection, the largest gain, got coverage, energy
  and safety clearances. Our reading: diagnostics that say *what is missing*
  help, and statistics that merely describe do not. The paper does not test
  this.
- **Beside [[literature/papers/fan2026dejavubench]].** There the verifier's
  full output beat pass/fail on 12 of 12 multi-hour project comparisons. That
  output comes from the tests that decide the pass; much of this paper's does
  not bear on the score. No contradiction.
- **Beside [[literature/papers/lumer2026reflective]] and
  [[literature/papers/dumitrescu2026simplicity]].** Lumer: a scalar transferred
  nothing and reasons did. Dumitrescu: a strong optimizer barely needs
  diagnostics on familiar tasks. This paper adds a cost side, and a cheap
  remedy: ration them.

## Trust signals

- **Credibility:** 3. Microsoft Research with two universities; unreviewed;
  code promised but not linked. Run-level tables are complete, which is what
  allowed the recount above. Held down by a headline built on maxima of three
  to eight runs with no intervals.

## Follow-up

- **Relevance:** 4. New evidence for
  [[concepts/programmable-evaluator-oracle]] on what an evaluator should
  return over a long loop, with a schedule variable the graph did not have.
- **For this box (our inference).**
  - Keep diagnostics that name a failure. Return them every few submissions,
    or on a stall, rather than on every one.
  - When a loop plateaus, dropping the diagnostics and keeping the history is
    a cheap first intervention.
  - Report run means and spread beside the best run. Here the choice of
    statistic changes the sign on three of 15 tasks.
- **What would change this note:** the frequency study on more than one task;
  a placebo arm in the continuations; ten or more runs per arm.
- **Candidates** (cited, not checked against the graph): Chong et al. 2026
  (CUDAnalyst, arXiv 2605.26720); Chen et al. 2026 (CausalGame, arXiv
  2607.04293); Yan et al. 2026 (PACEvolve, arXiv 2601.10657).
