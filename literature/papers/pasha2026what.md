---
kind: paper
title: "What Makes an Agent Skill Effective? A Controlled Leave-One-Out Ablation of Skill Components for LLM Coding Agents"
authors: ["Md Juhaer Adittya Pasha", "Yash Ram Nimbalkar", "Aishwarya Pramod Sawant", "Parthosarothi Mahottam", "Xiao Cheng"]
institutions: ["Macquarie University"]
year: 2026
venue: "arXiv 2612.12725 (cs.AI), v1 2026-12-08, preprint (13 pages with appendix)"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.12725"
code_url: null    # None named in the PDF or on the abs page (checked 2026-12-15). One of the 24 skills is printed in full (Fig. 5).
citations: null
source: "raw/papers/pasha2026what.pdf"
added: "2026-12-15"
relevance: 3
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/skill-library-lifecycle]]"
  - "[[concepts/intent-level-briefing]]"
tags: ["agent-skills", "claude-code", "haiku-4.5", "sonnet-5", "swe-bench-lite", "quixbugs", "leave-one-out", "section-ablation", "task-specific-skill", "solution-disclosure", "localization", "no-skill-control", "first-edit-step", "post-hoc-metric", "underpowered", "ceiling", "step-budget", "dead-end-commands", "small-n"]
---

# What Makes an Agent Skill Effective?

## TL;DR

Claude Haiku 4.5 and Sonnet 5 run in Claude Code on 12 SWE-bench Lite issues
and 12 tiny seeded-bug packages, with and without a skill. On SWE-bench Lite
the skill takes Haiku from 30.6% to 88.9% and Sonnet from 80.6% to 100%. On
the seeded packages it does nothing measurable.

**Each skill was written for one bug, by the authors, who already knew the
defect.** All 12 SWE-bench Lite skills name the file to fix, and 10 of 12
state the change to make. So the gain is the value of being handed most of
the answer. No arm separates that from method. The authors say this
themselves in Sections 4.1, 6 and 7; the abstract doesn't.

The section ablation can't rank sections on pass rate. With 12 tasks it
could reliably have seen a drop of about 13 points, and the largest was 6.9.

## Claims

- A skill raises the resolved rate "principally by directing the agent to the
  file that needs fixing".
- Where the issue already names the affected package, a skill "has no
  measurable effect on success".
- Removing the procedure delays the first edit to the right file more than
  removing any other section (p < 0.001), "because the procedure is what
  converts a located defect into a repair".
- A skill works when it gives information the agent lacks, orders it into a
  plan, and prescribes actions the environment can run.
- "The weaker model with a skill outperforms the stronger model without one."

## Methods

- **Who wrote the skills, and from what.**
  - One skill per task, "authored by the team" (§2.1), "hand-written"
    (§2.2), "with knowledge of each defect" (§6). Whether a model helped
    draft them is not said.
  - The paper never says whether authors had the gold patch open. The
    content shows they knew the fix. The one printed skill
    (`psf__requests-2317`) gives the file, the method and the faulty line,
    and says to swap `builtin_str` for the codebase's existing "to native
    string" helper. That is the upstream fix: `to_native_string(method)` in
    requests v2.6.0 (our check).
  - 426–822 words each on SWE-bench Lite, 461–544 on QuixBugs.
- **Location is in every section, on purpose.** In v1.0 of the QuixBugs
  skills only Procedure named it, and that confounded the ablation. From
  v1.1 all four sections do.
- **Six conditions**, cut by script from the one file: full; minus Procedure,
  Examples, Validation or Recovery Advice; no skill.
- **Tasks.**
  - SWE-bench Lite: 12 of 300 (seaborn 4, requests 3, sympy 5), two added
    for difficulty. No selection rule is given. Official grader. 30 steps.
  - QuixBugs Repository-Level: 12 author-made packages of 21–43 lines, one
    single-line bug each, issue names the package, skills "indicate" the
    faulty code without stating the fix. 15 steps. The sandbox has no
    visible tests and no `python` binary.
- **Replication.** 6 trials × 6 conditions × 12 tasks × 2 models × 2 sets =
  1,728 runs. The paper names the task as the unit of analysis.
- **General skills were tried first and dropped.** One skill per domain gave
  "no measurable improvement on repository-scale tasks" in pilots. No
  numbers are given.

## Results

- **Pass rate (Table 2, 72 runs per cell).**

  | Condition | SWE Haiku | SWE Sonnet | Quix Haiku | Quix Sonnet |
  |---|---|---|---|---|
  | full | 88.9 (76–99) | 100 | 91.7 (85–97) | 100 |
  | minus examples | 87.5 | 98.6 | 90.3 | 100 |
  | minus procedure | 81.9 | 98.6 | 87.5 | 100 |
  | minus recovery | 83.3 | 100 | 86.1 | 100 |
  | minus validation | 83.3 | 98.6 | 91.7 | 100 |
  | no skill | 30.6 (11–51) | 80.6 (64–94) | 90.3 (81–97) | 100 |

- **How much the skill dictates the patch (SWE-bench Lite).** Passing patches
  identical to the reference fix: Haiku 14% → 48%, Sonnet 28% → 66%. The two
  models write the same patch as each other in 49–64% of cases, against
  14–17% without a skill.
- **Finding the file.** Runs that edit the reference-fix file: Haiku 43% →
  79–89%, Sonnet 76% → 96–100%. But the skill "helps more with" acting than
  finding: unaided, Sonnet sees the file one step later and takes **nine**
  more steps to edit it.
- **"Issue already names the package": n = 12 packages, 72 runs per arm per
  model.** Haiku 66/72 with against 65/72 without (3 tasks better, 6 tied, 3
  worse). Sonnet 72/72 in all six conditions. Haiku's flat result is +16.7
  points on the 5 tasks with headroom and −9.5 on the 7 it always solves.
- **First edit to the right file (Table 3).** Minus procedure +6.7% of the
  step budget, later on 37 of 48. Recovery +2.1 (p = 0.043), validation +1.3,
  examples +1.4. Pass-rate change without procedure −3.1 (p = 0.15).
- **Environment fit.** 58–73% of the test commands issued under QuixBugs
  skills were dead ends. Minus validation, Haiku's stuck runs on SWE-bench
  Lite rose from 6.9% to 18.1%; no effect on QuixBugs.
- **Cost.** Sonnet with a skill on SWE-bench Lite: 24–28% fewer steps,
  17–22% fewer tokens (prompt-cache traffic not counted). 812 of 814 runs
  that stopped by themselves passed.
- **Security pilot (App. B).** 21 single-function tasks; 18 of 21 skills
  state the repair. First-attempt gain +0.317 for Haiku, +0.119 (p = 0.126)
  for Sonnet at 16% more cost. An earlier design with a *general* skill (17
  tasks, 675 trials) showed no first-attempt gain.

## Critique / open questions

- **Skill or leaked hint? Mostly a hint, and the design can't split it.**
  - The paper calls its own skills "a form of solution leakage". A
    `location_only` arm exists in the authors' generator and was not run.
  - What can be said for Haiku (ours, from §4.2 and §4.6): unaided, about 31
    of 72 runs edit the right file and about 20 of those pass (65%). With a
    skill it is about 94%. So reaching the file is part of the gain, and
    knowing what to write there is another large part. If unaided runs
    reached the file as often as skilled ones and still passed 65% of the
    time, that would give roughly half of the 58 points. For Sonnet the same
    sum gives about 95% unaided, so there the gain is mostly reaching an
    edit at all.
  - The paper's "92% pass once the file is edited" pools skilled and unaided
    runs, which hides this for Haiku.
  - So "principally by directing the agent to the file" is stronger than the
    body supports.
- **"No effect where the issue names the package" is not a test of naming
  the package.** It compares two task sets that also differ in repo size, bug
  type, step budget, a broken sandbox and how much the skill gives away.
  There was also little to gain: 7 failed Haiku runs of 72, none for Sonnet.
- **What the ablation could have detected (ours).**
  - The paper says 37 tasks would be needed to see procedure's −6.9 at 80%
    power, and 95 for validation or recovery. That implies a between-task
    spread of about 15 and 19 points. With 12 tasks the detectable drop is
    then **about 13 points for procedure and 17 for the other two**. The
    chance of detecting the drops actually seen was about 32% and 15%.
  - Sonnet sits at 98.6–100%, at most one failed run per arm. Nothing about
    sections can be learned from it.
  - Any three sections keep 88–98% of the gain because each repeats the
    location and much of the fix. Small drops are a result of that design.
- **Sonnet's +19.4 has no task-level test behind it.** Five tasks improved
  and seven tied. With five non-zero differences the paper's own exact test
  can't go below p = 0.0625 (ours). The quoted p ≤ 0.0001 is a run-level
  test, which the paper says covers only these 12 instances.
- **The procedure ranking is exploratory.** The metric was picked after
  seeing the data, as the authors say. "48 tasks" is 24 tasks counted once
  per model. The delay is about 2 steps of 30, or 1 of 15, with no shown cost
  in pass rate. And "Procedure" here carries the diagnosis and the change, so
  its effect isn't evidence for step-by-step format.
- **The v1.0 story doesn't add up as told.** It reports a "19.4-point
  whole-skill gap" on QuixBugs, where v1.1 leaves at most 9.7 points above no
  skill. The no-skill arm shouldn't depend on the skill version. Not
  explained.
- **The printed skill names tools the agent doesn't have.** It says
  `list_files`, `read_file`, `write_file`, `run_tests`, `finish`. The agent
  had Read, Edit, Write, Bash and Glob. This cuts against the paper's own
  advice to make every prescribed action runnable (our observation, one
  skill).
- **The step budget shapes Haiku's result.** 83–96% of its SWE-bench Lite
  runs hit the 30-step limit, and 36 of its 50 unaided failures are empty
  patches. A larger budget might shrink the gap. Not tested.
- **Haiku with a skill beats Sonnet without one** only where the skill's
  author already solved the bug. That isn't model substitution in practice.
- **Beside [[literature/papers/kasturi2026do]] (item 9).** One comparison is
  fair: where the model already passes unaided (Sonnet on QuixBugs; GPT-5.5
  on three SkillsBench tasks), a skill can't show a gain. The SWE-bench Lite
  gain and Kasturi's 97% no-skill result are *not* in conflict and shouldn't
  be compared. These skills carry one bug's answer; Kasturi's cover a task
  type and start with a planted wrong rule. Models and harness also differ.
- **Against the digest entry (item 10).**
  - Summary: **at** the abstract, with every number right, but **above** the
    full text in two places. "Mainly by pointing to the file" leaves out that
    10 of 12 skills state the fix. "Where the issue already names the
    package" is a difference between two task sets, not a tested condition.
  - Why: **above**. The information supplied was the answer to the specific
    task, so it is weak support for a rule about general skills. The general
    skills the authors piloted showed no gain. Its caution that the gain "may
    be partly a hint" was right, and too mild.

## Trust signals

- **Credibility:** 3, at the low end. University preprint, no code, skills or
  logs released, 12 tasks per set, an abstract stronger than the body.
  - For:
    - A no-skill arm, six trials, the official grader, full trajectories.
    - Unusually open: solution leakage, the v1.0 confound, the post hoc
      metric, the broken sandbox and the power shortfall are all disclosed.
  - Against:
    - Skills, tasks (QuixBugs), harness and analysis come from one team.
    - The abstract omits that the skills state the fix.
    - Only one skill can be inspected.

## Follow-up

- **Relevance:** 3. It is on this box's harness and two of its model
  families, and it bounds what with-and-without skill numbers mean for
  [[concepts/skill-library-lifecycle]] and
  [[concepts/intent-level-briefing]]. Not 4: it tests answer sheets, so it
  shifts no rule about general skills.
- **What would settle it** (the authors propose the first two):
  - `location_only` and hint-only arms on about 40 SWE-bench Lite tasks.
  - The same ablation on skills written without knowledge of the bug.
  - The pilot numbers for the general skill.
- **Candidates** (cited, not yet in the graph):
  - Li et al. 2026, SkillsBench (arXiv 2602.12670).
  - Aleithan et al. 2024, SWE-Bench+ (arXiv 2410.06992), on solutions leaked
    in issue texts.
  - Ling et al. 2026, 40,285 public Claude skills (arXiv 2602.08004).
