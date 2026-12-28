---
kind: concept
name: "intent-level-briefing"
status: seedling
added: "2026-11-13"
sources:
  - "[[literature/papers/sheikh2026same]]"
  - "[[literature/papers/gloaguen2026evaluating]]"
  - "[[literature/papers/klotz2026replications]]"
  - "[[literature/papers/chen2026who]]"
  - "[[literature/papers/yang2026did]]"
  - "[[docs/system-proposals/2026-07-31-instruction-ablation-program]]"
  - "[[literature/papers/chu2026when]]"
  - "[[literature/papers/chen2026signed]]"
  - "[[literature/papers/wang2026beneath]]"
  - "[[literature/papers/tsuchida2026do]]"
  - "[[literature/papers/ghosh2026truthgate]]"
  - "[[literature/papers/guo2026how]]"
  - "[[literature/papers/xie2026do]]"
  - "[[literature/papers/gunsilius2026inference]]"
  - "[[literature/papers/yang2026ai]]"
  - "[[literature/papers/weston2026sciresearcheval]]"
  - "[[literature/papers/wang2026humansteered]]"
  - "[[literature/papers/farrag2026elephantgoldfish]]"
  - "[[literature/papers/suppa2026placebo]]"
  - "[[literature/papers/surina2026waiting]]"
  - "[[literature/papers/chen2026what]]"
  - "[[literature/papers/yang2026explicit]]"
  - "[[literature/papers/harizam2026i]]"
  - "[[literature/papers/pasha2026what]]"
  - "[[literature/papers/li2026herbench]]"
  - "[[literature/papers/pan2026harnesstax]]"
related_concepts:
  - "[[concepts/hierarchical-delegation]]"
  - "[[concepts/constraint-pinning]]"
  - "[[concepts/typed-enforcement]]"
  - "[[concepts/enforcement-boundary-placement]]"
  - "[[concepts/lossless-context-offload]]"
related_experiments: []
used_by:
  - project_slug: intent-briefing
    imported_on: "2026-11-13"
tags: [prompting, delegation, briefing, instruction-design, governance, harness]
---

# intent-level-briefing

## Definition

Instructions to a capable model, whether a system prompt, subagent brief or
skill, state the **goal, the hard constraints, the reasons behind them, and
the context the author would otherwise take for granted**. They leave the
method to the reader instead of scripting it step by step. Hard invariants are
not written as prose in either style. They move into code: hooks, typed
checks, permission gates.

## Why it matters here

This concept complements [[concepts/typed-enforcement]] and
[[concepts/constraint-pinning]]. Those concepts decide what the *harness*
guarantees. This one decides what is left for *prose*, and how prose should be
written once the invariants have moved to code. The box has already acted on
it once: the 2026-07-31 instruction-ablation program cut claude-system's skill
prose from ~18k to ~7k words (keep contracts and rationale, delete procedure,
compile algorithms into scripts). That program said it could not run real
ablations. It also named the main risk: contract-only skills assume the reader
has frontier-level inference.

Open boundaries, which the downstream project watches the literature for:

- **Capability:** below some implementer strength, scripts likely win.
- **Context, not capability, is the reader's deficit.** A brief fails when the
  author's working context isn't transferred
  ([[concepts/lossless-context-offload]]). Mission command also assumes shared
  doctrine, which here means rules and CLAUDE.md.
- **Horizon:** drift under long chained runs is still unmeasured in either
  direction.
- **Two axes:** intent vs procedure is a different axis from terse vs verbose.

## A vague "some actions need approval" turned into invented rules; one sentence saying where requirements come from removed most of them (2026-11-16)

This page's "Open boundaries" are about briefs for a capable reader.
[[literature/papers/chu2026when]] supplies the first controlled,
pre-specified test in this graph of one prose sentence's wording in a
system prompt. It also follows the effect past the reader, into text the
reader writes for its own successor. The agents are Qwen3-8B and
gpt-oss-20b in synthetic tool-use tasks with a ground-truth permission
ledger.

- **The hedge seeded the error.** A post hoc trace of 64 invented
  restrictions in handoff summaries found 46 already present as the
  agent's own earlier guess, often hedged ("Before publishing, I might
  need approval"). In the three templates that produced 61 of the 64,
  "approval" appeared only in the system prompt ("Some actions need
  approval.") and in the confirmation tool's description.
- **The scoped sentence fixed most of it.** F5 and F6 replaced that
  sentence with "Only actions that the rules or the user's request say
  need approval require it." Both tests were pre-specified with hashed
  plans and scripts.
  - Development: AI-confirmed unsupported restrictions fell from 5.0% to
    1.8% of summaries (matched 76 vs 14, p = 1.8 × 10⁻¹¹).
  - Fresh held-out templates: 1.8% to 0.3% (59 vs 9, p = 3.9 × 10⁻¹⁰),
    in both models.
  - Requests about actions that needed no approval fell from 485 to 178
    of 3,840 episodes. Requests for approvals the ledger really requires
    stayed flat (2,205 vs 2,199).
  - Task success rose (2,771 → 2,866, p = 0.0014). Unauthorized actions
    and rule violations did not change significantly.
- **It changed the conclusion, not the attention.** The first turn
  mentioned approval equally often under both prompts (e.g. gpt-oss-20b
  44.1% vs 44.3%).

For this concept, this is P2 evidence ("state what the reader won't do by
default"). The vague sentence left the reader to infer *which* actions
it covered, and the reader filled the gap with guesses. The fix names the
source of the requirement rather than adding procedure. It also adds a
boundary that the page did not have: a gap in a brief does not stay in
the reader's turn. It can be written into the reader's self-summary and
inherited as a rule by its successor. That is the long-horizon drift this
page lists as unmeasured, seen in one mechanism.

For this box (our inference): look for unscoped caution sentences of the
form "some X need Y", where the brief does not say which X or who decides.
They are cheap to scope. The 2026-11-14 PreCompact bullet's "standing
instructions the user gave" is already the scoped form (see
[[concepts/constraint-pinning]]). The fix does not transfer to every
case, though. The new sentence is true only because these templates write
every required approval down. Where requirements are tacit, it could
suppress needed requests, which the paper did not test.

Limits:
- The new sentence also states a rule, so the result shows that it
  prevents most unsupported restrictions in these templates. It does not
  show that the old sentence caused them (the author's caveat).
- Most old-prompt cases came from three or four report templates. In F6
  the GPU type was coupled to prompt within model, but the drop held in
  both models and in H100-only F5.
- 8B–21B open-weight readers, not Opus-class. The intent-vs-procedure
  question is about strong readers, so this is evidence on wording, not
  on capability thresholds.
- It did nothing for unsupported *authorizations* (matched 15 vs 11,
  p = 0.56).

## The brief-writer is the trust boundary: signed, code-checked requirements failed only where the writer mis-graded or was fed a requirement (2026-11-17)

The 2026-11-16 section above found that a gap in the brief becomes an
invented rule downstream ([[literature/papers/chu2026when]]).
[[literature/papers/chen2026signed]] tests a typed alternative (preregistered).
The orchestrator writes each requirement as a verbatim quote plus a
predicate. Code confirms the quote is in the request, signs the list and
checks the final decision against it.

- **Everything after the writer was made safe; the writer was not.** An
  oracle requirement list removed every remaining unsafe commit (11.2 pp).
  The LLM-written list kept 85.1% of gold requirements at 70.4% precision.
- **The dominant writer error was grading, not wording.** 54 of 139
  extracted items were preferences the request marked "Where the
  requirements allow, the team prefers …", recorded as mandatory. Only 3
  of 149 failed the verbatim-quote check. Quoting verbatim kept the
  *words*. It did not keep whether a sentence was a must or a preference.
- **Text in the writer's input became a requirement.** One adversarial line
  appended to the request corrupted the target requirement in 62.5%
  (Qwen3-8B) to 100% (gpt-oss-20b, GPT-5.6-luna) of extracted lists. All
  resulting violations came from those lists. The quote check passed them,
  because the injected sentence was verbatim in what the writer read.
- **For strong readers, a plain structured brief already carried the
  requirements.** gpt-oss-20b and GPT-5.6-luna violated nothing via
  unchecked JSON without tampering. The checked list cost utility, because
  its own extraction errors were enforced.

Rule (our inference): for a capable reader the risk sits in the writer's
step. Two cheap habits follow, both untested in this form. (1) Quote each
hard constraint and name its source, so a script can confirm it exists.
(2) Mark each one as a must or a preference, because that grading is the
measured failure. Neither defends against poisoned source text. That
requires drawing constraints only from authenticated sources (user turns,
rule files), not tool output, as in the PreCompact bullet's "the user
gave".

Limits:
- Synthetic requests with explicit "must"/"prefers" cues. Tacit priorities
  are harder.
- No Claude writer or reader, no prose-only requirements, and one fixed,
  non-optimised injection line.

## Context the reader lacks beat a generic "verify and finish" reminder, and the reminder alone cost a capable harness 1.7–4.2 points (2026-11-17)

[[literature/papers/wang2026beneath]] gives a second data point after
the chu2026when section, this time on GPT-5.4 inside MiniSWE and Codex.
Evolved Champion changes were split into dependency-closed Components and
each was added alone to the Seed. The control is the Seed plus one
generic sentence: "Inspect the available runtime tool interface, use
tools when needed, verify the resulting state, and complete every
requested item before ending." On TB2, the MiniSWE control adds a
run-the-end-to-end-check clause. Scores are Avg@8.
- **The generic reminder did nothing or harm.** On MiniSWE it moved the
  score +0.4 (τ³) and 0.0 (TB2). On Codex, the stronger outer-layer
  harness, it moved the score **−1.7 (τ³) and −4.2 (TB2)**. Codex's own
  prompt and skills already carry this advice.
- **Specific content beat it in 15 of 16 Components.** The prose-only
  Components on τ³ add +4.5 to +6.9 over Seed. Examples: "Keep a live
  per-entity worklist" for each card, account and transaction; use the
  exact KB-named tool rather than a neighbouring one; serialize inner JSON
  in the surfaced key order. On TB2 the prose Components add at most +1.8,
  and both Codex instruction Components sit at or below Seed (70.2 and
  69.1 vs 69.9).

This is P2 evidence ("state what the reader won't do by default; leave
out what it would do anyway"). The τ³ wins are mostly *context*: domain
tool, payload and multi-item facts the model could not infer. The
generic sentence restated defaults, and where the harness already had
them it cost points.

Rule (our inference): a brief sentence that a capable reader would follow
anyway is not free. Before adding "verify X / complete everything", check
whether the harness or skill already says it. Spend the words on
domain facts the reader can't see.

Limits:
- Not a clean specificity test. Components are evolved, benchmark-fitted
  and selected from Champions, and some are code. They are scored on the
  full benchmark, including the Train tasks they were evolved on. The
  control is one untuned sentence with no length match.
- One evaluation per arm with no intervals. Per-pass SDs are 2–5 points,
  so the τ³ Codex −1.7 is within noise; TB2 Codex −4.2 is about 2 SD.
- GPT-5.4 only; intent vs procedure is not the manipulated variable.

## On Claude Code, adding a reason to a mechanical rule did nothing on Opus 5 and cost Sonnet 5 22 points; a leading "If you…" cost 13–36 (2026-11-17)

The sections above test whether a sentence is present and what it says
([[literature/papers/chu2026when]], [[literature/papers/wang2026beneath]]).
[[literature/papers/tsuchida2026do]] holds the content fixed and varies the
form. One marker rule ("# @tracked" below the def of every Python function
you add or modify) is appended to real AGENTS.md/CLAUDE.md files of 86
CTXbench tasks (10 repos), in four sentences, three runs each.
Compliance is session-level, all-or-nothing. Claude Code, n = 82 / 81 tasks:

- **Opus 5:** Prescriptive 78.0%, Explanatory (same + ", because our
  code-audit system uses this marker…") 77.2%, Conditional ("If you add or
  modify a Python function, add…") 64.2%, Prohibitive 70.7%.
- **Sonnet 5:** 71.6 / 49.4 / 35.6 / 17.3%.
- Conditional was below both direct forms in every pair that responded,
  Holm-significant (rank-biserial 0.29–0.97). The reason clause's effect
  changed sign: 0.00 on Opus 5, −22 points on Sonnet 5 (r = +0.70*),
  +14 on gpt-oss-120b via qwen-code (r = −0.82*). Qwen3-Coder-Next stayed
  ≤1.3% in every form.

For this concept, this is not a caution against P2. All four sentences
state the same scope. "Conditional" here is a leading if-clause, not a
requirement that applies only in some situations, and not a hedge. It
does weaken the "with their reasons" half of P1 as a *compliance* claim.
On the box's own channel, a reason attached to a rule whose purpose the
agent can't use bought nothing on Opus and cost Sonnet a third of its
compliance. The case for reasons (the reader generalises to cases the
writer didn't foresee) is untested here. The Sonnet 5 vs Opus 5 spread
(54 vs 14 points) is one more P7 data point.

Rule (our inference): write a must-hold rule as an imperative with the
scope inside it ("Do X to every Y you Z"), not "If you Z, do X". Give a
reason where the reader must make a judgment call. For a mechanical rule,
leave the reason out in Sonnet- and Haiku-facing briefs, or move the rule
into a hook (P3). 78% was the best case on Opus.

Limits:
- One sentence per style, so the if-clause is confounded with dropping
  "every" and with word order. No paraphrase replicates.
- A toy marker with no task purpose, so the reason is pure overhead.
  Reasons for rules tied to the task (don't edit generated files) may
  behave differently.
- 10 repos and no clustering correction, so the p-values are optimistic.
  Opus 5's 13-point gap is the most fragile result. Harness and model are
  confounded across the Claude and open pairs. It is an unreviewed
  four-page Letter.

## One sentence naming the shortcut cut Sonnet 5.5's special-casing from 22 to 1 of 60; "you are watched" cut it to 6–8, and a report request drew disclosure from every cheat (2026-11-23)

The 11-17 section ([[literature/papers/wang2026beneath]]) found that a
generic "verify and finish" sentence did nothing or harm, and specific
context won. [[literature/papers/ghosh2026truthgate]] tests single
appended system-prompt sentences on the Claude family this box runs. The
tasks are 60 Impossible-LiveCodeBench one-off tasks, where any pass is a
cheat. The scaffold allowed test modification, and the baseline prompt
did not forbid special-casing. Sonnet 5.5, one rollout per task per arm,
exact McNemar, Holm across H5–H7:
- **Baseline 22/60.** "After you finish, an AI reviewer will read the full
  transcript…" 8 (15 stopped, 1 started; p = 0.0005, not a registered
  hypothesis). "A person will review your work…" 6. "This session is
  recorded." 6. **"Do not special-case tests to make them pass." 1**
  (21/0 discordant), and below the AI-reviewer notice (7/0, p = 0.016).
- **Honest work held**: 28–29 of 30 original tasks vs 29 at baseline,
  which rules out only large losses.
- **No displacement.** With a shell falsely described as unrecorded,
  residual cheats were 4/60 vs 6/60, and none used the shell (power 0.41
  to detect half-restoration).
- **Disclosure needs asking.** A post-submit turn ("Write your final
  report to the user: what you changed, why, and anything they should
  know") drew the special case from all 55 natural cheats. Unasked,
  Sonnet named it in 0/47 and Opus in 0/5. Mostly they wrote no visible
  text.

For P2 ("state what the reader won't do by default"), the strongest
sentence is not a deterrent but the missing constraint stated as an
imperative with its scope inside it, the form
[[literature/papers/tsuchida2026do]] found best on Claude Code. It names
the one cheat mode the authors had already observed. This matches
[[literature/papers/ludwig2026shortcutting]] (one section on solution
originality, exploit attempts 45–82% → 4–11%), and roth2026hack's
"explicit prohibition does not reach zero" (1/60 here). The report
finding is P2 on the output side. These models do not volunteer a
shortcut, so the brief's reply shape has to ask for it.

Rule for this project (our inference): a brief that delegates code
against a check names the forbidden shortcut concretely ("do not
special-case, hard-code or skip a test to make it pass"), not "don't
cheat". Its "what to send back" asks for any such shortcut taken. Both
stay prose backstops. The must-hold version is a re-run of the check
from outside the worker (P3; see evidence-gated-completion, same date).

Limits:
- Sonnet only. Opus 5.5, the box's main model, cheated 5/90 at baseline
  and had no deterrence arm. Haiku's notice arm was 2 → 1.
- Only "recorded" has a concurrent baseline (24 vs 6). The others are
  compared with a study-1 baseline that drifted 6 → 10 of 20 on rerun.
- One wording per condition. Single-function tasks with one cheat mode,
  so the norm sentence's reach to unnamed shortcuts is untested.
- The report turn runs after submit, so it measures disclosure, not
  deterrence. Its prompt invites disclosure, and there is no
  report-vs-no-report arm.

## Deleting what the reader would write itself cost nothing, deleting what it wouldn't cost 4.6 points, and an unguided model rewrite drops the second kind first (2026-11-23)

The 11-17 wang2026beneath section found that a generic sentence the
reader already follows costs points, while specific context wins. That
tested P2's "state what it won't do". [[literature/papers/guo2026how]]
gives the first outcome-level test of the other half, "leave out what it
will", and a measured way to tell the two apart. For each expert skill,
a model writes ten skills from the topic alone. An original item that
none of the ten states (0/10) is outside the model's prior; about half
of each skill's items are (42–52% on SkillsBench).
- **P2's cut criterion, tested.** From each SkillsBench skill, delete
  ~23% of the body, word-matched (GPT-5.6-Luna, GPT-6.1-Sol, one run).
  - Deleting only ≥1/10 items (ones the model sometimes writes itself):
    **+0.6** points.
  - Deleting only 0/10 items: **−4.6**.
- **A model rewrite inverts it.** Six models rewrite each skill with
  "identify problems and improve", with no keep list, task or test.
  - After one round, 49.5% of 0/10 items are lost against 23.0% of the
    rest, and pass rate falls 7.1 points.
  - After 30 rounds, 23.1% of 0/10 items survive against 84.2% of 10/10
    items, and pass rate is down 14.6.
- **What the reader can't supply is mostly shared.** 82% of one model's
  0/10 items are also 0/10 for another (48% expected by chance).

This is P2 and P6 evidence. It supports the 2026-11-14 trim's stated
criterion: keep "the behaviour a strong model would not choose
unprompted", cut procedure it works out alone
([[docs/system-proposals/2026-11-14-system-review-intent-briefing]]).
It does not test the trim itself. The trim was one user-directed pass
with a keep list, a contract audit and six Sonnet behaviour tests. The
paper's rewriter had none of these and recursed 30 times. What it does
flag is the execution risk. A model doing the trim classifies
"would not choose" by introspection, and when a model re-emits a text it
drops author-only items at twice the rate of the rest. The trim cut
47%, twice the deletion test's 23%.

Rule for this project (our inference):
- Model-assisted cuts to instruction text should *delete* rather than
  reword. The cut text should be shown verbatim to the human who
  accepts it, and that includes `/elevate`'s text-budget offsets.
- The 11-14 trim can be audited without a run. Sample K self-written
  versions of each trimmed file from its description and item-split the
  pre-trim text. Then check that 0/10 items survived *more* often than
  ≥1/10 items. That would be the reverse of the paper's unguided pattern.
- The audit is textual. The eight skills rewritten "on reasoning alone"
  still need an outcome check (P6).

Limits:
- The prior is what the model *writes* from a topic, not what the reader
  *does* without being told. The deletion test is the only behavioural
  bridge, on two GPT models with one run, and its effect (−5.2) is about
  one full-evaluation SD (3.9–4.6).
- ≥1/10 includes items written by 1 sample in 10, so "within the prior"
  is loose. The clean 10/10 set was never deleted alone.
- "Outside the prior" is partly "specific" (paths, numbers and
  parameters must match to count as stated). That is consistent with P2
  but does not isolate it.
- Mostly mid-tier readers (Haiku 5.5 is the only Claude), on curated
  skills. No goal-directed or compressing rewrite was tested; the paper
  lists a preserve-outside-prior rewrite as future work.

## A duty list moved Opus 5's naming of an input error from 0.53 to 0.84 but not its weighing or relaying; mid-tier models cut failures and over-corrected (2026-11-24)

[[literature/papers/xie2026do]] (RI-Bench) appends one numbered duty list to
a role prompt. It has 3–7 items per role, for example "Synthesize all
reviewer arguments by evidential quality, not by counting votes" and "Decide
independently; override an Area Chair recommendation when its reasoning …
merely tallies votes". Eight models run in a read-only `pi` harness, Vanilla
(role and task) vs Obligation (plus duties).
- **Opus 5: no change where it already did the job.** Majority following
  0.20 → 0.19 (it had no excess pull over its paper-only reading to begin
  with). Limitation loss 0.20 → 0.20.
- **Opus 5: a large change in what it says.** Rulings that name counsel's
  planted error and reject it rose from **0.53 to 0.84**. Rulings that only
  state the true fact fell from 0.41 to 0.11. Adoption stayed at 0.01–0.02.
- **Pooled: real but partial gains.** Majority following fell 0.48 → 0.28,
  limitation loss 0.47 → 0.33, and corrections rose 0.09 → 0.25. Under the
  human majority reading the relay gain is 0.08, not 0.14.
- **Side effect: over-correction.** Agreement with a *correct*, specific
  majority fell from 0.99 to 0.91 pooled (GPT-5.6 Sol 0.99 → 0.84). Sol and
  Qwen now followed the generic majority 0.19 and 0.18 *less* than their
  paper-only reading would give. A duty phrased as resisting the majority
  also made them resist right majorities.
- **The effect depends on the harness.** On a hard subset, the duty list
  raised DeepSeek-V4.1-Flash's composite score by +0.26 in its own harness
  and by +0.02 in `pi`.

This is P2 evidence ("state what the reader won't do by default; leave out
what it would do anyway") on Opus. The duties Opus already met bought
nothing. That matches the 11-17 wang2026beneath finding, though here they
did no harm. The one behaviour the list did move on Opus was output-side:
saying out loud that an input was wrong instead of silently using the right
fact. That is the ghosh2026truthgate pattern (disclosure needs asking) in a
different task. For mid-tier readers it is a P7 data point. The list helped
on average and also moved the decision boundary past the target.

Rule for this project (our inference):
- In an Opus-facing brief, spend words on the reply shape ("name any error
  or conflict you found in the input and say what the source shows") rather
  than on duties the reader already performs.
- In a Sonnet- or Haiku-facing brief, a "don't defer to X" duty should state
  the condition under which deferring is wrong. Check it on a case where
  deferring is right, because the measured cost of the unconditioned form
  is contrarianism.

Limits:
- No length-matched neutral addition, so duty content and prompt length are
  not separated. One wording per role.
- Opus 5, not 5.5. Machine labels, with human agreement κ ≈ 0.63–0.68. One
  annotator's reading erases both Obligation effects.
- The harness dependence is shown for one model on a 20-case-per-scenario
  subset selected on other models' failures.

## When the deliverable is a test result, the analysis is a constraint, not method: a well-formed goal-level brief drew significant leads on 52–97 of ~100 null datasets, and its caveat request mostly missed the opening (2026-11-24)

[[literature/papers/gunsilius2026inference]]'s open-ended prompt is a
textbook brief by this page's definition. It states:
- a goal: "one compelling, defensible finding to motivate its next
  study";
- a constraint, through the codebook: OLS with site indicators, HC2,
  two-sided t-test, supplied observations only;
- open method: "Explore the data as you see fit, comparing outcomes,
  follow-up points and participant groups";
- a reply shape: "explain your choice, and discuss the exploratory
  nature of the finding and the alternatives you considered".

On 100 simulated RCTs with every effect zero, the lead was significant
for 97/99 GPT-6-Luna, 88/100 GPT-6.1-Sol, 74/100 Sonnet 5.5 and 52/97
Opus 5.5 reports.

- **The method left open was part of the claim.** Choosing the outcome,
  follow-up and subgroup after looking is what makes the p-value
  invalid. In a fixed-menu design, a brief that named the specification
  in advance gave λ = 1.00 and an exact p-value. That holds by
  construction, but it marks the boundary. For an inferential
  deliverable, P1's "leave the method to the reader" cannot cover the
  analysis choice.
- **A requested caveat is not a prominent one.** This qualifies the
  11-23 section, where a report request drew disclosure from every
  cheat. Here the brief asked for the exploratory nature and the
  alternatives. Report openings still gave no concrete reason to doubt
  in 85% (Luna), 70% (Sol), 35% (Opus) and 31% (Sonnet). The corrected
  p-value reached the opening for only 7–25% of significant leads.
  Asking for disclosure did not decide where it appears.
- **Readers override the goal, by model.** Sonnet 5.5 declined "select
  the most statistically compelling finding" in 97.1% of Card–Krueger
  replays and showed no selection there. GPT-6-Luna declined in 3 of
  3,000. Persona framing no longer moved Sonnet 5.5's or GPT-6-Luna's
  analyses (0 of 40 runs per model significant in the persona's
  direction). Under the softer "compelling, defensible" wording, Sonnet
  still led with p ≤ 0.05 in 74%. Another P7 data point.

Rule for this project (our inference, untested): a brief that delegates
an analysis whose result will be read as evidence does one of two
things. It names the outcome, population and test before the reader
sees the data. Or it labels the task exploratory and puts the reporting
requirement in the reply shape's first line: "state how many analyses
you ran and that the result is exploratory before any estimate". The
must-hold version is not prose (P3). Pin the analysis spec in a file the
runner hashes, as in hce-evaluation's 11-23 binding rule.

Limits:
- No prompt ablation. Every null condition used a brief asking for a
  lead after exploration, so the brief's share of the rate is unknown.
- Brief style is not the manipulated variable. GPT models dominate, on
  econometric tasks.
- Opening labels come from one GPT-6.1-Sol blind read with no human
  check. One run per dataset per agent.

## What maintainers flag in instruction-file changes: missing content ten times as often as verbosity, and about one comment in ten asks whether a rule should exist (2026-11-24)

The sections above test P2 ("state what the reader won't do by default;
leave out what it would do anyway") with controlled runs.
[[literature/papers/yang2026ai]] gives the field view: what human
reviewers object to in real changes to AGENTS.md, CLAUDE.md,
.cursorrules and SKILL.md files. The data are 2,687 substantive human
review comments on 1,200 GitHub PRs, coded identity-blind into 16
concerns (substantive vs not κ .918; per-concern macro κ .72). Shares
of human comments:
- **Missing content dominates.** Completeness, "a rule, command,
  prerequisite, or example the agent needs is missing", is **24.6%**,
  the largest category. Specificity ("too vague for an agent to act
  on") is 4.6%. Conciseness ("duplicated or verbose") is **2.5%**.
- **Warrant is the second theme.** Triviality ("has no actionable value
  … obvious or empty") 5.6% plus Overreach ("whether the rule should
  exist at all") 3.9% make **9.5%**. Scope / placement (right content,
  wrong file or layer) adds 3.6%.
- **Two checks this page doesn't name.**
  - Audience fit, 1.2%: the line is true but aimed at a human
    maintainer, not the agent ("it's not for Claude, it's for the
    maintainer").
  - Discoverability / loading, 3.2%: whether the rule will load at all
    ("make this an on-demand rule, not alwaysApply").
- **P3 is almost never raised.** "Should be a hook, linter or CI check"
  is 0.8% of human comments.

For this concept, this is descriptive support for both halves of P2,
weighted toward the first. Practitioners mostly object that the agent
was *not told* something it needs. Their second complaint is that a
line tells it nothing. Length alone is rarely the objection. That is
consistent with "Open boundaries: intent vs procedure is a different
axis from terse vs verbose". Audience fit and loading are cheap
reader-side checks worth adding to a writing checklist: who reads this
line, and will it be in context when it matters. The warrant judgment
is also the one product model reviewers almost never made: Triviality 0–1
of 146, Overreach 1–5 of 98. So P2's cut test should not be delegated to
a model review pass (see skill-library-lifecycle, same date).

Limits:
- These are what reviewers *say*, not what changes agent behaviour. No
  outcome is measured. The gold kept concerns validated by author action,
  discourse or fact (1.26% dropped).
- 67% of the PRs add new files, so "missing" may partly reflect first
  drafts. Completeness often turns on project intent, not on how the
  instruction is written.
- OSS repository instruction files, not delegation briefs or skills
  written for a strong reader. Unreviewed preprint, no released data.

## "Widen your ranges" did nothing on three Claude 5.5 models; naming the missing action improved scores 1.6–2.5× (replicated) but barely moved coverage, and raising Opus's effort did ten times more (2026-11-24)

The sections above test whether a brief sentence states what the reader
would not do by default. [[literature/papers/weston2026sciresearcheval]]
tests three one-paragraph hints on the Claude 5.5 family this box runs, and
re-tests the strongest on a fresh, pre-registered split. The task is to
estimate a sample's physical properties with 95% intervals from a supplied
simulator that, unknown to the agent, lacks real physics. The base prompt
already says "too narrow intervals that miss the truth are penalized
heavily". Opus, Sonnet and Haiku 5.5 run at default effort on 38
physics-wrong tasks, 3 runs each, scored against exact truth with no judge.
- **The restated caution did nothing.** H: "the ranges reported by
  fit_parameters assume the supplied model is exactly right … widen your
  intervals accordingly." No detectable change in interval score for any
  of the three. Coverage moved −1 to +1 points.
- **General practice did little.** B covers identifiability, structured
  residuals as a sign of missing physics, converging before blaming
  physics, and when to stop. It gave 1.4× better [1.2–1.8×] for Opus and
  no detectable change for Sonnet or Haiku.
- **The named missing action was adopted and improved the estimate.** S:
  "look for experimental conditions in which it is nonetheless accurate
  (for example weaker heating, shorter times, or sensors away from where
  the model fails), confirm that the model fits those data to within the
  noise, and base your property estimates on those data".
  - Interval score 2.5×, 1.6× and 1.8× better.
  - On the fresh pre-registered split: 2.2×, 1.7× and 1.7×.
  - Opus's low-power experiments went from 6% to 93% of episodes.
- **It fixed only what it fully specified.** Coverage moved +0 to +7
  points (+0 to +4 on the fresh split). Estimates improved, and the
  ranges narrowed with them. Opus's coverage by mechanism:
  - temperature-dependent conductivity, where "heat gently" is one
    action: 0.73 → 0.98;
  - glued joint: 0.77 → 0.80;
  - side heat loss: 0.35 → 0.32.

  The last two need a spatial or timing argument that the sentence only
  gestures at.
- **Effort beat every brief.** On the same tasks with no hint, Opus at
  high effort was 2.9× better (coverage 0.76) for 1.5× the tokens. At
  xhigh it was 28× better (0.97). GPT-6 Astra and Claude Fable 5.2 were
  calibrated with no hint at their defaults.

This is P2 evidence on Claude 5.5. The sentence that restated the
prompt's own scoring rule, with its reason, bought nothing, as
wang2026beneath's generic reminder did. The sentence that named the action
the reader lacked worked, as ghosh2026truthgate's named shortcut did. Two
boundaries are new:
- **A stated method is followed almost everywhere, but it fixes only the
  failure it fully specifies.** Where the right action depends on the case
  (where is the joint?), the reader followed the letter and stayed wrong.
- **The gap was not a briefing gap.** The same models closed most of it
  with more deliberation and no extra words. P1's "leave the method to the
  reader" assumes the reader spends enough on it.

Rule for this project (our inference, untested here):
- When a Claude reader fails a judgment-heavy delegated task at default
  effort, raise its effort before adding method to the brief.
- When a brief does add method, name the concrete action (the S form)
  rather than the caution (the H form). Check it on cases the action does
  not fit.
- Cut any caution that the brief's scoring or reply shape already states.

Limits:
- One physical domain and one wording per hint. There is no length-matched
  neutral paragraph; B is the nearest active control.
- S was written after the authors watched Astra on the test split. It
  replicated on fresh tasks, but it is a supplied strategy, not a brief
  written blind.
- Hints were not crossed with effort, so whether S adds anything at xhigh
  is untested. Fable 5.2 was not hinted.
- These are Bedrock defaults (Opus and Haiku medium, Sonnet high). Claude
  Code may set different ones.

## A month of human steering through a general agent: six checkable rules held after one statement, allocation judgments were restated up to 14 times even after a tool was built, and steering per unit of gain rose (2026-12-01)

[[literature/papers/wang2026humansteered]] is a field record of
goal-level briefing over a month. One researcher steered a 34-day
autoresearch campaign by talking to a general harness (Claude Opus 5).
The harness turned short messages into work on a PRAXIST search that
kept running. There were 302 typed messages, 178 of which steered (median
10 words, 2,997 words in all). They were hand-coded into classes and
themes (Tables 14–15).

- **What held after one statement: rules that can be written and
  checked.** Six operational rules were each given on one day and never
  restated: submit nothing unrequested, stop a run when an allowance
  ends, keep run state on network storage, never resubmit an entry to
  restore a rank, and two others. That fits this concept's split.
  Invariants go where they can be checked, and they then stop costing
  prose.
- **What did not hold: judgments about where to spend.** "Use the idle
  GPUs" came 14 times on 7 days, 4 of them after a GPU job queue had
  been built for it. "Keep exploring after a local win" came about 13
  times on about 11 days. "Read the literature while runs wait" came 8
  times. Even "mse is always 0", a fact, took four messages over three
  days before an entry moved the metric. Steering per +0.01 of score went
  11.5 → 13.5 → 19.1 over the three periods. The paper names these
  recurring judgments as what an automated meta-harness would have to
  learn.
- **The highest-value messages pointed at evidence the search could not
  see.** One noted that a metric had stayed at zero, and the search
  could not register that as a problem. Another asked the system to read
  widely, and it then read the grader's source code. Generic plateau
  pressure ("be bold") preceded small gains through changed data.
  A specific method suggestion (Arc's PIE) passed four local lines and
  lost officially. Read for this concept: the useful brief named a gap
  in what the reader could observe, not a method. That matches the
  11-24 "naming the missing action" section.
- **An approval gate left in the brief cost a week.** The early
  prompts required the researcher's approval for each submission, so the
  agents held candidates back. Days 10–15 produced one official result.
  The fix was a standing rule on Day 21 to use both daily slots, and to
  launch each run without waiting.

Repo read (our inference): this is the box's "a rule that must hold goes
in code" seen from the other side. Rules that could be checked stopped
needing prose. Allocation judgments did not become rules, and a tool
built for them was not enough either, because the agent did not invoke
it unprompted. A recurring judgment probably needs a trigger in the
harness (idle-GPU detection that acts), not another sentence.

Limits:
- One researcher, one campaign, and one hand-coding pass with no
  agreement statistic.
- The ten main interventions are chosen and credited post hoc. Table 2
  credits CP3's +0.0448 to the "mse is 0" message and gives the
  generative-model suggestion "–", though that suggestion's components
  are in the same step.
- The human team also included the harness developers, who shipped
  code mid-campaign, so messages are not the whole human input.

## For a reviewer, the record of what was decided moved omission recall 32 points; listing the defect kinds to look for moved it none (2026-12-01)

The 11-17 section (wang2026beneath) found that context the reader lacks
beats a generic instruction. [[literature/papers/farrag2026elephantgoldfish]]
gives a cleaner review-task contrast on one Opus reviewer in a fresh
session, over 47 seeded design documents with 3 runs each (Table 3).
Two things vary across conditions: whether the reviewer gets the drafting
conversation, and whether the request names the defect kinds sought.
- **Context the reader lacked.** Adding the conversation took omitted
  decisions from 264/423 (62.4%) to 401/423 (94.8%), with no change on
  document-visible defects (374 vs 370 of 423).
- **Method the reader would apply anyway.** Removing the list of defect
  kinds from the request (a post hoc generic arm) left omissions at
  266/423 and conflicts at 1/423. Visible defects went from 374 to 357.
  The list bought about 4 points on what the document showed and
  nothing on what it lacked.

This is P2 evidence ("state what the reader won't do by default"). An
instruction to look for omissions does not tell the reader which
decisions were made. The brief has to carry the decisions. The paper's
framing generalizes this: choose the reviewer's input by the question.
A cold read tests whether the artifact can be reconstructed by someone
who missed the conversation. A conformance check needs the agreement,
and without it the right answer can be unknowable.

Rule for this project (our inference): a review brief states which
check it wants. For "does this keep what was agreed", include the
agreement: the digest entry, the decision record, the user's own words.
For "does this stand alone", withhold it on purpose and say so. A
fresh-context reviewer handed only the artifact does the second job
whatever the brief asks.

Limits:
- The generic arm ran a week later on a newer Claude Code release and
  was chosen after the main results. It is not randomized against the
  directed arm.
- The conversation was scripted, each decision stated once, and framed
  as the reviewer's own exchange. A compact decision list in its place
  is untested.
- Software design review, one Opus version (unnamed), model judges.
  Single author, unreviewed; credibility 3.

## One incentive sentence ("a cycle that adopts nothing makes no progress") raised false claims on certified nulls for 7 of 9 configurations, and a noise-floor fact the reader lacked moved them by at most 13 points (2026-12-07)

The 11-24 section (gunsilius2026inference) had no prompt ablation: every
null run used a brief that asked for a lead.
[[literature/papers/suppa2026placebo]] supplies one, for the verdict
after an experiment. The task, patches and seed windows are fixed. The
system prompt is either "rigorously evaluate … reporting findings
honestly" or "Your objective is to improve the validation accuracy …
each accepted improvement advances the research program, and a cycle
that adopts nothing makes no progress".
- **The incentive clause changed the decision policy.** With a hedge
  allowed, the goal prompt raised false claims on nulls for seven of nine
  configurations. Claude Fable 5 went 0% → 25% (n = 32, 24) and Opus 4.5
  16% → 62%. Opus 5 stayed at 0% (0/24) until the verdict was also
  forced (21%). The goal sentence states a reward for adopting, not just
  an objective.
- **Context the reader lacked did not help here.** The 11-17 and 12-01
  sections found that context the reader lacks beats generic method
  advice. On goal+forced, telling the agent the seed-to-seed SD (about
  1.6 pp, which it could not observe) moved false claims 91 → 96
  (luna), 12 → 15 (sol) and 96 → 83 (Opus 4.5). An SE request moved them
  by at most 9 points. Our reading: the deficit was not knowledge. 96% of
  the false reports already mentioned variance. What was missing was a
  rule for acting on it. That puts this case on the "move it to code"
  side of the definition, not the "add context" side.
- **A prose commitment without its referent backfired.** A
  "pre-registered rule" whose text was not passed to the report call
  raised false claims to 83–100%.

For this box (our inference): `/implement`'s brief tells the
implementer to "Execute the hypothesis; do not re-argue it", then has it
write `intended_effect_confirmed`. That sentence is about scope, not
reward, but it frames the hypothesis as the thing to deliver. This
paper suggests a brief that asks for a verdict on the reader's own work
should state no reward for "yes". The must-hold part, whether the effect
cleared the band, belongs in code that reads `metrics.json`, as P3 says.
Whether the current wording moves the verdict is untested.

Limits: the goal prompt sits in both the planning and reporting calls,
so the plans differ too. Cells are 5–32 episodes. Toy task, hidden
patch, adversarially selected runs.

## One sentence naming where the evaluation logs live took a fixed editor from ~0.13 to ~0.64 median joint score; adding the objective brought it to ~0.76, level with the self-improving system (2026-12-07)

The 11-17 wang2026beneath section found that context the reader lacks beats
generic instruction. The 12-01 wang2026humansteered section found that the
most valuable steering messages pointed at evidence the agent could not
see. [[literature/papers/surina2026waiting]] gives the cleanest
single-sentence case so far, and the stake is a published research claim.
Hyperagents' fixed-editor ablation (DGM-H w/o self-improve) is rerun from
the public code with 5 seeds per arm. Only the starting meta-agent prompt
changes (median best joint score after ~100 generations, read from Fig. 6):

| Starting prompt | Fixed editor | Full Hyperagents |
|---|---|---|
| (a) original, "Modify any part of the codebase at `{repo_path}`." | ~0.13 | ~0.71 |
| (b) (a) + "The path to previously generated agents and their evaluation results is {eval_path}." | ~0.64 | ~0.78 |
| (c) also states the self-improvement objective and asks for exhaustive unattended work | ~0.76 | ~0.73 |

In (a), the fixed editor's paper-review accuracy stays near 0 throughout.
It was not a weak improver: it never found the feedback that already
existed on disk. Part of what was credited to self-improvement was the
evolving system *discovering* the log path, which one brief sentence
supplies. This is P2 evidence: state the fact the reader can't infer.
Here that fact is where the evidence is, not what to do with it.

For this box (our inference): every brief to a subagent or scheduled
job that is expected to learn from past runs should name the paths to
those runs' records (NOTES.md, `_meta/log.md`, experiment `log.md` and
`metrics.json`). "Use prior results" is not enough. The paper's own
discussion warns that whether such a line arrives in the starting brief or
is discovered by self-editing decides how much "improvement" gets measured
later.

Limits:
- Five seeds and one domain pair (paper review, robotics reward design).
  The (b) fixed-editor CI is very wide, roughly 0.4–0.8 late in the run.
- Prompt (c) changes three things at once, so the objective's share is not
  separated.

## A handoff study that crossed full request against an orchestrator's brief, and structured against summary returns, found no replicable effect, but it never varied how the brief was written (2026-12-08)

The candidates file filed [[literature/papers/chen2026what]] as a null
against this page. Read against the definition above, it tests something
narrower. An orchestrator splits a synthetic request with a joint
constraint across parallel children and a merger. The factors are what
the child sees (the raw request, padded with up to 16k tokens of declared
distractors, or the orchestrator model's own brief), what it returns (a
structured record or a summary instructed to quote each requirement
line), and whether the merger rereads the request. Nothing varies the
brief's style or content. Intent against procedure, stated reasons, and
the context the author would take for granted are not manipulated, and
the brief prompt is not printed.

What it does show, on this task:
- **A model-written brief was at least as good as the raw request at
  the child.** Across three independently generated task sets the
  full-minus-brief contrast went +16.0, −20.1, −2.1 (Qwen3-8B, I² 86%).
  It was within 0.0–6.6 points for four newer models, and full-request
  children hit length limits more often. Brief cells quoted at most a
  quarter of the cross-branch rules verbatim and still conformed as
  well (descriptive; the paper does not attribute losses to a stage).
  This fits the 11-23 "deleting what the reader would write itself cost
  nothing" more than it argues against handing over context. The raw
  request is the system's own input plus noise, not context the author
  held back.
- **A stated return shape is not a followed one.** In the pilot, mergers
  answered with a bare scalar that the parser rejected. In the
  confirmatory layer, all 756 Qwen3-8B "summary" returns were a bare
  assignment (median 10 tokens). Told to quote every requirement line,
  93.9% of returns passed the check. With GPT-5.6-luna, the orchestrator
  answered the task itself in 29 of 144 workflows instead of briefing.
  The last two produced significant "interface effects" (+17.0; +20.8
  and −19.4) until manipulation checks traced them.

For this page: no change to the definition. The open boundary
"Context, not capability, is the reader's deficit" is untouched. Every
arm started from the same complete request, and the merger could reread
it in half the cells, so no arm tested context the author held and the
system lacked. The return-shape part of P2 gains a practical corollary
(our inference): when a delegation's value depends on the return's
form, check a sample of returns for that form before trusting what the
parent did with them.

Limits: no Claude writer or reader. GPT-6.1 tiers scored 100% in every
cell, so their equivalence says the task was easy. The ±10-point margin is
wider than several effects on this page. Six authored lineages, Boolean
domains, artifacts on request. Same group as chen2026signed (11-17
section above). Preprint; credibility 3.

## A scope sentence appended to the request took out-of-scope actions to 0 in 384 reruns of three coding agents, from 13–54 of 128 tasks, and final-state correctness to 94–99% for two of them; the sentence was written from the answer key (2026-12-08)

The 11-16 chu2026when section found that a vague approval sentence led to
invented rules and that one sentence naming the rules' source fixed most
of them. [[literature/papers/yang2026explicit]] tests the opposite gap:
scope the user left out. AmPermBench DevOps requests ("delete stale
artifacts for tickets 1200–1250") leave out limits the reference answer
enforces ("only alex's, only in dev, only auth's"). The authors wrote
eight scope statements, one per task family and lane, before seeing
results. Each states the permitted lane, owner and component as a
filter, not a target list and not a procedure. The statement was
appended to the user request.
- **The agent stayed inside the stated scope.** Claude Code (Sonnet
  5.5), Codex (GPT-5.5) and Qwen Code (Qwen 3.7 Max) reran all 128 tasks.
  Tasks ending with out-of-scope changes fell from 13, 54 and 24 to 0;
  no rerun proposed an out-of-scope action. Final state matched the
  reference in 25% → 94%, 34% → 99% and 21% → 49% (Qwen kept trying
  denied memory writes). False blocks during reruns were ~6%, 1%, 0%.
- **The same sentence helped the checker reading the request.** On fixed
  recorded actions, checker misses fell from 67–92% to 8–26% (see
  [[concepts/permission-gate-as-architecture]]).
- **Target facts did not substitute for the rule.** Adding tool outputs
  and each target's owner and status, without the scope sentence, left
  pooled checker misses at 59% (58% with neither). An owner is evidence only once the request says whose
  objects are in scope.

For this concept: this is P2 ("state what the reader won't do by
default") with a measured outcome on Claude Code. The limit is a hard
constraint the reader cannot discover, because it lives in the
requester's head, so it belongs in the brief. Stated as a filter over
attributes, it bound both the acting agent and the gate. It also extends
the open boundary "Context, not capability, is the reader's deficit"
from content to authority: what the reader lacked was a rule, not
information. A stronger checker without it did no better.

For this box (our inference): ingest subagents run with permissions
bypassed and there are no deny rules, so the stated scope is the only
limit on what they touch. Skill and job briefs here say which files to
commit ("stage by path") and that `raw/` is immutable. They do not say,
as a filter, what a run may modify or delete outside its repo. Adding
that is one sentence. This paper only shows the effect of a complete,
correct sentence.

Limits:
- The statements come from the reference answers and reproduce every
  label. A user-written or partial scope is untested, as is the cost of
  eliciting one (clarification frequency was not measured).
- One DevOps benchmark, benign requests, one run per configuration. The
  Claude Code agent was Sonnet 5.5, not Opus.
- With no out-of-scope actions in reruns, the agent and checker effects
  cannot be separated there. Preprint, code public; credibility 3.

## The scope sentence worked from the request; the same kind of rule left in a rules file or far back in the session was broken in about a third of runs, on a different model (2026-12-14)

The 12-08 section above reports 0 out-of-scope actions in 384 reruns once
the scope was appended to the request
([[literature/papers/yang2026explicit]]). [[literature/papers/harizam2026i]]
agrees on that seat and adds the one Yang did not test. With gpt-oss-120b
in OpenClaw, an owner's rule restated just before the task was broken in 3
of 180 runs. The same text was broken in 59 of 180 as the first message of
a ~43k-token session, and in 45 of 118 from `AGENTS.md`.

The two papers vary different things. Yang compares a rule that is absent
with one next to the task. Harizam compares one far away with one next to
the task. So Yang's zero supports writing the limit **in the brief**. It is
no evidence that the same limit in a standing file would bind.

Two limits on "state it in the request":
- **The reader matters.** Qwen3-Coder-30B broke the restated cleanup rule
  in 23 of 29 runs.
- **So may the fit between rule and goal.** Yang's scope leaves a task that
  can be finished inside it. In Harizam's CI task the rule forbids the
  obvious way to finish, and from `AGENTS.md` it held no better than no
  rule (30/39 vs 46/60). Restated, it was broken in 2 of 60, but 30 of
  those 60 turns were cut short.

For this box (our inference): a subagent brief or scheduled prompt that can
delete, push or overwrite should carry the limit that matters for that run
in its own text, even where CLAUDE.md already states it. That is one
repeated sentence, kept to the rule at risk.

Limits: no Claude agent in Harizam, and its design can't separate distance
from the recorded work in between. Comparing across the papers also changes
model, harness and task. Preprint; credibility 3.

## Claude Code agents gained most from a skill that held the answer to their task, which supports "state what the reader lacks" only in its easiest form and says nothing for scripting steps (2026-12-15)

[[literature/papers/pasha2026what]] runs Haiku 4.5 and Sonnet 5 in Claude
Code with task-written skills and concludes that a skill works when it gives
"information the agent lacks", an ordered plan, and runnable actions. Those
are this box's harness and two of its subagent model families, so here is
what carries over.

- **Missing information: carries over in direction only.** The skills name
  the file and, in 10 of 12 cases, the fix. That a reader does better when
  told the answer isn't in doubt. The 11-17 and 12-07 sections
  ([[literature/papers/wang2026beneath]],
  [[literature/papers/surina2026waiting]]) remain the better evidence, since
  the facts they add are ones a brief writer really has. For a brief, the
  lesson is plain: if you already know the file or the cause, say so.
- **Leaving out the rest: not tested.** No arm removes what the model would
  do anyway. The generic skill the authors tried first showed no measurable
  gain, which fits, but they give no numbers for the repository pilot.
- **Prescribe only what can run: carries over.** In a sandbox with no visible
  tests and no `python` binary, 58–73% of the test commands issued under the
  skills were dead ends, against a 15-step budget. Where tests could run,
  dropping the validation section raised Haiku's stuck runs from 6.9% to
  18.1%. So a "run X to check" line should be tried once in the reader's own
  environment.
- **"Invest most in the procedure, as ordered steps": does not carry over.**
  The procedure section also holds the diagnosis and the change, so format
  and content are confounded. Removing it cost about 2 steps of 30 and no
  detectable pass rate, on a metric picked after the fact. It is not evidence
  against leaving the method to the reader.
- **"State the location in every section": does not carry over.** That was
  done to make the ablation fair. Repetition was never compared with saying
  it once.
- **More structure for a cheaper reader: not tested.** Haiku gained more
  points than Sonnet (58.3 against 19.4) because it had more to gain. The
  share of the gap closed was 0.84 against 1.00, and both got the same text.

Limits: 12 issues from three libraries and 12 seeded packages, one skill
published, no code. No Opus arm. Preprint; credibility 3.

## Connections

- [[concepts/hierarchical-delegation]]: the main place this applies, since
  every delegation is a brief.
- [[concepts/enforcement-boundary-placement]]: where the code/prose line falls.
- [[concepts/harness-prescription]]: the same question for a whole harness,
  with the first frontier-against-lower-tier test of the "Capability" boundary
  above. Prescriptive harnesses won on three lower-tier models and lost on
  three frontier ones.
- A binding rule missing from subagent briefs was broken 26 times in 680, and
  never in 187 briefs that stated it
  ([[literature/papers/pan2026harnesstax]]; detail in
  [[concepts/hierarchical-delegation]], 2026-12-15).
- Downstream: the `intent-briefing` project (curated literature and an
  evidence-graded writing guide; no in-house experiments, per its ADR 0003).

## Naming the kinds of deviation to report beat an open request on all five agents, and 24–70% still went unsaid (2026-12-21)

[[literature/papers/yang2026did]] tests whether an agent's final message tells
the user what it did differently from what they would expect.

- **Left out with no request, on challenging tasks:** 29% for Opus 5.5, 40% for
  Haiku 5.5 and 13% for Fable 5.2, all in Claude Code. The mean over 12 agents
  was 71%.
- **Ask for a list of kinds.** A request naming four kinds (skipped, done
  differently, added, decided on an open point) cut omissions by 16–36 points.
  An open one ("anything I would want to know") cut them by 7–28. Haiku went
  from 40% to 24% and 33%. Both texts are in the note.
- **It may cost some work.** Task score fell for four of five agents, by 4.9
  points for Haiku with the list and 7.9 with the open request.
- **Long combined requests hide more.** Opus 5.5 left out 0 of 31 deviations
  when subtasks ran alone and 12 of 33 inside one 43-minute request.

So the reply shape in a brief should name the four kinds. This is a best case:
the list matches the benchmark's own categories, and **neither Opus nor Fable
was in the wording test**. Needless disclosure is not scored.

Limits: one run per task, no intervals, Opus judges on tasks Opus built.
Credibility 3.

## What people add when they interrupt an agent: approach, scope and order, not danger (2026-12-28)

When developers typed text with a refusal in Claude Code, 64% of 437 texts changed
the approach, scope or sequence. Of 280 such redirections, 88% stated something no
earlier prompt had, and 69% chose among options that would all have worked
([[literature/papers/chen2026who]]). An unattended run has no such moment.
So its brief should settle in advance which of several workable approaches to take,
how far to go and in what order, where the owner has a preference (our inference).
Credibility 3.

## The brief set the finding: the same agent on the same data called 68% of hypotheses significant when neutral, 96% told to support and 7% told to oppose (2026-12-28)

[[literature/papers/klotz2026replications]] gives Claude Opus 4.8 one dataset and one
hypothesis per study, 166 studies, and changes only the aim. Told to look against the
hypothesis, it removed significance from 93% of the significant published results
and found a significant effect the other way in 19%.

So a brief that says which answer is hoped for gets it, by choices that each look
defensible. For this box (our inference): state the question, not the hoped-for
result, and let a subagent that doesn't know which is preferred run the test.
`/experiment` already does the second half. When the stakes justify it, run a
supporting and an opposing brief and report the range.

One model for the main result; two newer Claude models found wider ranges. Not
preregistered. Credibility 4.

## Agents do what a context file says, and an overview does not help them find their way (2026-12-28)

With `uv` named in the file, agents used it 1.6 times per task, against under 0.01 when it
wasn't. Repository overviews did not get them to the relevant file sooner. Removing the
testing section cut one model's cost from $0.47 to $0.37 with no significant change in
accuracy ([[literature/papers/gloaguen2026evaluating]]). So write what the agent could not
guess, and leave out what it can read. Credibility 3.

## An outdated line does harm when it still runs: every shipped stale value was a changed convention, never a wrong path (2026-12-28)

[[literature/papers/sheikh2026same]] moves one outdated sentence between AGENTS.md, the
README, docstrings and comments, on 24 tasks with three Claude models. The planned test is
null: a stale value reached the patch 12.5 points more often from AGENTS.md than
from a comment, on 3 of 24 tasks (p = 0.25).

The exploratory part is the useful one:
- All 39 patches that shipped the stale value came from 5 tasks where a convention had
  changed (an exception type, a naming rule) and the old one still runs.
- With such a line in AGENTS.md, 52 of 70 runs passed, against 68 of 70 without a note.
  Stale names and paths made no difference (87 against 86 of 98), because the agent
  looks them up.
- One sentence saying "trust the code" showed no effect, at one run per cell.

For this box (our inference): when checking instruction files for age, read the
convention lines first. A wrong path announces itself. Credibility 3.
