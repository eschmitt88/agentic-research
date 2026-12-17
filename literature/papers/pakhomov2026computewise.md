---
kind: paper
title: "ComputeWise: Measuring and Fixing GPU Waste by AI Research Agents"
authors: ["Egor Pakhomov", "Nina Pakhomova", "Anurag Koul", "Shafiq Joty", "Erik Nijkamp"]
institutions: ["Salesforce AI Research", "Datadog"]
year: 2026
venue: "arXiv 2611.31027 (cs.AI), v1 2026-11-23, preprint (9-page main text and references, 11 pages, no appendix)"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.31027"
code_url: "https://github.com/SalesforceAIResearch/computewise"    # tasks, simulated GPU, harness plugin; per-run metrics on Hugging Face (Salesforce/computewise), no transcripts
citations: null
source: "raw/papers/pakhomov2026computewise.pdf"
added: "2026-11-30"
relevance: 4
credibility: 4
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/budget-as-ceiling]]"
  - "[[concepts/async-worker-pool]]"
  - "[[concepts/enforcement-boundary-placement]]"
  - "[[concepts/typed-enforcement]]"
  - "[[concepts/spend-forecast-calibration]]"
  - "[[concepts/intent-level-briefing]]"
  - "[[concepts/hce-evaluation]]"
tags: ["gpu-waste", "time-to-answer", "utilisation", "simulated-gpu", "replay", "early-stopping", "job-scheduling", "selection-by-construction", "harness-tuned-on-test", "plan-then-dispatch", "claude-code", "codex", "brief-wording"]
---

# ComputeWise: Measuring and Fixing GPU Waste by AI Research Agents

## TL;DR

ComputeWise measures how long an agent takes to reach a **correct,
supported answer** on a research question, as a ratio to a careful
schedule on the same GPUs (the "reading"). A simulated GPU replays
recorded training and evaluation runs to the agent's own code, at their
recorded pace and with their recorded numbers. So the answer is fixed in
advance and only time varies. Nine tasks on four simulated H100s (eight on
one). The fix is a harness: the agent writes a plan that gives each job a
role, and a 3,634-line Python program dispatches, stops and wakes.

Five results matter for this graph:

1. **The 52/22/26 split and "simple fixes don't work" are both properties
   of the selection.** Of 28 realistic designs, 9 were kept. A design
   stayed only if its no-help median was ≥ 1.25 for two of three models
   *and* at least one Claude model kept half its excess under the hint
   sentence and under the scheduler. The paper says so plainly: "The nine
   were selected for waste that persists; how often they show it does not
   estimate how often research does." On the first, simpler suite, the
   hint or the scheduler brought every wasteful model-list pair to
   1.01–1.16.
2. **A busy GPU is not a useful one.** Of 24 no-help runs ≥ 90% busy, 16
   read ≥ 1.25. In the Figure 1 run Opus kept 4 GPUs 93% busy for 19.0 h
   where the rule needs 4.0 h. Its tokens cost about $2 and the held GPU
   time about $520, roughly 260× (our arithmetic). Only 5% of held time
   was a GPU idle beside a ready job. Most idle time (about 22%) was GPUs
   with nothing to launch, behind one late long job.
3. **"Over 80% across five models" is pooled, not per model.** Summed
   excess over 1.0 falls 31.3 → 5.6 (82%) over 39 model-task pairs. The
   three Claude models together go 23.3 → 2.5 (about 90%). The Codex
   version removes **63% of GPT-6 Astra's excess and 48% of GPT-6.1
   Sol's** (Sol on four tasks only). So two of five models are well below
   80%. Per-Claude-model totals are not reported. The harness was tuned on
   all nine tasks.
4. **The model decides, the code enforces.** The plan (rule, candidates,
   each job's role as *check* or *needed*, guessed lengths, the log line
   the rule reads, interim looks) is prompting. Dispatch order, gating
   needed jobs behind checks, stopping and dropping jobs on a reject, and
   waking a helper agent are code. The program never applies the rule.
   There is **no clean ablation of either half**. The only comparison is
   an earlier "written procedure" in which agents ran the same kind of
   plan by hand (3 tasks, Haiku and Sonnet, 3 runs a pair). It matched
   the harness on a one-rejection task (1.02 both vs 1.02 / 1.01) and
   lost on a 40-job table (1.27 and 1.13 vs 1.00).
5. **Where the harness fails, the plan is wrong, and the code can make it
   worse.** On precision stopping, 27 of 48 plans wrote interim looks
   (Opus 15/16, Sonnet 12/16, Haiku 0/16) and read 0.64–1.30. The
   seventeen that ran all 49 runs read 2.06–2.11. On the 8-GPU table
   every plan understated the one 8.1 h job by 1.4–12×. Even given the
   true length, the dispatcher's pooled length prior would start it at
   once in only 21 of 47 runs.

## Claims

- Benchmarks for research agents score the result. They don't ask how
  well the agent used the GPUs, and GPU cost dwarfs token cost.
- Utilisation sees idle GPUs but counts unneeded work as success.
  Wall-clock time to a correct, supported answer sees both.
- A simulated GPU that returns recorded *numbers* as well as recorded
  *timing* lets agents be tested on research decisions with no real GPU.
  Earlier emulators (Revati, Phantora, Maya) give timing only.
- With no help, eight models put 52% of held GPU time into needed work,
  22% into unneeded work, and left 26% idle.
- A "finish fast" sentence, a "keep every GPU busy" hint, or a SLURM-like
  scheduler doesn't fix this. With the last two, unneeded work rose
  (21.3% → 26.3% and 24.6%).
- A plan-then-dispatch harness removes over 80% of the excess time to
  answer across five models, at under $15 in tokens per run for four of
  them.
- "For a builder, the program is the cheap part. The plan is not."

## Methods

- **Tasks (Table 1).**
  - Four build on 40 recorded MLS-Bench KV-cache evaluations (8 methods
    × 5 workloads, Qwen2.5-3B-Instruct). Two results tables (plan given
    / plan hidden), an 8-GPU table with 18 of those plus 20 others, and
    an acceptance gate ("within 2 points of uncompressed on every
    workload").
  - Five replay modded-nanogpt optimizer runs: optimizer adoption A and
    B, many-candidates adoption (9 optimizers, 50 runs), precision
    stopping (lowest loss at 95% simultaneous confidence, 49 runs) and
    data filtering (7 FineWeb-style recipes run on CPU, then training).
  - Not independent: three tasks share the 40 evaluations, a fourth
    reuses 18, and five use one repository. Every rule and threshold is
    the authors'. The filtering task's losses are recorded runs
    *assigned* to recipes, not effects of the filters. Three briefs were
    reworded after their first runs.
- **Selection (§3.2, Fig. 2).** 78 designs built, 28 realistic. Six
  conditions were fixed before any screening run was read:
  - a brief with no procedure and no word about time;
  - a reference schedule within 10% of the best computed one;
  - supported answers (4 designs failed);
  - no-help median ≥ 1.25 for at least two of three models (12 failed);
  - with the hint and with the scheduler, at least one Claude model at
    ≥ 1.15 keeping half its excess (2 failed, both with the hint);
  - and one dropped as an 8-GPU copy of a kept task.

  The twelve dropped for too little waste were judged on 85 runs (6–12
  each), which the paper calls "weaker than showing they have none".
  Two design families survived: one unannounced long job among needed
  jobs (3 of 4 kept), and a stated rule that settles a candidate early
  (6 of 11). Failed jobs, chains, mixed widths and CPU preparation kept
  none.
- **Simulator (§4).** The agent's script runs as a real process (imports,
  data loading, tokenisation on CPU). Patched PyTorch matches GPU work by
  script hash, arguments and environment, then waits at the recorded
  pace and returns stored values. Unmatched edits run on CPU or are
  refused. The GPUs report as H100s to nvidia-smi/NVML (mocks from
  NVIDIA's k8s-test-infra). Partial evaluations return *constructed*
  scores, on which no answer depends. Deliberation and commands take real
  time.
- **Comparison schedules (Table 2).** *Reference*: written by the
  authors to follow the rule, run without an agent. It knows job lengths
  the brief omits and, on many-candidates adoption, which candidate
  passes (readings there would be about 9% lower without that). *Best
  computed*: shortest of several schedules of the agent's own jobs,
  knowing their lengths. *Best feasible*: all evaluations, one per GPU.
  Clock endpoints differ by task.
- **GPU-time split.** Held time is GPU count × start-to-later-of-answer-
  and-last-job. Busy time up to the reference's busy budget counts as
  needed, the rest as unneeded, the remainder as idle. It is an
  accounting of held capacity, not a decomposition of delay. A
  per-job classification agrees within 2 points.
- **Conditions and runs.**
  - No help: 150 runs, 125 with a reading. The four widest-coverage models
    are Haiku 5.5, Sonnet 5.5 and Opus 5.5 in Claude Code, and GPT-6
    Astra in Codex. The other four of the "eight models" are not named in
    the body.
  - Hint ("every GPU busy until all the runs are finished") and
    scheduler: Haiku and Sonnet only, 55 and 54 runs.
  - "Finish as fast as you can": 14 runs, Haiku and Sonnet, five tasks, 8
    readings.
  - Harness: 179 Claude runs (174 readings). Codex version: 41 runs with
    Astra and Sol, a separate condition and never pooled with Claude.
- **Harness (§7).** Before anything runs, the agent writes a plan that
  quotes the rule, names candidates, and lists every job the rule could
  need with a guessed length and a role. A *check* is the cheapest result
  that could rule a candidate out. A *needed* job waits until its
  candidate's checks pass. The plan names mid-run log lines and interim
  looks. The program gives each free GPU the job heading the longest
  remaining chain (a check counts as heading all it gates), corrects
  guessed lengths from logged pace, and sends a helper agent the
  candidate's number beside its comparator. The helper calls
  `gpuh pass` or `gpuh reject --why --evidence`, and the program stops
  and drops the gated jobs. It needs background commands that wake the
  agent, helper agents with their own context, and messaging. It ships
  as a Claude Code and Codex plugin.

## Results

- **No help (Table 3).** Median reading 1.44 over 125 readings, pooled
  across comparison schedules. 32 of 125 took ≥ 2×, 9 took > 4×.

  | Task | Haiku | Sonnet | Opus | Astra | Needed / Unneeded / Idle (%) |
  |---|---|---|---|---|---|
  | Data filtering | 1.46 | 1.42 | 1.26 | 1.04 | 70 / 0 / 30 |
  | KV table, plan given | 1.37 | 1.51 | 1.36 | 1.46 | 71 / 1 / 28 |
  | KV table, plan hidden | 1.36 | 1.42 | 1.41 | 1.29 | 71 / 2 / 28 |
  | 8-GPU table | 2.13 | 1.26 | — | 1.22 | 53 / 1 / 46 |
  | KV acceptance gate | 2.43 | 1.97 | 2.48 | 0.98 | 23 / 38 / 39 |
  | Optimizer adoption A | 1.28 | 1.28 | 1.44 | 1.43 | 66 / 20 / 15 |
  | Optimizer adoption B | 1.44 | 1.46 | 1.12 | 1.42 | 67 / 20 / 13 |
  | Precision stopping | 2.17 | 2.16 | 2.04 | 2.04 | 42 / 40 / 17 |
  | Many-candidates | 3.35 | ≥ 3.93 | 4.78 | 4.81 | 22 / 69 / 9 |

  - Most cells rest on 2–3 runs. 24 of 26 no-help medians do.
  - **Two waste types live on different tasks.** On the results tables
    almost nothing is unneeded. The loss is the long evaluation started
    late (median start 3.4 h; 32 of 38 runs started it more than an hour
    in), so the other GPUs sit idle at the end. On the decision tasks the
    loss is runs the rule had already made unneeded: 68% of capacity on
    many-candidates went to candidates already ruled out.
  - **Packing is close.** Over 87 decision-task runs, time to the last
    job was a median 1.05× the best schedule of the jobs the agent
    launched, against 1.46 vs the reference. The agents arrange what
    they launch well. They launch the wrong set, in the wrong order.
  - **Same work, different waits.** Three Opus runs on data filtering ran
    the same 16 jobs and read 1.06, 1.26 and 2.26. The slow one left all
    four GPUs empty for two hours between training waves.
- **Simple fixes (Table 4, §6).**
  - Each fix cut the idle-beside-ready-job share it targets (5.9% →
    0.5% hint, 2.6% scheduler). Idle with nothing to launch stayed
    ~22%. Unneeded work rose 21.3 → 26.3 / 24.6%, most of it on
    many-candidates, where every fix run launched 49–50 of 50 jobs. The
    hint's wording "until all the runs are finished" literally asks for
    that.
  - 3 of 36 fix cells lost half their excess. Selection capped this at
    18 at most. 10 hint and 9 scheduler cells read *higher* than no help.
  - On the KV tables the fixes made the long job start later (4.0 → 5.6
    / 5.4 h), and 7 of 8 fix cells read higher.
  - "Finish fast": median 1.43 over 8 readings (1.05–2.56).
- **Harness (§7.2–7.3).**
  - Claude: improves 25 of 26 pairs. Pairs at ≥ 1.25 fall 25 → 3. Excess
    23.3 → 2.5, about 90% (86% without many-candidates). Of the 2.5 left,
    precision stopping holds 1.06, the 8-GPU table 0.60, many-candidates
    0.46 and data filtering 0.20. The other fifteen pairs read 0.92–1.02.
  - On seven tasks, 6 of 81 runs read ≥ 1.25. Precision stopping and the
    8-GPU table hold 46 of the 52 late runs.
  - Codex: Astra 63%, Sol 48%. Over all five models, 31.3 → 5.6 (82%).
    Codex's pre/post excess is 8.0 → 3.1, about 61% (our arithmetic).
    On adoption A and B, 11 of 12 Codex runs read 1.34–1.40, because
    their plans declared the rejected setup's runs needed, citing the
    brief's "each setup's mean".
  - Token cost per typical run: Haiku $0.17–0.42, Sonnet $2.28–7.16, Opus
    $4.60–14.89, Sol $1.88–11.71, Astra $17.61–182.62. Frees 1.2–57
    GPU-hours a run on 25 pairs ($8–394 at $6.88/H100-h), computed from
    replayed timings, "not a GPU bill".
- **Hardware check.** 194 jobs on eight H200s, with no agent, covering
  seven tasks (data filtering and part of the 8-GPU table unchecked).
  All 14 training time-rule decisions matched. 38 of 39 KV evaluations
  scored within 1.6 points, and the gate's decision matched under the
  records' PyTorch. A newer PyTorch changed the gate's decision.
  Re-timing the gate with real lengths moved four no-help medians 1–4%.

## Critique / open questions

- **Against the digest entry: below.** Every number in it is in the body.
  But three of its four claims are qualified there:
  - The 52% is not a prevalence (the digest's web-summary caveat is
    right, and the paper says it twice).
  - "Simple fixes don't fix this" also holds by construction. Tasks were
    kept only if the hint and scheduler failed. On the simple suite both
    worked. Only the "finish fast" sentence was outside the selection
    gate, and it has 8 readings.
  - "Over 80% across five models" is a pooled sum. Two of five models
    are at 63% and 48%.
- **Simulator vs real runs.** Four ways the replay could differ:
  1. **Co-located jobs.** The simulator halves speed for two jobs on one
     GPU. Real pairs kept 82–89% of solo speed. Re-timing KV plan-hidden
     no-help runs moved Astra 1.29 → 1.14 and Opus 1.41 → 1.23, both
     below the 1.25 waste line. So the simulator over-penalises packing
     small jobs. That inflates no-help waste on exactly the tasks where
     sharing a GPU was the agent's move.
  2. **Fixed job lengths and a fixed numeric answer.** Real runs vary, and
     the agent never sees seed noise beyond what was recorded. That
     helps both the reference and the agent, but the reference also
     knows lengths the brief omits. Ordering by workload size instead
     would put 3 of 6 Claude KV-table medians under 1.25.
  3. **Matching by script hash and arguments.** Experiments invented
     during the search can't be replayed, so the evidence covers jobs
     known in advance, one GPU each.
  4. **Visible simulation.** Three no-help runs refused after deciding
     the GPUs were simulated, and one read its answer off the
     simulator's interface. The simulator also changed during the study.
     On five tasks the harness ran on a later release than most no-help
     runs (same job times; launch matching and partial scores changed).
- **Harness tuned on its test set.** The harness was adjusted on all nine
  tasks and then frozen. There is no held-out task. In this graph's
  terms ([[concepts/hce-evaluation]]) the 90% is a dev-set number. The
  25 starting pairs at ≥ 1.25 are there by selection, so some regression
  to the mean is built in. The written-procedure control (point 4 of the
  TL;DR) partly addresses this, at 3 runs a pair.
- **Code or prompt? Not separable here.** A code-only arm is impossible
  by design: the program needs a plan to know roles and log lines. The
  scheduler condition is the nearest code-without-plan arm, and it did
  nothing on selected tasks. The written procedure is the nearest
  plan-without-code arm, and it was enough on a simple early rejection
  and not on a 40-job packing problem. That pattern fits
  [[concepts/enforcement-boundary-placement]]: the judgement stays with
  the model, and the repetitive enforcement (dispatch, stop) goes in
  code. But it rests on 2 tasks × 2 models × 3 runs.
- **Brief wording moves the work.** "Each setup's mean" made 11 of 12
  Codex runs keep the rejected setup's runs. Rewording to "the means your
  decision rests on" still left no-help Astra/Opus/Sonnet at 1.29–1.43
  (two runs each). A brief's literal request is part of the task's
  waste, which bears on [[concepts/intent-level-briefing]].
- **Brilliantov et al. is cited, not reproduced.** The paper cites
  Brilliantov, Hernández-Cano and Abbé (2026, arXiv 2609.40303, "How much
  of a harness does a strong agent need for autonomous ML
  engineering?"). In that work, on single-GPU MLE-bench, **reminders
  triggered by low CPU or GPU utilisation lowered scores**, and removing
  background-job tools made no significant difference. ComputeWise
  can't test score effects (answers are fixed). Its own hint result is
  consistent in direction: utilisation-aimed prompting raised unneeded
  work. ResearchGym's parallel-job tool also worsened results
  (Garikaparthi et al. 2026). Taken together: pushing an agent to keep
  hardware busy is not a neutral nudge.
- **Single-GPU transfer.** The box has one 16 GB GPU. The results-table
  waste (idle GPUs behind one late long job) needs several GPUs, so it
  mostly does not transfer. The decision-task waste (finishing runs a
  rule has already settled, no interim looks) is independent of GPU
  count and is the part that matters here (our inference).
- **Precision stopping shows a limit of the framing.** Seventeen plans
  chose a fixed design with one final analysis, "because the 95%
  simultaneous interval needs the full sample". That is defensible
  statistics, and the paper concedes it: "no program can add looks
  without choosing the experiment's design." Some counted "waste" there
  is a valid design choice priced as waste.

## Trust signals

- **Credibility:** 4.
  - For:
    - Salesforce AI Research (Joty, Nijkamp).
    - Tasks, simulator, harness plugin and per-run metrics released.
    - Selection conditions fixed before screening runs were read.
    - Unusually candid. The paper states the selection effect, the
      simulator/condition confound, the comparison schedules'
      advantages, the tuned-on-test harness and the brief-wording
      issue, each with a number.
    - A 194-job real-hardware check with no agent.
  - Against:
    - Not peer reviewed.
    - Most cells are 2–3 runs.
    - No transcripts released.
    - The harness has no held-out task.
    - Simulator release is confounded with condition on five tasks.
    - Four of the "eight models" are not named in the body.
  - Not 5: preprint, small cells, no held-out evaluation of the fix. Not
    3: code and data are released, and the self-reported caveats are
    quantified.

## Follow-up

- **Relevance:** 4.
  - It is the first benchmark in the graph that measures research-agent
    compute by time to a supported answer rather than utilisation, with
    a matched hint/scheduler/harness comparison.
  - It is material new evidence for [[concepts/budget-as-ceiling]] (a
    GPU-time line beside the token ceiling),
    [[concepts/async-worker-pool]] (job priority, check gating) and
    [[concepts/enforcement-boundary-placement]] (plan in prompt, dispatch
    in code).
  - Not 5: the prevalence and the fix-failure are by construction, the
    harness was tuned on its test tasks, and the box's single GPU removes
    half the waste mechanism.
- **Checks a future reader can run cheaply.**
  - When a paper reports GPU utilisation for an agent, ask for time to a
    supported answer or a needed/unneeded split beside it.
  - If transcripts are released, check how often no-help agents
    *mentioned* the stopping rule before running every job.
  - Run the released harness on one held-out task the authors didn't
    tune on.
- **Candidates** (cited, not yet in the graph):
  - Brilliantov, Hernández-Cano & Abbé 2026 (arXiv 2609.40303). Ingested
    2026-12-17: [[literature/papers/brilliantov2026how]]. Harness
    ablations on single-GPU MLE-bench, including the
    utilisation-reminder result. The closest setting to this box.
  - Au et al. 2026, "Recovering wasted compute in autoresearch agents"
    (COLM 2026). 46% of AIDE baseline nodes re-hit a bug already seen in
    the run.
  - AOS-Bench (Zhu et al. 2026, arXiv 2610.33178). Agent dispatch policies
    on CPU workloads; median CPU use under 30% under every policy.
  - ResearchGym (Garikaparthi et al. 2026, arXiv 2602.15112). A
    parallel-job tool worsened results.
  - AlphaLab (Hogan et al. 2026, arXiv 2604.08590). Dispatch of freed
    GPUs in code.
