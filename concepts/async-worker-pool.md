---
kind: concept
name: "async-worker-pool"
status: experimental
added: "2026-04-24"
source_papers:
  - hambardzumyan2026aira
  - li2025fm
  - hu2026flashevolve
  - pakhomov2026computewise
  - cao2026full
sources:
  - "[[literature/papers/wu2026rules]]"
  - "[[literature/papers/luyten2026what]]"
  - "[[literature/papers/shi2026decentralized]]"
  - "[[literature/papers/zhang2026agora]]"
  - "[[literature/papers/hambardzumyan2026aira]]"
  - "[[literature/papers/li2025fm]]"
  - "[[literature/papers/hu2026flashevolve]]"
  - "[[literature/papers/philippov2026glite]]"
  - "[[literature/papers/ishibashi2026effective]]"
  - "[[literature/papers/li2026autorecsys]]"
  - "[[literature/papers/lange2026agentic]]"
  - "[[literature/papers/shi2026weight]]"
  - "[[literature/papers/pakhomov2026computewise]]"
  - "[[literature/papers/cao2026full]]"
used_by: []
related_concepts:
  - "[[concepts/evolutionary-expansion]]"
  - "[[concepts/budget-as-ceiling]]"
related_experiments: []
tags: [infrastructure, async, parallelism, distributed]
---

# async-worker-pool

## Definition

Autonomous experiment execution runs on a pool of asynchronous
workers sharing a job queue. Workers claim experiments, run them,
report metrics, and free themselves. The orchestrator proposes new
experiments faster than any single worker can execute them;
parallelism comes from the pool, not from a single worker running
faster.

## Why it matters

AIRA_2 ([[literature/papers/hambardzumyan2026aira]]) names
synchronous execution as one of three dominant bottlenecks in AI
research agents. At steady state, a single-worker loop is GPU-idle
most of the time (proposing, analyzing, writing) and GPU-bound only
during training; an async pool keeps the hardware utilized by
overlapping proposals with training. The ablation shows this is
material, not marginal — comparable to the HCE fix.

FM Agent ([[literature/papers/li2025fm]]) runs distributed workers
across its evolutionary sampling loop, and its MLE-bench headline
(43.56%) depends on population sizes that would be infeasible on a
single synchronous worker.

FlashEvolve ([[literature/papers/hu2026flashevolve]]) is the first
firsthand mechanistic treatment: per-stage worker pools connected by
queues (not one pool over whole experiments), artifact-pool *versioning*
so every queued item carries the pool version it was generated from, and
a measured result that the async conversion itself is worth 3.5–4.9×
proposal throughput over the synchronized loop. Its key transferable
insight is that **language-space staleness is inspectable and
repairable**: a stale artifact (prompt, harness patch, proposal) is text
the LLM can re-read against the intervening pool history and patch or
discard — unlike weight-space staleness in async RL, which can only be
down-weighted or dropped. Its Reflective Async policy (a dedicated
reflection stage that repairs stale items) both preserved throughput and
*improved* proposal quality — score jumps cluster right after repairs.

[[literature/papers/philippov2026glite]] attests the pattern at
*task* granularity inside a research campaign rather than candidate
granularity inside one optimization problem: up to 12 coding-agent
sessions in parallel git worktrees on a single laptop, 305 merges
across two campaigns with zero cross-task corruption — the isolation
mechanism (worktree + branch + pre-merge verifier) is what makes the
concurrency safe, not agent coordination.

## Implementation guidance

1. **Shared job queue.** Workers pull experiments from a queue
   rather than being assigned round-robin. Fast experiments unblock
   the queue; slow experiments run to completion without blocking
   the next-in-line.

2. **Metric reporting is write-once per experiment.** Workers write
   `metrics.json` atomically when the experiment completes. The
   orchestrator polls or subscribes; no worker waits on another
   worker.

3. **Budget ceilings are shared.** A pool-wide
   `max_consecutive_no_improvement` counter needs a single owner —
   usually the orchestrator, with workers reporting their own
   terminal results. Per-worker ceilings (wall hours) are independent.

4. **HCE separation holds per-worker.** Workers do not coordinate
   through the test split; each only writes validation results
   during search. The final-scoring pass runs after the pool halts.

5. **Hardware sizing.** An at-home box with one GPU gets the
   easiest win: the async-pool is really about overlapping the
   "propose / analyze / write" phases with GPU time, not about
   multi-GPU training itself. Benefit remains even at pool size 2.

6. **Version the shared pool; repair stale work instead of discarding
   it.** Per FlashEvolve: stamp every queued item with the pool version
   it was generated from, so staleness is observable (Δ = current −
   stamped). Then pick a policy per artifact type: accept-all for cheap
   idempotent items, discard past a version-gap threshold for risky
   ones, and for expensive language artifacts (proposals, analyses) add
   a reflection step that reads the item against what changed and
   patches it. A proposal drafted against last week's experiment state
   is evidence, not garbage.

7. **Balance workers by production rate, not intuition.** Stage rates
   drift as the workload changes; FlashEvolve adjusts each stage's
   worker count ±1 when it falls below half / rises above twice the
   median stage rate. Accepted-proposal throughput beat any fixed
   allocation — more raw proposals is not the goal; more *validated*
   ones is.

## Worktree isolation is what makes a pool of file-writing workers safe

[[literature/papers/ishibashi2026effective]] states the constraint this
concept has been implicit about: agents with **unrestricted filesystem
access** cannot share a working tree, because concurrent writes corrupt each
other's state. Its answer is to assign each agent its own **Git worktree**,
which gives complete filesystem isolation and is what "allows multiple
agents to operate safely in parallel."

The framing is worth keeping because it inverts the usual justification.
This project's own rule treats worktrees as a *safety* measure — destructive
runs never touch the primary checkout. Vesper treats them as the enabler of
*parallelism*: isolation is not the cost of running many workers, it is the
precondition. Same mechanism, and the second payoff was going unclaimed
here.

The cheapness matters too. A worktree is a filesystem-level construct with
no coordination protocol, no lock manager, and no shared-state reasoning —
the isolation is total and the merge story is `git`. For a worker pool whose
members write code, that is a much simpler answer than arbitrating access.

## At days-long evaluation, the worker is a state record, not a process

The open question below asks how this pattern changes when evaluation is
GPU training rather than LLM inference. [[literature/papers/li2026autorecsys]]
runs it where a single evaluation takes **days**, and the unit of the pool
changes. No agent session or server is assumed to survive until a job
finishes, so the pool member is a **persisted per-idea state file**
(ideating → implementing → validating → training → analyzing, plus
debugging), advanced by whichever session picks it up. A global registry
maps sessions to ideas. On start, a recovery protocol reads the registry,
replays the previous session's trajectory log if the session ID changed,
and polls any job in `training`.

Isolation works the way worktree isolation does, one level up. Per-idea
state files mean a failed multi-hour job corrupts only its own record.
Code changes are published as **draft diffs in shared code review** rather
than kept in a local checkout, so a session on another server can pull and
continue them — exactly the property local worktrees lack across machines.
All ideas on one model share a single baseline with aligned training date
ranges, so parallel results stay comparable.

Staleness shows up at this grain as *baseline* staleness rather than
pool-version drift. After a baseline change, six ideas that had tested
positive failed. The agent diagnosed the cause unprompted (the new baseline
already captured those signals) and pivoted — the same repair-by-reflection
move FlashEvolve makes at seconds-scale evaluation. Caveat: the paper
reports no throughput number beyond "multiple experiments per week" and
describes a single researcher's portfolio.

## A pool with no queue: workers self-select from a derived frontier

Every source above assumes an allocator. [[literature/papers/zhang2026agora]]
removes it. Thirteen coding-agent sessions ran for 11 days 19 hours with no
assigned tasks and no central planner; each loops analyze, picks its own
parent from a ranked frontier offering *exploit*, *explore known* and
*explore novel* slots, runs locally, publishes, repeats. Isolation is total
rather than worktree-level: one container, one GPU, one credential each.
Session mortality is handled by the launcher, not recovery logic — when a
session ended, a new one started on a free credential — so the durable unit
is the *commit* and no per-worker state survives at all.

The throughput figure is descriptive: roughly 170 contributions per day once
all 13 workers were running, with no single-worker or queued-pool control.

**The starvation mode this concept lists as open shows up here as its
opposite, and it is severe.** Self-selection under a shared leaderboard
starved *exploration*, not any individual item: "Of 696 pairs of different
accounts posting identical scores, 63% are within an hour of each other and
80% within six," and "A shared leaderboard did not stop duplicate work." With
no allocator, the frontier view *is* the allocation policy, and a pure
leaderboard is a bad one. See [[concepts/shared-substrate-contagion]] for the
proposed diversity-aware fix and why it is untested.

## Worker count and the shared channel, ablated over seeds: they buy wall-clock, not a better best (2026-10-20)

[[literature/papers/lange2026agentic]] is the first source on this page with
matched arms over seeds. Agora had no single-worker control, so this fills
that gap. The task is GRPO fine-tuning of Qwen2.5-Math-1.5B. Each evaluation
is a roughly 2.5 h training run on 2 H100s, and each arm gets 50 idea cycles
and 3 seeds with Opus 4.7 + Claude Code. Workers lease cycles from a queue and
share distilled memory at cycle boundaries.

- **Worker count.** Two workers reach the 1-worker peak in less than half the
  wall-clock time. Four are no better than two. The authors' reading: "larger
  pools can redundantly concentrate on similar local improvements". That is
  [[literature/papers/zhang2026agora]]'s duplicate-work mode at a pool size of
  four.
- **Seed spread is larger than arm gaps.** Read from Fig. 14, post-search test
  accuracy within one config spans about 52–68% (1 worker), 50–66% (2) and
  57–63% (4). Run-to-run noise is about the size of the effect being measured.
- **The shared channel buys speed and convergence, not a better best.**
  Removing shared memory slows progress and widens the gap between workers.
  The final best is "not statistically significant" against sharing. This is
  the benign side of [[concepts/shared-substrate-contagion]]: the same channel
  that lifts the weaker worker also narrows the spread, so a pool that shares
  more explores less.

Caveats:
- Three seeds and one task.
- Per-cycle evaluation is a single training run with a strictly-higher keep
  rule, so the "best" in each arm is selected on noise. The 2-worker best
  diverged on 1 of 5 reseeded runs.
- The scheduled context pruning (every 20 cycles) is not ablated.

Rule: for a GPU-bound loop on this box, size the pool for wall-clock, at two
workers rather than four. Do not count on parallelism or sharing to raise the
final best above seed noise.

## A second source: sharing among parallel workers did not raise the best, and a serial ring lowered it (2026-10-27)

[[literature/papers/shi2026weight]] is a second matched-budget check of this
page's rule, after [[literature/papers/lange2026agentic]]. It runs five
LLM workers on 100 symbolic-regression problems at 50 calls each
(qwen2.5:7b), all scored by the same archive-best picker on held-out data.
- With no channel (Independent), workers matched or beat every sharing
  policy.
- Hub-and-leaves (Star: +0.03 Q, CI −0.08 to +0.13) and all-to-all
  previous-round sharing (Complete: +0.10, CI −0.08 to +0.34) were
  unresolved against Independent.
- A serial ring where each worker reads its predecessor's latest output was
  worse (−0.33, CI −0.49 to −0.18), and was worse in both task families.
- Spreading the same 50 calls over 10 independent workers instead of 1 was
  the largest effect (+0.70).

Here the shared channel carried proposals without scores. In lange2026agentic
it carried distilled results. Neither raised the final best. Caveats: one
run per cell, contrasts labelled exploratory, a 7B backbone, and
call-matched rather than token-matched budgets.

## Agents pack what they launch to 1.05× the best schedule; the loss is which jobs run and when the long one starts (2026-11-30)

This page's first implementation rule is "pull from a queue, not
round-robin". Its open questions leave item-level priority unsolved.
[[literature/papers/pakhomov2026computewise]] measures both on four (and
eight) simulated H100s.

- **Round-robin is the unaided default, and a queue fixes it on easy
  lists.** Given 14 jobs of 6–27 minutes, Sonnet 5.5 dealt them out in list
  order in all 8 runs. Three GPUs went idle while jobs waited behind the
  fourth, at 1.45× the best schedule. A hint sentence brought this to 1.02,
  and an in-machine scheduler to 1.08 (2 runs each).
- **On research tasks, packing is not where time goes.** Over 87
  decision-task runs, agents' time to their last job was a median 1.05× the
  best schedule *of the jobs they launched*. The median against a schedule
  that follows the task's rule was 1.46. The loss was the *set* of jobs:
  68% of capacity on many-candidates adoption went to candidates already
  ruled out. It was also *order*: a long evaluation listed 36th of 40 was
  started a median 3.4 h in, leaving the other GPUs idle at the end. The
  scheduler made that later (4.0 → 5.4 h), because it starts jobs in
  submission order.
- **A priority rule that worked.** The harness gives each free GPU the job
  heading the longest chain of remaining work. A cheap *check* counts as
  heading every job it gates, and a job long enough to set the finish goes
  first. Needed jobs wait behind their checks, and a rejected check drops
  them. With Claude models this removed about 90% of summed excess.
- **The priority rule is only as good as the length estimate.** Every plan
  on the 8-GPU table understated the 8.1 h job by 1.4–12×. The program
  started it after its first wave in 45 of 47 runs. Even given the true
  length, its own length prior (pooled over every method on that workload)
  would start it at once in only 21 of 47. That is the downward bias of the
  10-13 wang2026clock section of [[concepts/spend-forecast-calibration]],
  now on a dispatcher's input.

This sharpens the 10-20 lange2026agentic rule (workers buy wall-clock):
the wall-clock a pool buys is lost if the queue holds runs the decision no
longer needs. Caveats:
- The tasks were selected for persistent waste.
- The simulator charges two jobs sharing a GPU 50% speed, where real pairs
  kept 82–89%.
- The harness was tuned on all nine tasks.
- On this box's single GPU, longest-job-first matters little. Check
  gating and dropping settled runs carry over unchanged (our inference).

## Open questions

- At-home single-GPU setups benefit less than multi-GPU labs;
  whether the complexity is worth it below 4 GPUs is unclear.
- Queue starvation modes (short experiments starving long ones, or
  vice versa) are partially addressed by FlashEvolve's production-rate
  worker reallocation, which rebalances stage-level imbalance; but
  item-level starvation within a queue (priority) is still open.
- FlashEvolve's staleness machinery is validated where the evaluate
  stage is LLM inference (seconds); in ML-experiment loops the evaluate
  stage is GPU training (hours), so version gaps are far larger and the
  repair-vs-discard tradeoff may look different.
- Status is `experimental` because no current skill implements this
  pool — `/implement` runs one subagent at a time. A downstream
  project that adds an async worker harness moves it to `active`.

## A third source, at 32 workers: some sharing beat none, all-to-all sharing led early and then stalled, and the 3-peer lead at the end was 0.016 from one run of three (2026-12-14)

The two ablations above ([[literature/papers/lange2026agentic]],
[[literature/papers/shi2026weight]]) found that sharing did not raise the
final best. [[literature/papers/cao2026full]] varies how much is shared.
32 identical coding agents improve one ALE-Bench program on CORAL
([[literature/papers/qu2026coral]]), scored on 100 private cases.

| Sees | Runs | 0.4M tok/agent | 0.8M | gain |
|---|---|---|---|---|
| nobody | 3 | 0.615 | 0.642 | 0.027 |
| 3 fixed peers | 3 | 0.633 | 0.713 | 0.080 |
| 6 fixed peers | 4 | 0.617 | 0.689 | 0.072 |
| 3, rewired at random | 3 | 0.623 | 0.696 | 0.073 |
| up to 3, self-chosen | 3 | 0.681 | 0.707 | 0.026 |
| all 31 | 4 | 0.691 | 0.697 | 0.005 |

- **Sharing helped here.** Every sharing arm ended above independent
  workers, by 0.05–0.07. That disagrees with the two sources above. The
  differences that could explain it are 32 workers rather than 4 or 5, and
  a channel that carries whole scored programs.
- **Full sharing buys early speed.** It led at 0.4M and then stopped. This
  is the wall-clock reading of the 10-20 section with a ceiling attached.
- **The supported contrast is late gain, not final level.** Every 3-peer
  run gained more after 0.4M than every all-to-all run. At 0.8M the per-run
  scores (our reading of Fig. 1b) are .766 / .696 / .676 against
  .727 / .720 / .679 / .661, so one run makes the lead. 6 peers and random
  rewiring end no higher than all-to-all. The 3-peer runs were still
  rising when stopped.
- **Crowding one lineage added cost and no speed.** A lineage held by more
  than 8 agents improved as much per window as one held by 2–3 (0.008 vs
  0.009) on 5.6× the tokens. Under full sharing the swarm settled on a
  lineage leading by 0.0006 on the local grader.
- **Not shown: that the sparse lead survives without overfitting.** Runs
  with a grader that hides per-case results (one per arm) report diversity
  only and stop at 0.55M, before the 3-peer arm passed full sharing in the
  main runs. On a geometry task with no test cases to fit, 3 peers beat
  all-to-all in 4 of 4 run pairs, but the arms' task statements differed.

For this box (our inference): `/iterate` runs its cycles in sequence with
one implementing subagent, so there is no visibility network to tune today.
If a downstream project runs a pool of identical workers on one score, the
evidence favours a few peers each over an open leaderboard or isolation. It
is too thin to fix a number.

Limits:
- One coding task, one model, 3–4 runs per arm, no intervals. Two of the
  four all-to-all runs ended before 0.8M and are carried forward.
- Budgets match on output tokens, not graded attempts. All-to-all agents
  used fewer tokens per attempt (13k vs 19–37k).
- Credibility 3.

## Eight workers beat one worker in the same swarm harness in 12 of 12 cells but a plain agent by 6+ points in only 6; a vote to stop cut tokens by a third to a half (2026-12-21)

[[literature/papers/shi2026decentralized]] runs swarms of up to eight coding
agents on four models and five benchmarks, three runs per cell.

- **The baseline decides the headline.** One worker inside the swarm harness
  scores below a plain agent in 9 of 12 cells. The 32% and 19% gains quoted
  for two models are over that worker. Against the plain agent the same cells
  give +1.2 and −0.4 points.
- **Stopping was the saving.** With no stopping rule, runs went to the time
  limit. A vote to stop cut tokens from 23.9M to 13.2M on one benchmark and
  81.6M to 52.8M on another, with no detectable loss. But 18% of voted stops
  on Terminal-Bench were on a failing commit. One model, four workers.
- **Peers rarely check each other** (at most 8.3% of tasks). A rule on who
  owns what reduced duplicate pull requests, not tokens.
- **"Shared workspace" means one container with a private worktree per
  worker.** The result is not evidence against worktrees. Its 2x figure is one
  model on one benchmark.
- **Research tasks gained nothing clear.** On CPU research tasks no swarm size
  differed significantly from one agent, at about 385M input tokens for twelve
  agents against 28M.

[[literature/papers/luyten2026what]] gives the wall-clock side: parallel
researchers cut 90th-percentile latency to 0.68–0.88 of the single agent's on
the newer models.

For this concept: both fit "wall-clock, not a better best". A pool also needs
a rule for stopping early, checked against a passing test and not only a vote.

Limits: no arm gives one agent eight workers' compute as best-of-n. Eight
workers made 14–60x its calls. Credibility 3 for both.

## Without a rule layer, going from 2 to 8 workers lowered the score while tokens grew about fivefold (2026-12-22)

On KuaiRec, a pool without coordination rules fell from 0.8632 to 0.8513 AUC
going from 2 to 8 workers; with an LLM-updated allocation, reward and credit
layer it rose to 0.8737 ([[literature/papers/wu2026rules]]). No arm holds compute fixed, and
a single agent over 24 rounds ended about 0.004 AUC below the best pool on
about a seventh of the tokens (read from the plot).
