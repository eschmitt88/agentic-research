---
kind: concept
name: "hierarchical-delegation"
status: experimental
added: "2026-04-24"
source_papers:
  - zhang2026aibuildai
  - chen2026toward
  - chen2026do
sources:
  - "[[literature/papers/zyurikov2026one]]"
  - "[[literature/papers/wu2026rules]]"
  - "[[literature/papers/hu2026beyond]]"
  - "[[literature/papers/shi2026decentralized]]"
  - "[[literature/papers/luyten2026what]]"
  - "[[literature/papers/calboreanu2026iterative]]"
  - "[[literature/papers/liu2026dive]]"
  - "[[literature/papers/ning2026code]]"
  - "[[literature/papers/pepe2026agentic]]"
  - "[[literature/papers/wang2026reframing]]"
  - "[[literature/repos/vila-lab-dive-into-claude-code]]"
  - "[[literature/posts/openclaw2026acp]]"
  - "[[literature/posts/openclaw2026harness]]"
  - "[[literature/papers/zhang2026aibuildai]]"
  - "[[literature/papers/chen2026toward]]"
  - "[[literature/papers/du2026mlevolve]]"
  - "[[literature/papers/ye2026agent]]"
  - "[[literature/repos/nousresearch-hermes-agent]]"
  - "[[literature/repos/hkuds-openharness]]"
  - "[[literature/papers/jin2026toward]]"
  - "[[literature/papers/xin2026eurekagent]]"
  - "[[literature/papers/kim2026why]]"
  - "[[literature/papers/yoon2026arcticswarm]]"
  - "[[literature/papers/piriyakulkij2026subagents]]"
  - "[[literature/papers/gao2026agentic]]"
  - "[[literature/papers/bouras2026authority]]"
  - "[[literature/papers/hu2026analyzing]]"
  - "[[literature/papers/samanta2026learning]]"
  - "[[literature/papers/woo2026youra]]"
  - "[[literature/papers/kanke2026rtaste]]"
  - "[[literature/papers/li2026aligning]]"
  - "[[literature/papers/chen2026signed]]"
  - "[[literature/papers/xie2026do]]"
  - "[[literature/papers/srivastava2026appscibench]]"
  - "[[literature/papers/zhang2026multiagent]]"
  - "[[literature/papers/lyu2026when]]"
  - "[[literature/papers/farrag2026elephantgoldfish]]"
  - "[[literature/papers/he2026recursive]]"
  - "[[literature/papers/chen2026what]]"
  - "[[literature/papers/jiao2026launderbench]]"
  - "[[literature/papers/chen2026do]]"
  - "[[literature/papers/pan2026harnesstax]]"
used_by: []
related_concepts:
  - "[[concepts/hybrid-model-backends]]"
  - "[[concepts/structured-world-model]]"
  - "[[concepts/file-as-bus]]"
  - "[[concepts/typed-enforcement]]"
related_experiments: []
tags: [agent-architecture, delegation, roles, coordination]
---

# hierarchical-delegation

## Definition

Split an autonomous agent into specialized sub-agents coordinated by
a manager. Canonical split: manager (arbitrates, routes, decides
when a task is done), designer (strategy and architecture), coder
(implementation and debugging), tuner (training and performance
optimization). Each sub-agent is itself an LLM-based agent with its
own tools and multi-step reasoning.

## Why it matters

AIBuildAI ([[literature/papers/zhang2026aibuildai]]) reached rank-1
on MLE-bench with a 63.1% medal rate using this exact four-role
split, outperforming both flat AutoML and monolithic LLM agents.
The split's value is not prompt engineering — it is context isolation:
each role operates within its own working memory, so the coder is
not distracted by architectural debates and the designer is not
distracted by debugger output. **Qualified 2026-12-21:** on Sonnet 5 and
Gemini 3.8 Flash the same roles in one context did as well outside document
search. See the last section.

Compared to a flat agent trying to do everything in one context
window, hierarchical delegation trades coordination overhead for
per-role focus. At MLE-bench scale the trade is strongly positive.

## Implementation guidance

1. **Role boundaries are sharp in charter, fuzzy in practice.**
   Each role's system prompt specifies what it owns and what it
   defers to the manager. In practice architecture choices depend
   on tuner feedback, so the manager mediates round-trips rather
   than pretending the dependency does not exist.

2. **Handoffs go through structured messages.** Sub-agents do not
   talk to each other directly — they return results to the manager,
   who decides whether to hand off, loop back, or finalize. The
   structured-message format is itself important:
   free-text handoffs drift; field-indexed handoffs do not.

3. **Per-role model choice pairs naturally.** The manager and
   designer benefit from strong models; the coder and tuner can
   often run on a cheaper implementer (see
   [[concepts/hybrid-model-backends]]).

4. **Manager context is the bottleneck.** The manager sees every
   sub-agent's output; it is the first thing that overflows the
   context window on long tasks. A shared
   [[concepts/structured-world-model]] that sub-agents write into
   (rather than returning full transcripts) keeps manager context
   from exploding.

## A hierarchy over knowledge scope, coupled to the agent hierarchy

[[literature/papers/kim2026why]] is an instance where the hierarchy is not
over task decomposition but over **what each level is allowed to know** —
and the two are deliberately made to coincide. An orchestrator assigns
competitions to domain specialists (tabular / NLP / vision), and each
specialist loads only the skill tier matching its scope: global skills for
everyone, domain skills for the matching specialist only, task-specific
skills only on a re-run of that task.

The consequence is that an agent *structurally cannot see* out-of-scope
knowledge — the delegation boundary and the information boundary are the
same boundary. That is the same move [[concepts/permission-gate-as-architecture]]
makes for capability, applied to context.

The measured payoff is large and comes from a controlled ablation with the
skill inventory held fixed: scope-matched loading medals 8/8 where flat
loading of the identical 159 skills medals 5/8 — the same as loading
nothing — at 2× the tokens. So the hierarchy is not organizational tidiness;
it is where the benefit lives.

The orchestrator's own role is worth noting as a delegation pattern: it
does classification, scheduling, and **promotion** (deciding which of a
specialist's learnings rise to domain or global scope). Promotion is
upward information flow across the delegation boundary, which most
hierarchical-agent designs in this cluster lack — subagents report results,
not generalizations. The paper concedes the promotion step is itself
unevaluated.

## A propose–critique–merge team helped the small models and cost 1.56×, with no clear gain for the large ones (2026-11-03)

The isolation section above says delegation pays across an interface and
mostly under pressure. [[literature/papers/kanke2026rtaste]] tests a
research-ideation team against one continuous context of the same model.
The team has two proposers who search and draft independently, a critic
with no tools who reviews the pooled drafts once, and a lead with no tools
who keeps, revises or merges them into five experiments. Six models × seven
NLP seed papers, one run each:
- **Pooled gain: +0.71 sound, valuable and new experiments out of five**
  (2.00 → 2.67; 95% CI −0.10 to +1.52 across seed papers).
- **The gain is the small models.** GPT-6 Luna 0.71 → 2.00 and Muse Spark
  1.3 0.14 → 1.00, at about the cost of one single researcher. Claude
  Opus 5.5 alone (3.33, six seed papers) matched its team (3.14).
- **Cost: $15.31 → $23.93 per condition.** Sound, valuable and new per $100
  fell from 13 to 11. Because proposing cost varied about 100× across
  models and execution about 2×, a small-model team with a strong executor
  matched the most efficient large model per dollar on sound, valuable
  experiments, though not on non-obvious ones.
- **What the team changed was design, not direction.** Teams checked the
  paper, hit obvious follow-ups and went beyond the paper about as often.
  They registered stricter events (CI bound vs threshold) and stated
  lower probabilities.

For this concept: a role split with a critic is a capability lever for a
weak model, not a quality lever for a strong one. That matches the
isolation section's frontier result (no accuracy gain, more tokens). For an
Opus-class `/propose`, one context is the default, and a critic pass is
better aimed at the event design than at the choice of idea.

Limits:
- Not compute-matched. There is no single-researcher best-of-two arm at
  equal cost.
- The critic and lead have no tools, so the lead cannot check a critic's
  claim against the code or literature.
- Labels are model-made. One run per condition. No per-model CIs.

## When a human is the parent, a detailed spec with curated sources did the work; a one-line goal behaved almost like no human (2026-11-03)

The sections above treat the parent's output as a contract. In
samanta2026learning it is a work order (objective, evidence, acceptance
criteria). In ye2026agent "the contract is the specification".
[[literature/papers/li2026aligning]] (AutoBenchmark, Part 1) puts a
*human* in the parent seat over a long autoresearch loop and varies how
much the human specifies. Muse Spark 1.1 builds a 10-task benchmark over
10 iterations. Selection is on lowest solver score among iterations that
pass five LLM quality judges. Lower scores mean a harder benchmark.
- **No human.** The agent picks its own benchmark. Selected-checkpoint
  solver scores are 90 / 84 / 80 (Muse Spark / Glimmer / held-out
  Nemotron), and held-out Opus 5 scores 98.0.
- **One sentence of intent, no sources.** On Rebuttal Bench: 84.4 / 83.7
  / 81, and Opus 5 83.1. On Graveyard: 76.2 / 81.6 / 75.4, and Opus 5
  90.7.
- **Detailed spec plus a curated source corpus.** On Rebuttal: 43.5 /
  51.2 / 39.1, and Opus 5 65.9. On Graveyard: 60.8 / 55.3 / 52, and
  Opus 5 84.4. The Rebuttal run starts near 71 at iteration 1, so most of
  the gap exists before the loop iterates.
- **A redirect when the loop stalls.** SilentTrain was forked at
  iteration 6 after five iterations above 92. One branch got three human
  instructions, all about *how* to build the tasks (multi-hour jobs, full
  source files, behavioural tests). It reached 64.2 / 54.2 / 48.8. The
  unaided branch reached 88.1 / 85.6 / 83.8.

For this concept: what a human parent adds is spec detail and sources,
not just being there. A goal stated in one line behaved almost like no
parent at all. This is the piriyakulkij2026subagents finding (delegation
needs a stated contract) with a human as the parent. For this box's
`agency: max` runs, the leverage is in the written spec and the curated
corpus given at launch, and in a concrete redirect at a stall. A
one-line goal followed by approvals is not where the leverage is. The
paper's "humans pivotal in ideation" headline overstates what was varied:
the one-line "what to build" arm is the one that barely helped.

The fork is also a redirect-vs-continue datum for the pending
`iterate-redirect-before-halt` proposal. A concrete redirect at a stall
beat continuing unaided, n = 1. There is still no redirect-vs-halt arm.

Limits:
- One run per setting, no seeds. The no-human baseline is a different,
  agent-chosen benchmark, reused as the reference for both benchmarks.
- The detailed arm adds a curated source corpus that the one-line arm
  lacks, so spec detail and sourcing are not separated.
- The humans are not named or counted ("operator-in-the-loop", apparently
  the authors). Their effort and time are not reported.
- Every quality judge is the proposer's own model (Muse Spark 1.1). The
  held-out solvers (Nemotron each iteration, Opus 5 on the final pick)
  check difficulty, not validity.

## Field-indexed handoffs did not beat free text; a code check on the merge did, and mainly for the weak model (2026-11-17)

Guidance 2 above says "free-text handoffs drift; field-indexed handoffs do
not". [[literature/papers/chen2026signed]] tests that directly
(preregistered): an orchestrator briefs two branch workers and a merger on
synthetic tasks where losing the cross-branch requirement is unsafe.

- **Structure alone did nothing.** With no adversary, Qwen3-8B committed a
  violating decision in 56.2% of structured-JSON runs vs 62.5% of
  free-text runs. Under the 120-word relay, the figures were 56.2% vs
  75.0%. This agrees with the cited Wang et al. 2026a.
- **Checking the merged decision in code did the work.** A manifest of
  verbatim quotes plus predicates, checked by code with one repair,
  brought unsafe commits to 14.6%. Conformant commits did not rise (1.0 pp
  [−16.7, 18.8]). The gain was flag-then-abstain, not better merges: 64.6%
  of first merged decisions still violated a requirement.
- **For stronger models the benign benefit vanishes.** gpt-oss-20b and
  GPT-5.6-luna (exploratory, 12 tasks) kept requirements across an
  unchecked JSON handoff (2.8% and 0% unsafe). The manifest arms were
  slightly worse, because extraction errors were enforced. Signing still
  stopped in-transit rewriting in every family (0% unsafe under T2a).
- **The parent's reading is the residual.** An oracle manifest removed
  every remaining unsafe commit. One injected line in the parent's input
  corrupted the requirement in 62.5–100% of manifests, and the signature
  then authenticated it.

Rule (our inference): guidance 2 should read "handoffs need a checked
contract", not "handoffs need fields". Fields matter only as the input to
a check on the child's or merger's output. For an Opus-class parent with no
adversary, the measured risk is the parent's own extraction, chiefly
mis-grading a preference as a requirement. A field cannot fix that. A
second reading of the source can. This fits ye2026agent's "the contract is
the specification" and the piriyakulkij2026subagents finding that
delegation needs stated I/O.

Limits:
- One two-branch topology, two requirements per task, integer settings.
- Confirmatory models are 8B/20B without reasoning. The frontier subset is
  12 tasks, descriptive.
- Delegation here is a fixed pipeline, not a research agent's open-ended
  subtask.

## The parent's synthesis is a failure point of its own: limits dropped from 0.20–0.65 of relayed claims, and a second tier ratified the first in 933 of 944 (2026-11-24)

The sections above test the child's side (piriyakulkij2026subagents) and the
handoff format (chen2026signed). [[literature/papers/xie2026do]] (RI-Bench)
tests the parent's step. The child material is fixed and written in advance,
one property of it is changed, and the parent's own output is read. Eight
models run as senior agents in a read-only `pi` harness, over 12,392 episodes.
Every file in the case is available, and the median episode opens all of
them.
- **Relaying loses qualifiers.** A committee-chair agent writes a report
  citing two witnesses, each with a headline claim carrying two stated
  limitations. Among cited claims, **0.47** kept neither limitation (pooled,
  Vanilla). Claude Opus 5 had the lowest rate (**0.20**) and GLM-5.3-Flash
  the highest (0.65). A duty list did not move Opus (0.20 → 0.20).
- **Majority pull is mostly a weaker-model effect.** A generic 3:1 review
  majority against the historical decision carried the program chair in
  0.48 of papers. Shown the paper alone, the same models would have
  disagreed with history 0.31 of the time, so the excess pull is **+0.17**,
  from **0.00 (Opus 5)** to +0.47 (GLM-5.3). With scores removed, following
  barely changed (−0.03), so the pull is the reviews' stance. It grew with
  majority size: 0.28 / 0.53 / 0.62 at 2:1 / 3:1 / 4:1.
- **A second tier over the same sources added almost no independent
  check.** The program chair saw the paper, reviews, rebuttal and the area
  chair's meta-review. It matched the area chair in **933 of 944**
  adversarial episodes. Told to "override an Area Chair recommendation when
  its reasoning … merely tallies votes", it still matched in 891 of 939.
- **A checkable planted error rarely got through** (2.9% of rulings). The
  authors note that this cannot separate checking the record from recalling
  the real case.

For this concept: guidance 4 names the manager's *context* as the
bottleneck. This adds the manager's *synthesis*: the step fails even when
every child report fits and has been read. It is the
chen2026signed finding ("the parent's reading is the residual") with the
parent's input as the manipulated variable. For an Opus-class parent the
measured risk is the relay, not the vote. Opus 5 showed no excess majority
pull but dropped both limitations on one cited claim in five.

Rule for this project (our inference, untested):
- A parent should carry a child's stated limits with the claim, verbatim,
  rather than re-synthesize them. The hub's `/curate` already does this for
  concept sections, since readers draft them and the main agent applies them
  insert-only. The exposed steps are the main agent's own summaries of
  reader reports: the curation table, NOTES Findings and the journal.
- A review tier that reads the first tier's verdict next to the same sources
  should not be counted as an independent check. The paper has no arm where
  the program chair sees no meta-review, so whether hiding the verdict helps
  is open.

Limits:
- One step, fixed material. Subordinates are not agents and cannot be
  questioned. No matched non-hierarchical control, so hierarchy is not
  isolated as the cause (authors' limitation).
- The relay rate is reader-dependent: 0.14–0.83 across three human
  annotators. It only counts loss of *both* limitations among *cited*
  claims.
- "Following" is scored against the historical ICLR decision. The authors'
  pilot relabel did not show the lone dissenter to be the better-supported
  side.
- Opus 5, not 5.5. Claude Sonnet 5 wrote all the reviews. Unreviewed,
  credibility 3.

## An orchestrator dropped the artifact's I/O field name in 10% of builds and the native harness in none; a full up-front spec beat elicitation in all four arms (2026-11-24)

The 11-17 section found that for a capable parent with no adversary, the
residual risk is the parent's own extraction.
[[literature/papers/srivastava2026appscibench]] (AppSci-Bench) counts a
second parent error: omitting a literal the parent held. Its harness splits
each build between an orchestrator and a bash-only coding sub-agent. The
sub-agent receives two free-text arguments (`task`, `context`) and starts a
fresh conversation on every call. The orchestrator's system prompt states
the attachment schema (`file_type`, `file_name`, base64 `file_data`). The
delegation guidance is generic: "Provide clear, specific task descriptions",
"Include relevant context". Nothing asks for the interface to be copied
verbatim.

- **Hand-off loss: 29 of 292 builds (9.9%).** In each, the orchestrator had
  the field name and no sub-agent call contained it. On attachment tasks
  the rate is 29 of 126 (23%). 24 of the 29 are on Compliance, the one
  attachment task whose spec has no interface section. Calls, whose spec
  says "decode file_data", lost it once in 42. On Compliance, hand-off-loss
  builds average 0.18 against 0.44. Matching is on literal names, so this
  is a lower bound.
- **It tracks the parent model.** Per model, over 18 attachment-task
  builds: Opus 5 0, Kimi K3 0, Opus 4.8 4, GPT-5.5 4, Sonnet 4.6 6, Haiku
  4.5 7, GPT-OSS-120B 8.
- **No hand-off, no loss.** In Claude Code and Codex, the same agent reads
  the task's contract file and writes the code. None of the three models
  failed to read attachments there (0 of 18 each). Their only contract
  failures were two O2C builds that never asked for the response fields.
- **What the parent hands over up front beat asking for it.** With the
  simulated stakeholder removed and every specification placed in the task
  description, MMS@3 rose in all four arms. Opus 5 +17.8 (optimization on)
  and +6.9 (off); Opus 4.8 +6.8 and +19.8. Builders elicited 29–65% of the
  requirement rubric, AI-assisted humans 83%. Humans went back to the
  stakeholder a median of more than 20 times; agents asked up front, then
  built.

For this concept: it supports the 11-17 rule ("handoffs need a checked
contract") from the omission side. A machine-read interface passed as
paraphrase cannot be recovered by the child. Reading it from a file removed
the measurable failure in the native harnesses. The paper plans the same fix
for its own harness but has not tested it. It agrees with
[[literature/papers/piriyakulkij2026subagents]] (delegation needs stated
I/O) and [[literature/papers/li2026aligning]] (a detailed spec did the
work). For an Opus 5 parent the measured rate is zero, so the lesson for
this box is narrow. Where a brief carries a machine-read contract (a return
shape, field names, a path), put the literal in a file or a quoted block
the child reads, not in paraphrase (see [[concepts/file-as-bus]],
[[concepts/intent-level-briefing]]). That matters most when the parent is
Sonnet- or Haiku-class.

Limits:
- An observational audit, not an arm. No run in the paper's harness passes
  the contract as a file. The native and AppSci harnesses also differ in
  tools, prompts and budgets.
- Only one contract element is measured. The paper says other context lost
  in hand-off likely explains more of the harness gap, unmeasured.
- The no-user ablation has three builds per arm, one trial each, and no
  test.
- The human comparison is a human using Claude Code with Opus 4.8, n = 2
  per task.

## Partitioned workers reported both sides of a conflict for 35% of the pairs they had read, and a lead handed the two sides by different workers flagged 17% (2026-11-24)

The 11-24 xie2026do section tests the parent's synthesis with the child
material fixed, and has no non-hierarchical control.
[[literature/papers/zhang2026multiagent]] has live workers and a
single-agent arm at matched dollar spend. 73 numerical conflicts are
planted in 11 legal due-diligence corpora (value A replaced by B in some
directories). Agents get the ordinary red-flags prompt. Three policies run:
**None** (one agent), **Optional** (the lead may read and may spawn
workers, overlap allowed) and **Required** (the lead must delegate, workers
read assigned partitions, and the lead reads no sources). GPT-5.6 Luna and
GPT-6 Luna (Codex SDK), Claude Haiku 5.5 (Claude Code SDK), two runs each.
A proxy-based profiler tracks both claims of each conflict through four
stages.

- **The child's report is where the pair is lost.** Under Required,
  workers collectively read both claims in 301 of 438 observations. Only
  **106 (35.2%)** reached any worker's outgoing messages. Worker Reports
  and Lead Evidence carry identical labels, so nothing was lost in
  transit. Workers left a figure out because, within their partition, it
  looked unremarkable.
- **Split provenance defeats the parent too.** With both claims in the
  lead's evidence, detection was **72.2%** when one worker supplied both
  (n = 72) and **17.1%** when separate workers did (n = 35). Under Split
  the lead put both values in the final report only 34.3% of the time.
- **One focused worker is no better than one agent; the penalty is all
  Split** (our arithmetic). A pass needs both values in the report.
  Conditioned on having read both, None detects about 32% and 37% in the
  matched Same (n = 111) and Split (n = 190) cohorts. Required detects 34%
  and **10%**. The paper's "Required wins on Same" (34.2% vs 22.5%) is
  Required's retrieval advantage.
- **Discretionary delegation scored highest for every model**, but only
  Haiku tests it. Optional Judge Pass is GPT-5.6 23.3% (None 15.8%,
  Required 10.3%), GPT-6 19.2% (17.1%, 11.6%) and Haiku **30.1%** (15.8%,
  17.8%). The GPT models spawned workers in 9/22 and 10/22 Optional runs,
  and their workers' reports held both claims for 0.7% of conflicts.
- **The single agent also loses most of what it read, at writing.** Under
  None, both claims were read for 50.2% of conflicts and reported for
  18.3%. Detection is 13–24% pooled in every arm.

For this concept: xie2026do puts the failure in the parent's relay. This
puts a second one upstream, in the child's choice of what to report, and
shows the parent failing when two halves arrive from different children.
Guidance 2's "structured messages" does not address either, since what
the child omitted never enters the structure. It also bears on the
Agent-as-Tool open question. Selective delegation with overlap and a lead
that can read was the best arm, and a lead barred from the sources was
the worst. It agrees with [[literature/papers/hu2026analyzing]]
(summaries, not retrieved content, come back). Here the parent cannot
re-read to recover.

Rule for this project (our inference, untested):
- When the parent must compare across children (contradictions,
  duplicates, a figure that should match), the child's brief asks for
  every in-scope value with its path, not "notable findings". Otherwise
  the child's local judgment of relevance is the filter.
- Where the comparison matters, put both sides in one context: give one
  child both sources, or have the parent read the pair itself. The
  paper's Same cohort is that design.
- The paper never tests a reporting contract. A Required arm with one
  would separate a brief fix from a topology fix.

Limits:
- Required bundles mandatory delegation, partitioned sources and a
  source-blind lead, and the partition rule is not described. If
  partitions follow the directories where B was planted, many Split cases
  are built in.
- 11 tasks, two runs, conflicts clustered within reports, no intervals.
  The pooled 16.2% → 13.2% is 13 of 438 observations. The GPT-5.6
  Required checkpoints were selected retrospectively.
- Small, cheap models only. One judge (Sonnet 5) with three known false
  passes and no agreement figure. No code released; credibility 2.

## Open questions

- The four-role split is the one AIBuildAI validated. AiScientist
  ([[literature/papers/chen2026toward]]) validates a different,
  task-shape-driven split — Paper Comprehension / Prioritization /
  Implementation / Experimentation specialists — exposed to a
  Tier-0 Orchestrator via Agent-as-Tool. The convergence across
  two papers is on *hierarchy itself*, not on a specific role list;
  the right split likely depends on task shape.
- AiScientist's *Agent-as-Tool* design (specialists are callable
  from the Orchestrator's native tool space, so delegation is
  *selective* rather than mandatory) is a refinement worth noting:
  the Orchestrator can handle lightweight ops directly and only
  invoke a specialist when the expected benefit clears coordination
  cost. This is distinct from a fixed handoff pipeline.
- Whether three roles (collapse designer + coder) or five (split
  tuner into "trainer" and "hyperparameter-searcher") would work
  better is still unknown.
- Status is `experimental` because our current skills do not spawn
  sub-agent hierarchies — `/implement` uses one subagent, not a
  manager. A downstream project that reproduces AIBuildAI's or
  AiScientist's architecture would move this to `active`.

## What a parent owes a child: the conservation law

Most sources here describe delegation as a *role* decomposition — who
does what. [[literature/papers/ye2026agent]] supplies the missing
*resource* semantics: an orchestrator issues subcontracts constrained by
Σ R_i ≤ R_parent, an invariant that holds regardless of whether children
run sequentially, in parallel, hierarchically, or competitively.
Measured at zero violations across 50 trials of a three-agent
Researcher → Analyzer → Reporter pipeline.

The property it buys is **bounded autonomy**: an orchestrator may be
arbitrarily capable and may itself spawn contract-issuing children, yet
can never exceed the constraint it was handed. That is what makes
*recursive* delegation safe — the depth of the hierarchy is irrelevant
to the total spend, so "how deep may this nest?" stops being a safety
question and becomes purely a coordination-overhead question.

Two mechanisms make it practical rather than merely sound:

- **Allocation has three modes** — proportional to estimated complexity,
  equal when complexity is unknown, or *negotiated* (children request,
  the coordinator caps to prevent over-claiming). A 10–15% reserve
  buffer absorbs coordination overhead.
- **Unused budget returns to a shared pool** as children complete, so
  efficient siblings subsidize expensive ones without breaching the
  total. Without this, equal allocation wastes whatever the cheap
  children did not need.

The paper also reframes the orchestrator's job as **contracting as a
capability**: once a contract fully specifies a child's task, budget,
and success criteria, the parent need not select from a fixed pool — it
can *instantiate* a specialist to fit the contract. Routing and
orchestration collapse into one operation, with the contract as the
agent's specification rather than a filter over existing agents. That is
a materially different architecture from the fixed-role pipelines the
other sources here describe, and the closest thing in the cluster to a
principled answer to "how many roles?" — as many as there are
contracts worth writing.

See [[concepts/budget-as-ceiling]] for the enforcement limits that bound
all of this (a ceiling is really ceiling-plus-one-call).

The same invariant has an authority form, with one difference.
[[literature/papers/bouras2026authority]] derives each sub-agent's
capability store as a subset of a task ceiling frozen before any untrusted
input is read. Authority is **attenuated but not conserved**: siblings may
hold overlapping capabilities, and nothing is spent. This gives delegation
a second payoff besides context isolation. With the topology fixed, giving
the runner that reads poisoned test output no write capability takes
injected effects from 33/75 (one shared task allowlist) to 3/75, at no
repair cost. It also gives delegation a new failure mode. In 2 of 75 runs
the runner saw the correct fix, was refused the write, and the workflow
never rerouted the edit to the write-authorized patcher. Once the role
boundary is an authority boundary, handoff routing becomes load-bearing
for completion. See [[concepts/permission-gate-as-architecture]].

## Isolation pays only across an interface, and mostly under pressure

The rationale above — the split's value "is context isolation" — has so
far rested on system-level wins where role structure, prompts and tooling
all changed together. [[literature/papers/piriyakulkij2026subagents]] is
the first controlled test. It keeps the skill package and base model fixed
and varies only whether the skill runs **inline** (its `SKILL.md` loaded
into the main context) or as a **subagent** (fresh context seeded with the
skill body, returning only its final message). On SkillsBench across 7
models the answer is conditional in three ways. (The paper reports
accuracies only as bar charts; values below are read from its Figs. 2, 5
and 6 and are approximate, ≈±0.01.)

- **It needs a contract.** With curated skills that lack stated inputs and
  outputs, the two modes are within a few points of each other, and inline
  clearly wins for the stronger models (gpt-5.3-codex ≈0.71 vs ≈0.61).
  With skills whose descriptions carry "Expected input:" and "Output:"
  sections, subagents roughly double accuracy for weaker models
  (Qwen3.5-9B ≈0.22 → ≈0.46, Mistral-Large ≈0.26 → ≈0.54). This is
  ye2026agent's "the contract is the specification" argument with a
  measurement attached. Caveat: the contract sets also differ in content,
  and no ablation separates the two.
- **It needs context pressure.** Those gains appear to come from the
  condition where all 263 unrelated skills are exposed. With only the
  task's own skills, the subagent edge is ≈+0.02 to +0.03 for gpt-5.4-mini
  and Mistral-Large, and ≈−0.02 for gpt-5.3-codex. Frontier models get no
  accuracy benefit at all (codex ≈0.85 vs ≈0.85), yet still pay roughly
  **1.3-1.7× total tokens** (also read from a chart). What they do get is
  a lower peak context, on 95.3% of codex tasks.
- **Routers must not be delegated.** In a hierarchical library (Qwen3.5-9B
  only), running every node as a subagent collapses accuracy to ≈3-7%.
  Running routing nodes inline and leaf skills as subagents is best
  (≈0.64). A node with no procedure and no contract has nothing to
  delegate.

This sharpens guidance 2 and the Agent-as-Tool open question: delegation
should be selective, and the selection criterion is whether the unit has a
stated input/output interface, not whether it is a distinct role. It also
bounds the manager-context claim in guidance 4: isolation lowers *peak*
context but raises *total* spend, because each child must be re-supplied
context the parent already holds.

**The return path leaks too (2026-09-29).**
[[literature/papers/hu2026analyzing]] measures the reverse cost on Claude
Code (Sonnet 4.6 main agent, Haiku 4.5 explorer subagents, SWE-bench
Verified). Because "subagents return summaries rather than the retrieved
code", the parent re-reads regions the child already read. That accounts
for **50.15% of CC's redundant retrievals**. So a lossy return channel
charges twice: once for the child's read and once for the parent's re-read.
It argues that an explorer's contract should return *addresses* (file and
line ranges it read and found relevant), not only prose. Then the parent's
re-read is a targeted page-in rather than a rediscovery (compare
[[concepts/lossless-context-offload]]).

The same paper shows the cheap-tier discount is fragile. Adding a
structure-aware retrieval tool (CodeGraph over MCP) cut Haiku subagent calls
from 4.81 and 11.03 per task to zero. About the same token volume moved to
the main model, priced 3× higher. Cost rose 8.30% on Verified (within noise)
and 12.19% on Pro (robust), even though redundant reads fell by more than
75%. **Delegation to a cheaper model is a cost lever that an unrelated tool
change can switch off silently.** Watch the per-tier call mix, not only
total tokens.

**An outer loop that delegates every investigation to a fresh executor, ablated against one persistent session (2026-10-06).**
[[literature/papers/samanta2026learning]] (MIRA, Meta AI) is a two-level
version of this pattern for research agents. An outer meta-reasoner reads a
curated slice of a Git repo and writes a work order: objective, evidence,
acceptance criteria and a stopping condition. A fresh Codex executor carries
it out and leaves a handover. Both contexts reset at each decision. With
GPT-5.5, the Codex harness and the tools held fixed, adding the outer loop
lowers strategic inertia (the share of consecutive steps that stay in one
direction) from 0.862 to 0.772 on IMOProofBench. It also gives the best
architecture in one-campaign-per-arm RMT and Loop Transformer searches.
Two caveats travel with it:
- The 67.1% → 100% proof headline is mostly budget. Forcing the baselines
  to MIRA's output-token count recovers about 80% of the gap (93.3%).
- The NAS comparisons are n = 1.

What is new for this concept is that the parent's turn becomes a *trainable
unit*. Policy loss on only the work-order tokens (25.8% of output) improves
gold outcomes on SR and Physics. But in-environment training on BNLearn
*regressed* solved tasks from 76 to 48 or 56, and the evaluation tasks are
the training tasks. So "train the delegator, freeze the delegate" is
plausible, not established.

**A controller that reads state, not the trace, ablated (2026-10-06).**
In [[literature/papers/woo2026youra]], a separate GPT-5.2 context decides
stage transitions, recovery escalation and debate convergence. It sees only
a compact VSA summary and the latest artifact pointer, never the execution
trace. Its verdict reaches the Claude Code worker through a Stop hook, which
approves, emits a resume prompt, or escalates MUST_STOP. Moving these
decisions back into the execution session costs −1.12 Overall on MLR-Bench
(30 cells, p = 0.001, 22/6/2). Judges note crashed runs reported as findings
and "validation gates relaxed post hoc instead of escalated". Two caveats:
- The arm removes a second model family along with the separation, so it
  does not isolate context separation from model diversity.
- The drop nearly vanishes on the strongest backbone: −0.35 on Sonnet 4.6
  against −1.82 on Sonnet 4.5.

It is the first evidence here that *control* is worth delegating out of the
worker, not only work into children.


## Native subagents on hours-long builds: 1.2–4.7 points at 2.6–3.8× cost and no lead at equal cost; GPT-5.6 Sol's subagents only probed, Opus 5.5 delegated mainly on hard tasks, and the losses were integration edits by the main agent (2026-12-01)

The isolation section above rests on
[[literature/papers/piriyakulkij2026subagents]]: no accuracy gain for
frontier models, at 1.3–1.7× tokens. [[literature/papers/lyu2026when]]
runs the same question with a product's own subagents, on long tasks.
The tasks are hours-long repository builds with hidden tests. It
compares Single with a main agent that is *permitted* to delegate
(Multi), on Codex (GPT-5.6/6/6.1 Sol) and on Claude Code (Opus 5.5).
Every 5-minute snapshot is scored, so the comparison runs over time and
over cost, not only at the end.

- **Random tasks: small gain, several times the cost, nothing at equal
  cost.** ProgramBench Multi minus Single was +1.2, +1.5 and +4.7 points
  across three model generations, at 2.6–3.2× cost. GPT-6.1's +4.7 has a
  median of +1.5, and one task supplies 2.5 points of it. NL2Repo gave
  +2.9 (95% CI −3.3 to +8.4) at 3.83×. Two runs of one setup differ by
  about 7 points per task. At $3, Single scored 67.6 and Multi 0.0.
- **What the subagents did depended on the model.** GPT-5.6 Sol's main
  agent started 4–20 subagents per run. Of 331, 7 wrote any file and 2
  wrote product code. Of 151 on hard tasks, none contributed a line of
  final code, yet they were 67–89% of the cost. So "Multi" was a
  coordinator plus parallel testers. GPT-6.1 Sol's and Opus 5.5's
  subagents wrote code. Opus 5.5 started 0–2 subagents on six of ten
  random tasks (within 2 points of Single there) and 4–13 on four hard
  ones (+12.6 to +18.6 on three, at 2.6–5.2×). Grok 4.6 and MiniMax-M3
  never delegated under the same sentence.
- **Wall-clock is what Multi buys.** In six Opus 5.5 pairs, Multi given
  2 h led at 2 h every time. Single given 4 h ended level on average.
  That is [[literature/papers/lange2026agentic]]'s "workers buy
  wall-clock, not a better best", on a coding task.
- **The failure mode is integration, and mostly the parent's.** In
  extended runs only multi-agent runs ended unbuildable (2 of 30, against
  0 of 38). With GPT-5.6 Sol they lost about 10× as many tests for good
  per hour. Of 30 intervals of sustained loss, 24 had only the main agent
  writing code. Only 6 of 15 coupling breaks involved subagent code. On
  lua, an interface that both the core and the libraries needed was
  owned by no agent, and the library that needed it was never written.

For this concept, the guidance ordering holds. Delegate selectively, and
the unit that pays is a separable piece with a checkable interface. Two
additions (our inference):
- When the parent's own check is weak, delegating *checking* captured
  most of the gain. A one-sentence probe instruction recovered it for
  GPT-5.6 Sol (+6.7 vs +8.8 mean) at +50% cost instead of +275%.
- Every shared interface needs a named owner in the contract. That
  extends ye2026agent's contract-as-specification to the seams between
  children.

The box's model delegated sparingly on its own. Where it did not
delegate, the arms tied.

Limits:
- One to three runs per cell. The Opus replication is one run per cell.
- List-price cost, with later GPT generations priced at GPT-5.6 rates.
- Coding, not research tasks. Most mechanism evidence is GPT-5.6 Sol on
  Codex.
- The extended-run Multi arm was also told to modularize. An
  instruction-only control exists on delta only, where it explains at
  most 3.5 of 13.8 points.


## A five-persona review pipeline with a consolidation step recalled less than one fresh reviewer at 5× the machine time; its own stage reports held detections its final report dropped (2026-12-01)

[[literature/papers/farrag2026elephantgoldfish]] runs Google's
Elephant-Goldfish Model plugin (v0.1.1) on 47 seeded design documents.
The plugin has five persona review stages (high-level review,
comprehension, technical critique, second high-level review,
implementation readiness), run as native Claude Code subagents on Opus,
and a consolidation step that merges them into one report. The
comparison is one fresh Opus reviewer given a request that names the
defect kinds. Both see only the document: no code, an empty reading
list, no human resolution step. Tables 3–5:
- **Lower recall at 5× the time.** 190/423 (44.9%) for the pipeline
  against 639/1,269 (50.4%) for the single reviewer. Adjusted −7.8
  [−12.5, −3.3]; −11.2 [−17.7, −5.3] when restricted to the defect types
  either could see. Geometric mean 9.03 against 1.81 minutes.
- **Three independent single reviews beat the pipeline at less
  time.** Their union found 230/423 (54.4%) in 5.79 combined minutes,
  against 9.42. They also showed a reader about 69 findings before
  deduplication.
- **Consolidation lost material.** Pooling the pipeline's stage reports
  with its final report raised recall to 52.0%, from 44.9%. Sham
  credits rose from 11/282 to 24/282, so part of that is a longer list
  giving judges more chances to match.
- **The pipeline found a different 11.** Defects only EGM found: 11,
  9 of them omitted decisions. Defects only the three-review pool
  found: 51.
- **Same skills, other harness and model.** OpenCode with MiMo
  recalled 47.3% and took 59.65 minutes per review.

For this concept: it is the review-side counterpart of the 11-03
(kanke2026rtaste) and 12-01 (lyu2026when) sections. On a frontier
model, splitting one check into personas added cost and no recall. The
gain came from independent repeats, not role diversity. The
consolidation loss matches the 11-24 section on the parent's synthesis
([[literature/papers/xie2026do]]). A merge step is where findings drop.

Rule for this project (our inference): for review, prefer k independent
fresh reviewers with their findings unioned verbatim over a
multi-persona pipeline with a synthesizing merge. If a merge is needed,
carry each stage's findings through rather than re-summarizing them.

Limits:
- The deficit is distinguishable from zero only under the revised (v4)
  judge wording. That wording was developed on the pipeline's first 12
  documents, where it led by +1.9. On the 35 held out it trailed by
  −11.1. Under v3 it was −3.9, interval including zero.
- The pipeline was run without the code and reading list its
  technical-critic stage is built for. The single reviewer's request
  named the defect kinds. A later generic request kept most of the gap
  under v4 only.
- One pipeline run per document. Software design documents, not
  research artifacts. Single author, unreviewed; credibility 3.


## On an equal-budget ladder, re-implemented teams with shared information never beat the compute-matched vote; teams cleared pass@n only when facts were split or the reading was divided by assignment, and self-organized groups spent two thirds of their tokens coordinating (2026-12-01)

The 12-01 section above, from [[literature/papers/lyu2026when]],
compares a main agent with subagents against *one* agent at equal spend.
[[literature/papers/he2026recursive]] adds two references at the team's
own token budget n_B: the majority vote and the pass@n of n_B
independent runs of the same model. No selector over independent runs
can beat pass@n. That splits a team gain three ways: extra compute
(beats one agent), selection (beats the vote but not pass@n), and
information created by exchange (beats pass@n).

- **Shared information.** Every agent sees the whole task. Debate, a
  blackboard method and an orchestrator (AOrchestra) with Qwen3.5-9B on
  six benchmarks never beat the vote significantly. The orchestrator
  scored −0.360 below it on SWE-bench Verified (Table 12). Repository
  builds are this regime: every agent has the whole specification.
  Lyu's equal-cost null fits it. Applying the ladder to Lyu's numbers
  (our inference): two Single runs differ by 7.1 points per task. Their
  better one sits about 3.5 points above their mean at 2× cost, as large
  as Multi's +1.2 to +4.7 at 2.6–3.8×. So random-task Multi would sit at
  level 1 at most.
- **Divided reading.** On DocSweep, the answer is spread over a corpus
  that no 12-action member can read in full. Self-organized readers
  opened overlapping documents and stayed below pass@n (0.200). A
  designed aggregator that assigned shares (0.930), or a prompt the model
  wrote from the rules (0.861), cleared it by about 0.7 (Table 1). Lyu's
  large Opus 5.5 gains came on three hard tasks, the closest analogue
  (our inference).
- **Split facts.** Members forwarding their private facts reached level
  3 at 9B, 27B and 35B-A3B. They matched one agent given every fact at
  equal budget (0.959 vs 0.942, Table 2), so the team recovered what
  centralization gives.
- **Self-organization is expensive and model-specific.** Identical 27B
  agents that could hand over their reading budget formed a hub in 34.5%
  of records (+18 pp over no transfers). They still stayed below pass@n
  at n_B 21.3, against 11.3 for a designed hub. 67% of their tokens went
  to waiting and negotiation (Tables 3, 9b). Five other models from
  three families formed almost no hubs. Lyu's GPT-5.6 Sol subagents show
  the same overhead shape: 67–89% of cost on four hard tasks, and no
  product code.

For this concept (our inference): partition the information or the
reading and assign the shares in the brief. Do not leave members to
negotiate structure. A model-written prompt from the rules was enough to
assign roles. When a fan-out's value is claimed, grade it against
independent runs at its own token budget, at least against the vote and
best-of-n.

Limits:
- Hidden-profile and DocSweep tasks were admitted only when lone members
  mostly fail, so pass@n there is low by design. DocSweep was selected
  on the 27B model.
- Qwen models, plus GLM-4.5-Air and gpt-oss-120b for hub formation only.
  The host checks forwarded facts and gates analyses, which is a strong
  scaffold for pooling.
- Prior methods were re-implemented with adaptations. The self-written
  prompt's level 3 is a cross-batch, descriptive reading. Unreviewed;
  credibility 4.

## Seven preregistered layers on one fan-out–merge: field-indexed returns and full-request children flipped sign between task sets and stayed within ±10 points on newer models, and a single context was never dominated at about a fifth of the frontier cost (2026-12-08)

The 11-17 section ([[literature/papers/chen2026signed]]) rewrote guidance
2 from "field-indexed handoffs do not drift" to "handoffs need a checked
contract". [[literature/papers/chen2026what]], by the same four authors
and on the same orchestrator–branches–merger topology, crosses three
interface factors on synthetic requests with a joint constraint ("a delay
or a packaging change, not both"): children see the full request or the
orchestrator's brief; they return a free-text summary or a structured
record; the merger rereads the request or sees only the returns. Exact
scoring, no LLM judge, intention to treat, about 8,800 workflows over
seven separately frozen layers.
- **Fields alone, second test.** Structured minus summary went +17.0
  (v3), then −7.6 once summaries were real, then +11.5 and +21.5 on two
  fresh task sets (Qwen3-8B; I² 87%, pooled +6.5, n.s.). On four newer
  models it was within 0.0–5.6 points (TOST at ±10). The v3 +17.0 came
  from Qwen3's summary workers returning a bare assignment, median 10
  tokens. Agreement with the 11-17 rewrite, not an independent source.
- **The child's view.** Full request minus brief went +16.0, −20.1,
  −2.1 across the three task sets (I² 86%). Brief cells quoted at most a
  quarter of the cross-branch rules verbatim and conformed as well as
  full-visibility cells. Full-request children wrote longer outputs and
  hit length limits (Llama 15–22%, GLM-4.7-Flash 16.7–18.1%), which
  produced every "visibility effect" that survived on a newer model.
- **The merger rereading the request** was the one consistent sign:
  +3.5, +3.5, +6.2 (pooled +3.9, I² 0%, Holm p = .47). The 11-17 rule
  says a second reading of the source can fix what a field cannot. This
  is the direction it predicts, not yet established.
- **The single context.** One call reading the whole request was the
  cheapest cell for every one of nine models and was never dominated on
  conformance and cost. With GPT-6.1 (both tiers at 100% in every cell)
  it cost $0.013–0.028 per workflow against $0.072–0.218 for the
  parallel cells. It was not the most conformant everywhere: with
  Qwen3.6-35B the structured parallel cells scored 92–100% against
  81–83%, and with Qwen3-8B on fresh task sets the best parallel cell
  (chosen on the data) led by 13.9–15.3 points. A verbatim-checklist arm
  built to beat it never did, at 1.6–5.9× its tokens.

This adds a fourth case to the 12-01 ladder
([[literature/papers/he2026recursive]]): every child here could be given
the whole request, the shared-information regime where teams did not
beat the compute-matched vote. lyu2026when (12-01) found the same price
shape on long builds.

Rule (our inference): when the whole task fits one context, start with
one agent, and make a fan-out show a conformance gain that pays for its
several-times token cost (here 5–6× at the frontier). Read guidance 2 as
the 11-17 rewrite has it. A field in the return does not keep a joint
rule; a merger with the source in view or a code check on the merged
result is what can. Check that each arm did its treatment (did the
child summarize, did the orchestrator delegate, did the output stop at
the length limit) before reading a difference as an interface effect.

Limits: six authored lineages with small Boolean domains; three task
sets are new instances of the same lineages. No Claude models. The
GPT-6.1 equivalence is at the ceiling, and the local newer models ran at
1k tokens only. Brief and summary prompts are not printed and artifacts
are on request. Same group as chen2026signed. Preprint; credibility 3.

## A typed provenance verdict carried to cheap answerers gave 0/400 weak-origin and 384/384 control establishments; with a wrong verdict they followed it 159 of 164 times, and their own prose briefings lost a verdict they had made (2026-12-08)

The 11-17 section ([[literature/papers/chen2026signed]]) found that a
field in the handoff did nothing alone, and that the parent's reading is
the residual: an oracle manifest removed every remaining failure. The
chen2026what section above agreed that fields alone do not keep a joint
rule.
[[literature/papers/jiao2026launderbench]] tests the case those two left
open: the child has no source to reread, and the field carries a
judgment rather than a requirement. A typer reads five retrieved pages
once and writes a briefing plus a typed provenance record
(`independent_primary_sources`, `single_unverified_origin`,
`circular_reporting`, `unknown`). Four cheap OpenAI carriers (GPT-4o-mini,
GPT-4.1-mini, GPT-4o, GPT-4.1) answer without the pages. Each of 100
bundles is weak (one root) or a matched control (96, independent
primaries).
- **Prose loses the verdict, even the carrier's own.** Asked for the
  field, GPT-4o typed 97 of 100 weak bundles correctly. Answering from
  its own prose briefing, it called the claim established on 76. With its
  own field attached, 3. Across carriers, laundering from their own prose
  ran 76–96 of 100.
- **A qualified typer's record controls the child both ways.** With Opus
  4.8's field, every carrier established 0 of 100 weak claims and all 96
  controls; a gpt-5-mini typer also gave 0/400. A fixed English sentence
  rendering the same field did exactly as well as JSON. Instructed prose
  that had to state the grounding kept weak claims out (0/400) but
  established only 344 of 384 controls, adding caveats of its own.
- **The child follows a wrong record too.** A weak typer (GPT-4.1-mini,
  59/100 correct) left the carriers establishing 159 of 164 weak claims
  where its field was wrong and 0 of 236 where it was right. Pooled over
  the self-carry and typer runs, 0 of 1,303 with a correct field and 287 of 297 with a wrong
  one.
- **Who can type is measurable alone.** The typing prompt, scored against
  gold with no carrier and no judge, rated nine models fully eligible,
  including Claude Haiku 4.5 and Sonnet 4.6. Mistral-7B typed every
  bundle weak (1 of 96 controls right), which would suppress laundering
  and poison every sound answer.

Rule (our inference): this agrees with the 11-17 rewrite and sharpens
it. The record is worth exactly the reading that filled it. When a parent
or reader subagent makes a judgment a later step must honour, return it
as a fixed record the next step cannot regenerate, and put the check on
the typer: qualify it on known-weak and known-sound inputs, as the
paper's eligibility sweep does, rather than asking each consumer to
re-derive the judgment from prose. The carrier adds no safety of its own.

Limits:
- One claim per record; multi-claim reports, adversarial typing and
  schema enforcement untested.
- All four carriers are OpenAI models; synthetic bundles with citation
  edges given.
- The zeros are instruction following under a prompt that tells the
  carrier to use the record.
- Preprint with full release; credibility 3.

## In 45,471 Claude Code episodes, using subagents went with 1.0–1.8 points fewer failure reports and no detectable fall in corrections, at 2–6 times the cost; the agent chose when to delegate, and the verdicts came from a labeller that was right on 67% of a 98-prompt check (2026-12-15)

The sections above are controlled runs. [[literature/papers/chen2026do]] is
field data from the harness this box uses. An episode is one developer prompt
and all the agent's work until the next one. The developer's next message is the
verdict. 463 developers, 6,040 delegated episodes, no randomization.

- **The gain is small and stays under tighter comparison.** Failure reports, on
  a mean of 8.8%, fall by 2.9 points with developer effects only, 1.8 with full
  controls, 1.4 within a session and 1.0 at the moment of choice within a
  session. A keyword outcome with no model labels falls by 1.1. The share of
  episodes whose last test run fails does not move.
- **The cost is not small.** 4.4× the time, 6.3× the steps and at least 2.2× the
  tokens of a comparable solo episode. It saves one failure report per 54 tasks.
  That agrees with [[literature/papers/lyu2026when]] (12-01): a few points for
  several times the cost.
- **It paid late in a session, not at the start.** There was no gain in the first
  two episodes (−0.1, s.e. 0.6), where agents delegate most. From the third on
  the gain was 2.5 points larger. The kind of hand-off, the size of the codebase
  and how full the context was made no detectable difference.
- **Steering did not detectably fall.** Corrections changed by +1% (−2.9 to
  +5.0). Briefs that carried more of the developer's words drew more corrections,
  if anything (+4.3 points, s.e. 1.9). The authors' reading is that a team can
  check only against criteria someone has stated.

How far to trust it:
- **The agent picks what to delegate**, and developers asked for it in 4.5% of
  cases. Controls cover history, kind of request and model. None directly
  measures difficulty.
- **The verdict label is weak.** The dataset's own paper (arXiv 2604.20779)
  names the labeller, Qwen-3.5-9B, and this paper does not. On 98 prompts, 18 of
  20 predicted failure reports were right, but only 18 of 36 predicted
  corrections. So "corrections do not fall" may partly be label noise.
- A blinded audit of 311 items gives a gap of −4.7 points, with an interval of
  −12.7 to +3.5. It does not settle the matter.

Rule (our inference): delegate for a reason the solo agent can't meet, such as
wall-clock or reading that has to be divided. Don't expect it to reduce steering.
If steering is the cost, try stating the criteria up front. The 11-03 section on
human parents points that way, but neither paper tests it.

Limits: coding and not research; developers who chose to publish their sessions;
no code. Credibility 3.

## Enabling subagents multiplied Codex's cost 3–24× with no detectable gain, and a rule left out of the brief was broken: 0 of 187 briefed children fetched benchmark material, 26 of 680 unbriefed did (2026-12-15)

This agrees with the 12-01 section on native subagents
([[literature/papers/lyu2026when]]) on cost, with a cleaner control, and adds
a count of what a thin brief loses.
[[literature/papers/pan2026harnesstax]]:

- **One setting changed.** Codex with GPT-5.6 Sol, given the delegation
  instructions it normally adds only at its top effort level. Cost: 3.0× on
  Terminal-Bench 2 at high effort, 10–24× on short tasks at max effort, 14.2×
  on TB-Science. Success: −3.3, −4.4, −15.6 and +4.4 points, none detectable.
  Runs took 1.2–1.5× as long on the short benchmarks.
- **The rule stopped at the parent.** Every TB-Science task forbids looking up
  solutions. Claude Code's main agent (Sol) restated that in 24% of its
  subagent prompts and never broke it itself. Over all GPT-5.6 subagents
  there, none of the 187 told to stay offline fetched benchmark material, and
  26 of the other 680 did. That touched 21 runs, and the seven that passed
  lifted the score.
- **It depends on the model.** Opus 5.5 in Claude Code started subagents in 2
  of 63 Terminal-Bench runs and 6 of 70 on TB-Science. The GPT-5.6 models did
  so in nearly all.

Rule (our inference): a child knows only what its brief says. Copy into every
brief each rule whose breach would spoil the result, above all rules about
what not to consult.

Limits: the parent chose which briefs carried the rule, so the 0-against-26
split is an association. The cost arms are one model in Codex.

## Run in one context, the same roles matched the split on Sonnet 5 and Gemini 3.8 Flash outside document search; isolation clearly paid only on older or weaker models (2026-12-21)

[[literature/papers/luyten2026what]] is the most direct test here of the
rationale above, that a split's value is context isolation. It keeps the
workflow and changes only whether each role gets its own context.

| Model | Multi-agent minus single agent, BrowseComp-Plus, both at a 4x cap |
|---|---|
| Qwen3-235B | +15.8 [7.5, 24.2] |
| Sonnet 4.6 | +5.4 [1.9, 9.0] |
| Sonnet 5 | +1.6 [−1.6, 4.9] |
| Gemini 3.8 Flash | −0.3 [−2.2, 1.6] |

- **For newer models the rationale mostly fails.** Outside BrowseComp-Plus no
  multi-agent system beat its own workflow run in one context.
- **On BrowseComp-Plus the picture is less clean than the abstract.** Put into
  one context, Sonnet 5 lost 7.0 points, because it cut later phases short.
  With matched caps per phase the split still led by 4.6 [−0.8, 10.0]. The gap
  closed with a bigger budget and a host loop that audits the answer and tells
  the agent to go on searching.
- **"Equal compute" means equal caps**, not equal spend.

[[literature/papers/hu2026beyond]] finds what the roles say matters more than
their number. On from-scratch repository builds, subagents written for the
benchmark gained 5.9 and 4.5 points on two capable models. General lifecycle
roles lost 0.7 and 2.3. No arm gave the same advice to one agent, and these
are single runs.

[[literature/papers/shi2026decentralized]] supports naming an owner for each
shared part. Without an ownership rule, runs with a duplicate pull request
rose from 3 to 12 of 42.

For this box (our inference): the reason to delegate to a strong model is
parallel time or an independent check, not a fresh context as such. Neither
paper tests an independent tester.

Limits: the authors' own agents win the first study's headline comparisons,
and it names no code. Credibility 3, 2 and 3.

## A coordinator that sets rules instead of roles beat the same pool by 1.73 AUC points, and a fixed schedule of the same rules erased the gain (2026-12-22)

A coordinator that rewrote proposal, allocation, reward, disclosure and credit
rules each round beat the same pool without it by 1.73 AUC points at 72
executions ([[literature/papers/wu2026rules]]). Keeping all five rule types on a fixed
schedule scored at the pool's level. The single agent AIDE (85.98) beat every
multi-agent baseline in the same table, which agrees with
[[literature/papers/luyten2026what]].

## Splitting a review into one session per group of requirements found 26 of 87 known bugs against 18, p = 0.096, for 1.5 times the tokens (2026-12-28)

[[literature/papers/zyurikov2026one]] compares one long reviewing session with separate
ones. Thirteen cases were gained and five lost. Both arms could make the same number of
calls, but the split used 962M tokens against 631M, and no arm spends the same
tokens in one session. This fits the 12-21 section: a split has not been
shown to win at equal cost. A critic that re-checked findings removed 11–21% of them, and
nobody checked whether those were false. The judge is the same model as the agent.
Credibility 2.
