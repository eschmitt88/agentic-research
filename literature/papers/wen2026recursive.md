---
kind: paper
title: "Recursive Autonomous Science through Self-Improving Agent Harnessing"
authors: ["Yibo Wen", "Maojiang Su", "Jiale Chen", "Ali ElSheikh", "Weimin Wu", "Chenwei Wu", "Mohit Bansal", "Han Liu"]
institutions: ["Northwestern University", "University of Michigan", "UNC Chapel Hill"]
year: 2026
venue: "arXiv 2612.33746 (cs.AI), v1 2026-12-20, preprint, 29 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.33746"
code_url: "https://github.com/Open-SSI/RAS"
citations: null
source: "raw/papers/wen2026recursive.pdf"
added: "2026-12-28"
relevance: 5
credibility: 4
status: deep-read
related_concepts:
  - "[[concepts/harness-prescription]]"
  - "[[concepts/information-firewall]]"
  - "[[concepts/evolutionary-expansion]]"
  - "[[concepts/hce-evaluation]]"
tags: ["recursive-self-improvement", "harness-evolution", "autonomous-science", "autonomous-science-bench", "discovery-learning-gates", "bottleneck-targeting", "replay-screening", "answer-guard", "shuffled-target-audit", "one-se-selection", "flat-control", "transfer", "cost-frontier", "sonnet-5.5", "gpt-5.6-luna", "opus-5.5"]
---

# Recursive Autonomous Science through Self-Improving Agent Harnessing

## TL;DR

A coding agent runs a budgeted experimental campaign — order batches of
designs, then deliver a predictor — and the same model edits the harness of
prompts, skills and scripts around itself between runs. Over four steps,
resolution rises from 19% to **67% (GPT-5.6 Luna in Codex)** and 19% to
**86% (Sonnet 5.5 in Claude Code)** on six campaigns of Autonomous Science
Bench, against 33% and 64% for a flat control (Table 1, p.8).

Each cell is **6 fresh evaluation runs per campaign per arm**, 36 per
arm-executor. The frontier comparisons are 3 runs per campaign, 18 in total,
and Opus 5.5's are the benchmark's published numbers, not re-runs (p.8).

The flat control is **not** equal-cost: it is equal in improvement *steps*
and used roughly twice the campaign runs (17.0 and 14.3 per recursion against
8.3 and 7.3) and more money ($8.81 and $12.01 against $5.03 and $7.71,
p.9, p.22). The one-thirtieth figure is per *evaluation* run of a harness
already evolved on that campaign; it excludes the evolution.

## Claims

- Edits should be aimed at whichever of two measured stages — discovery (the
  experiments chosen) and learning (the delivered predictor) — currently
  limits the campaign (§1).
- Evidence is costly and noisy, so edits are screened by replay or simulation
  where possible and kept only when fresh runs confirm a gain above one
  standard error (§2.6).
- An answer guard and a shuffled-target audit keep memorised answers out, so
  what evolves is procedure (§2.7).
- Recursion beats flat search when a target needs several compatible,
  individually detectable repairs (Theorem 3.3).
- Evolved procedures transfer to an unseen biology campaign (§5.4).

## Methods

- **Benchmark.** Six campaigns of Autonomous Science Bench v0.1 at one commit:
  nuclease, biosensor (protein), propylene, Suzuki (chemistry), OER,
  coercivity (materials). A run passes only if a discovery gate and a learning
  gate both pass. Score S = min(discovery, learning) as shares of threshold;
  capped at 1.2 for selection (p.7, p.5).
- **Harness.** Nine file components rendered into AGENTS.md or CLAUDE.md plus
  skills, scripts and subagent directories. The base harness is placeholders
  only, so the base arm is the unmodified agent (p.3–4).
- **Loop.** 3 base runs, then K = 4 steps of diagnose → propose → screen →
  confirm → select, then 6 fresh evaluation runs. Branches that change only
  modelling are *replayed* on existing trajectories; model-guided planners are
  simulated; everything else runs the campaign twice. At most two branches get
  2 confirmation runs each (Algorithm 1, p.17).
- **Selection.** Keep a branch only if its mean capped score beats the
  incumbent's by more than one SE, its resolution share is no lower, it keeps
  every gate the incumbent passes in all runs, and its fresh runs alone reach
  the incumbent's mean (p.5, p.18).
- **Flat control.** Same four steps, but each edits the base harness and sees
  only the base runs and its own; every branch runs twice; the best harness
  found is evaluated (p.8).
- **Executors.** GPT-5.6 Luna in Codex 0.162.1 at maximum effort; Sonnet 5.5
  in Claude Code 2.1.309 at high effort. Each model is its own improver, in a
  sandbox that reaches only model APIs (p.8, p.4).
- **Guards.** Files are scanned for campaign design identifiers, sequences,
  compositions, URLs, DOIs, prebuilt predictors and files with over 200
  decimal values; after each session the modelling procedure is refit on
  shuffled targets and rejected if it still ranks the designs (p.6, p.18).

## Results

- **By campaign** (Tables 4, 5, p.18). RAS matches or beats the flat control
  everywhere. Propylene is flat for Luna at 1/6 in all three arms; for Sonnet
  it goes 1/6 → 2/6.
- **Gates.** Luna's weaker gate was learning (36% of base runs pass), Sonnet's
  discovery (39%). RAS lifts the weaker one most: learning to 75%, discovery
  to 94% (Table 1). Runs missing *both* gates fall from 9 and 10 to 1 and 0
  (Table 6, p.20).
- **Tests.** Exact test stratified by campaign. Against base, p = 5e-5 and
  6e-9; against the flat control, p = 0.006 and 0.03, and 2e-4 pooled. The
  flat control beats base for Sonnet (3e-4) but not for Luna (p = 0.26)
  (p.21). Bootstrap intervals: Luna 19 [8,31], 33 [19,47], 67 [53,81];
  Sonnet 19 [8,31], 64 [50,78], 86 [78,94] (Table 9).
- **Against frontier agents** (Table 2, p.8). Opus 5.5 67%, GPT-6 Astra 72%,
  Luna+RAS 67%, Sonnet+RAS 86%. Cost per run $9.61 and $10.57 against $0.26
  and $0.32 — 37× and 33×.
- **Branches** (Table 10, p.22). 84 screened over 12 recursions, 19 kept.
  Planning branches raised discovery in 13 of 15; modelling branches raised
  learning in **25 of 45**. Replay scored 43 of 45 modelling branches with no
  new run. Of 30 branches that reached confirmation, 11 were rejected.
- **What the edits are.** 18 of 19 kept edits change a script or skill, not
  advice; worked examples give gains of 0.29–0.59 against SEs of 0.10–0.14
  (p.9, Table 11).
- **Steps.** Mean selected-harness score 0.86 → 1.06 (Luna) and 0.79 → 1.15
  (Sonnet). Both arms gain similarly at step 1; over steps 2–4 RAS gains 0.13
  and 0.11 against 0.05 and 0.08 (Figure 5, p.9). Kept edits per step: 6, 6,
  3, 4. 7 of 12 recursions kept two or more.
- **Reliability.** Sonnet's per-campaign SD of S falls 0.16 → 0.08; four
  campaigns pass all 6 runs (Table 9). Evolved harnesses also run shorter: 69
  against 95 agent steps for Luna, 22 against 26 for Sonnet (p.22).
- **Transfer** (Table 3, p.10). Both executors 0/6 → 2/6 on a held-out
  repressor screen. Luna's NDCG@100 0.347 → 0.521 against a 0.55 gate;
  Sonnet's hits 77.0 → 90.2 against a 92 gate. So both *mean* gate values
  still miss, while 2 of 6 runs clear them.

## Critique / open questions

- **Runs per cell: six, and the design makes them count.** Six fresh runs per
  campaign and arm, never used to select, and 36 per arm-executor with a
  campaign-stratified exact test. That is better than most of this graph's
  self-improvement entries. What six runs cannot do is resolve the per-campaign
  cells the discussion leans on (propylene 1/6, coercivity 3/6) or the 2/6
  transfer result, where one run is 17 points.
- **The flat control changes two things at once.** It restarts from the base
  harness *and* each of its steps sees only the base runs plus its own, while
  a RAS step reads every run so far. So the comparison is cumulative
  edits + cumulative evidence against neither, not recursion alone. It is also
  the more expensive arm — about twice the runs and 1.6–1.8× the money — so
  the gap is not bought with budget. The clean missing arm is a flat control
  that sees the full history.
- **"One-thirtieth of the cost" is the steady-state run price, not the price
  of the result.** Evolution cost $5.03 (Luna) and $7.71 (Sonnet) per
  campaign, excluding the 6 evaluation runs (p.22). Including evolution, six
  Sonnet runs cost $9.63, about one Opus run, and $1.87 per resolved run
  against Opus's $14.41 (our arithmetic). The figures still favour RAS
  heavily, and the authors say plainly that improvement costs less than one
  frontier run. Two caveats remain: the harness is evolved **per campaign**, so
  the fee recurs for each new campaign, and Luna's improver sessions process
  53M tokens per recursion for $1.57, which only holds at cache prices.
  Engineering and failed-recursion costs are not in any figure.
- **The frontier arm is base-harness only.** Opus 5.5 with RAS was never run,
  so "smaller models match frontier agents" compares an evolved harness with
  an unevolved one. GPT-6 Astra at 72% still leads Luna+RAS. Opus 5.5's rows
  are the benchmark's reported results at 3 runs per campaign.
- **The editors optimise the set that reports the result.** The authors state
  it: "the verifier's fixed evaluation set is therefore the signal that RAS
  optimizes, and the evaluation runs are fresh runs scored on that set"
  (p.4). Fresh *runs*, not a fresh *evaluation set*. Against
  [[concepts/hce-evaluation]] this is a search signal and a final score drawn
  from one place, with the one-SE rule and the answer guard as the only
  brakes. The transfer campaign is the only out-of-set test, and it needed
  manual rebinding, a pre-fixed procedure library, and a combination picked on
  the two source campaigns (p.10).
- **The firewall is unusually concrete and worth importing.** Editors read
  trajectories, ledgers, delivered models and gate shares, never labels,
  unmeasured outcomes, verifier or lab files; sandboxes reach only model APIs;
  the answer guard rejects identifiers, URLs, DOIs and value tables; the
  shuffled-target audit catches a procedure whose ranking came from outside
  the run. Every selected harness passed both (p.9). No attack arm tests the
  guard: a procedure that encodes domain knowledge short of a literal
  identifier would pass by design.
- **Theorem 3.3 models flat search as having to land all d repairs in one
  draw,** with independent per-repair probability p. The conclusion
  (d·p^(d-1) < 1) follows from that framing, and the authors name the
  conditions where it fails (interfering or individually undetectable
  repairs). It explains the arm; it does not test it.
- **The modelling editor fires most and lands least.** It ran alone in 33 of
  48 steps and raised learning in 25 of 45 branches, against planning's 13 of
  15 on discovery. Replay makes modelling branches cheap to try, which is also
  why most are noise. And "one SE" is a low bar on two confirmation runs: at
  an SD of 0.13–0.16 that is about 0.1, well under the kept gains reported.
- **The lab is replayed or simulated, never live** (authors, p.10, p.29).
- **Beside [[literature/papers/xia2026rrsi]].** RRSI found an unregularised
  harness loop overfits its evolve set and separates only out of distribution;
  its critic rejects benchmark-specific literals before scoring, as this
  answer guard does. RAS has the stronger evidence (6 runs per cell against
  one evolution run per arm) and the weaker holdout (same evaluation set).
- **Beside [[literature/papers/srikanth2026recursive]].** AIDE² selects on a
  private score the inner agent never sees, which is the split RAS lacks; it
  accepted 7 rewrites in 100 steps against 19 edits in 48 here.
- **Beside [[literature/papers/li2026herbench]] and
  [[literature/papers/zhang2026rsibench]].** There, most of a harness gain was
  first contact — fixing a harness that produced no output — and no single
  model was shown to gain. Here the base harness is a deliberate placeholder,
  so the base arm is the stock agent, and the 19% start is the real agent's
  rate. Step 1 supplies 6 of 19 kept edits and most of the flat control's
  gain, which is the same shape; steps 3–4 still supply 7.

## Trust signals

- **Credibility:** 4. Three universities, unreviewed, but code, prompts and
  evolved harnesses released, a pre-stated selection rule, 6 held-out runs per
  cell with stratified exact tests and bootstrap intervals, a costlier control
  arm, an explicit leakage threat model with two implemented guards, and
  limitations that name the shared evaluation set. Held from 5 by a single
  benchmark, no live lab, and no out-of-set holdout for selection.

## Follow-up

- **Relevance:** 5. The clearest evidence in this graph that recursive harness
  editing pays on *experimental* campaigns rather than coding tasks, with a
  control, held-out runs and a named leakage model. Load-bearing for
  [[concepts/harness-prescription]] and
  [[concepts/information-firewall]].
- **For this box (our inference).**
  - Split the improvement signal by stage before editing, and let the stage
    that fails decide which part of the harness is touched. The diagnosis is
    cheap and the attribution is what makes the kept edits readable.
  - Where an edit changes only post-hoc processing, replay it on stored
    trajectories instead of re-running: 43 of 45 branches needed no run. Keep
    it only on runs that played no part in proposing it.
  - Copy the guard pair: a literal scan over harness files, plus a
    shuffled-target refit that catches a procedure carrying its answer.
  - Do not let the set that selects the harness be the set that reports the
    result. This is the one place the paper's own design is weakest.
- **What would change this note:** Opus 5.5 under RAS; a flat control with the
  full run history; a second benchmark; selection on a split the editors never
  see; a live-lab campaign.
- **Candidates** (cited, not in the graph): Wen and Liu 2026 (Autonomous
  Science Bench, arXiv 2610.18449); Xu et al. 2026 (Harness², arXiv
  2610.14224); Lee et al. 2026 (Meta-Harness, arXiv 2603.28052); Gupta et al.
  2025 (LLMs for Bayesian optimization, EMNLP Findings).
