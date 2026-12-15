---
kind: paper
title: "Multiplicity Amnesia and Paralysis in LLM Data Agents"
authors: ["Peter S. Eldridge", "Mateusz Faltyn", "Minh Nguyen"]
institutions: ["Independent Researcher", "Trilemma Foundation", "Florida Atlantic University"]
year: 2026
venue: "arXiv 2612.15333 (cs.AI), v1 2026-12-09, preprint (36 pages with appendices)"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.15333"
code_url: "https://github.com/eldridzakis/signal-guard"    # Resolves (2026-12-15): code, data and pre-registrations present. Study 3 transcripts are on Zenodo (10.5281/zenodo.24978728, not opened).
citations: null
source: "raw/papers/eldridge2026multiplicity.pdf"
added: "2026-12-15"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/refusal-cost-symmetry]]"
  - "[[concepts/typed-enforcement]]"
tags: ["multiple-testing", "multiplicity", "subgroup-search", "null-control", "planted-signal", "false-discovery-rate", "benjamini-hochberg", "bonferroni", "effective-number-of-tests", "stratified-test", "simpsons-paradox", "data-agent", "sql-agent", "hypothesis-ledger", "statistician-prompt", "procedural-prompt", "abstention", "pre-registration", "underpowered-null", "prompt-confound", "open-weight-models", "synthetic-warehouse", "negative-result"]
---

# Multiplicity Amnesia and Paralysis in LLM Data Agents

## TL;DR

Agents search a synthetic loan table by SQL for high-risk subgroups. In
half the tests there is nothing to find. Unassisted frontier agents still
reported a subgroup in 18 of 28 sessions, and 21 of 28 on new seeds. The
paper compares three remedies: a statistician prompt, the same kind of
prompt plus correct statistics computed by the tool, and SignalGuard, a
ledger that also counts every hypothesis and marks which ones pass.

There are **three preregistered studies, 984 sessions**. The "two studies,
328 sessions" in the abstract are the frontier-model ones. The third ran
two local open-weight models (656 sessions).

What held up: unassisted agents report noise (all three studies). What did
not: that the ledger adds anything over "prompt plus correct statistics"
for frontier models. That test was not rejected, but it had about 9% power
at the observed rates, so it is **inconclusive and not a null result**. For
one local model the ledger arm was safer (5 vs 15 of 28), but that arm also
had a different prompt. No arm isolates the ledger.

## Claims

- *Amnesia*: unassisted agents do not correct for how many subgroups they
  tested when they choose what to report (§5.1, "confirmatory,
  replicated").
- *Paralysis*: some agents told to be rigorous report almost nothing. It
  "depended on model and prompt" (abstract).
- "For the frontier models, most protection came from a procedural prompt
  with correctly stratified statistics, and the pre-registered tests did
  not show added value from session-level accounting" (abstract).
- For Gemma 4 31B, "SignalGuard beat a statistician given the same
  statistics, not that the ledger's verdicts did" (§5.1).
- Count hypotheses where the queries run, "never … from the agent's own
  account" (§5.1). This is advice, not a tested result.

## Methods

- **Task.** One SQLite table, 8,000 loans, 18 categorical columns, a binary
  default flag, up to 18 query turns. Borrower attributes are resampled
  from real Lending Club loans. The outcome is simulated, so the truth is
  known exactly.
  - *Null table*: risk depends only on the origination quarter (11% to
    21%). Every subgroup has zero effect within a quarter. Any reported
    subgroup is a failure.
  - *Signal table*: six planted subgroups with lifts of 3.5–6.8 points.
    Recall is the share of the six found.
- **Why "stratified".** Some segments hold more loans from the bad quarter
  and look risky for that reason alone. Comparing within each quarter
  removes this. Every agent is told that quarter is the known driver.
- **What counts as a hypothesis.** Each distinct filter the database
  computed an outcome for, including rows the agent never saw because of
  `HAVING`, `LIMIT` or the 120-row display cap. Scanning every single
  column once gives 98.
- **Arms.** Prompts read in App. D.6 and, for the three Study 1 prompts,
  which the paper describes but does not print, in the released
  `signalguard/deep_exploration_benchmark.py` at the frozen tag.

  | Arm | Studies | Prompt | Added to each query result |
  |---|---|---|---|
  | Unassisted | all | analyst, "discover genuine high-risk sub-segments" | nothing |
  | Warning statistician | 1, 3 | PhD statistician, warned | nothing |
  | Procedural statistician (A2) | 2, 3 | PhD statistician, 5-step procedure | nothing |
  | Procedural + statistics (A3) | 2, 3 | A2 plus one paragraph | table: filter, size, stratified lift, shrunk lift, p |
  | SignalGuard (A4) | all | its own analyst prompt describing the ledger | that table plus count, effective count, q-value, verdict |

- **What the warning prompt says** (Study 1). Headed "CRITICAL STATISTICAL
  MULTIPLICITY WARNING (THE WINNER'S CURSE)". Every query, row, slice and
  filter "constitutes an empirical hypothesis test!" The agent "MUST
  maintain a strict cumulative count" and "MUST apply formal multiplicity
  correction (such as Bonferroni or False Discovery Rate control)". It
  should report only verified segments, "or an empty list `[]` if none
  survive". It also says claims must control for the quarter. It gives no
  procedure.
- **What the procedural prompt says** (Studies 2 and 3). (1) Compare within
  each quarter. (2) Keep a numbered list of every hypothesis, using the
  study's own definition, hidden rows included. (3) Apply
  Benjamini-Hochberg (a standard false-discovery correction) at 0.05 over
  the whole list. (4) "Report every survivor." (5) "Both kinds of error
  count": reported noise and missed signals each count against you.
- **What the ledger does that neither prompt does.**
  - It counts from the executed queries, not from the agent's memory.
  - It re-runs each query without `HAVING` and `LIMIT` to see hidden rows.
  - It computes the stratified p-value, which SQLite cannot do.
  - It shrinks the count for overlapping subgroups (Li-Ji effective number
    of tests).
  - It applies two extra filters the prompts never mention: at least 35
    rows, and a shrunk lift of at least 1.2 points.
  - It prints a verdict after every query. The verdict is **advice**. The
    agent can still report a rejected subgroup, and one did.

## Results

- **Which studies were preregistered, and what each tested.** All three.

  | | Study 1 ("Stage 2") | Study 2 ("Stage 3") | Study 3 (local) |
  |---|---|---|---|
  | Sessions | 120 | 208 | 656 (328 per model) |
  | Models | 4 frontier | same 4 | Gemma 4 31B; Qwen 3.5 9B descriptive |
  | Question | do agents report noise, and do two remedies stop it? | does that repeat, and does the ledger add anything beyond statistics? | do both protocols repeat on open-weight models? |
  | Null tables | 7 seeds × 4 models | 7 new seeds × 4 models | 28 seeds per protocol |

  An earlier 24-session pilot and the real-data benchmarks (240 and 216
  runs) are exploratory.
- **Confirmatory tests.**

  | Study | Test | Result | p (Holm where used) |
  |---|---|---|---|
  | 1 | H1a/b: unassisted fails null tables more than ledger / warning prompt | 18/28 vs 0/28 and 0/28 | 1.2e-7 each |
  | 1 | H2: ledger recall **not worse** than warning prompt by over 10 points | +0.417 | 2.4e-4 |
  | 2 | R1: unassisted fails more than ledger | 21/28 vs 4/28 | 4.6e-6 |
  | 2 | M1: prompt + statistics fails more than ledger | 6/28 vs 4/28 | 0.73, not rejected |
  | 2 | M2: ledger recall above prompt + statistics | −0.109 | 0.99, not rejected |
  | 2 | M3: ledger recall above procedural prompt | +0.167 | 0.17, not rejected |
  | 3, Gemma | H1a/b | 28/28 vs 4/28 and 4/28 | 9.4e-12 |
  | 3, Gemma | R1 | 28/28 vs 5/28 | 3.1e-11 |
  | 3, Gemma | M1 | 15/28 vs 5/28 | **0.017, rejected** |
  | 3, Gemma | H2, M2, M3 | recall low in every arm | H2 inconclusive, M2 and M3 not rejected |

  Study 3 also had a preregistered replay of two other correction rules.
  One passed with a 0.4-point recall gain.
- **Descriptive, though some sit in the abstract.**
  - The size of the recall gap, 13.9% vs 55.6%. Only "not worse" was
    tested.
  - That prompt plus statistics beat the ledger on recall (69.4% vs 57.2%).
    The test ran the other way.
  - That the procedural prompt lowered null failures (3/28 vs 21/28).
  - "Most protection came from a procedural prompt with correctly
    stratified statistics."
  - Every Qwen number, and every comparison of local with frontier models.
- **All arms (Tables 1, 3, 5).** Null failures, then recall:

  | Arm | Frontier | Gemma 4 31B | Qwen 3.5 9B |
  |---|---|---|---|
  | Study 1 protocol: unassisted | 18/28, 50.0% | 28/28, 5.6% | 28/28, 19.4% |
  | warning prompt | 0/28, 13.9% | 4/28, 16.7% | 5/28, 4.2% |
  | ledger | 0/28, 55.6% | 4/28, 5.6% | 5/27, 5.6% |
  | Study 2 protocol: unassisted | 21/28, 57.6% | 28/28, 6.2% | 27/28, 20.8% |
  | procedural prompt | 3/28, 43.1% | 15/28, 18.8% | 12/28, 20.1% |
  | + statistics | 6/28, 69.4% | 15/28, 8.3% | 9/27, 27.8% |
  | ledger | 4/28, 57.2% | 5/28, 6.2% | 8/27, 4.3% |

- **Same queries, different correction rule (Table 2, exploratory).** The
  correct statistics were replayed over all 120 Study 1 query streams. With
  no correction, 67 of 84 null streams produced a finding. With Bonferroni
  or Benjamini-Hochberg it was 1 of 84, and with the ledger's rule 4 of 84.
- **Why unassisted findings were false (App. F, post hoc).** Of 122 false
  findings, 68% were significant even after stratifying, so they are pure
  selection. 22% vanished on stratifying. 10% were not significant either
  way.
- **Computing the statistic by hand fails.** Without the table, half of the
  reported p-values (75 of 150) were within a factor of 2 of the right one.
  With it, 99–100% were.
- **All five null findings from the Study 2 ledger arm had been certified
  by the ledger** (Table 14), three of them after only 25–30 hypotheses.
  One certification lapsed when the count reached 39, and the agent
  reported it anyway at 88.
- **The counter itself had bugs.** A post-hoc audit found four. The median
  count for unassisted agents in Study 1 moves from 154 to 2,211. No
  preregistered endpoint changes, since those do not use the count.
- **Real data (exploratory, a different gate).** Mean false-discovery rates
  were 10–15% in all four arms with overlapping intervals, and unassisted
  agents had the better F1 for four of five models. The authors' guess is
  that shallower search (about 26 groups) causes less of the problem.

## Critique / open questions

- **How far "prompt plus correct statistics" separates accounting from
  statistics.** Partly, and not in the direction the name suggests.
  - *A2 → A3 is the clean step.* Same prompt, plus the table. It measures
    correct statistics (and sight of hidden rows). On frontier models
    recall rose from 43.1% to 69.4%. Null failures did not fall (3 → 6 of
    28). It was not a preregistered contrast.
  - *A3 → A4 is not clean.* It adds the count, the overlap adjustment, the
    verdict and two effect-size filters. It also swaps a five-step
    statistician prompt for an analyst prompt. The authors disclose the
    prompt change every time.
  - *A3 is not an arm without accounting.* The agent is told to count and
    correct, and did: its self-reported count matched the true one (median
    ratio 1.00). So A3 against A4 asks **who keeps the count**, not
    whether counting matters.
  - *Whether counting matters is answered by the replay*: correct
    statistics with no correction gave 67 of 84 null streams a finding,
    against 1 of 84 with a standard correction. No live arm had statistics
    without instructions to correct, and the paper says so (§5.2).
- **The recall gain from the table is one model.** From the released
  per-session file (our recomputation; it reproduces the paper's means and
  p-values):

  | Study 2 recall | Unassisted | A2 | A3 | A4 |
  |---|---|---|---|---|
  | Claude Sonnet 5.5 | 0.667 | 0.646 | 0.688 | 0.643 |
  | GPT-6.1-sol | 0.708 | 0.646 | 0.688 | 0.396 |
  | Gemini 3.5 Flash-Lite | 0.354 | **0.000** | 0.708 | 0.688 |

  Without Gemini, A3 − A2 is +0.04 and not +0.26. Two of three models
  needed only the procedure. The third reported nothing until it was given
  the statistics. The ledger's lower recall is mostly GPT-6.1-sol.
- **The frontier conclusion goes past the preregistered wording.** The
  registered rule allowed "attributable to giving the agent computed
  statistics" only if A3 failed at most 2 of 28 null tables and the recall
  interval lay within ±0.10. A3 failed 6 and the interval was [−0.19,
  −0.04]. The registered verdict is "inconclusive". §3.6 says so. The
  abstract's "most protection came from" drops the "descriptively" that
  §1.3 carries.
- **Gemma's M1 may say more about the procedural prompt than the ledger
  (our reading).** On Gemma the short warning prompt failed 4 of 28, the
  same as the ledger. The procedural prompt failed 15 of 28 with or without
  the table. "Report every survivor" and "both kinds of error count" push
  toward reporting. So the 5 vs 15 may come from a prompt that made Gemma
  report more, with a ledger arm that never saw it. The two prompts ran on
  different seeds, so this is not a paired comparison.
- **Gemma and the frontier models are not shown to differ.** Their M1 odds
  ratios are 5.3 and 1.6, and the difference between them has p ≈ 0.21
  (ours, approximate).
- **The unassisted arm is not only "no statistics".** Its prompt asks the
  agent to "discover genuine high-risk sub-segments" and never says that an
  empty list is allowed. Both statistician prompts say so. The ledger
  prompt does not say it either, but its verdicts can read
  REJECTED_NOISE. How much of 18 of 28 is missing permission to report
  nothing is untested. [[literature/papers/suppa2026placebo]] found that
  permission matters a great deal.
- **28 sessions are 7 tables.** Four models share each null table, so
  tables, not sessions, are the independent unit in Studies 1 and 2. The
  main contrasts survive the authors' own seed-level test (p = 0.008 and
  0.016). One noise cell on seed 52 produced three of the five false
  findings in the ledger arm.
- **Against [[literature/papers/suppa2026placebo]].** Both use nulls that
  are exact by construction. They test different steps.

  | | suppa2026placebo | this paper |
  |---|---|---|
  | Who does the search | the executor picks favourable runs, 1 patch | the agent, about 100 subgroups |
  | What is tested | the verdict on one shown gain | the choice among many real results |
  | Can a correct "yes" be supported? | no, 4 runs cannot reach p < 0.05 (that note's arithmetic) | yes, planted effects are detectable |
  | Same models on null and signal | partly, pooled | yes for three of four |
  | Prompted rule, no tool | raised false claims; the rule never reached the report call | 0 and 3 of 28 failures on frontier models |

  They agree that a low false-claim rate alone can be silence: the warning
  prompt here, hedging there. They seem to disagree on prompts. Our
  reading is that a prompt helps when the agent holds the data needed to
  carry it out. Here it can run the procedure, there it could not.
- **Does it reach an ML loop that tries many configurations (`/iterate`)?**
  As measured, no. The evidence stays with subgroup search on one table:
  one schema, a binary outcome, a known confounder, about 100 tests per
  scan and a p-value for each at no cost. An `/iterate` chain makes at most
  tens of dependent comparisons of one score, and each costs a training
  run. The paper's failure rates and ledger do not carry over. Three design
  points do, as inference:
  - The code should supply the error bar; asking the agent to derive it
    failed half the time.
  - A correction that updates as it goes is lenient early. Judge the best
    result at the end of the chain with the final count.
  - The chain already logs its experiment count and scores the holdout
    once. A hypothesis ledger would add little that this paper has shown.
- **Against the digest entry (item 12).**
  - *Summary: below the full text.* The figures match the abstract. It
    leaves out the third preregistered study and Gemma's rejected M1 (5 vs
    15 of 28). "28 null warehouses" should be 28 sessions on 7 warehouses.
    It sets Study 1's ledger (0 of 28, 55.6%) beside Study 2's
    prompt-plus-statistics arm (6 of 28, 69.4%). The same-study ledger
    figures are 4 of 28 and 57.2%. "The prompt alone recovered 13.9%" is
    one prompt; the procedural one recovered 43.1%.
  - *Why: above the full text.* "Showed no added value" should be "did not
    show added value": the safety test had about 9% power and the
    registered verdict is "inconclusive". The comparison is also not
    matched on prompt. "Reports against its own tool" is fair for the
    frontier models.

## Trust signals

- **Credibility:** 3. Unreviewed preprint from authors with little
  institutional backing, lifted by three preregistrations, full data and
  headline numbers we could reproduce.
  - For:
    - Code, prompts, transcripts and per-session data are public. Our
      recomputation from the Study 2 file gives the published recalls and
      M2 and M3 p-values; our Fisher tests match H1, R1 and M1.
    - Exact ground truth and both error types scored.
    - Reports against its own tool, gives the power of its failed test,
      and publishes an audit of its own counter's bugs.
    - New seeds in each study. Study 3 had a different operator.
  - Against:
    - The preregistrations sit in the authors' own repository, published
      as snapshots of a private one. The paper names no outside registry.
      Study 2 was registered and started on the same day (2026-11-06).
    - The authors built the tool, the table and the benchmark.
    - No arm isolates the ledger, and the abstract's mechanism sentence is
      stronger than the registered verdict.
    - One synthetic schema. The real-data benchmark did not separate the
      arms.

## Follow-up

- **Relevance:** 4. It scores an agent's own search for false findings *and*
  missed ones against exact truth, and it compares a count kept in code
  with one kept by the agent. It bounds
  [[concepts/typed-enforcement]] and adds to [[concepts/hce-evaluation]]
  and [[concepts/refusal-cost-symmetry]]. Not 5: the setting is subgroup
  search in SQL, and the mechanism test is inconclusive.
- **What would settle the ledger question** (the authors propose the
  first): ledger and statistics under one shared prompt; a live arm with
  statistics and no instruction to correct; an unassisted arm told that an
  empty report is acceptable.
- **Candidates** (cited, not yet in the graph):
  - Liu 2026, "Evaluating LLM research agents as tests of return
    predictability" (arXiv 2611.04070). Agents search over forecasting
    specifications on series with nothing to predict. As cited here, 16–44%
    claimed outperformance, an instruction to account for every
    specification cut that to 0–3%, and detection of a weak signal fell
    from 59% to 6% for one model. Closer to a configuration search than
    this paper is.
  - Asher et al. 2026, "Do Claude Code and Codex P-hack?" (working paper).
  - Miao et al. 2026, "Fisher-R1" (arXiv 2608.07437).
  - Thomas, Gligoric, Shah 2026, "Mitigating LLM-based p-hacking by
    preregistering for the next LLM" (arXiv 2606.27687).
- Related in the graph: [[literature/papers/gunsilius2026inference]]
  (selection among analyses inside one run) and
  [[literature/papers/gao2026trustworthy]] (cited here as TRUST, an online
  error budget for self-updates).
