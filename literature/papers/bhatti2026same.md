---
kind: paper
title: "Same Runs, Different Winner: Step-Limit Leaderboards Can Pick the Wrong Coding Agent"
authors: ["Amit Singh Bhatti", "Vishal Vaddina"]
institutions: ["Phi Labs, Quantiphi"]
year: 2026
venue: "arXiv 2612.06816 (cs.AI), v1 2026-12-04 (20 pages: 8 main text, appendices A–P). The anonymized artifact URL names AAAI, so probably under AAAI review (our reading)"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.06816"
code_url: "https://anonymous.4open.science/r/aaai-curve-765F/"    # Checkpoint wrapper, replay agents for both harnesses, grading driver with cache, pre-registrations, analysis scripts; `make reproduce` regenerates 61 outputs and asserts each against the paper. Not checked for contents.
citations: null
source: "raw/papers/bhatti2026same.pdf"
added: "2026-12-08"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/budget-as-ceiling]]"
  - "[[concepts/evidence-gated-completion]]"
tags: ["swe-bench-verified", "step-limit", "leaderboard", "completion-only-scoring", "stopped-state-score", "budget-hit-runs", "ranking-reversal", "limit-emulation", "limit-blind-harness", "replay", "live-snapshots", "content-addressed-grading", "pre-registration", "upstream-leakage", "serving-drift", "budget-unit", "model-selection", "mini-swe-agent", "terminus-2", "coding-agents"]
---

# Same Runs, Different Winner: Step-Limit Leaderboards Can Pick the Wrong Coding Agent

## TL;DR

SWE-bench's resolved-versus-step-limit chart counts a run at limit c
only if it submitted a passing answer within c model calls
(completion-only). The authors grade instead the repository a run
leaves when the limit stops it (the stopped-state score), using
per-command git snapshots or log replay (CURVE). In a pre-registered
test, GPT-5.4-mini and MiniMax-M3 were stopped by a **real 30-step
limit** on 150 fresh SWE-bench Verified tasks under two harnesses, two
runs each, with code hosts blocked. Completion-only puts GPT-mini ahead
by **+22 and +32 points**; grading the same runs' repositories puts
MiniMax ahead by **13 and 20**. Most of the swing is MiniMax, which
submitted in 27% and 3% of runs (23% → 60% and 3% → 58%). The
registered hypothesis is only that the two readings differ (I ≠ 0); the
opposite winners are read off the two differences. MiniMax still
reached fix-bearing outside code in 44 of 600 runs; dropping the 93
tasks where it read any outside copy (post hoc) leaves the flip. Read
off long runs, completion-only understates every model at 10 steps by
16–52 points on terminus-2 and 3.0–37.8 on mini-swe-agent
(exploratory). A long run matched the real 30-step limit within 4
points in three of four cells and missed by 21 for MiniMax on
mini-swe-agent across collections.

## Claims

- Completion-only scoring answers "would the run have submitted in
  time?"; a deployment that stops an agent keeps the repository, which
  can be graded directly (§1, §3).
- Score decomposition p(c) = F(c) + g(c)·S(c): completion-only reports
  F alone and omits passing states among runs still going. Without a
  grade of the stopped state, p(c) is only bounded in [F, F + S] (§3,
  Eq. 1).
- Under a limit-blind harness and unchanged serving, one long run gives
  the stopped-state score at every smaller limit (Proposition 1).
- The two readings name opposite winners at a real limit (pre-registered
  I ≠ 0, confirmed on both harnesses; §6.1).
- The step limit itself reorders GPT-mini and MiniMax (pre-registered,
  confirmed on both harnesses; §6.2).
- Replay reproduces live snapshots; long runs match real limits only in
  part (§6.3).
- Recommendations: grade the state where each run stops; report several
  limits with task-clustered pairwise intervals; name each budget's
  unit, pricing basis and stopping rule; report missing grades as
  outcomes (§7).

## Methods

- **Models (§5, App. F).** Sonnet (claude-sonnet-5), MiniMax
  (minimax-m3), Luna (gpt-5.6-luna), DeepSeek (deepseek-v4-flash),
  GPT-mini (gpt-5.4-mini). Provider-default decoding and reasoning;
  requests carried only the model name. By documentation GPT-mini runs
  without reasoning, Luna at medium, Sonnet adaptive at high. MiniMax and
  DeepSeek via OpenRouter, with the host's defaults.
- **Harnesses.** terminus-2 (harbor 0.7.0) and mini-swe-agent 2.4.6, the
  leaderboard's bash-only harness. Both limit-blind (never tell the agent
  its limit). A step is one model call, which may issue several commands
  (1.69% of calls overall; 11.9% for GPT-mini, 9.4% for Luna).
- **CURVE (§4).**
  - *Capture*: after every command, write the working tree into a
    separate git index and store the diff with index hashes. Median
    0.66 s per command (p90 2.1 s), 6.8% of in-run wall clock on
    mini-swe-agent, but a median 56% of GPT-mini's short runs.
  - *Replay*: re-execute logged commands in a fresh container of the
    original image where capture was not instrumented.
  - *Grading*: apply each distinct diff in a fresh container and run the
    hidden tests; cache by task + diff hash (removes 83–87% of grading
    calls on mini-swe-agent, 30–37% on terminus-2). States are indexed by
    the harness's own call counter.
- **Studies (Table 2).**
  - *Discovery*: 41 tasks (not a random sample: 4 of 45 screened tasks
    dropped), terminus-2, 5 models × 6 repeats, limit 150, replay. Formed
    the hypotheses.
  - *Emulation check*: same 41 tasks at real limits 30 (5 models) and 10
    (3 models), 3 repeats, against replay.
  - *Long runs* (pre-registered): 150 fresh tasks (seed 47 from 455
    unused, reference fixes checked twice), terminus-2 limit 150, 2
    repeats, plus 10 anchor tasks; mini-swe-agent limit 250, 2 repeats
    for GPT-mini and MiniMax, 1 for the others. Live snapshots.
  - *Real-limit test* (pre-registered in week 12 before its data):
    150 fresh tasks, GPT-mini and MiniMax (MiniMax pinned to its
    first-party host), both harnesses, real limit 30, 2 repeats, code
    hosts and package index blocked by hostname. One hypothesis:
    I(30) ≠ 0, where I = (GPT-mini − MiniMax under completion-only) −
    (same under stopped state), Holm over two harnesses, missing grades
    as failures. Blocking method fixed in a registered amendment after a
    smoke test. It replaced an open-network run of the same week that was
    set aside because MiniMax fetched the task's fix in 144 and 148 of
    150 tasks.
- **Statistics.** Task-clustered bootstrap (tasks with their repeats,
  10,000 replicates). Reversal rule: interval excludes zero with one sign
  at a short limit and the other at 150, corrected over 10 pairs × 4
  limits (α = 0.05/40). Replay valid at a limit if every model's 90%
  replay-minus-live interval lies inside ±5 points.
- **Missing grades (Eq. 2, §6.4).** Count as failures on the discovery
  tasks; the fresh-task studies grade the run's earlier states instead.
  §6.4 reports scored-as-failure, earlier-state and dropped readings.

## Results

- **Real 30-step limit, fresh tasks (Fig. 1, Fig. 8, §6.1).**

  | Harness | Model | submitted | completion-only | stopped state |
  |---|---|---|---|---|
  | terminus-2 | GPT-mini | 86% | 45 | 46 |
  | terminus-2 | MiniMax | 27% | 23 | 60 |
  | mini-swe-agent | GPT-mini | 95% | 35 | 39 |
  | mini-swe-agent | MiniMax | 3% | 3 | 58 |

  - GPT-mini − MiniMax: completion-only +22 [+15, +29] (terminus-2) and
    +32 [+26, +39] (mini-swe-agent); stopped state −13 [−20, −7] and
    −20 [−27, −13]. I = +35 [+29, +42] and +52 [+45, +58]; the
    registered test is confirmed on both.
  - On mini-swe-agent, 292 of MiniMax's 300 runs stopped without
    submitting, and 167 of those already passed.
- **Robustness (§6.4).**
  - Upstream access: despite the block, MiniMax reached fix-bearing code
    in 44 of 600 runs (35 terminus-2, 9 mini-swe-agent) via pinned
    GitHub addresses, package archives or newer copies in the image;
    GPT-mini in none. Dropping every task where MiniMax read any outside
    copy (93 of 150, a post hoc rule) leaves 57 tasks: completion-only
    +20 [+9, +32] and +34 [+24, +45]; stopped state −12 [−24, −1] and
    −18 [−29, −6]; I = +32 and +52.
  - Also counting runs that ended on their own without submitting (8
    and 11 runs): completion-only +19 and +36, I = +33 and +56.
  - 19 mini-swe-agent MiniMax runs opened their own run log, which
    records the limit; without them I = +54.
  - Missing grades: conclusions unchanged whether scored as failures, by
    earlier graded states, or dropped.
- **Long runs read at smaller limits (§6.1, Fig. 3, Fig. 7;
  exploratory).** Step-10 shortfall (stopped minus completion-only):
  16–52 points on terminus-2, 3.0–37.8 on mini-swe-agent (smallest:
  MiniMax on mini-swe-agent). Of 50 pair–limit comparisons (10 pairs × 5
  limits), the difference moved detectably in 35 (terminus-2) and 34
  (mini-swe-agent). On terminus-2 the pairwise decision changed in 24
  and the leader flipped in 3.
- **Limit reorders the pair (§6.2, pre-registered).** GPT-mini −
  MiniMax: terminus-2 +21.7 [+9.7, +33.0] at 10 and −24.7 [−36.0,
  −13.7] at 150; mini-swe-agent +36.7 [+26.0, +47.7] and −40.0 [−51.3,
  −28.7]. Exploratory: 4 of 10 pairs reverse on mini-swe-agent, each an
  early submitter (GPT-mini, Luna) against one that keeps working.
  - Other units: confirmed in tokens and dollars on mini-swe-agent. On
    terminus-2, inconclusive in tokens and refuted in logged dollars
    under the registered rule; confirmed at billed prices only if the
    call that crosses the budget may finish.
- **Validity (§6.3, App. C).**
  - Replay vs live (terminus-2): within ±5 points at every limit 10–100
    (widest 4.1); same pairwise verdict in 50 of 50.
  - Replayed vs live states identical in 16,239 of 16,270 (99.8%) on
    mini-swe-agent; the grade-level test is inconclusive from step 20.
  - Diff vs full-container grading 180/183; regrading changed 1 of 373
    (terminus-2) and 0 of 104 (mini-swe-agent; 95% bound 3.5% against a
    registered 2%).
  - Long run vs real 30-step limit, fresh tasks: within 4 points in 3 of
    4 cells. MiniMax on mini-swe-agent scored 21 points higher in the
    real-limit test (week 12, first-party host) than in the long runs
    (weeks 8–9). The swap point moved from 30–50 calls to by 30.
  - Real 10-step emulation not confirmed for GPT-mini (same-week gap
    −1.6 [−5.7, +2.4], too wide for ±5 equivalence).
  - Discovery tasks at real limit 30: completion-only GPT-mini +17.9
    [+8.1, +27.6]; stopped state −8.9 [−20.3, +1.6]. The lead is
    removed, not reversed.
- **Model selection (§7, App. H; exploratory).** Choosing a model on half
  the tasks and scoring on the other half, stopped-state labels raise
  the chosen model's score at 10 calls by +20.3 [+13.2, +27.3] on
  mini-swe-agent (Luna instead of GPT-mini) and +9.9 [+4.5, +16.4] on
  terminus-2. At step 10, completion-only regret 0.125 against 0.017,
  and a worse pick in 98% of splits. At longer limits both readings
  pick alike.
- **Cost (Table 1).** terminus-2: agent runs 205 container-hours, full
  replay with grading 378 (1.84×), grading live checkpoints 68 (0.33×).
  mini-swe-agent: all 17 limits 1.68 grading calls per rollout; one known
  limit about 1.
- **Telling the agent its limit (App. K).** A 30-step reminder raised
  confirmed completion for Sonnet, MiniMax and Luna, not GPT-mini or
  DeepSeek; 102 reminded runs against 7 ended on an unconfirmed
  completion call on the last turn.
- **Run-to-run.** Two runs of the same task disagree at a given limit in
  7–26% of cases; run-to-run differences carry 21–53% of score variance.
- **Leaderboard audit (App. G).** Of 20 Verified submissions, a limit was
  found for 13 (11 at 250 steps with a $3 budget); only 1 states it in
  its description; the leaderboard table shows none.

## Critique / open questions

- **The stopped-state score is graded by the hidden tests, which a
  deployment does not have.** Of 292 unsubmitted MiniMax runs, 167
  passed and 125 did not. A user who keeps a stopped repository gets
  that mix with no signal of which is which; the agent's submission is
  such a signal. So the stopped state measures "work present", and
  completion-only measures "work present and declared done in time".
  The paper names both as well-defined questions; its "the ranking a
  budget-limited deployment actually gets" assumes the deployment ships
  unsubmitted states unverified (our reading).
- **Most of the flip is one model's submission rate at one limit.**
  MiniMax averages 52 steps per run on the discovery tasks and
  submitted in 3% of mini-swe-agent runs at 30. The paper scopes it as
  a short-limit result: the order flips between 20 and 30 steps on
  terminus-2 and 30–50 on mini-swe-agent. One registered pair.
- **Outside code reached 62% of tasks.** The post hoc exclusion of 93 of
  150 tasks is a large cut, and the remaining 57 are the tasks MiniMax
  did not look up (the authors flag this selection). The open-network
  run, where MiniMax fetched the fix in 144–148 of 150 tasks on its
  first-party host, is a leakage result in its own right: retrieval of
  the task's fix depends on the serving host, not only the model
  string.
- **Serving drift is uncontrolled.** The 21-point MiniMax gap between
  collections, a DeepSeek rise of +19.5 points at 10 steps from week 1
  to week 7 under an unchanged request string, and OpenRouter not
  reporting the host: the long-run emulation is only as good as serving
  stability, and the authors recommend checking one real limit.
- **Unmatched reasoning settings.** Provider defaults put GPT-mini
  without reasoning and the others with it. The comparison is "as
  served", which the authors state; it is not a matched-compute model
  comparison.
- **The paper scores missing grades as failures by default**, the
  opposite of `evaluation.md` §4's "missing, not zero", and shows the
  choice changes no conclusion here. Missingness is model-specific (all
  12 harness errors were Luna's; Luna 0.620 over graded vs 0.589 over
  launched).
- **Budget unit.** The terminus-2 dollar reversal is refuted under the
  registered rule and confirmed only under a soft-limit billed-price
  rule. The "limit reorders the pair" finding is unit-dependent.
- **Against the candidates-file entry (item 9).**
  - Correct: the chart's completion-only rule; grading the stopped
    repository; pre-registered, 150 held-out (fresh) tasks, two
    harnesses; GPT-5.4-mini ahead by 22–32 under completion-only,
    MiniMax-M3 ahead by 13–20 under stopped state; all four 95% CIs
    exclude zero. arXiv 2612.06816, 2026-12-04, 2 authors. No wrong
    number or ID.
  - Slightly above: "understates every model at 10 steps by 16–52
    points" is terminus-2 only (mini-swe-agent 3.0–37.8), read off long
    runs, and marked exploratory in Table 4. The registered test was
    I ≠ 0; "opposite winners" is read from the two differences (the
    paper says so).
  - Missing: MiniMax's 3%/27% submission rates carry the flip; outside
    code in 44 of 600 MiniMax runs and the post hoc 93-task exclusion;
    the 21-point long-run vs real-limit miss for MiniMax across
    collections; the terminus-2 token/dollar reversal inconclusive or
    refuted; provider-default (unmatched) reasoning settings.
  - The Why fits the mechanism and overstates the remedy. The accepted
    `hce-score-coverage-count` bullet (`evaluation.md` §4) says an item
    the pipeline never graded is missing, not zero, and arms with
    unequal coverage are not ranked until the gap is explained.
    Completion-only does zero-fill runs it never graded, as in
    liu2026silent (an episode that never formally ended), and the
    submission rates (95% vs 3%) are a coverage gap the rule would
    refuse to rank across. But the paper's fix is neither zero nor
    missing: it grades the state the run left, as Liu re-graded under
    the benchmark's own rule. Treating MiniMax's unsubmitted runs as
    missing would leave 8 of 300 on mini-swe-agent. And the paper scores
    its genuinely missing grades as failures (Eq. 2), showing the choice
    changes nothing here. So it is not "a direct example of missing, not
    zero"; it is the boundary case the proposal flagged (an agent's own
    budget stop: a bad submission or a missing grade?), and with
    wang2026harness the second source that a budget-hit run has two
    readings that can decide a registered comparison. "How a run that
    hit its ceiling is scored can flip a ranking" and the
    `budget-as-ceiling` link are at the text.
  - Verdict: summary at the full text, with one scope slip (16–52 is
    terminus-2 only, exploratory); the Why is above it.

## Trust signals

- **Credibility:** 3. Two authors at Phi Labs (Quantiphi), an industry
  group not known for evaluation work; arXiv preprint, not
  peer-reviewed; anonymized artifact with pre-registrations and a
  `make reproduce` that asserts each stated number (not checked).
  Unusually careful design for its size, but one registered pair, one
  benchmark, uncontrolled serving.
  - For:
    - Pre-registered real-limit test with its registration, amendment
      timing and the set-aside open-network run disclosed.
    - Same runs read two ways, so the finding needs no emulation
      assumption.
    - Status table (Table 4) marks every result pre-registered,
      exploratory or post hoc; refuted and inconclusive verdicts
      reported (dollars on terminus-2, 10-step GPT-mini emulation).
    - Validity checks: replay vs live, state identity, diff sufficiency,
      grader stability, each with counts.
    - Leakage audited and reported (44 of 600, 19 limit-visible runs).
  - Against:
    - Upstream code reached 62% of tasks; the exclusion rule is post hoc.
    - Serving drift explains a 21-point gap the authors cannot resolve.
    - Unmatched reasoning settings across models.
    - The discovery tasks are not a random sample; the swap point
      depends on collection week.

## Follow-up

- **Relevance:** 4. Evaluation methodology for agent comparisons under
  a step or budget ceiling, the setting of every downstream `/iterate`
  arm with a wall budget and of MLE-bench-style runs. Material new
  evidence for [[concepts/hce-evaluation]] (second source, after
  wang2026harness, that a budget-hit run has two readings that can flip
  a registered comparison), [[concepts/budget-as-ceiling]] (the limit's
  value and unit reorder models) and
  [[concepts/evidence-gated-completion]] (the agent's declaration of
  done is neither necessary nor sufficient; the state is the outcome).
  Not 5: coding agents on one benchmark, one registered pair.
- **Box check (our inference).** The 11-24 hce-evaluation rule ("write
  `n_budget_hit` per arm; if it differs, report budget-hit runs at 0 and
  scored from their output") now has two sources and is not in
  `evaluation.md` §4. NOTES flagged adding it to the accepted proposal.
  Route to /elevate: a one-clause amendment to the coverage bullet
  ("a run stopped by its budget is graded on what it left and counted as
  `n_budget_hit`; report both readings when counts differ").
- **Cheap checks once artifacts are checked.**
  - Re-run the real-limit test at matched reasoning settings (GPT-mini
    with reasoning on).
  - Measure how often a user could identify a passing stopped state
    without hidden tests (e.g., the agent's own last test run).
  - Repeat on a benchmark with no public upstream (the fix-retrieval
    confound disappears).
- **Concept candidate waiting for a second source.** *Limit-blind
  long-run emulation*: with a harness that never shows the agent its
  limit and per-step state snapshots, one long run yields the score at
  every smaller budget, valid only while serving and environment are
  unchanged and only if checked against one real-limit run. McFadyen et
  al. 2026 is the nearest (submission-based) candidate. For now a
  section under [[concepts/budget-as-ceiling]].
- **Candidates** (cited, not yet in the graph):
  - McFadyen et al. 2026, "How inference compute shapes frontier LLM
    evaluation" (arXiv 2606.17930).
  - Liu et al. 2026a, "Coding agents have converged: Why the SWE-bench
    leaderboard can no longer order its top entries" (arXiv 2609.17394,
    ADMA 2026).
  - Hardy et al. 2026, "Agent evaluation reliability: More tasks won't
    (always) fix an agent leaderboard" (arXiv 2610.00651).
  - Gonuguntla 2026, "The replay gap: Static evaluation of model
    switching in LLM agents scores the wrong world" (arXiv 2608.08239,
    COLM 2026).
  - Xing et al. 2026, "CurveShift: Is agent progress scalar? Separating
    level from shape" (arXiv 2608.00355).
