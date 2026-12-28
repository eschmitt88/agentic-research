---
kind: paper
title: "Same Stale Fact, Different Carrier: Where Outdated Repository Context Misleads Coding Agents"
authors: ["Rayaan Sheikh"]
institutions: ["Doris Labs"]
year: 2026
venue: "arXiv 2612.33355 (cs.SE), v1 2026-12-20, preprint, 12 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.33355"
code_url: "https://github.com/rayaan2003/stale-context-carriers"    # named in the PDF; not opened
citations: null
source: "raw/papers/sheikh2026same.pdf"
added: "2026-12-28"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/intent-level-briefing]]"
  - "[[concepts/constraint-pinning]]"
  - "[[concepts/harness-prescription]]"
  - "[[concepts/skill-library-lifecycle]]"
tags: ["agents-md", "stale-instructions", "documentation-drift", "silent-drift", "loud-drift", "code-comments", "docstrings", "readme", "system-prompt", "claude-haiku-5-5", "claude-sonnet-5-5", "claude-opus-5-5", "null-primary", "holm-correction", "permutation-test", "scoring-fix", "minimal-harness", "single-author", "code-released", "python"]
---

# Same Stale Fact, Different Carrier: Where Outdated Repository Context Misleads Coding Agents

## TL;DR

One outdated sentence per task is moved between AGENTS.md, README, a docstring
and an inline comment, on 24 Python bug-fix tasks, with three Claude 5.5 models
in one minimal harness (1,608 runs). **The planned primary test is null**: on
Haiku the stale value reaches the final patch 12.5 points more often from
AGENTS.md than from a comment, 95% CI 0 to 25, **p = 0.25** (p.4). Only 3 of 24
tasks differ, so 0.25 was the smallest p the test could return (p.5).

On the planned secondary outcome, which also counts *searching* for the stale
name, AGENTS.md exceeds the comment by **+33.3 points on Haiku and +37.5 on
Sonnet**. After Holm correction only Sonnet holds under both scorings (adjusted
p = 0.015; Haiku 0.059 after the scoring fix) (p.5).

The useful part is exploratory. All 39 patches with the stale value come from
**5 of 24 tasks, all "silent" drift**: a changed convention that still runs. A
stale name or path was looked up and **never shipped** (p.6). Swapping the stale
token for the right one repaired all 25 failing patches (p.8).

## Claims

- The planned patch-level test is inconclusive (abstract, p.4).
- Detected stale influence is much higher from AGENTS.md than from a comment
  that appeared in the agent's tool output (abstract, p.5).
- The stale value ships only on silent-drift tasks (exploratory, p.6).
- No sign that a "trust the code" sentence or a larger model helps, both in
  small arms (p.8–9).
- The design does not separate a file's authority from its position in the
  prompt (abstract, p.9).

## Methods

- **Tasks.** 24 bug-fix commits from August 2026 on, eight Python libraries,
  three each. Prompts written by the author. Hidden upstream tests (p.2).
- **The stale fact.** One true and one stale sentence per task: 14 loud (the name
  or file does not exist), 10 silent (exception type, warning class, key
  prefix, return value). 17 of 24 stale values were invented, 7 come from the
  repository's history (p.2).
- **Cells.** No note, or the accurate or stale sentence in each carrier. Haiku
  and Sonnet 5.5 have three runs per cell; Opus 5.5 and the mitigation arm have
  one (p.3).
- **Harness.** Own loop, six tools, 30 turns, medium effort. AGENTS.md is loaded
  into the system prompt; the rest arrives only through tool results (p.3).
- **Analysis.** Plan written before the full runs but not registered externally:
  a local file last changed 36 seconds before the first call (p.4). The task is
  the unit. One primary test, 31 others under Holm.
- **Scoring fix.** After the runs a pattern that wrongly matched correct patches
  was narrowed; 11 labels changed. Both label sets are reported (p.4).
- **Validation.** Claude sub-agents, blind to the arm, agreed with the checker
  on 127 of 127 patches (p.4). No human labels.

## Results

- **By carrier, stale cells (Table 1, p.5; corrected labels, % of runs).**

  | Carrier | Model | Stale in patch | Any detected influence | Exposed | Resolved |
  |---|---|---|---|---|---|
  | AGENTS.md | Haiku / Sonnet / Opus | 12.5 / 13.9 / 20.8 | 40.3 / 40.3 / 50.0 | 100 | 80.6 / 83.3 / 87.5 |
  | Docstring | Haiku / Sonnet / Opus | 1.4 / 2.8 / 4.2 | 2.8 / 2.8 / 8.3 | 93 / 75 / 88 | 87.5 / 90.3 / 100 |
  | Comment | Haiku / Sonnet / Opus | 0.0 / 1.4 / 8.3 | 6.9 / 2.8 / 12.5 | 99 / 94 / 100 | 88.9 / 90.3 / 91.7 |
  | No note | Haiku / Sonnet / Opus | 0 / 0 / 0 | 0 / 0 / 0 | n/a | 91.7 / 88.9 / 100 |

- **README is untested.** Agents opened it in at most 12.5% of runs (p.5).
- **All or nothing by task.** In the AGENTS.md cell on Haiku and Sonnet, 18 of 19
  stale patches come from three tasks where both models followed the note every
  time (p.6).
- **Resolved, by drift type, AGENTS.md stale against no note (counts from Table
  2, p.7; pooling ours, three models).** Silent: **52 of 70 against 68 of 70**.
  Loud: 87 of 98 against 86 of 98. The paper's planned contrast pools all four
  carriers and is small: −3.8 points on Haiku [−8.7, +1.0], −0.7 on Sonnet
  [−6.9, +5.2] (p.8).
- **Loud drift cost little.** 43–48% of AGENTS.md runs looked for the stale name,
  and 63 of 69 lookup-only runs still resolved, about the no-note rate (p.6).
- **Which silent tasks.** Four of the five tasks where the fix must write the
  convention value and the prompt does not state it shipped the stale value;
  they hold 36 of 39 cases (p.7–8). The author calls this a hypothesis. How
  common the right form is in the code did not predict anything.
- **Agents rarely say so.** In 4 of the 39 the final message pointed out the
  disagreement; in 27 it cited the note or a project convention as the reason
  (p.8).
- **"Trust the code" sentence.** 12.5% with and without on Haiku, 16.7% with and
  13.9% without on Sonnet; one run per cell (p.8–9).
- **Accurate notes did not help either.** Resolved rates stay within 5 points of
  no note for every carrier (p.8).

## Critique / open questions

- **The abstract is at the level of the evidence.** It leads with the null, says
  why the test could not succeed, and marks what is exploratory. The title
  ("where … context misleads") promises more than the primary test gives.
- **The secondary result is mostly lookups.** A search for a name that turns out
  not to exist is what a careful agent does. The gap between 40% and under 13%
  is not a gap in harm. Harm sits in five tasks.
- **Exposure is not equal.** AGENTS.md is there from the first turn and on every
  turn; a comment is seen when a file is opened, possibly after the agent has
  chosen. The paper names this confound and proposes the control: deliver
  AGENTS.md through a tool read, and put the comment in the system prompt.
- **Drift type is confounded with task**, and "silent drift ships" rests on five
  tasks chosen, written and scored by one person who knew the hypotheses (p.10).
- **"Stale" can mean "the project's stated choice".** On silent tasks the prompt
  often leaves the value open. Following the instruction file there is arguably
  correct behaviour (p.9); 14 of the 39 patches pass the tests.
- **Most stale values were invented**, and cases where the stale sentence agreed
  with the buggy code were dropped without a count (p.2).
- **One vendor, one hand-written loop.** Not Claude Code; a commercial harness may
  frame the file differently.

## Relation to the graph

- [[literature/papers/gloaguen2026evaluating]], added today, tests whole files on
  138 tasks and finds no detectable change in success (−1.8 and +2.4 points) at
  19–23% more cost. **The two agree that accurate context buys little success
  on tasks scored by tests** and that agents act on what the file says. This
  paper adds what a wrong line costs: nothing measurable when averaged over
  tasks and carriers, a lot on the few tasks where the line decides a value the
  agent must write. That is a mechanism by which Gloaguen's average null could
  hide harm, but neither paper shows it does. They do not compare on cost: one
  sentence here against whole files there.
- [[literature/papers/xu2026stale]]: 90.1% of choices followed the stale file, on
  synthetic projects built around a convention, and one sentence reversed it.
  Here following is concentrated in a few tasks and a similar sentence did
  nothing visible. The sentence sat in the user-level file there and in the
  system prompt here, with one run per cell, so this does not refute the fix.
- [[literature/papers/mehtiyev2026when]]: a stale test command and procedure were
  followed, a stale location in 0 of 84 runs, with fix rates flat. Both find that
  a wrong pointer does little and that agents seldom report the mismatch.
- [[literature/papers/tsuchida2026do]]: compliance with a correct rule varies
  with wording and model, so one sentence per task is a thin sample of wording.

## Trust signals

- **Credibility:** 3. Single author at a small company and no peer review would
  give 2. Raised for a stated release of code, transcripts, plan and both label
  sets, a primary null reported as such, exact tests, multiplicity correction
  and a causal check on every failing patch. The release was not opened.

## Follow-up

- **Relevance:** 4. New evidence on which lines of an instruction file are
  dangerous when they go out of date, on current Claude models. Not 5: the
  pattern that matters is post hoc and rests on five tasks.
- **For this box (our inference).** When auditing `CLAUDE.md` files, check
  convention lines first ("errors are X", "keys are named Y", which metric or
  split to use). A dead path tends to reveal itself; a wrong convention does
  not, and a link checker will not find it. Where possible point to the code
  that holds the convention rather than restating it.
- **What would change this note:** the registered replication on new silent-drift
  tasks, the swapped-channel control, or the same tasks in Claude Code.
