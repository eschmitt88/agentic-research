---
kind: concept
name: "structured-world-model"
status: experimental
added: "2026-04-24"
source_papers:
  - mitchener2025kosmos
  - chen2026toward
sources:
  - "[[literature/papers/mo2026ramulus]]"
  - "[[literature/papers/fu2026evidencedriven]]"
  - "[[literature/papers/pandit2026premortem]]"
  - "[[literature/papers/zhao2026scienceflow]]"
  - "[[literature/papers/guo2026guiding]]"
  - "[[literature/papers/mitchener2025kosmos]]"
  - "[[literature/papers/chen2026toward]]"
  - "[[literature/papers/jin2026toward]]"
  - "[[literature/papers/xu2026evoarena]]"
  - "[[literature/papers/cao2026agentsk1]]"
  - "[[literature/papers/yu2026recursive]]"
  - "[[literature/papers/badhe2026skill]]"
  - "[[literature/papers/woo2026youra]]"
  - "[[literature/papers/wang2026pear]]"
  - "[[literature/papers/wang2026language]]"
  - "[[literature/papers/xu2026replaylens]]"
  - "[[literature/papers/wang2026between]]"
  - "[[literature/papers/chen2026pro2]]"
used_by: []
related_concepts:
  - "[[concepts/citation-anchoring]]"
  - "[[concepts/hierarchical-delegation]]"
  - "[[concepts/file-as-bus]]"
  - "[[concepts/agent-native-memory]]"
related_experiments: []
tags: [world-model, long-horizon, coordination, shared-state]
---

# structured-world-model

## Definition

A shared, field-indexed state object that multiple sub-agents read
and write to coordinate over long horizons. Not a free-text
scratchpad, not a message log — a schema'd object whose fields
(hypotheses, evidence, provenance, open questions, open experiments)
are named and addressable. Sub-agents query and update fields rather
than exchanging free-form messages.

## Why it matters

Kosmos ([[literature/papers/mitchener2025kosmos]]) reports 12-hour
autonomous runs spanning ~200 agent iterations, ~42,000 lines of
code executed, ~1,500 papers reviewed per run. Coherence at that
horizon is the hardest problem — sub-agents that pass free-text
messages drift, forget, or contradict each other. The paper's
finding is that a structured world model is the mechanism that
keeps the data-analysis agent and the literature-search agent
aligned across this horizon.

The equivalent without a world model would be either passing the
full transcript (context-window death) or compressing the transcript
(information loss). Field-indexed state dodges both: each sub-agent
reads only the fields relevant to its role, and the schema enforces
consistency across rounds.

## Implementation guidance

1. **Define the schema explicitly.** For a research project, at
   minimum:
   ```yaml
   hypotheses: []         # active + rejected + pending
   evidence: []           # {claim, anchor, source}
   open_experiments: []   # slugs, status, expected metric
   open_questions: []
   recent_findings: []    # last N results
   ```
   Extend per-project. The point is that every field is named so
   downstream prompts can reference it precisely.

2. **Sub-agents read field subsets, not the whole model.** The
   coder sees `open_experiments` and relevant `evidence`; the
   literature agent sees `open_questions` and `recent_findings`.
   Scoped reads keep each sub-agent's context manageable.

3. **Every write carries provenance.** An agent that updates
   `evidence:` cites the anchor (see
   [[concepts/citation-anchoring]]). Unsourced writes are defects.

4. **The world model is the NOTES.md tail plus.** In the simplest
   realization, NOTES.md + `_meta/iteration_log.md` +
   frontmatter-indexed experiment READMEs together already form a
   crude world model. A dedicated file (e.g. `_meta/world.yaml`)
   is worth promoting when manual maintenance of the implicit one
   starts failing.

## Open questions

- Kosmos does not publish the schema. Re-deriving a good one from
  the paper's reported behavior is partly inference; the right
  schema likely varies by domain.
- **A published, full-scale schema now exists for the knowledge half
  of the state.** Agents-K1 ([[literature/papers/cao2026agentsk1]])
  publishes what Kosmos withholds: a complete five-category schema
  (meta/factual, textually-mentioned, implicit/abstracted, citation
  relations, knowledge relations) for structured scientific knowledge,
  with per-field provenance ⟨doc, section/page, span⟩ plus a
  calibrated confidence score — guidance #3's "every write carries
  provenance" enacted at 2.46M-paper scale — and its propositions
  (identifier-preserving joins, cross-view reachability) formalize
  *why* one connected, field-addressable graph beats reasoning over
  separate text fragments. Scope caveat: Scholar-KG is a read-mostly
  knowledge substrate, not a mutable coordination object — it attests
  the schema'd-state half of this concept (typed fields,
  addressability, provenance), not the multi-agent read/write
  coordination half.
- AiScientist ([[literature/papers/chen2026toward]]) takes a
  related but distinct stance: the durable state lives as
  *heterogeneous artifacts in a workspace* (paper analyses, code,
  configs, append-only logs) rather than as a single field-indexed
  object. Its File-as-Bus ablation drops PaperBench by 6.41 points
  and MLE-Bench Lite Any Medal% by 31.82 points — strong evidence
  that *durable state continuity* is what matters, with the schema
  vs. workspace question being a design knob within that. See
  [[concepts/file-as-bus]] for the workspace variant.
- Whether the structured-world-model approach is load-bearing at
  shorter horizons (1-2 hours) or only at 12h+ is unknown — could
  be the kind of ablation a downstream project runs.
- **The world model's state may need to be versioned, not just
  field-indexed.** EvoArena ([[literature/papers/xu2026evoarena]]) shows
  that when the *environment itself* evolves (interfaces, rules, code,
  user prefs change across releases), a latest-state world model suffers
  **state collapse** — overwriting a field loses a value still valid for
  an older version and the rationale for the change. Its fix
  (version-aware state tracking via an append-only patch history) suggests
  schema fields here should arguably carry their own change history, not
  just current values — a `hypotheses:` field that records *why* a
  hypothesis was rejected and under what conditions, recoverable later, is
  more robust than one that just deletes rejected entries.
- Status is `experimental` because no current skill materializes
  a world-model file; NOTES.md + log files substitute implicitly.
  Graduate to `active` when a downstream project uses a dedicated
  world-model artifact end to end.
- **A published hypothesis-ledger schema from a production loop
  (2026-10-06).** [[literature/papers/wang2026pear]] (ByteDance search
  AutoResearch) keeps one research state per strategy task:
  context/protocol, hypotheses, intervention space and evidence. App. B.1
  gives the hypotheses half as a schema:
  - each hypothesis has Support/Refute/Neutral counters and
    Score = S − R, with ≥ 2 meaning active, ≤ −2 meaning risky, and
    superseded entries archived rather than deleted;
  - each has a scope and a risk field, plus evidence references in the form
    round:candidate verdict;
  - at most one verdict per round per hypothesis, and at most 3 new
    hypotheses per round;
  - a **strategy-version fingerprint**, so a hypothesis is reused only when
    the version matches.

  The fingerprint is the EvoArena versioning point above, applied to
  hypotheses. The lessons log adds a write rule: "When summaries disagree
  with measured evidence or experimental records, correct the summaries."
  Caveats:
  - the verdicts are LLM-assigned vote counts, not statistics;
  - nothing ablates the ledger;
  - it is single-agent per task, so it attests the schema'd-state half of
    this concept, not multi-agent coordination.

**A second ML-research ablation, this time of the schema'd variant
(2026-10-06).** [[literature/papers/woo2026youra]] (YouRA) keeps research
state in one `verification_state.yaml`. It holds hypotheses, MUST_WORK
gates, evidence pointers, a failed-hypothesis registry and a timestamped
history, and every stage reads and writes it. Replacing it with "a short
in-context state summary at each stage" costs −1.13 Overall on MLR-Bench's
10-task end-to-end subset (30 backbone × task cells, p = 0.002, 22/8/0).
Judges flag numbers that disagree across sections, code that implements a
different experiment from the paper, and selective reporting. That is the
drift this concept predicts. With chen2026toward's workspace ablation, both
ends of the schema-vs-workspace knob now have an ML-research ablation, and
this one carries the history field xu2026evoarena argued for. Limits: one
run per cell and LLM judges only. The drop is also smallest on the strongest
backbone (−0.95 on Sonnet 4.6 against −1.32 on Sonnet 4.5).

## Same name, different object: the predictive "research world model" (2026-10-13)

[[literature/papers/wang2026language]] uses "Research World Model" for an LLM
that predicts the outcome of an experiment before it runs. That is a world
model in the Dreamer/MuZero sense, an action-conditioned predictor. It is not
the schema'd shared state this concept describes, and the paper's own
footnote makes the same distinction against a knowledge-graph usage. Its
bearing here is on what the state should *contain*. The predictor's inputs
are just this concept's `open_experiments` and `evidence` fields, made
complete: environment and reference, the materialized diff, the outcome and
the seed, for every run, *including the ones that did not improve*.
Conditioning on those records was the largest lever measured. It added +0.27
Spearman in-environment, and it beat changing the backbone (13 tried) or
raising reasoning effort (LOW to MAX: +0.04). So if a project keeps a world
state, failed experiments belong in it as first-class records, not only
in an audit log. Caveats: transfer across environments was shown only among
five small autoregressive pretraining setups, and in-environment histories
were not filtered for near-duplicate interventions.

## The iteration log as state: bindings matter, order mostly does not (2026-10-13)

Guidance #4 treats `_meta/iteration_log.md` as part of the implicit world
model. [[literature/papers/xu2026replaylens]] is the first measurement in
this graph of how an agent reads such a log. Strong hosted models read an
(action, score) ledger as key–score bindings (choices match a
historical-mean rule) and ignore record order: moving intact pairs changed
0.000 of GPT-6 Astra's decisions, and at most 0.017 for GPT-5.6. Qwen3-8B
reached 0.154, so order invariance is a model property, not a guarantee.
Misattached scores carry through to the final pick (sealed-test utility
0.618 → 0.359 in a toy planning loop), and three fresh experiments did not
repair them. Our inference for the log: each `Δ<metric>` line keyed by
experiment slug is a derived copy of that experiment's `metrics.json`.
The chain's best should therefore be read from the folder, not the line,
and a final champion should be re-measured rather than taken from its
logged score. Merging or reordering log lines looks low risk.
Renaming or renumbering experiments without carrying their scores is the
risky migration: key-slot reassignment changed 0.77 of decisions. The
designed histories are short (24 records, 4 actions), so long-log behaviour
is untested.

## A round log read by the deciding call: the full log beat last-round-only on 2 of 2 tasks at one run each, and the no-log arm also lost its incumbent (2026-11-24)

The 10-13 section read the iteration log as state that an agent consults
([[literature/papers/xu2026replaylens]]). [[literature/papers/wang2026between]]
(BRED) varies how much of such a log the per-round decision reads. The
log has one entry per round. It holds the decision, every candidate's
metric or failure diagnosis, the round's best and a lesson. The lesson
may state only what was measured, never a cause. Each solution is
recorded by a ≤ 12-word mechanism signature that an LLM writes from the
actual code, not from the proposal. The prompt shows one line per round
plus the last five rounds in full. Best verified result, one run per
setting:

| Decision step reads | ETTh1 MAE ↓ | CIFAR-100 ↑ |
|---|---|---|
| Nothing (and restarts every round) | 0.4299 | 83.71 |
| Last round only | 0.4244 | 84.01 |
| Best solution + full log | 0.4172 | 84.63 |

The bottom rung is the confounded one. "Nothing" also removes building on
the best solution. The cleaner comparison is last round vs full log:
1.7% MAE and 0.62 points. The paper doesn't say whether the last-round
arm's extensions still start from the best solution.

For this concept: it is the first ablation in the graph of how much of a
research loop's own history the deciding step should read, and the
direction favours the whole log. It also enacts two points from earlier
sections without testing them: failures go in as first-class records
([[literature/papers/wang2026language]]), and the final best is
re-measured, not read from its logged score. On DAIC the re-run on fresh
seeds gave 0.6164 against a logged 0.6019. Our inference for guidance #4:
`/iterate` decides from the latest experiment's Diagnostics. That is
closer to the last-round rung than the full one, but this evidence is too
thin to change it.

Limits:
- One run per rung, two tasks, one controller model. The idea generator
  reads the full ledger in every setting.
- No arm isolates which part of the log matters, and the facts-only
  lesson rule is not ablated.
- Histories are at most ten rounds long.

## A bottleneck-indexed state on MLE-bench Lite: building it before the first code moved first solutions from 7 to 31 of 66 medals, and updating it in the loop added 4 at the end (2026-11-24)

[[literature/papers/chen2026pro2]] (Pro²) indexes the state by diagnosed
*problem*, not by hypothesis. Each entry is a performance bottleneck with
its profiling evidence. Under it sit candidate fixes, each with a belief
in [0, 1] and literature or run evidence. The state is built before any
solution code, from probe scripts run on the raw data and from web and
academic search keyed to each bottleneck. It seeds the first solution.
Single-variable tests then raise or lower beliefs. A next-hypothesis
priority of b / (N(P) + 1) penalises repeated attempts on one bottleneck.
Every state version maps one-to-one to a git snapshot, so the state sits
beside the code, not in place of it.

Its ablation is the first in this graph to separate building, grounding
and updating a research state. MLE-bench Lite has 22 tasks; the ablation
runs 24 h, 3 runs, with the same models and wall clock. Medalled
task-runs out of 66:

| Variant | First solution | End of budget |
|---|---|---|
| Codebase state | 7 | 37 |
| State, no grounding | 31 | 51 |
| Static state (grounded, never updated) | 37 | 55 |
| Full (grounded, updated) | 38 | 59 |

For this concept:
- **Supports:** an explicit diagnosis written before the first experiment
  is a large lever on MLE-bench-style tasks. Removing the state costs
  about 33 points at the end of the budget. That is the same size as
  [[literature/papers/chen2026toward]]'s File-as-Bus ablation (−31.82 on
  Lite).
- **Weak support for in-loop revision as the main value.** Updating adds
  4 of 66, about 1.3 tasks per run, with SEs of 1.5–3.0. A grounded static
  plan already reaches 83.3%. On this evidence the state works mainly as
  a front-loaded plan. The loop's spine it is claimed to be shows up as
  the smaller increment.
- **New schema point:** key entries by the bottleneck and nest the
  candidate fixes under it, plus an attempt counter per bottleneck. The
  hypothesis-keyed ledgers above ([[literature/papers/wang2026pear]],
  [[literature/papers/woo2026youra]], [[literature/papers/jin2026toward]])
  have no field that says *which limitation* a hypothesis targets.
  Neither the keying nor the counter is ablated.

Our inference for guidance #4 and `/iterate`: `/iterate` already seeds
from the latest Diagnostics, which is near the static-plan rung. This
paper argues more for a diagnosis written before cycle 0 than for a
persistent state read every cycle. It does not overturn the 11-24 BRED
section's "too thin to change it".

Limits:
- The "Codebase State" arm is not described. Its first-solution rate
  (10.6%) differs from the described Direct Coding Loop (12.1%), so it is
  unknown whether it lost only the state or also profiling, the PI agent
  and the engineering MCTS.
- Matched on wall clock, not on tokens. No arm reports cost, and the
  state arms add a Gemini 3.1 Pro PI that inspects every 10 steps.
- "End of budget" is the best node reached, not necessarily the
  submitted one (see [[concepts/pass-at-k]], same date).
- One benchmark split, one model pair (Gemini 3.1 Pro PI with Gemini 3.5
  Flash implementer), no code, belief-update constants unreported.

## A ledger of predicted against measured effects helped a little; a short history of titles and outcomes helped some choices and hurt others (2026-12-21)

- **Record the prediction, not only the result.** In
  [[literature/papers/guo2026guiding]] a ledger with predictions beat one
  without by 0.0068 bits per byte [0.0018, 0.0118], three runs, on the search
  metric. Discarded edits stay in the ledger. No arm removed only those, so
  this does not show what failed experiments add.
- **History can mislead a judge.** In
  [[literature/papers/pandit2026premortem]] a list of earlier titles and
  outcomes reduced a bias toward later changes for three judges. It lowered
  Opus 5.5 from 0.728 to 0.661 on single changes.
- **A published state with a schema.**
  [[literature/papers/zhao2026scienceflow]] stores a workspace snapshot,
  folded memory, validation evidence and resource records. Removing its
  return-to-an-earlier-state step went from 80.3% to 66.7% on MLE-bench Lite,
  3 of 22 tasks at three seeds. That tests the use of the state, not its
  fields. Workers exchange summaries, so shared reading and writing is still
  untested.

## A trial journal, failures included, indexed as direction cards the agent opens on demand: fewer tokens, a medal gain no test separates from noise (2026-12-22)

EDL keeps every trial and groups them deterministically by algorithmic
direction into cards the agent opens when it chooses. Overview entries fell
71.5% and input tokens 14.7%. Reading on demand beat a preloaded bundle 74.24%
to 69.70% medals on MLE-bench Lite over three runs, p about 0.3 (our test), and
no arm removes the failed trials, so their value is not isolated
([[literature/papers/fu2026evidencedriven]]). Open models only; the strongest baseline is the
authors' own.

## A claim tree that only a program may write carried one open problem to a proof across campaigns; nothing isolates the tree's part in it (2026-12-28)

[[literature/papers/mo2026ramulus]] keeps each line of research as a tree of claims. A
program without a model is its only writer: it checks each report against rules, undoes
failed writes and never edits an established claim. Agents come and go; the tree stays.
It settled a geometry constant open for nearly four decades, in runs of 73 and 137
agent tasks.

- **What crossed between campaigns was small and chosen by hand:** three checked claims
  into the first proof, one into the second.
- **The people did more than set the topic.** The problem statement for the closing
  campaign gave the suspected answer and a suggested approach for each bound. One was
  followed.
- **No ablation.** The single-agent baseline was one attempt per problem. The paper's
  premise, that an agent's judgement degrades over a long session, is cited and not
  tested.

It fits this page's design, a shared state with a checked writer, better than any
earlier source. It doesn't show the design is what worked. Credibility 3.
