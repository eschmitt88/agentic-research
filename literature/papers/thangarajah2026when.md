---
kind: paper
title: "When Skill Libraries Help Coding Agents: Lessons for Practice"
authors: ["Kishanthan Thangarajah", "Boyuan Chen", "Ahmed E. Hassan"]
institutions: ["Centre for Software Excellence, Huawei Canada", "Queen's University"]
year: 2026
venue: "arXiv 2612.26833 (cs.SE), v1 2026-12-16, preprint, 12 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.26833"
code_url: "https://doi.org/10.5281/zenodo.23603765"    # per-task outcomes, skill diffs, tool-call streams, diagnostic tool
citations: null
source: "raw/papers/thangarajah2026when.pdf"
added: "2026-12-21"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/skill-library-lifecycle]]"
  - "[[concepts/shared-skill-namespace]]"
  - "[[concepts/evidence-gated-completion]]"
  - "[[concepts/pass-at-k]]"
  - "[[concepts/harness-prescription]]"
tags: ["skills", "skill-libraries", "superpowers", "coding-agents", "swe-bench-verified", "swe-bench-pro", "terminal-bench", "routing", "adherence", "verification-scope", "test-first", "mcnemar", "benjamini-hochberg", "single-run", "harness-by-library", "skill-edit", "glm-5.2", "deepseek-v4", "qwen3.6", "opencode", "released-data", "reanalysed-here"]
---

# When Skill Libraries Help Coding Agents: Lessons for Practice

## TL;DR

Three popular skill libraries were compared with no library across three
open-weight models, two harnesses and three benchmarks. Only **9 of 54**
comparisons show a significant gain (+5.4 to +9.8 points), all on SWE-bench
Verified. The libraries changed behaviour far more often than results. That
finding is sound, and we reproduced it from the released data.

The paper's explanation is much weaker. It says libraries help when three
conditions hold: the skill is reached, it is followed, and its checks cover
the task ("scope"). But scope is measured as a fixed property of each
benchmark, so it cannot separate a good library from an easy benchmark. A
12-line edit telling the agent to list and test every requirement did raise
SWE-bench Pro by 11.3 points. That is one run, and the edit also raised
skill use, test-first behaviour and session length.

**One printed result is mislabelled.** The gains by number of grading targets
are given as "compared with SP". In the released data they are gains over
*no library*. Against SP the trend is gone (see Critique).

## Claims

- Popularity and published scores do not say whether a library will help a
  given team (§I, §V).
- Following a library is not the same as benefiting from it (§V-A).
- Gains are more likely when routing, adherence and scope are all
  "sufficiently supported"; the diagnosis finds limits and does not predict
  gain size (§III, §VI-A).
- Strengthening routing or adherence moves behaviour, not score; broadening
  scope moves score (§VII).

## Methods

- **Libraries.** `obra/superpowers` (SP), `mattpocock/skills` (MT),
  `addyosmani/agent-skills` (AD), one archived version each.
- **Grid.** GLM-5.2, DeepSeek-V4-Flash and Qwen3.6-35B-A3B, each under an
  unnamed commercial harness (CH) and OpenCode (OC). SWE-bench Verified (500),
  the 283 bug fixes in SWE-bench Pro, Terminal-Bench 2.1 (89). That is 18
  configurations × 3 libraries. **One run per task** (§IX).
- **The library arm is library plus instruction.** The prompt orders the
  agent to use the library and not go straight to code. The baseline gets no
  such text (§IV), so a "library effect" includes the order.
- **Conditions (§IV).** Routing: the relevant skill was invoked. Adherence: a
  test was seen to fail before the first source edit. Scope: the share of
  tasks with exactly one grading target. "Weak" is under 30%.
- **Significance.** Exact McNemar on tasks paired with the baseline, then
  Benjamini-Hochberg at q = 0.05 with each benchmark as its own family.
- **Three edits (§VII),** each on one model in CH: AD routing and MT
  adherence on Verified; SP scope ("SP-Fix") on Pro, Verified and
  Terminal-Bench.
- **Our checks.** We read the Zenodo package (v1), recomputed the statistics
  from its per-task outcomes and read the skill diffs. Items marked
  *(artifact)* come from there, not from the paper.

## Results

- **Nine gains (Fig. 5), all on Verified.**

  | Model, harness | No library | SP | AD | MT |
  |---|---|---|---|---|
  | GLM-5.2, CH | 66% | +8.2* | +8.0* | +9.8* |
  | GLM-5.2, OC | 71.8% *(artifact)* | +8.2* | +7.4* | +8.2* |
  | DS-Flash, CH | 82.2% *(artifact)* | +8.0* | +6.4* | +5.4* |
  | DS-Flash, OC | 90.4% | +0.6 | +0.4 | +1.8 |
  | Qwen, CH | 63% | −1.2 | +2.6 | −4.1 |
  | Qwen, OC | not in package | +2.3 | +4.2 | −3.2 |

  None on Pro (−5.3 to +4.6) or Terminal-Bench (−11.2 to +7.9). No
  significant loss anywhere.
- **The harness mattered as much as the library.** DS-Flash with no library
  is 8.2 points better in OC than in CH. The best library in CH (90.2%) only
  reaches bare OC (our reading of the released counts).
- **Motivating study (§II), outside the 54.** An unnamed commercial model on
  Verified: 76.4% bare, 89.2% with SP, 79.0% MT, 78.6% AD. Only SP is
  significant.
- **Behaviour moved, results mostly did not.** Test-first runs go from under
  9% of sessions to as much as 92%. On Pro, adherence rose 11 to 80 points
  with no significant gain (§V-A).
- **Conditions against gains (§VI-A).** All three above 30%: 8 of 11 settings
  gain. At least one weak: 1 of 43.
- **The three edits (§VII).**

  | Edit | Behaviour | Score against the original library |
  |---|---|---|
  | AD, routing; GLM, Verified | skill reached 22% → 80%; test-first 32% → 86% | +1.8, n.s. (454 tasks, against a control copy without the new link) |
  | MT, adherence; DS-Flash, Verified | test-first 73% → 82% | −0.4, n.s. (477 tasks) |
  | SP-Fix, scope; DS-Flash, **Pro** | see below | **+11.3** (60 gained, 28 lost) |
  | SP-Fix; DS-Flash, Verified | median calls 69 → 71 | +0.2, n.s. |
  | SP-Fix; Qwen, Terminal-Bench | about 1% test-first | +9.0, n.s.; +13.5 over no library, significant |

  On Pro, SP-Fix is +9.2 over no library (52 gained, 26 lost). SP itself was
  2.1 below no library. Median calls: 39 bare, 65 SP, **124** SP-Fix.

## The significance testing

- **The count of nine is robust.** The released outcomes reproduce the
  McNemar p-values in all 51 comparisons that have per-task data. Pooling all
  54 into one family still gives nine; Bonferroni gives eight (ours).
- **Nine is not nine independent results.** They are three configurations ×
  three libraries, and each trio shares one baseline run. A low baseline
  draw would lift all three.
- **The nulls are weak outside Verified.** With the observed rate of changed
  outcomes, a single uncorrected comparison has 80% power for about 5 points
  on Verified, 7 on Pro and 14 on Terminal-Bench (ours). But the average
  effect is −0.3 on Pro and −0.2 on Terminal-Bench, so a hidden Verified-sized
  gain across the board is unlikely.
- **"Libraries change which tasks succeed" has no control.** A median of 20%
  of tasks change outcome (§V). The baseline was never run twice, so rerun
  noise and library effect are mixed in that figure.
- **Tests of the edits** carry no stated correction. SP-Fix against SP on Pro
  (p = 0.0008) and against no library (p = 0.004) would survive one for six
  tests. Terminal-Bench (p = 0.012) would survive BH but not Bonferroni
  *(artifact p-values; correction ours)*.

## How the scope edit was made

- **By the authors, after seeing where SP failed.** How the wording was
  drafted is not described. The paper says it changed "SP's entry skill" (§VII-B). The released diff changes **three**
  skills, 12 lines added and 5 removed *(artifact)*:
  - debugging: a new step to write down every behaviour the fix must satisfy,
    and one failing test per item, replacing "simplest possible
    reproduction";
  - test-driven development: list the targets, one test each, replacing "one
    minimal test";
  - verification before completion: re-read the issue and confirm each target
    has a passing test.
- **It moved all three conditions.** On Pro the skill was reached in 72% →
  96% of sessions and test-first rose 63% → 85% (Fig. 6; start values from
  the artifact). That is a bigger adherence shift than the MT "adherence"
  edit made. The text does not mention it.
- **Tested on the tasks that prompted it.** No held-out split, no
  neutral-text control, one run. Whether other wordings were tried is not
  said. The package's `patch_sp_scope_edit.py` holds a *different* SP patch,
  aimed at agents that stop after writing a test.

## Critique / open questions

- **The dose-response figure is against the wrong arm.** §VII-B says that
  "compared with SP" SP-Fix gains 2.6, 6.7, 17.1 and 15.1 points as grading
  targets increase, trend p = 0.037. In the released data those four numbers
  are exactly SP-Fix minus **no library** (groups of 1, 2–3, 4–9 and 10+
  targets). Against SP they are **10.4, 6.7, 15.8 and 13.2**, with no
  detectable trend (our permutation p ≈ 0.26, against 0.04 for no library).
  Single-target tasks gained about as much as the rest. This was the main
  evidence that the edit works by covering more requirements.
- **Scope is a benchmark label.** Its value is 69% for every Verified row,
  about 29% for every Pro row and 23% for every Terminal-Bench row (Fig. 5).
  No property of the library enters it.
- **The 8-of-11 result depends on the 30% line, which sits just above Pro's
  28.9%.** At 20%, 28 settings clear all three and 9 gain: 32%, not 73%
  (ours). The paper's sensitivity check reports only how many *weak* settings
  gained, which hides this.
- **Inside Verified the conditions mostly sort Qwen from the rest.** Three of
  4 supported configurations gain against 0 of 2; Fisher p = 0.2 (ours). The
  authors do concede the benchmark confound (§VI-A, §IX).
- **Within a benchmark, scope points the other way.** On Verified the net
  library gain is +3.8 points on single-target tasks and +5.2 on multi-target
  ones (ours). Single-target tasks are easier, which raises rescues and
  lowers breaks for any arm.
- **Scope against routing and adherence was never a fair race.** Those edits
  were tried only on Verified, where the scope edit did nothing either. On
  Pro only the scope edit was tried.
- **Effort is an open rival explanation.** SP-Fix nearly doubled tool calls on
  Pro and did not on Verified, and the gain follows the same pattern. The
  authors say they "cannot fully separate" the two.
- **Terminal-Bench uses a different SP run.** The comparator there resolves
  36%, while Fig. 5 implies 39% for the same model, harness and library. The
  paper says only that the entry skill was "explicitly invoked".
- **Abstract wording.** "11.3%" is percentage points, over a library that was
  not helping; against no library it is 9.2. Gains occurring "when all three
  are sufficiently supported" omits the one gain with weak routing and the 3
  of 11 supported settings that did not gain.

## Trust signals

- **Credibility:** 3. Strong release: per-task outcomes, diffs, tool-call
  streams and a tool, and the main count reproduces. Held at 3: unreviewed,
  one run per cell, a commercial harness and model left unnamed, and a
  mislabelled comparison under a central claim. The outcomes behind the AD
  and MT edits and the Terminal-Bench edit are not in the package.

## Follow-up

- **Relevance:** 4. The widest library-by-harness-by-model grid in the hub
  on real, popular skill packs, and a cheap, promising skill edit. The tasks
  are bug fixes and terminal work, not research.
- **For this box (our inference).**
  - A skill that fires and is followed is not yet a skill that helps. Log
    both, and still compare outcomes.
  - "List every requirement, then check each one" is worth trying in a
    verification skill. Budget for longer sessions and compare with an
    equal-effort control.
  - Re-test a library after changing harness; its gain may vanish.
- **What would change this note:** SP-Fix rerun with several seeds, on unseen
  tasks, beside a same-length neutral edit; the AD and MT edits on Pro.
- **Candidates** (cited, not in the graph): Cheng et al. 2026 (arXiv
  2610.08875) on skills' downstream utility; Gautam et al. 2026 (SkillAxe,
  arXiv 2606.10546) on trigger, compliance and coverage diagnostics.
