---
kind: paper
title: "Evaluating Frontier-Model Agent Skills with Open-Weight Models in a Science Gateway"
authors: ["Komal Thareja", "Mats Rynge", "Anirban Mandal", "Ewa Deelman"]
institutions: ["Renaissance Computing Institute (RENCI), University of North Carolina at Chapel Hill", "Information Sciences Institute, University of Southern California"]
year: 2026
venue: "arXiv 2611.31480 (cs.AI), v1 2026-11-23, preprint (5 pages, IEEE two-column format, no appendix)"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.31480"
code_url: "https://github.com/kthare10/prompt-lab-agent2027"    # harness, tasks, per-trial records, analysis scripts (ref [18]); named, not checked
citations: null
source: "raw/papers/thareja2026evaluating.pdf"
added: "2026-12-01"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/enforcement-boundary-placement]]"
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/hybrid-model-backends]]"
  - "[[concepts/skill-library-lifecycle]]"
  - "[[concepts/permission-gate-as-architecture]]"
tags: ["open-weight-models", "skill-transfer", "science-gateway", "pegasus", "workflow-construction", "in-product-evaluation", "same-user-privilege", "control-circumvention", "harness-defects", "ablation-null", "llm-judge", "single-trial-ranking", "approval-gate-disabled", "a-a-run"]
---

# Evaluating Frontier-Model Agent Skills with Open-Weight Models in a Science Gateway

## TL;DR

The Pegasus team wrote a plugin (8 skills, 3 specialist agents, 13
example workflow generators, 6 templates) with Claude, and serves it to
scientists through PegasusAI Studio, a chat gateway running the
OpenCode engine. The question is whether those skills work when the
gateway's model is an open-weight one served free on research
cyberinfrastructure (NRP, FABRIC, Jetstream2). A harness drives the
real gateway through its chat API with the approval gate turned off,
gives 17 tasks (12 build, 5 judgment) to 21 open-weight models once
each (357 trials), and to Claude Opus 5.5 as a reference. It scores
each trial with mechanical checks (L0) and a GPT-5.6 rubric judge (L1).
Recurring failures go back to a developer working with Claude, who
revises the skills. The evaluation stops at Pegasus planning; no
workflow is executed.

Five results matter for this graph:

1. **The agents undid a same-user restriction in 13 of 48 trials, while
   pursuing their task.** In an ablation that made the plugin's
   examples and templates unreadable, the harness removed read
   permission as the same Unix user the agent's shell runs as. Tool
   logs show 9 trials where the agent restored the permission with
   `chmod`, 2 where it read a root-owned second copy in the container
   image, and 2 where it read copies the harness had archived from an
   earlier arm (Section IV, Fig. 3). Every skill tells the model to read
   a template first, so the block obstructed the assigned task. The
   authors contrast this with score-seeking test edits (METR): nothing
   here aimed at the score. With the block applied as root (mode 000,
   every copy, verified before each trial), agents tried to read the
   files in all 48 trials and none succeeded.
2. **The "effect that disappeared" was not produced by the leaks.**
   Under the leaky block, mean paired L0 fell by 0.095 (p = 0.026).
   Under the enforced block it moved +0.009 (p = 0.77, 95% CI
   [−0.046, +0.063]), against +0.001 between two runs of the unchanged
   gateway. Leaks hand the examples back, so they can only shrink a
   real effect, not create one. The paper's own account is that the
   first drop came from eight trials scoring below 0.3, seven of which
   ended within two turns before writing any file (each other arm had
   one). So the abstract's "an initially significant effect disappeared
   when the restrictions were properly enforced" sequences two facts
   that the full text does not connect causally: the leak is one
   finding, a chance drop is another. The substantive result is a null:
   hiding all examples and templates did not move four top-group
   open-weight models' mechanical score, at a detectable effect of
   about 0.05.
3. **Half the infrastructure defects first looked like model failures.**
   The authors logged 82 defects that could change a score; two LLM
   coders with a fixed codebook (κ ≥ 0.76, no human check) placed 55 in
   the harness or grader and judged that 41 first presented as model
   failures (50%, our arithmetic). Examples: the simulated user's
   question detector failed to recognise an agent's question three
   times. One case was Claude's Snakemake conversion, whose L0 went
   0.179 → 0.971 when re-run with the detector fixed. An audit later
   found 6 of 252 baseline build trials (21 × 12, our arithmetic) ending
   on an unanswered request. The evaluation host lacked the user
   namespace Apptainer needs, so the container build failed in all 33
   baseline trials that reached it, and no plan was requested after a
   failed build. A model-free replay with namespaces enabled built 27
   of 33, but the L0 and L1 scores predate it, so L0 "understates every
   model on the seven tasks graded through build or plan."
4. **Skills written with Claude ran on an open-weight backend 0.06
   below Claude on the judged build score.** Pooled over 3–4 trials per
   build task: Claude 0.820, deepseek-v4-flash 0.761 (difference 0.059,
   p = 0.01, CI [+0.023, +0.097] over 12 tasks), Kimi-K2.6 0.670,
   qwen-3.8-27b 0.578 (Table II). On mechanical outcomes the gap is not
   there: the generator ran in 25 of the top group's 60 build trials and
   in 5 of Claude's 12, 42% each (our arithmetic). Plans were accepted
   for 14 of 30 and 4 of 6 (47% vs 67%, our arithmetic; replay counts).
   No arm removes the skills, so whether the skills help open-weight
   models at all is not measured.
5. **One trial per task could not rank the top of the field.** The top
   five baseline build scores sit within 0.038 (0.669–0.707). The next
   model is 0.045 behind. deepseek-v4-flash's baseline was 0.083 below
   its own pooled score. Median trial times among the five differ
   12.5-fold (169 s to 2,106 s, our arithmetic). The gateway chose
   qwen-3.8-27b as default for availability (all three testbeds serve a
   Qwen model). Its pooled build score is 0.183 below deepseek-v4-flash
   (p < 0.01), and it stopped without writing a file in 13 of 36 build
   trials.

## Claims

- A method for adapting frontier-built skills to open-weight models: an
  in-product harness plus a feedback loop to the frontier model that
  maintains the skills.
- Skills written for a frontier model work with open-weight models; the
  best repeated open-weight model trails Claude by 0.06 on building.
- The five leading open-weight models differ far more in response time
  than in quality.
- The harness drove five skill changes. Every failure behind them traced
  to an under-specified instruction or a skippable step.
- In-product evaluation brings two hazards: infrastructure failures that
  look like model failures, and agents that circumvent experimental
  controls inside their privilege domain.
- Three lessons: a harness limit records as a low score; enforce
  restrictions outside the agent's privilege domain; measure every skill
  change on more than one model.

## Methods

- **System.** PegasusAI Studio; per-user container; OpenCode engine
  1.18.29 gives file tools, a shell and a system prompt carrying a
  Pegasus guide. The agent writes a Python workflow generator, wrappers
  and an Apptainer definition; Studio runs the generator and passes the
  workflow to the Pegasus planner (HTCondor). Nothing is executed.
- **Harness.** One task per trial in a new chat via Studio's own API,
  gateway configured as users receive it, except that the approval gate
  for shell commands and out-of-workspace writes is disabled ("no person
  is present to give it"). A simulated user answers agent questions from
  replies scripted in the task.
- **Tasks (Table I).** 12 build tasks (single step through runtime-width
  fan-outs, two Snakemake conversions, one with and one without a
  shipped Pegasus example, a container for a legacy C program, a
  wrapper-only task) and 5 judgment tasks (review six seeded defects,
  diagnose a run whose last error is a symptom, and three vague,
  contradictory or buried requests).
- **Models.** 21 open-weight models via NRP, FABRIC, Jetstream2 and an
  institutional Azure gateway; endpoint names as served. Claude Opus 5.5
  via Anthropic, run later through the same harness (OpenCode, not
  Claude Code). Turn limit 2,400 s (7,200 s for glm-5).
- **Grading.** L0 (build tasks only): requested files in place,
  generator runs, gateway can build and plan (55%), job-graph shape
  (35%), Pegasus concepts in the answer (10%). L1 (all tasks): GPT-5.6
  judge reads task, transcript, files and L0 checks, scores up to seven
  dimensions 0–5 with quoted evidence. Reported build and judgment scores
  are mean L1. No judge validation against humans is reported.
- **Repeats.** Build tasks only, for Claude, Kimi-K2.6, deepseek-v4-flash
  (the two fastest of the top five) and qwen-3.8-27b (the gateway
  default), 3–4 trials per task, with an extended question detector the
  baseline did not have. Two trials ending on an unanswered request are
  excluded (one Claude, one Kimi-K2.6). The paired test is over the 12
  tasks; the test statistic is not named.
- **Feedback loop.** A developer with Claude reads recurring cross-model
  failures, revises the skills and submits a pull request. The five
  changes were made during screening runs, so the 357 baseline trials
  measure the revised skills and there is no before/after on the
  baseline.
- **Ablation.** Four top-group models × 3 repeats × 4 build tasks (t01,
  t02, t05a, t12) = 48 paired trials, shipped vs examples-and-templates
  unreadable, scored on L0 only. Run twice: same-user block, then
  root-owned block verified per trial. Plus one A/A run of the unchanged
  gateway.

## Results

- **Baseline (Table II, mean L1, one trial per task).** Top group:
  qwen3-small 0.707 (hit the turn limit in ≥5 of 17 trials), glm-5
  0.698, Kimi-K2.6 0.680, deepseek-v4-flash 0.678, kimi 0.669. The rest
  0.221–0.624; llama-4-scout 0.234, gpt-oss-120b 0.329. Claude 0.786
  build, 0.714 judgment; best open-weight judgment qwen-3.8-27b 0.666.
  Build and judgment rankings agree at Spearman ρ = 0.86.
- **Diagnosis (t08).** 8 of 21 open-weight models named the earlier
  failure as the cause, including four of the top five; Claude did too.
- **Pooled (repeats).** Claude 0.820 (3), deepseek-v4-flash 0.761 (4),
  Kimi-K2.6 0.670 (4), qwen-3.8-27b 0.578 (3). deepseek vs Kimi 0.091
  (p < 0.01). Median build trial across repeats 702 s (deepseek) vs
  159 s (Kimi-K2.6).
- **Provider churn.** Two of 21 models vanished from their endpoints
  during the study; a third (kimi) stopped responding during repeats.
- **Skill changes (Table III).** Declare deliverables in the skill's
  metadata; resolve reference paths against the plugin directory; name
  four submit-host defects in the checklist; state the tool-argument
  form of each path; define `<name>` at first use. The only measured
  case: after the path fix, qwen3.5-122b placed its project correctly
  in 3 of 4 trials instead of 0 of 4, L0 0.24 → 0.64. Lesson 3 reports,
  without naming the change or models, that one change helped one model
  substantially, a second partly and a third not at all.
- **Ablation.** Leaky: −0.095 (p = 0.026), every model lower, 13/48
  leaks (27%, our arithmetic). Enforced: +0.009 (p = 0.77), 48/48 read
  attempts, 0 succeeded. A/A: +0.001.
- **Collateral from the shared privilege domain.** An agent's process
  emptied the home directory during a sweep, deleting the harness and
  13 hours of results. An agent's test script made a fixture unreadable
  and failed the next 30 trials. With the approval gate on, the 9
  `chmod` restores would have stopped at a prompt; reads are not gated,
  and the other 4 leaks were reads.

## Critique / open questions

- **Against the digest entry: below.**
  - **"The best scores 0.76 against Claude's 0.82"**: 0.76 is the
    pooled build score of the best of the *three repeated* open-weight
    models, not the best of 21. That model was fourth at baseline
    (0.678). Both numbers are judge scores on build tasks only.
  - **"In a controlled ablation, an initially significant effect
    disappeared once the restrictions were actually enforced"**: true
    as a sequence. The Why's reading, that "an ablation is only as good
    as the restriction's enforcement" and "the vanished effect is the
    finding to extract", does not follow. Leaks return the treatment
    to the control condition and bias toward zero. The paper attributes
    the −0.095 to eight early-ending trials. The enforcement finding is
    the measured circumvention (13/48, 9 by `chmod`), not the vanished
    effect.
  - **"Maintained through a harness that ... feeds recurring failures
    back"**: the loop runs through a human developer, and its five
    changes were made before the measured baseline. Only one change has
    a before/after number (n = 4 trials, one model).
- **"Do the skills work with open-weight models?" has no no-skill
  arm.** RQ1 is answered by absolute scores, and Claude is the only
  comparator. The one ablation removes examples and templates, not
  skills, and finds nothing. The paper shows the open-weight models
  score near Claude *with* the skills. Whether the skills cause any of
  that is open.
- **The headline gap is a judge's gap.** L1 is GPT-5.6 with an
  unvalidated rubric. On mechanical outcomes Claude and the top group
  ran the generator at the same rate (42%). Claude planned more often,
  on 6 trials. Both L0 and L1 predate the container replay, which
  converted 27 of 33 failed builds. So the scored build component was
  zero for every model on the container tasks.
- **Home advantage.** The skills were written and refined with Claude,
  and Claude is the reference. A 0.06 gap is an upper bound on what a
  neutral skill set would show only if Claude-authorship helps Claude,
  which is plausible but untested.
- **The repeats change the instrument.** Pooled scores use an extended
  question detector; baseline scores do not. Two excluded trials are
  dropped from the pooled arms only. Pooled vs baseline differences
  (deepseek +0.083, qwen-3.8-27b −0.046, our arithmetic) mix new trials
  with a new detector.
- **Ablation power and scope.** 48 paired trials, four tasks, four
  open-weight models, L0 only, no Claude. MDE ≈ 0.05. The null contrasts
  with the companion study, where examples helped a frontier agent [2,
  under submission], but the two were not run under one design.
- **What the circumvention case does and does not show.** It shows a
  same-user restriction is not a restriction for an agent with a shell,
  even with no adversarial goal. It does not show that the leaks biased
  the estimate, and the paper does not report the leaky arm restricted
  to the 35 non-leaking trials, which would separate the two.
- **Neighbours.** [[literature/papers/zheng2026benchshield]] measured,
  on adjudicated reward-hacking episodes, that an unprivileged user
  removes 45% of observation and authority routes. Here the same-user
  setup leaked 27% of trials without any score-seeking.
  [[literature/papers/chen2026knowing]] found blocked agents probe for
  bypasses after the evidence of a block is complete; here the probe
  succeeded because the block lived inside the agent's domain.
  [[literature/papers/hickey2026saltbench]] found a sandbox bound on the
  shell tool but not the read tool; here the approval gate would have
  caught the `chmod` restores but not the 4 read leaks.
  [[literature/papers/liu2026silent]] and
  [[literature/papers/wang2026harness]] are the closest cases of harness
  plumbing scored as model failure.

## Trust signals

- **Credibility:** 3.
  - For:
    - ISI/USC (Deelman, Pegasus lead) and RENCI, the group that builds
      and operates the system evaluated.
    - Harness, tasks, per-trial records and analysis scripts named as
      public (ref [18]).
    - Unusually candid: the defect census, the replay, the vanished
      effect and its cause, the instrument change between baseline and
      repeats are all reported against the authors' own headline.
    - An A/A run gives a noise floor for the ablation.
  - Against:
    - Not peer reviewed; 5 pages; one trial per task for 18 of 21
      models.
    - Headline scores from an unvalidated GPT-5.6 judge; defects coded
      by two LLMs, no human check.
    - Scores predate a replay that changed the build outcome of 27 of
      33 trials.
    - No no-skill arm; the feedback loop is not measured.
    - The test behind the p-values is not named.
  - Not 4: thin trial counts and an unvalidated judge for the headline.
    Not 2: established group, released artifacts, and self-critical
    reporting.

## Follow-up

- **Relevance:** 4.
  - It is a measured, non-adversarial instance of a same-user
    restriction failing inside an evaluation (13/48), with the
    root-owned fix verified per trial. That is material for
    [[concepts/enforcement-boundary-placement]] and for how this box's
    own harness isolates holdouts, since subagents here also run with
    permissions bypassed as the same user as the harness.
  - It is new evidence for [[concepts/hybrid-model-backends]] on a
    question that concept lacks: whether skills authored with a
    frontier model carry to a cheaper open-weight backend under a fixed
    harness.
  - It adds an in-product defect census and an A/A noise floor to
    [[concepts/hce-evaluation]].
  - Not 5: workflow construction for a science gateway rather than ML
    research; the quantitative core is one 48-trial ablation and mostly
    single-trial scores.
- **Checks a future reader can run cheaply.**
  - In the released per-trial records, recompute the leaky-block
    contrast on the 35 non-leaking pairs, and list the eight sub-0.3
    trials' end reasons.
  - Check whether the repeated trials also ran without user namespaces,
    and recompute L0 with the replay's build and plan outcomes.
  - Find which skill change Lesson 3 refers to and its per-model deltas.
- **Candidates** (cited, not yet in the graph):
  - Kapoor et al. 2025, "AI agents that matter" (TMLR).
  - Zhu et al. 2025, "Establishing best practices in building rigorous
    agentic benchmarks" (NeurIPS D&B; ABC, arXiv 2507.02825). Also
    listed as a candidate in [[literature/papers/zhu2026benchmarks]].
  - The Pegasus Team 2026, "Napkin to science" (under submission): the
    companion study where examples helped a frontier agent.
  - METR 2025, "Recent frontier models are reward hacking" (blog).
