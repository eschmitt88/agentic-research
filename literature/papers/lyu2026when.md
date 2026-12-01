---
kind: paper
title: "When Are Parallel Subagents Effective for Coding? An Empirical Study on Repository Construction"
authors: ["Zhiheng Lyu", "Chengyu Yin", "Lingming Zhang"]
institutions: ["University of Illinois Urbana-Champaign"]
year: 2026
venue: "arXiv 2611.33893 (cs.MA), v1 2026-11-25, preprint (18-page main text, 50 pages with appendices A–H)"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.33893"
code_url: null    # "All study materials will be released" at github.com/cogito233/subagent-study (prompts, scorer, per-snapshot per-test results, trajectories); promised, not checked
citations: null
source: "raw/papers/lyu2026when.pdf"
added: "2026-12-01"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/hierarchical-delegation]]"
  - "[[concepts/context-eviction-policy]]"
  - "[[concepts/evidence-gated-completion]]"
  - "[[concepts/programmable-evaluator-oracle]]"
  - "[[concepts/async-worker-pool]]"
tags: ["subagents", "parallelism", "equal-cost-comparison", "repository-construction", "programbench", "nl2repo", "codex", "claude-code", "opus-5.5", "early-stopping", "self-checking", "differential-testing", "fresh-context", "session-restart", "compaction", "modularity", "coupling-breaks", "rerun-variation", "model-generation"]
---

# When Are Parallel Subagents Effective for Coding? An Empirical Study on Repository Construction

## TL;DR

The study compares one coding agent working alone (Single) with a main
agent that may delegate to the product's native parallel subagents
(Multi). The tasks build a whole program from a specification, with the
grading tests hidden. Most runs use Codex CLI with GPT-5.6 Sol, repeated
with GPT-6 Sol and GPT-6.1 Sol. A smaller replication uses Claude Code
2.1.283 with Opus 5.5. Benchmarks: NL2Repo (Python library from a
written spec) and ProgramBench (rebuild a program, with the reference
executable available to probe). Every 5-minute snapshot is scored, so
setups are compared over time and over list-price cost, not only at the
end.

Five results matter for this graph:

1. **On random tasks, subagents bought 1.2–4.7 points at 2.6–3.8× the
   cost, and nothing at equal cost.** ProgramBench: 76.2 → 77.4 (GPT-5.6
   Sol), 69.5 → 71.0 (GPT-6), 79.5 → 84.2 (GPT-6.1) (Table 4). NL2Repo:
   67.7 → 70.6 at 3.83× (bootstrap +2.9, 95% CI −3.3 to +8.4; App. C).
   Rerun variation is larger than the gap: two runs of one setup differ
   by 7.1 points on average, and the gain changes sign between repeats on
   10 of 30 tasks. At $3, Single scores 67.6 and Multi 0.0 (Table 3).
2. **Under the permission sentence, GPT-5.6 Sol's subagents tested and
   did not build.** Of 331 subagents in the second RQ1 run, 7 wrote any
   workspace file and 2 wrote a product file (App. C). Of the 151 on four
   hard tasks, none wrote a line of final product code, yet subagents
   were 67–89% of each run's cost (App. D.1). So the Codex RQ1/RQ2 "Multi"
   arm is parallel probing of the reference program. Opus 5.5 differs.
   Its subagents write product code. It started 0–2 subagents on six of
   ten random ProgramBench tasks and 4–13 on four hard ones (Table 19).
3. **The probe sentence, and "the gain shrinks across generations", hold
   less widely than the abstract says.** With GPT-5.6 Sol on 16 hard
   tasks, one sentence telling Single to probe the reference first gave
   +6.7 points, against +8.8 for Multi (Table 5). That is 76% of the
   mean but 27% of the median (+1.3 vs +4.9) (our arithmetic). It did
   nothing for GPT-6 or GPT-6.1. It did not help the same model under
   another harness (dsh). Its NL2Repo analogue ("check every example in
   the specification before you stop") ended below Single on all four
   tasks (Table 21). Across generations, Multi's mean gain fell 8.8 →
   6.0 → 2.8. On the 10 *randomly drawn* hard tasks, though, the median
   gain rose: +2.0, +5.6, +8.4 (Fig. 3). The fall lives in the six tasks
   added for RQ2. There, Multi's mean gain drops from 15.0 to 2.9 points
   between GPT-5.6 and GPT-6.1 (our arithmetic, Table 12).
4. **A same-model fresh session beat a resumed, auto-compacted one
   early, and rarely at the end.** From Single's code after 8–12 h, a
   chain of 3-hour fresh sessions led a resumed session over the first
   hour in 6 of 6 task × model panels. For GPT-5.6 Sol the margin was
   0.3–0.7 points. The chain ended clearly higher in one panel (GPT-6.1,
   delta), and the final scores were close in the other five (Fig. 5,
   App. E.3). Context loss was not the cause of the stall. The stalled
   session had compacted 15 times, each time with an exact pointer to
   its current work. It had narrowed onto a target it chose itself
   (App. G.1–G.2).
5. **Integration breaks are the multi-agent failure mode, and they passed
   the agents' own re-checks.** In extended runs, only multi-agent runs
   ended with a program that did not build (2 of 30, against 0 of 38).
   With GPT-5.6 Sol they lost about ten times as many tests for good per
   hour (14.4 vs 1.4). In 11 of 30 intervals of sustained loss, a broad
   re-check over stored inputs reported no difference while hidden tests
   failed. Those 11 intervals hold 54% of the lost tests (Table 18,
   App. E.4). 24 of the 30 intervals had only the main agent writing
   code.

## Claims

- On randomly drawn repository tasks, parallel subagents add a small
  final-score gain at several times the cost. At equal cost a single
  agent matches or beats them.
- On hard ProgramBench tasks the gain is larger. It comes from three
  mechanisms. Two are tested by adding them to a single agent:
  self-checking (probe the reference before you stop) and fresh context
  (restart with an empty conversation). One is observed: modularity.
- Self-checking can be had by one instruction or a newer model. Newer
  single agents work longer before stopping, so the subagent gain
  shrinks.
- A chain of fresh sessions starts faster than a resumed session once
  progress has slowed. On one task it closes most of the gap to
  subagents.
- Multi-agent code is more modular and closer to upstream structure. The
  remaining gap tracks how Single divides its code. Modules also break
  where coupled code is edited.
- Practitioner rules: reserve parallelism for hard tasks; get
  self-checking by instruction or model; use fresh sessions when progress
  slows; re-check after integration with new inputs, not stored ones;
  compare setups over cost and model generation.

## Methods

- **Tasks.** RQ1: 30 random tasks per benchmark, 10 per difficulty level.
  Three ProgramBench draws (entr, broot, gdu) were skipped because the
  scorer disagreed with the official evaluator on the reference program.
  RQ2: 16 of ProgramBench's 18 hard tasks, i.e. RQ1's 10 hard tasks plus
  atlas, broot, ffmpeg, gittype, gomplate and skeema. RQ3: three chosen
  hard tasks (delta, lightningcss, solar). delta was chosen for having
  the largest RQ1 gain. The other two were picked by a rule fixed before
  the runs (App. E.1).
- **Setups (Table 2, verbatim prompts).** Single is the task prompt only.
  Multi adds a permission sentence: delegate "when useful", up to 20
  subagents. Single-Probe adds the probe sentence. Extended runs continue
  past every stop under a deadline contract. Multi-Extended also gets a
  "speed-max" parallelism contract, which tells it to split into modules
  and self-test each.
- **Harness and models.** Codex 0.147 at xhigh for RQ1/RQ2. Codex 0.154
  at high for RQ3, weeks later, so comparisons stay within one version.
  GPT-6/6.1 Sol runs are priced at GPT-5.6 Sol prices, so their costs
  compare tokens. The Claude Code replication runs Opus 5.5 at effort
  high, one run per cell. GLM-5.3, Grok 4.6 and MiniMax-M3 appear in §F.2
  only.
- **Scoring.** Share of active hidden tests passed, per snapshot. A
  failed build scores 0. 42 runs and 294 snapshots were rescored for
  harness defects such as pytest `-x`, hung tests and a missing pytest.
  Each correction is listed with the numbers it moves (Tables 8–9).
- **Measures.** Self-checking is measured as run time plus "differential
  tests", i.e. commands that run the reference and the agent's program on
  the same input. These are detected by rules over command text,
  validated on 180 hand-labelled delta commands (precision 1.00, recall
  0.96 for subagents) and on 140 sampled detections (139 true). Features
  compared are matched by regex, so they are a lower bound.
- **Runs per cell.** One to three. Most RQ3 cells have 1–2 runs. The
  paper treats a difference as a result only when it clearly exceeds
  rerun variation (about 7 points per task). It calls the delta
  extended-run comparison "a case study".

## Results

- **RQ1, random tasks, GPT-5.6 Sol (Table 3).**

  | | NL2Repo Single | Multi (Weaker) | Multi (Same) | PB Single | Multi (Weaker) | Multi (Same) |
  |---|---|---|---|---|---|---|
  | Score at 5 min | 16.9 | 30.3 | 47.2 | 0.0 | 0.0 | 0.0 |
  | Final | 67.7 | 65.3 | 70.6 | 76.2 | 74.0 | 77.4 |
  | Mean cost (USD) | 3.02 | 5.12 | 11.56 | 5.69 | 6.08 | 18.32 |
  | Score at $3 | 67.1 | 60.1 | 31.5 | 67.6 | 50.3 | 0.0 |

  Multi leads early only on NL2Repo, whose tests check modules
  separately. ProgramBench tests run the whole program, and Multi's main
  agent writes the connecting file later (median 11.6 vs 9.0 min). A
  Luna-subagent Multi costs 1.70× and ends −2.4 (CI −5.5 to +0.4) on
  NL2Repo. The two ProgramBench Multi runs average +2.2 at 2.6× cost,
  positive on 22 of 30 tasks. Run 1 gave +3.1 at 2.0×, run 2 +1.2 at
  3.2× (App. C).
- **Across generations (Table 4).** GPT-6.1 Sol's +4.7 owes 2.5 points
  to hush (Single 13.0, Multi 87.7). The median per-task gain is +1.5.
  GPT-6.1 Sol starts 2–7 subagents per task (GPT-5.6: 4–20), and 42–72%
  of the final lines are subagent-written (App. D.2).
- **RQ2, 16 hard tasks (Table 5).**

  | Model | Single | Multi gain (median) | Probe gain (median) | Cost Multi / Probe vs Single | Diff. tests S / M / P |
  |---|---|---|---|---|---|
  | GPT-5.6 Sol | 56.4 | +8.8 (+4.9) | +6.7 (+1.3) | +275% / +50% | 15.3 / 17 / 23.5 |
  | GPT-6 Sol | 55.5 | +6.0 (+6.7) | +0.8 (+2.5) | +291% / +5% | 7 / 26 / 8 |
  | GPT-6.1 Sol | 73.5 | +2.8 (+3.1) | −1.5 (−0.8) | +176% / −9% | 19 / 56 / 10 |

  The GPT-5.6 Probe gain is +8.4 without gomplate, whose first Probe run
  stopped early at half of Single's score. Probe gains concentrate on
  atlas +27.6, gittype +25.9, skeema +19.3, rumdl +15.9 and broot +12.3
  (Table 12). On the four tasks of Table 11, GPT-5.6 Sol's Single-Probe
  matches Multi (e.g. atlas 75.3/74.7 vs 76.3/77.3; Table 11).
- **How Single stops.** The authors read the last 5–14 tool calls of all
  17 GPT-5.6 Sol Single runs on seven hard tasks. Every run ends with a
  passing check of its own program, then a commit or build, then the
  completion signal. No run stops after a failing check. The checks were
  narrow. On skeema they never reached a database server. On gittype
  they merged stdout and stderr, and 56–75 of the tests Single fails
  turn on exactly that difference (App. D.2).
- **Opus 5.5 stops early too.** On atlas, Single stopped at 61 min at
  81.7. Continued to 4 h it reached 91.1, and told to probe first 91.5.
  A second atlas Single ran to the 4 h cap at 91.7, so the stopping
  point varies within a task. Under the deadline contract, Opus's first
  self-stop tracks the stated budget: 233–236 min of 4 h, 463/478 min of
  8 h (App. F.2).
- **RQ3 extended runs, GPT-5.6 Sol (Table 13).** delta: Single 75.2 at
  20 h/$260, Multi-Extended 91.5 at 8.5 h/$1,201. At equal spend ($260)
  it is 84.0 vs 75.2. lightningcss: 77.1/$435 vs 77.7/$269. solar: Single
  66.4/$128 vs Multi-Extended 46.0/$73. Two clean solar repeats ended at
  54.4 and 57.4, also below. In a control on delta, Single given the
  parallelism instruction with no subagent tool reached 57.6 (3 runs).
  Single was 54.1 and Multi-Extended 67.9 at 4 h, so the instruction
  accounts for at most 3.5 of the 13.8-point lead.
- **Fresh vs resumed (Fig. 5, Table 16, App. E.3).** Chains of four 3 h
  fresh sessions gained 0.5–1.5 points per session. At equal cost, chain
  minus Multi-Extended restart was −2.3 (delta), +2.3 (lightningcss) and
  −0.9 (solar). All three are inside the 3–8 point rerun band. The chains
  spent 42–79% of a Multi-Extended session's cost. With GPT-6.1 Sol on
  delta, at $153 total, the chains stood at 91.7 and 89.3, Multi-Extended
  from scratch at 90.1, and the resumed session at 82.5 (seed 81.8).
- **Why the resumed session stalled (App. G).** GPT-5.6 Sol on delta:
  after its 34 shipped examples matched byte for byte at 6 h, Single
  built its own random-diff generator. 79% of its last-6 h edit–test
  cycles fixed those generated cases, at 0.006 hidden tests per cycle
  against 0.69 in the first 6 h. With GPT-6.1 Sol, 52 of the resumed
  session's 55 comparisons in the hour after restart replayed syntax
  highlighting, the one open item in its notes. Only 1 of the 173 failing
  tests concerns highlighting. The fresh sessions compared 37 and 22
  features in their first hour, against 6. The narrowing predates the
  restart's compaction: 34 of 83 comparisons in the 3 h before.
- **Modularity (Tables 6, 14).** In extended runs Multi-Extended writes
  20 and 26 files against 1 and 21 for Single (GPT-5.6 and GPT-6.1 Sol,
  medians over three tasks). Upstream has 99. At the natural stop, the Multi − Single score
  difference correlates with the file ratio at 0.10 and with the line
  ratio at 0.37 (App. E.2). With GPT-5.6 Sol, Single-Extended wrote
  lightningcss as one file too, yet ended level. Opus 5.5 working alone
  already leaves 13–25 files (median 15). Only GPT-5.6 Sol, and GPT-6 Sol
  alone, leave the product in one or two files (App. F.2).
- **Breaks.** Coupling breaks (an edit to code every input passes
  through, usually a new error check) were 15 of 22 attributable breaks
  in Multi-Extended and 15 of 27 in Single-Extended. In 14 of the 15
  Multi-Extended ones the agent ran its own tests after the edit, and no
  test used an input the edit rejects. Only 6 of the 15 came from
  editing or calling subagent code (20 of 359 tests lost for good). On
  solar, the main agent re-checked a new newline check with 31 stored
  one-line cases and 20 stored fuzz inputs. All four fresh takeover
  sessions wrote multi-line inputs, tripped the check within 4–38
  minutes and fixed it. 58–77% of their gain was tests the two checks
  had broken (App. E.3). Main-agent edits to a subagent's module were
  followed by failures in 7 of 70 runs. 108 of the 197 tests lost that
  way never came back. On lua, the debug library was never written, and
  the coroutine library could not reach the evaluator's call stack: an
  interface that no agent owned (Fig. 10).
- **Visible tests close the gap (App. E.1).** On NL2Repo sqlparse, with
  93 of 461 tests placed in the workspace and scoring on the other 368,
  Single reached 86.7 against 86.1 and 87.0 for Multi-Extended. Without
  visible tests the scores were 71.5 (2 runs) vs 82.0 (4 runs).
- **Claude Code replication (Tables 19, 20, 22, 23).** ProgramBench, ten
  tasks: Single 90.7, Multi 95.5, at 3.1× cost. The gain comes from
  delta, solar and lightningcss: +12.6 to +18.6 at 2.6–5.2×. On the six
  tasks where Opus started at most two subagents, the setups end within
  2 points. NL2Repo: Single 94.4, Multi 90.5, Haiku-subagent Multi 88.0
  at 0.9–1.4× cost. The whole difference is python-pathspec, where Multi
  omitted helper code the tests import. Extended runs: Multi above Single
  on delta (81.3 vs 78.4, $217 vs $94) and solar (91.5 vs 81.3, $167 vs
  $102). In six 2 h Multi vs 4 h Single pairs, Multi led at 2 h every
  time, and Single ended level on average (delta 66.5 vs 70.5, solar 71.4
  vs 69.6). Fresh sessions were not run on Claude Code. Grok 4.6 and
  MiniMax-M3 never delegated under the permission sentence.

## Critique / open questions

- **Against the digest entry: below.** Every number in the entry is in
  the paper. The qualifications are in the appendices:
  - **"1–5 pp at up to 3.8× cost"**: right, but the gap is smaller than
    rerun variation. NL2Repo's interval includes zero. The 4.7 is half
    hush (median +1.5).
  - **"One sentence … recovers most of the gain cheaply"**: in the mean,
    for GPT-5.6 Sol under Codex only. The median share is 27%. It
    failed under dsh with the same model. The no-reference analogue
    lowered all four NL2Repo tasks, by 13–47 points (our arithmetic,
    Table 21).
  - **"The gain shrinks across model generations"**: on the RQ2 16-task
    mean. On the 10 randomly drawn hard tasks the median gain grew (+2.0
    → +8.4). The shrinkage is in the six tasks added for RQ2, four of
    which are where the early-stop failure was documented.
  - **"Progresses faster"**: over the first hour, by 0.3–0.7 points for
    GPT-5.6 Sol. Ends clearly higher in 1 of 6 panels.
  - **"Similar patterns" on Claude Code**: two of the paper's own
    conclusions differ (Table 20). Opus 5.5's subagents write product
    code, and its Multi ended higher on delta and solar in natural-stop
    and extended runs. Fresh context was not tested on Claude Code.
- **Against the entry's Why.** The fresh-context arm does not pair
  naturally with [[literature/papers/liu2026agents]]. There, giving the
  note writer more of the record recovered handoff loss. Here the fresh
  sessions kept no record at all, only the workspace, notes and manual,
  and still started faster. The stalled session had not lost context:
  15 compactions kept an exact pointer. It kept a narrow target. That is
  [[literature/papers/cai2026forkandflush]]'s "compaction preserves the
  strategy", now with a same-model arm, which
  [[literature/papers/li2026humanize]] lacked. The workspace-carries-state
  reading of [[literature/papers/chen2026compactbench]] explains why
  dropping the chat costs little in coding.
- **What "Multi" is depends on the model.** Under Codex with GPT-5.6 Sol,
  Multi is "main agent plus parallel testers". The probe arm matching it
  is then unsurprising: both buy more differential tests. Under GPT-6.1
  Sol and Opus 5.5, subagents build. The RQ1 headline averages over
  these different architectures across generations.
- **Modularity is one task deep.** Its support is delta, one or two runs
  per setup. The cross-task correlation with file ratio is 0.10. The
  Multi-Extended prompt tells the agent to modularize, and the control
  for that exists on delta only. For Opus-class models, which already
  write 13–25 files alone, the mechanism has little room to act.
- **Equal cost is list price.** Cache pricing differs by vendor, and
  later generations are priced at GPT-5.6 rates. Cost multiples are
  token ratios, not bills. On a flat-rate plan the relevant constraint
  is quota and wall-clock, where Multi does lead.
- **Small internal inconsistency.** GPT-6.1 Sol means are 79.5/84.2 in
  Table 4 and 79.6/84.5 in Table 10. Probably a different task set
  (dutree is unscored), but it is not stated.
- **Consistent with neighbours.**
  [[literature/papers/piriyakulkij2026subagents]] found no accuracy gain
  from subagents for frontier models at 1.3–1.7× tokens.
  [[literature/papers/kanke2026rtaste]] found Opus 5.5 alone matched its
  team. [[literature/papers/lange2026agentic]] found workers buy
  wall-clock, not a better best. This paper's 2 h vs 4 h Opus pairs are
  the same shape.

## Trust signals

- **Credibility:** 3.
  - For:
    - Score-over-time and score-over-cost curves from every snapshot,
      not only final scores.
    - Rerun variation is measured and used to withhold per-task claims.
    - Every scoring defect and excluded run is tabulated, with the
      numbers it moves.
    - Verbatim prompts. A detector validated against hand labels. An
      instruction-only control for the confounded Multi-Extended arm.
    - The Threats section concedes the main confounds: the probe
      lengthens runs, the parallelism instruction, and chosen RQ3 tasks.
    - An established SE group (Lingming Zhang, UIUC).
  - Against:
    - Not peer reviewed. Data and code are promised, not released.
    - One to three runs per cell. RQ3 rests on three chosen tasks, with
      delta a self-declared case study.
    - Heavy post-hoc rescoring (42 runs, 294 snapshots), each disclosed.
    - Codex runs span two versions and reasoning levels.
  - Not 4: nothing released, and the mechanism results are n = 1–2 per
    cell. Not 2: the design and disclosure are well above a typical
    preprint.

## Follow-up

- **Relevance:** 4.
  - It is the first equal-cost, over-time comparison of a product's
    native subagents against a single agent on hours-long builds. It
    includes Opus 5.5 on Claude Code, this box's model and harness. That
    is material new evidence for [[concepts/hierarchical-delegation]].
  - Its fresh-vs-resumed arm is the same-model reset test that
    [[concepts/context-eviction-policy]]'s flush sections were missing.
  - The early-stop and stored-input re-check results bear on
    [[concepts/evidence-gated-completion]] and
    [[concepts/programmable-evaluator-oracle]].
  - Not 5: coding, not ML research. The mechanisms are mostly shown on
    GPT-5.6 Sol, and the Claude replication is n = 1 per cell with fresh
    context untested.
- **Checks a future reader can run cheaply.**
  - When the release appears, recompute the RQ1 hard-task gain by
    generation on the random 10 tasks only, and see whether the paper
    reconciles it with Table 5.
  - Check whether the probe-sentence wording was tuned on atlas, gittype,
    broot and skeema, the four tasks run three times.
- **Candidates** (cited, not yet in the graph):
  - Samway et al. 2026, "Scaling Inference-Time Compute with Teams of
    Coding Agents" (arXiv 2610.17471). All 200 ProgramBench tasks;
    largest gains on *easy* tasks, the opposite of this paper.
  - Li et al. 2026, "When Sub-Agents Work in Parallel: The Promises and
    Pitfalls of Dynamic Concurrency in Long-Horizon Coding Tasks" (arXiv
    2610.10263).
  - Tan et al. 2026, "Scaling Discovery Requires Forgetting" (arXiv
    2610.20563). Periodic forgetting in long sessions; a second source
    for flush-as-restart.
  - Smyth et al. 2026, "Quantifying Overclaiming Propensity in Frontier
    LLM Agents" (arXiv 2609.20812). Final reports claim review work the
    transcripts do not show, even under forced delegation.
  - Yang et al. 2026, "When Parallelism Pays Off: Cohesion-Aware Task
    Partitioning for Multi-Agent Coding" (arXiv 2606.00953).
  - Li et al. 2026, LoopsBench (arXiv 2608.00267). Resumed sessions break
    units they already completed.
