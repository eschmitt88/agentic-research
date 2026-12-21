---
kind: paper
title: "Finding the Right Fit: Model–Harness Interactions across Agent Tasks"
authors: ["Yixuan Li", "Yiyun Zhou", "Yao Long Teng", "Fuchao Yang", "Yanchen Deng", "Zhiyi Lyu", "Xuyu Dong", "Feng Chen", "Bo An"]
institutions: ["Nanyang Technological University"]
year: 2026
venue: "arXiv 2610.00917 (cs.AI), v1 2026-10-01, preprint, 19 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2610.00917"
code_url: "https://github.com/liyix/finding-the-right-fit"    # exists 2026-12-21, not run. Data: huggingface.co/datasets/yixuanli97/finding-the-right-fit (per-task results opened and reanalysed here)
citations: null
source: "raw/papers/li2026finding.pdf"
added: "2026-12-21"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/harness-prescription]]"
  - "[[concepts/hybrid-model-backends]]"
  - "[[concepts/evidence-gated-completion]]"
  - "[[concepts/spend-forecast-calibration]]"
tags: ["harness-design", "harness-comparison", "harness-vs-model", "model-harness-interaction", "rank-reversal", "single-run", "no-uncertainty-reported", "reanalysis", "tool-timeout", "stuck-detector", "malformed-tool-calls", "self-verification", "continuation-prompt", "infrastructure-failures", "openhands", "deepseek-harness", "pi-harness", "openjiuwen", "codex", "claude-code", "terminal-bench-4", "tua-bench", "ale-cli", "claude-opus-5", "gpt-6-astra", "kimi-k3", "glm-5.3", "deepseek-v4"]
---

# Finding the Right Fit: Model–Harness Interactions across Agent Tasks

## TL;DR

Four configurable harnesses × five models × three benchmarks, plus Codex–GPT
and Claude Code–Claude: 66 configurations, 6,204 runs, **one counted run per
task**. The paper reports no interval or test. It does release per-task
results, so we tested its claims (our computation, marked † below).

- **That harness and model interact holds up.** On Terminal-Bench 4 (TB4),
  moving from OpenHands to PI costs Claude Opus 5 27.0 points and gains GPT-6
  Astra 11.1. The difference, 38.1 points [20.6, 55.6]†, survives correction
  over all 180 such contrasts.
- **That model rankings reverse does not.** GPT's lead in PI is solid. Claude's
  7.94-point lead in OpenHands is not distinguishable from zero (p = .33)†.
- **That the best harness changes with the benchmark is not shown** for any of
  the four models it is claimed for†.
- **That openJiuwen suits Kimi K3 mostly holds**, clearly against OpenHands
  and less clearly against the runner-up†.

The trajectory reading is useful on its own. Much of the misfit comes from
two harness defaults: a shell with no timeout (PI), and a detector that ends
the run after repeated malformed calls (OpenHands).

## Claims

- "Model rankings reverse across harnesses" (abstract, §4.1).
- The best harness changes across benchmarks for four of five models. Kimi
  keeps openJiuwen on all three (§4.2).
- A vendor's own harness is not reliably its model's best (Table 2).
- Higher cost does not reliably buy a higher score (§4.3).
- Models start almost all repairs themselves, so fit depends on whether the
  harness hands a failure back as usable feedback (§5.1).
- A generic "re-check your work" prompt does not replace a real acceptance
  criterion (§5.2, §6).

## Methods

- **Grid (§3.1).** OpenHands, DeepSeek Harness (DSH), PI and openJiuwen, each
  with Claude Opus 5, GPT-6 Astra, GLM-5.3, Kimi K3 and DeepSeek V4 Pro.
  Codex runs only with GPT, Claude Code only with Claude.
- **Tasks.** TUA-Bench 120, ALE-CLI 99, TB4 63 (the non-H100 subset). TB4 is
  pass/fail; the other two give partial credit.
- **Runs per cell: one.** Runs hit by infrastructure failures were redone, and
  the last one counts. A task with no valid outcome scores zero.
- **Settings.** High effort everywhere, though the label need not mean the
  same budget in each harness. Defaults otherwise, except OpenHands, whose
  context and output limits were raised to 1M and 128K.
- **openJiuwen is not an off-the-shelf harness here.** It is a framework, and
  the authors built the coding agent from it. They added a rail that states
  the time left on two of the three benchmarks (§3.2).
- **Trajectories (§5).** 192 failure events in ten same-task TB4 pairs, six
  more Kimi pairs, and all 45 TB4 failures of openJiuwen with Kimi.

## Results

- **TB4 scores (Table 1, %).**

  | Model | OpenHands | DSH | PI | openJiuwen | Vendor's own |
  |---|---|---|---|---|---|
  | Claude Opus 5 | 57.1 | 34.9 | 30.2 | 41.3 | 49.2 |
  | GPT-6 Astra | 49.2 | 52.4 | 60.3 | 54.0 | 55.6 |
  | GLM-5.3 | 41.3 | 42.9 | 31.8 | 41.3 | – |
  | Kimi K3 | 11.1 | 17.5 | 11.1 | 28.6 | – |
  | DeepSeek V4 Pro | 3.2 | 9.5 | 6.4 | 7.9 | – |

- **Kimi with openJiuwen (§4.2).** Ahead of the best alternative by 5.61
  (TUA), 6.91 (ALE) and 11.11 points (TB4).
- **Vendor's own harness (Table 2).** Claude Code leads the best alternative
  by 3.50 and 1.14 points on TUA and ALE and trails OpenHands by 7.94 on TB4.
  Codex trails the best alternative by 2.15 to 4.76 on all three.
- **Cost (§4.3).** GPT on TB4: $4.66 a task in PI for 60.3%, $19.94 in DSH for
  52.4%. Claude in PI costs $20.28 for 30.2%.
- **Who ends the run (§5.1).**
  - OpenHands stops after repeated identical failing actions. That ended 55
    runs, **48 of them Kimi** re-sending an edit call with a missing argument.
    One of the 55 scored above zero.
  - PI's shell has no default timeout. 34 PI runs on TB4 and TUA sat blocked
    in a command that never returned. GPT avoids this by setting its own
    timeout on 56–67% of shell calls.
  - openJiuwen resumes after a turn is cut by the output cap. That happened in
    100 runs, and 48 went on to score above zero.
- **False completion (§5.2).** Of 45 failed TB4 tasks with openJiuwen and Kimi,
  35 ended with a report, and all 35 said every requirement had been verified.
- **The re-check prompt** fired on 54 of 63 Kimi TB4 tasks and decided no
  matched pair the authors read (§6).

## Does it survive the noise? (†our reanalysis, 2026-12-21)

From the released `results/task_level.tsv`, which reproduces the paper's score
table. Paired by task, sign-flip tests, 95% task bootstrap. One run per task
still allows this: each task is an independent draw, so run noise is inside
the spread between tasks. It cannot show how much a cell would move on a
rerun, or catch anything that hit a whole cell at once.

- **Some interaction exists on all three benchmarks.** Test of the whole
  4 × 5 grid: TB4 p = .001, ALE p = .006, TUA p = .04. Dropping tasks with an
  unscored run gives .02, .01 and .06.
- **Few single contrasts are secure.** Of 180 (six harness pairs × ten model
  pairs × three benchmarks), 37 have p < .05, 7 pass a 5% false-discovery
  rate and 3 pass Holm. Those 3 are the 38.1-point TB4 contrast, and OpenHands
  against openJiuwen on ALE for Kimi against Claude (18.1) and against GLM
  (19.6). A typical TB4 contrast has a standard error of 7.6 points, so it
  must reach about 21 to be found 80% of the time.
- **The reversal is one-sided.** Claude minus GPT on TB4:

  | OpenHands | DSH | PI | openJiuwen |
  |---|---|---|---|
  | +7.9 [−4.8, 20.6] | −17.5 [−31.7, −3.2] | −30.2 [−44.4, −15.9] | −12.7 [−27.0, 1.6] |

  The order flips in 39 of the 180 comparisons. In **none** are both sides
  detectable, even uncorrected.
- **"Best harness" is mostly a coin toss.** The winner beats the runner-up at
  p < .05 in 2 of 15 rows, both Kimi (ALE p = .04, TB4 p = .04), and neither
  would survive correction. For the other four models the smallest p is .20.
  No claimed switch of winner is detectable at both ends.
- **Kimi with openJiuwen.** Against OpenHands: +13.9, +16.2 and +17.5, all
  p < .02. Against PI: +5.6 (p = .20), +6.9 (.05), +17.5 (.003). The
  direction is the same nine times out of nine.
- **Claude Code beats PI for Claude.** +10.7 on TUA [5.3, 16.6], which
  survives Holm over the 24 vendor comparisons; +19.0 on TB4 [7.9, 30.2],
  which does not (corrected p = .09); +4.1 on ALE, not detectable.

## Critique / open questions

- **The abstract states point estimates as findings.** One counted run and
  "run-to-run variance is not measured" appear only in the limitations (§7).
- **DSH's scores are partly failed runs.** 124 of the 6,204 runs have no
  verified outcome and score zero. **90 are DSH's, 68 of them on ALE**†, or 14%
  of its runs there. The paper does not give this split. On ALE tasks with no
  unscored run, DSH is no longer last for GPT or GLM†.
- **Provider errors count against the harness.** 25 of Kimi's 62 PI runs on
  TB4 were cut off by stream errors (§5.1). The authors call this harness
  resilience. It is also a property of that week's API.
- **Part of the Claude–PI collapse is time.** 9 of those 63 runs reached the
  eight-hour limit†, which fits the missing shell timeout. It is not all of
  it: without unscored and time-limited runs the 38-point contrast is 32
  [11, 53]†. The paper does not explain the rest.
- **It clashes with [[literature/papers/pan2026harnesstax]] on PI.** There,
  Opus 5.5 scores 57.1% on TB4 in both Pi and Claude Code. Here Opus 5 gets
  30.2% and 49.2%. Model version, effort (max there, high here) and routing
  (OpenRouter here) all differ. Neither paper has repeats on TB4.
- **It does not test model strength.** The strongest two models disagree about
  PI, the leanest harness. GPT does best there and Claude worst. So "leaner
  suits stronger" fails for one of them in this data. A better description is
  that lean suits a model that bounds its own commands.
- **The authors assembled the harness that does best most often.** openJiuwen
  leads TUA for four of five models. They say it was not tuned per model or
  task. They did add the time-left rail, and name no equivalent in the other
  arms.
- **The mechanisms are read, not tested.** No arm adds a timeout to PI or
  removes the stuck detector from OpenHands. Both are cheap to run and would
  show whether the interaction is mostly two defaults.
- **Trajectory coding** names no second coder or agreement figure.

## Trust signals

- **Credibility:** 3. An established university group, with adapters, per-task
  results and trajectories released; the score table reproduces from the data.
  Held at 3: unreviewed, one run per cell, no uncertainty reported, and
  headline claims that the released data only partly support.

## Follow-up

- **Relevance:** 4. The largest crossed harness × model grid in this graph and
  the clearest evidence that the interaction is real. It also qualifies two
  lines in [[concepts/harness-prescription]].
- **What would change this note:** three repeats of the four TB4 cells behind
  the 38-point contrast; PI with a default timeout; Claude in PI over the
  vendor API.
- **For this box (our inference).** Judge a harness swap on the model in use.
  Check first that shell commands are bounded and that a malformed call comes
  back as an error.
- **Candidates** (cited, not in the graph):
  - Yao et al. 2026 (Harness-Bench, arXiv 2605.27922).
  - Vats and Golev 2026 (Scaffold Effect, arXiv 2607.22585).
  - Kim et al. 2026 (arXiv 2606.25447), harness design and post-training.
