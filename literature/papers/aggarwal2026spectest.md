---
kind: paper
title: "Spec-Test Coverage Gap: Detecting Overspecified Tests in SWE-Bench-Style Benchmarks"
authors: ["Avi Aggarwal", "Yiran Hu"]
institutions: ["Purdue University"]
year: 2026
venue: "arXiv 2611.31839 (cs.SE), v1 2026-11-24, preprint (9-page main text, 7-page appendix with both prompts and per-repo tables)"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.31839"
code_url: "https://github.com/ObviAvi/Spec-Test-Coverage-Gap"    # "Code and data are available"; not checked
citations: null
source: "raw/papers/aggarwal2026spectest.pdf"
added: "2026-12-01"
relevance: 3
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/programmable-evaluator-oracle]]"
  - "[[concepts/hce-evaluation]]"
tags: ["overspecified-tests", "false-negative-grader", "spec-test-gap", "swe-bench-verified", "swe-bench-pro", "llm-judge-panel", "min-aggregation", "reference-free-audit", "test-relaxation", "regrading", "upper-bound", "leaderboard-rerank", "hidden-tests", "unstated-requirements", "validation-on-clear-cases", "same-model-relaxer", "contamination"]
---

# Spec-Test Coverage Gap: Detecting Overspecified Tests in SWE-Bench-Style Benchmarks

## TL;DR

SWE-bench tasks are graded by hidden tests taken from the original fix's
pull request. Some of those tests check details the issue never states:
an exact message, a sentinel value, a private helper. A correct fix that
chose differently then fails. The authors give an LLM only what the agent
is told plus the graded test patch (no repository, no reference fix) and
ask: would every reasonable correct fix pass? Two judges (Claude Opus 5.5
and GPT-6.1 Sol) score 1–4; a task is flagged only if both score ≥ 3.
Flags are then checked by execution: an LLM relaxer loosens the flagged
tests, and existing failed leaderboard patches are regraded, with no new
agent runs.

Five results matter for this graph:

1. **The reference-free text audit works on clear cases.** On the
   held-out test split (Table 4), the panel flags 100/112 known-
   overspecified tasks (89%, CI 82–94%) and 4/94 known-fine ones (4%,
   2–10%). The targets (≥ 70% recall, ≤ 15% false flags) were fixed
   before the frozen prompt ran on the test split. **The second judge
   adds nothing on test.** Claude alone gives the identical 100/112 and
   4/94. GPT alone flags 18% of fine tasks.
2. **Prevalence, after human screening.** 23% of Verified (117/500, CI
   20–27%) and 35% of public Pro (258/731) are flagged (Table 5). Pro
   without its 75 known-bad validation tasks is 31% (201/656). The Pro
   false-flag rate is unmeasured.
3. **The unsolved tail is mostly flagged.** Flagged Verified tasks are
   resolved by 31% of the top 30 submissions on average, against 88%.
   85% of the 39 tasks no top-30 submission solves are flagged, and 5% of
   the 309 that ≥ 90% solve (Fig. 1). Within each difficulty band the gap
   stays above 50 points (Table 8).
4. **Execution backs the flags, as an upper bound.** On 108 flagged
   tasks with candidates, 1,331 of 2,186 failed patches (61%, task-
   bootstrap CI 52–69%) pass the relaxed tests (Table 7). The forced
   control, loosening one requirement on tasks neither judge flags,
   flips 120/417 (29%), and 96 of those 120 come from five tasks. Given
   one prompt and no findings, the relaxer declines all 79 control tasks
   and still flips 49% on flagged ones.
5. **Leaderboard effect.** Counting every flip as resolved adds 33–60
   tasks per top-30 submission (median 45, so 6.6–12 pp), and 28 of 30
   change rank, by up to 10 places (Table 11). The paper calls this "an
   upper bound on the credit overspecified tests withhold, not corrected
   scores". The flips equal 26–43% of each submission's failed tasks
   (our arithmetic: 33/127 for JoyCode to 60/141 for the GPT-5.2 entry).

## Claims

- Overspecified tests can be detected from the specification and the
  test patch alone, cheaply, with a measured error rate.
- They are common in both benchmarks even after human screening, and
  concentrated among the tasks top agents fail.
- Loosening only the flagged requirements lets most failed patches on
  flagged tasks pass, and would reorder the Verified top 30.
- The detailed prompt is not the contribution: a one-paragraph baseline
  also meets both validation targets. The measured accuracy of the
  pipeline is.

## Methods

- **STCG question.** "Picture competent developers who … have read the
  specification, and have seen neither the tests nor the original fix.
  Each writes a correct fix. Would every such fix pass the evaluation
  tests?" Only reasonable fixes count (no fixes for the literal example
  only). Score 3 pins one valid observable choice. Score 4 tests how the
  fix was written (sentinel, internal state, private method, unstated
  name, different code path). Only FAIL_TO_PASS tests are rated.
- **Judge input.** Spec (issue text; for Pro also the requirements and
  interface fields agents receive), FAIL_TO_PASS names, and the test
  patch. No repository, no reference fix. The prompt asks the judge to
  list each requirement the tests impose, mark it settled by spec,
  settled by convention, or open, and name a reasonable fix that violates
  each open one. Output: reasoning, score, a concrete explanation, and
  the responsible test lines (full prompt, App. A).
- **Panel.** Both models at high reasoning effort. Final score = the
  lower of the two. A spread ≥ 2 is marked uncertain.
- **Validation sets (Table 3), no new labelling.**
  - Positives: 112 SWE-bench tasks OpenAI excluded from Verified, where
    all three annotators said the tests may reject valid fixes and nothing
    else was wrong; and the 75 Pro tasks SWE-Bench Pro Verified repaired
    for overly narrow tests, in original form.
  - Negatives: 157 Verified tasks all annotators rated fine, resolved by
    ≥ 90% of the top 30 with differing patches (mean pairwise Jaccard of
    changed lines ≤ 0.5). Verified only.
  - 40% dev (prompt development), 60% test, scored once with the frozen
    prompt. Wilson intervals, Cohen's κ.
- **Ablations (dev, Table 6).** Identical rerun, adding the reference
  fix, and a one-paragraph prompt.
- **Executable confirmation (Section 7).**
  - Candidates: top-30 failed patches with ≥ 1 failing evaluation test
    and no failing regression test. On flagged tasks this is 90% of
    2,434 failing patches; on tasks neither judge flags, 51% of 812.
  - Relaxer: claude-opus-5-5, given spec, test names, test patch,
    reference fix and both judges' findings. Edits must stay inside the
    test patch, may not add, rename or delete tests, and may decline. It
    never sees an agent patch.
  - Validity checks: the unfixed repo still fails ≥ 1 evaluation test;
    the reference fix passes everything; every previously resolving patch
    still resolves. Up to three attempts.
  - Regrading in the official containers. A flip passes every evaluation
    and regression test under the relaxed tests, and its published
    failure must reproduce. CIs resample tasks, not patches.
  - Controls: the 296 tasks neither judge flags (79 with candidates). The
    87 tasks exactly one judge flags were used to develop the relaxer
    prompt and are excluded from both groups.
- **Cost (Table 14).** 3,917 calls, $138 in total; the judge panel is
  $94 for 2,686 calls. That is 1,343 unique tasks × 2 judges (our
  arithmetic: 500 Verified + 731 Pro + 112 excluded tasks), about $0.07
  per task.

## Results

- **Validation (Table 4).**

  | Scorer | Dev recall | Dev false flags | Test recall | Test false flags |
  |---|---|---|---|---|
  | Panel | 81% (61/75) | 3% (2/63) | 89% (100/112) | 4% (4/94) |
  | Claude alone | 83% (62/75) | 3% (2/63) | 89% (100/112) | 4% (4/94) |
  | GPT alone | 88% (66/75) | 17% (11/63) | 94% (105/112) | 18% (17/94) |

  Test recall by source: openai_excluded 65/67 (97%), pro_narrow 35/45
  (78%). Pro specs state names, signatures and messages, so more of what
  tests check counts as specified. Test agreement 91%, κ = 0.82, 13
  uncertain. The four false flags are pinned choices (ordering of a
  de-duplicated list, an exact message, an array shape, an internal
  collection) that nearly all agents happened to make.
- **Prevalence (Table 5).** Verified: 78 at score 3, 39 at score 4; κ
  0.61, 57 uncertain (11%). Pro: 143 and 115; κ 0.62, 71 uncertain
  (10%). Per-repo Verified rates are 20–31% for the seven repos with
  ≥ 20 tasks. Per-repo Pro rates are 20–46% (Tables 12–13).
- **Against difficulty (Table 8).** By OpenAI's time-to-fix rating, flag
  rates are 13% (< 15 min), 25% and 58% (> 1 h). Mean top-30 resolve,
  flagged vs not: 41 vs 93%, 32 vs 85%, 16 vs 68%.
- **Ablations (Table 6, dev).** A rerun changes 6/138 flags. Adding the
  reference fix changes 5 and raises κ from 0.78 to 0.87, with no
  measurable recall change (87 vs 81%). The one-paragraph prompt drops
  recall to 72% (54/75) and raises false flags to 6%. The loss is almost
  all GPT (88 → 77%) and Pro (22/30 → 16/30). Exact scores match the full
  prompt on about two-thirds of tasks, against about 90% in the rerun.
- **Relaxation (Table 7).**

  | | Flagged, with findings | Flagged, no findings | Control, forced | Control, no findings |
  |---|---|---|---|---|
  | Tasks / candidates | 108 / 2,186 | 108 / 2,186 | 79 / 417 | 79 / 417 |
  | Valid relaxations / declined | 93 / 15 | 82 / 26 | 76 / 1 | 0 / 79 |
  | Median lines changed | 11 | 10 | 5 | – |
  | Flip rate, all candidates | 61% (52–69) | 49% (40–58) | 29% (13–45) | 0% |
  | Tasks with no flip | 22/108 | 40/108 | 60/79 | 79/79 |

  Difference, flagged vs forced control: 14–50 pp (95% CI). Within each
  resolve band, flagged flips beat control (App. F, e.g. 1–50% band
  696/969 vs 75/178). On flagged tasks the flip rate does not grow with
  relaxation size (77%, 74%, 66% for 1–5, 6–15, ≥ 16 lines).
- **Control flips, inspected.** 96 of 120 come from five tasks both
  judges scored 2. In four of the five, the inspected flipped patches fix
  the reported case but miss a related case that the removed requirement
  covered. So the relaxer did weaken real requirements there. On the
  other 74 control tasks, 8% flip.
- **Examples (App. G).** django-11790: test wanted integer 255; a patch
  storing '255' renders identical HTML (22 of 23 flip). pylint-4661: the
  test pinned the cache dir, the patch used the XDG data dir the issue
  names (30/30 flip; no top-30 submission resolved the original). The
  relaxed pylint test accepts any absolute path naming pylint, which the
  limitations section admits would also pass `/tmp/pylint`.
- **Ranks (Table 11).** The #1 spot moves from a 396-task tie (sonar-
  foundation-agent and livesweagent, both Claude Opus 4.5) to
  trae_doubao_seed_code (394 + 45 = 439). Under the forced control the
  gain is 2–6 tasks.

## Critique / open questions

- **Against the digest entry: at.** Every number in the Summary is in
  the paper: 89% / 4% on the 206-task test split, 23% / 35%, 31% vs 88%,
  61% of 2,186, up to 12 pp. Two qualifiers are missing. The 12 pp is the
  paper's own upper bound, not a corrected score. And the "two judges"
  behave as one: Claude alone reproduces the panel on test. The Why's "a
  large share of agent failure is the grader's spec" holds as an upper
  bound: 26–43% of a top-30 submission's failed tasks (our arithmetic).
- **Validated on the easy cases, applied to the hard ones.** The
  positives are tasks experts singled out. The negatives are tasks ≥ 90%
  of agents solve, which the authors note shows convergence, not the
  absence of alternatives. Agreement falls from κ 0.82 on validation to
  0.61–0.62 on the full benchmarks, and uncertain tasks rise from 6%
  (13/206) to 10–11% (our arithmetic). So the full-benchmark population
  holds more borderline tasks than the sets that measured 89% / 4%. The
  false-flag rate on Pro is not measured at all.
- **Part of the 31% vs 88% gap is built in.** The negatives are defined
  by ≥ 90% top-30 resolve, and the prompt was tuned on 63 of them. The
  ≥ 90% band's 5% flag rate (309 tasks) therefore includes 157
  calibration tasks. The resolve-rate comparison is consistent with the
  flags. It is not independent validation of them. The execution check
  is the independent check.
- **The executable check is one-sided and not independent.** The
  relaxer is Claude Opus 5.5, the same model as the judge that decides
  the panel. In the main run it also reads the findings. Validity checks
  ensure the relaxed test still rejects the unfixed code and accepts the
  reference. Nothing checks that it still rejects a wrong patch. The
  inspected control flips show the relaxer can drop a real requirement,
  and the pylint example shows an over-loose relaxation on a flagged
  task. No flagged-task flips were sampled for wrongness beyond the
  App. G examples. The no-findings arm (49% vs 0%) shows the gap is not
  produced by the findings. It does not show it isn't the same model
  agreeing with itself.
- **The control is the cleaner half of a three-way split.** Excluding
  the 87 single-judge tasks leaves clear cases on both sides. The
  authors say so. A forced relaxation on those borderline tasks would be
  the harder control.
- **What transfers to this graph.** The detector reads two texts, the
  brief and the checks, and asks what a reasonable correct solution
  could fail. It needs no reference solution and no execution, and it
  costs about $0.07 per task. That fills the gap noted in
  [[concepts/programmable-evaluator-oracle]] after
  [[literature/papers/zhu2026benchmarks]]: blind solving was proposed
  for the penalizing direction but never run, and no score effect was
  measured. Here both are measured, for one defect class (C2 there, "a
  requirement the prompt never states"), on unit-test graders.
- **Contamination, raised and not tested.** An agent that passes an
  overspecified test guessed the unstated detail, inferred it from the
  repository, or recalled it from training. On the 117 flagged Verified
  tasks the top 30 still resolve 31%. Some of the leaderboard's top-end
  differences may be recall. The paper proposes the test (reproduce the
  details from the issue alone, across model release dates) as future
  work.
- **Neighbours.** [[literature/papers/ding2026reexecuting]] showed a
  gold-validated grader rejecting correct alternatives through its build
  environment. This paper shows it through the test assertions, at
  benchmark scale. [[literature/papers/he2026swegate]] measures the
  opposite gap (functional tests pass, review constraints fail), so test
  suites are miscalibrated in both directions.
  [[literature/papers/liu2026silent]] reorders leaderboards through the
  run-time pipeline; this paper does it through the task's own tests.

## Trust signals

- **Credibility:** 3.
  - For:
    - Dev/test split, with the prompt frozen and pass targets fixed
      before the test split was scored.
    - Wilson CIs, a task-level bootstrap, a forced control, a same-prompt
      control, and a run-to-run noise ablation.
    - Both prompts printed in full. Per-repo and per-submission tables,
      and the API cost.
    - Code and data released (not checked here).
    - Limitations name the main weaknesses themselves: one-sided checks,
      same-model relaxer, clear-case validation, no Pro false-flag rate.
  - Against:
    - Two authors, not peer reviewed.
    - Every label in the executable phase comes from the same model
      family as one judge. No human check of flagged-task flips beyond a
      few examples.
    - Validation sets are clear cases; agreement drops on the full
      benchmarks.
    - No comparison with SPICE or other auditors on the same tasks.
  - Not 4: unreviewed, and the confirmation step lacks a wrong-patch
    check and an independent relaxer. Not 2: code is out and the
    controls are designed against the paper's own hypothesis.

## Follow-up

- **Relevance:** 3.
  - It is the first measured, reference-free detector for graders that
    reject valid work, with a score effect, adding numbers to the
    penalizing-direction rule in
    [[concepts/programmable-evaluator-oracle]].
  - It gives [[concepts/hce-evaluation]] a measured case of what a
    hidden grader does when its requirements are hidden along with its
    items.
  - Not 4: coding unit tests, not ML-research metric graders, and the
    hub already carries the rule this supports (test a correct-but-
    different submission). It measures that rule; it doesn't change it.
- **Checks a future reader can run cheaply.**
  - In the released data, compute Claude-alone prevalence on Verified and
    Pro. If it matches the panel as on validation, the second judge is
    paying only for uncertainty labels.
  - Sample flipped patches on flagged tasks and test them against a
    constructed wrong variant of the relaxed requirement, the check the
    pipeline lacks.
- **The other repair** (future work in the paper): put the missing
  requirement into the specification and measure how much of the gap
  agents close. That is the briefing-side fix (see
  [[concepts/intent-level-briefing]]) and would separate "agent wrong"
  from "agent not told".
- **Candidates** (cited, not yet in the graph):
  - Zheng et al. 2026, SWE-Bench Pro Verified (arXiv 2609.08149). Source
    of the 75 positives; cited in three notes already.
  - Oliva et al. 2025, SPICE (arXiv 2507.09108). The nearest LLM auditor
    (68.5% on test coverage against annotators).
  - Park 2026, Task Verification Bench (ICML 2026 DL4C workshop). Finds
    flag-anywhere scoring overstates auditor recall by up to 54 pp.
  - Yu et al. 2026, SWE-ABS (ICML 2026, arXiv 2603.00520). The
    weak-test mirror image: stronger tests reject ~20% of accepted
    patches and reorder all top 30.
  - OpenAI 2026, "Why SWE-bench Verified no longer measures frontier
    coding capabilities" (≥ 59.4% of 138 o3-unsolved tasks reject
    correct submissions).
