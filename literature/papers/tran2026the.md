---
kind: paper
title: "The Anatomy of AI-Assisted Mathematical Discovery: What Works, What Fails, and Why"
authors: ["Tuyen Tran", "Raffay Hamid"]
institutions: ["Meta"]
year: 2026
venue: "arXiv 2612.19445 (cs.AI), v1 2026-12-11, preprint, 43 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.19445"
code_url: null    # no code, run records or record objects named as released; a "Supplementary Information" is cited but not in the PDF
citations: null
source: "raw/papers/tran2026the.pdf"
added: "2026-12-21"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/budget-as-ceiling]]"
  - "[[concepts/spend-forecast-calibration]]"
  - "[[concepts/evolutionary-search-grain]]"
  - "[[concepts/evolutionary-expansion]]"
  - "[[concepts/programmable-evaluator-oracle]]"
  - "[[concepts/harness-prescription]]"
tags: ["mathematical-discovery", "prospective-audit", "record-tables", "error-correcting-codes", "matrix-multiplication", "claude-code", "codex", "opus-5.5", "gpt-6.1-sol", "outcome-forecasting", "pre-registration", "session-length", "one-long-vs-many-short", "tool-ablation", "exact-verification", "novelty-check", "failure-taxonomy", "negative-results"]
---

# The Anatomy of AI-Assisted Mathematical Discovery: What Works, What Fails, and Why

## TL;DR

Claude Code (Opus 5.5) and Codex (GPT-6.1 Sol) were set loose on open entries
in 13 public tables of best-known mathematical constructions, mostly for 90
minutes each. They improved **17% of 480 randomly drawn code-table entries**
and **none of 50 classic benchmarks**. A forecast fixed before the runs ranked
the random entries well (AUC 0.83) and got the total right (79.3 expected, 81
observed).

**On session length, the clean result is a tie.** On the same 60 entries, five
separate 90-minute sessions improved 11 and one 7.5-hour session improved 12,
at the same model usage. The 12–24 hour sessions improved 1 of 65 entries, but
those were chosen because they were classic or most-studied and had already
resisted. That low rate measures difficulty, not the value of long sessions.

## Claims

- Agents improve weak values often and classic benchmarks almost never (§5).
- Which entries yield can be predicted in advance, mainly from the gap to the
  proven bound and to neighbouring entries (§6).
- Newer models, not the harness or more time, made these records reachable
  (§7).
- Successful runs imposed a known algebraic structure early, checked exactly
  and repaired locally (§8.2, stated as association).
- Installing requested tools or removing the starting construction did not
  help (§8.4).

## Methods

- **One run.** One agent, one entry, 1.5 h, 8 cores, no internet, a usage cap,
  an exact checker it can call. The prompt states the time and money left and
  says "Do not stop while time is left", except on finding a record. In the
  first batch runs used about a fifth of the usage cap on average (§3.3).
- **Sampling.** Entries are ranked within each table by a "neglect score" and
  split into fifths, Q1 (most attended) to Q5 (least), then sampled at random.
  The score mixes two things: how weak the value looks, and signs that nobody
  has worked on it.
- **Classic benchmarks.** 50 entries in five tables, picked by a rule fixed in
  advance, such as sorting networks up to 20 inputs.
- **Success.** Strictly beating the value given, passed by two separately
  written exact checkers. A *record* must also beat every newer public value
  found.
- **The predictors.** There are three, and they should not be merged:

  | Used for | Model | Inputs |
  |---|---|---|
  | 480 random code entries | Boosted trees, fitted on 856 then 1,254 earlier code-table runs | Agent, field, table, code length and rate, gap to bound, neglect score and its parts, checking cost |
  | Ten later tables | Logistic, fitted on 1,100 code-table runs | Gap score and agent only |
  | 12–24 h campaign | Beta prior per entry, updated by its past failures | Mean proportional to the logistic forecast, scaled to 1% per attempt on average |

- **Session-length arms, and which entries each got:**

  | Arm | Entries | How chosen |
  |---|---|---|
  | 1.5 h, main | 1,796 | Random within groups, plus the cores and targeted code samples |
  | 7.5 h (5× usage) | 60 | Already tried at 1.5 h: 6 successes, 54 failures. The 54 are 34 random linear-code, 11 classic, 9 Q1 |
  | 5 × 1.5 h | the same 60 | Matched to the row above, same agent |
  | 6 h | 29 matrix formats, some graphs | Exploratory, after the first 2×7×9 record |
  | 12 h, then 24 h (16 cores, 10× and 20× usage) | 65 | Classic or Q1 entries that had held in the main experiment |

## Results

- **Yield (§5.1).** 81 of 480 random code entries (17% ± 3%). 388 records
  stood on 10 December, 323 of them linear codes. Most are one-unit gains.
- **By attention group (§5.2, Fig. 22).** Eleven tables: Q5 49/145 (34%), Q1
  15/145 (10%). Twelve of the 15 Q1 successes come from two covering tables.
  Classic benchmarks 0/50, and 0 of 148 further 90-minute attempts.
- **Forecast on random entries (§6.1).** AUC 0.83 and 0.84 on two batches of
  240. Brier 0.111 against 0.155 for a constant. The gap to the bound alone
  gives 0.78 (first batch, post hoc).
- **Forecast on new tables (§6.2).** The pre-specified pooled AUC over ten
  tables is **0.61**. The 0.80 is over the five tables where it worked. It was
  near chance on covering arrays (0.55) and below it on sequences (0.23, one
  success).
- **Neglect itself predicts nothing extra (§6.3).** Once the gap is known,
  signs of low attention add nothing (p = 0.19).
- **Using the forecast to allocate (§9.1).** The top tenth of each random
  batch gave 27 records in 48 sessions (0.56), the top fifth 0.48, against
  0.17 at random. This is a replay of finished runs with prior forecasts.
- **Five times the time (§7.3).** 6 of 54 resisting entries improved: 5 of 34
  random linear codes and 1 of 20 classic or Q1 entries. Four further
  90-minute sessions improved 5 of the same 54.
- **12–24 hours (§9.2).** 176 completed runs, 2 successes, both on one entry,
  A(28,12). 15.3 were expected. The other 64 entries held for 2,784 hours.
- **Time to a record (§5.1, §8.2).** Median 15 minutes, 90% within 51. A run
  with nothing after 45 minutes succeeded later in 5.5% of cases.
- **One run is one draw (§7.3, §5.1).** Of 50 entries tried twice more, 17
  improved at least once and only 9 both times.
- **Model against harness (§7.1).** On matched high-score entries, the two
  current models succeeded in 89 of 192 sessions, six earlier or smaller ones
  in 19 of 480. Three older Opus versions on the newer Claude Code got 0, 2
  and 2 of 48, against 25 for Opus 5.5.
- **Classical search (§7.2).** One specified portfolio at equal local compute:
  0 of 120, agents 18. Remote model compute is not matched.
- **Asking for tools (§8.4).** 72% of failed sorting-network runs and 66% of
  failed Ramsey runs said they lacked a SAT solver. With solvers installed and
  used, 0 of 107 runs in those tables set a record.
- **Early focus (§8.2).** Among runs with no record at ten minutes, an
  algebraic family already in use went with 2.0× the odds of a later record.
  Having tried more than six method families went with 0.39×.

## Critique / open questions

- **Session length and difficulty are confounded in the abstract, not in the
  matched arm.** "Sessions of 12 to 24 hours on well-studied entries improved
  only one" sits beside 90-minute rates on other entries. No ordinary entry
  got more than 7.5 hours, so nobody measured what 12–24 hours does there.
- **Five times the time mostly buys more draws.** The 60-entry sample was
  picked after the first attempt, mostly from failures, so the rise from 6 to
  12 improved entries (p = 0.03) is what any extra attempt tends to give. The
  matched arm confirms it. The tie rests on 11 against 12 entries, so it does
  not exclude a modest difference. The one entry only the long run opened was
  the 1998 graph, found at 2 h 50.
- **The campaign miss is not a miss of the AUC 0.83 model.** Fig. 1b puts
  79.3 against 81 beside 15.3 against 2 as one story. The second forecast uses
  another model, a chosen 1% scale, and counts a 12-hour run as eight fresh
  attempts. Their own data argue against that last step, since late records
  are rare within a run. How much each part contributes is not separated.
- **"Least-studied" is a misleading label.** The score behind it includes the
  gap to the bound, and the paper's own test finds attention adds nothing. Read
  it as "weakest-looking". The abstract keeps the attention wording.
- **The 34%, 10% and 2% are not over 1,796 entries.** They are over 145, 145
  and 121. They also use only the first code batch. In the second, Q1 improved
  5 of 48 and Q5 13 of 48 (Fig. 8 minus Fig. 18, ours). With both, Q1 outside
  the covering tables is 8 of 169, **about 5% and not 2%**, and all of it is in
  the code tables.
- **The famous records are mostly not among the 388 (§10).** The 73-vertex
  graph, six of the seven matrix schemes and A(28,12) came from longer or
  exploratory runs on chosen entries.
- **Forecast skill needs a history and a bound.** The 0.83 model was trained on
  hundreds of runs by these agents on these tables. It is evidence for
  forecasting inside a known family, not on a new problem.
- **Failure causes are self-reports** coded by the same two model families,
  unblinded, with no expert check yet. The authors call them hypotheses. The
  tool result shows why: the agents' stated cause was wrong or insufficient.
- **Early structure may just mark easier entries.** The authors say so.
- **Verification is the strong part.** Checkers were tested against 14,893
  published objects and about 21,500 corrupted ones. Even so, 58 of 446
  verified records had been matched or beaten by others at the last check.
- **Multiple tests.** About thirty, uncorrected in the text. The authors list
  which survive Bonferroni. The five-fold time result does not.

## Trust signals

- **Credibility:** 3. Meta; forecasts, samples and the main tests fixed before the
  runs, failures kept, limits stated plainly. Held at 3: unreviewed, and no
  code, run records or constructions are named as released, so the records
  cannot be checked from the paper. Money and token amounts are withheld.

## Follow-up

- **Relevance:** 4. A matched test of one long session against several short
  ones with a scorer in the loop, and a prospective outcome forecast. Mathematics, not ML, and success is a strict yes or no.
- **Not independent of** [[literature/papers/tran2026economics]]: same two
  authors.
- **Against other notes.** [[literature/papers/srinivasan2026continue]] found
  cold restarts lose under a shared cap; here they tie, on short tasks with
  little set-up to repay. [[literature/papers/shi2026hard]] found item
  features forecast almost nothing for coding issues; here a proven bound
  makes the item informative.
- **What would change this note:** 12–24 hour runs on random entries; released
  run records; the same length test on ML tasks with slow, noisy scoring.
- **For this box (our inference).** Before a batch, rank candidates by
  measured room to improve and spend there first. Do not read a failed long
  run on a famous problem as evidence against long runs. Do not install a tool
  only because an agent blamed its absence.
- **Candidates** (cited, no note in the graph): Adamczewski 2026 (OEIS Open,
  arXiv 2608.11941); Jenne et al. 2026 (randomly sampled conjectures, arXiv
  2610.40382).
