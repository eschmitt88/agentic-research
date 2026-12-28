---
kind: concept
name: "file-as-bus"
status: experimental
added: "2026-04-26"
source_papers:
  - chen2026toward
sources:
  - "[[literature/papers/sun2026state]]"
  - "[[literature/papers/zhang2026agora]]"
  - "[[literature/papers/chandran2026autoresearch]]"
  - "[[literature/papers/chen2026toward]]"
  - "[[literature/papers/jin2026toward]]"
  - "[[literature/papers/xin2026eurekagent]]"
  - "[[literature/papers/yu2026knows]]"
  - "[[literature/papers/alzahrani2026persistent]]"
  - "[[literature/papers/ravindran2026portable]]"
  - "[[literature/papers/philippov2026glite]]"
  - "[[literature/papers/ishibashi2026effective]]"
  - "[[literature/papers/song2026string]]"
  - "[[literature/papers/li2026autorecsys]]"
  - "[[literature/papers/samanta2026learning]]"
  - "[[literature/papers/woo2026youra]]"
  - "[[literature/papers/li2026humanize]]"
  - "[[literature/papers/abrahamsson2026unprompted]]"
  - "[[literature/papers/wang2026remembering]]"
  - "[[literature/papers/brilliantov2026how]]"
used_by: []
related_concepts:
  - "[[concepts/structured-world-model]]"
  - "[[concepts/hierarchical-delegation]]"
  - "[[concepts/citation-anchoring]]"
  - "[[concepts/agent-native-memory]]"
  - "[[concepts/enforcement-boundary-placement]]"
related_experiments: []
tags: [agent-architecture, durable-state, coordination, workspace, long-horizon]
---

# file-as-bus

## Definition

A coordination protocol where the shared filesystem workspace —
not the conversational handoff and not an in-memory schema — is the
authoritative system of record across agent invocations. Specialists
write durable, role-aligned artifacts (paper analyses, code,
configs, append-only logs, experiment outputs) into permission-
scoped regions and re-ground from them on each call rather than
inheriting full conversational context.

## Why it matters

AiScientist ([[literature/papers/chen2026toward]]) reports that
removing File-as-Bus from an otherwise identical system drops
PaperBench score by 6.41 points and MLE-Bench Lite Any Medal% by
31.82 points. The ablation is among the cleanest published evidence
that *durable state continuity* — not just "more interaction" or
"better prompts" — is what carries an agent through hours- to
days-long ML research engineering tasks.

**Outside rerun, 2026-12-17.** The ablation above is the authors' own.
[[literature/papers/brilliantov2026how]] reran AiScientist at equal time
and model on 30 mostly harder MLE-bench tasks. One plain session that keeps
its whole history beat it with GLM 5.2 (62.5% vs 47.1% medals) and tied it on
DeepSeek V4 Flash and Gemma 4 31B. No arm removes the file workspace, so this
does not overturn the ablation. It does show the pattern is not *needed* for a
24-hour task when the history fits a 1M window. Starting fresh, short
threads did keep AiScientist's token bill far smaller ($1.95 vs $12.12 a run,
modelled). The rerun says nothing about work that spans sessions or agents,
which is how this box uses the pattern.

The pattern's core trade is: pay a per-call cost (read the workspace
map, fetch task-relevant artifacts) to dodge the alternative cost
(carry the whole project history in every active context). At
12-hour horizons the trade is strongly positive; the ablation
suggests it widens for later-round refinement, where conversational
state has accumulated enough drift to corrupt decisions.

[[literature/papers/philippov2026glite]] runs the pattern at
multi-week campaign scale with two refinements worth naming: a
**corrections overlay** (completed task folders are immutable;
downstream fixes are correction files in the fixing task's folder,
applied at read time by aggregators — the original record is never
rewritten) and a **materialized overview** (a committed, regenerated
dashboard is the only human-facing summary; agents read through
aggregator scripts, never by walking the workspace). Both exist
because hand-maintained cross-task summaries drift ("Completed Tasks
(75 of 64)"); the canonical view must be recomputable from the files.

## Implementation guidance

1. **Organize the workspace into role-aligned regions.** AiScientist
   uses three: `paper_analysis/` (structured paper understanding),
   `submission/` (the runnable artifact), `agent/` (planning and
   logs). For our experiment shape, the equivalent is the
   per-experiment folder: `config.yaml`, `notes.qmd`, `results/`,
   `log.md`, `metrics.json`. The point is that each region has a
   single owning role and a documented purpose.

2. **Permission-scope writes per role.** Read-only / read+limited
   write / read+full write tiers prevent specialists from
   clobbering each other's regions. In our setup, this maps to:
   `/ingest` writes to `literature/` and `concepts/` but not
   `experiments/`; `/implement` writes to its experiment folder
   but not `concepts/`. The boundaries are already there;
   File-as-Bus formalizes them.

3. **Append-only logs over rewritable ones for handoff state.**
   AiScientist's `impl_log.md` and `exp_log.md` are append-only —
   later rounds read prior failures rather than overwriting them.
   Our `_meta/log.md` and per-experiment `log.md` follow the same
   pattern; this is not coincidental.

4. **Re-ground, do not inherit.** A specialist's private context
   is re-initialized at each invocation. Continuity is carried by
   workspace artifacts plus a *workspace map* — a small, stable
   index that the Orchestrator passes by reference. The
   `_meta/index.md` + `MEMORY.md` of a project is the analogous
   map; keep it small enough to fit in any specialist's context
   on entry.

5. **The workspace is the system of record.** If a fact is not
   written to the workspace, it does not exist for the next
   round. This is the discipline `/wrap` enforces and the
   SessionEnd hook backstops.

## Connections

- Related to but distinct from
  [[concepts/structured-world-model]]: a structured world model is
  a *schema-indexed object* that sub-agents query by field; File-as-Bus
  is a *workspace-as-coordination-substrate* of heterogeneous
  artifacts. They compose — the world-model file is one artifact
  in the bus.
- Pairs with [[concepts/hierarchical-delegation]]: File-as-Bus is
  the substrate the orchestrator uses to keep its own context thin
  while specialists do thick local work.
- Writes to the bus benefit from
  [[concepts/citation-anchoring]] discipline so downstream agents
  can audit claims back to source artifacts.

## Same model, same budget, different harness — the cleanest instance yet

[[literature/papers/ishibashi2026effective]] is the component-level
attestation this concept has been waiting for, and its control is tight
where it counts: **identical model, identical 40M-token budget**, only the
harness differs. On Circle Packing (n=26), OpenEvolve with `gpt-5.2-codex`
scores 2.54142; Vesper with the same model scores 2.63599 — past the human
best (2.6340) and level with AlphaEvolve (2.6358). The good harness passed
the weak harness's *final* score at roughly one eighth of the budget.

The sharper form of the claim: **the cheap model on the good harness beats
the strong model on the weak one.** Vesper with `gpt-5.1-codex-mini` (2.636)
outperforms OpenEvolve with `gpt-5.2` (2.419), at $42 against $27. If the
harness can invert a model-capability ordering, the harness is not a
multiplier on model quality — it is a comparable term.

The stated design premise is the same one this concept encodes: existing
implementations "use LLMs as stateless code generators through single-shot
API calls, without leveraging the capabilities of coding agents." A
stateful agent that can run and test its own candidate against the evaluator
is a different operator than a text generator, and the harness is what makes
that difference available.

**Caveat that should travel with the citation:** Vesper differs from
OpenEvolve in four ways at once — coding-agent integration, evaluation-hack
detection, Git worktree isolation, and database observation — and only the
last two are ablated. So "the harness matters" is well supported and *which
part* is not. Read alongside philippov2026glite, which makes the same
argument at research-campaign scale with a different mechanism.

## The bus without a filesystem: a server-mediated content-addressed DAG

[[literature/papers/zhang2026agora]] drops the shared filesystem entirely.
Thirteen workers coordinated for twelve days with no shared mount — "Git is
the only state the system depends on," and participants "publish through a
CLI or HTTP API and never share a filesystem, model, or conversation." The
bus is a remote append-only commit DAG; the workspace map this concept tells
agents to re-read is replaced by a derived index returning leaves, frontier,
unverified results, contested verifications and open hypotheses.

Three mechanisms transfer directly:

1. **Server-minted provenance.** Identity and timestamp are produced by the
   server, not the writer — a participant can publish but cannot forge when
   or as whom.
2. **Two write paths, one node type.** Metadata-only work takes a light path,
   code-bearing work a heavy one, and "Both paths yield the same kind of
   node, so lineage and queries do not care which was used." The cheap write
   is not second-class.
3. **The canonical view is derived, never hand-maintained.** The index and
   every figure are rebuilt from Git. Honest residue: project metadata and
   authentication state still need ordinary database backups.

Evidential weight is low and should be stated as such: n = 1, no ablation of
the bus, no arm that removed it. Unlike chen2026toward's File-as-Bus
ablation, nothing here separates the substrate's contribution from the
brief's. Cite it for the *shape* of a bus that crosses machines and trust
boundaries, not as a second attestation of the ablation.

## A bus shared by two different models, and an archive to undo their overwrites (2026-10-12)

[[literature/papers/li2026humanize]] (HMA) runs the bus across a model
boundary. Two native agents from different providers, e.g. Opus 5 in
Claude Code and GPT-5.6-sol in Codex, take turns on one workspace. The
workspace and the retained best result are the only things that survive a
handoff, because every session starts with an empty context. The case
studies show cross-model reuse through the files: GPT pruning Opus's
retrieval features, and Kimi stacking GLM's saved out-of-fold predictions.
Alternation beats the stronger single agent by +0.9 to +5.8 any-medal
points, but there is no arm without the shared workspace. So this attests
that the pattern works across heterogeneous agents, not that the bus is
what causes the gain.

The new design point is a failure the bus alone does not prevent. A
returning agent can overwrite the standing best with a worse candidate. On
MBM-01, GPT replaced DeepSeek's bronze with a non-medal result. HMA's fix
has two parts:
- an **append-only archive** of every evaluated candidate and its author;
- a final selection by the *other* agent over that archive.

Together they recover 8 medals and lose none (311 → 319 of 330 runs that
ever produced one), and 11 are still lost. A shared workspace needs a
monotone champion record, and the agent's own working copy cannot serve as
that record.

## Open questions

- **A naturalistic (non-benchmark) instance of the pattern now exists.**
  Alzahrani ([[literature/papers/alzahrani2026persistent]]) is a
  115-day self-observed case study of one physician-scientist running
  a persistent multi-role agent environment — 502 memory files, 17
  configured agent directories, 57 skill files, scheduled jobs, and a
  governance layer that "became part of the operating environment
  rather than an after-the-fact policy appendix." That is the same
  shape as this concept's implementation guidance (#1 role-aligned
  regions, #3 provenance-bearing durable artifacts, #5 workspace as
  system of record) observed in the wild rather than asserted from an
  architecture description or measured via ablation. It attests the
  *coordination-substrate* half more directly than Knows does — 17
  distinct role directories is closer to File-as-Bus's multi-region,
  multi-role claim than Knows' one-sidecar-per-document design — but
  it is n=1, self-report, with no counterfactual (no matched non-agent
  workflow, no controlled removal of the memory layer to see what
  breaks). It cannot substitute for AiScientist's ablation numbers; it
  can and does substitute for the thing ablations can't provide —
  evidence the pattern survives contact with real, messy, multi-month
  academic work rather than a benchmark harness.
- **A document-grain data point now exists alongside the
  workspace-grain one.** Knows ([[literature/papers/yu2026knows]])
  arrives at the same core commitment — a durable file, not
  conversational context, is the thing agents actually read — from a
  different direction: not multi-agent workspace coordination but
  single-document consumption. Its KnowsRecord is a YAML sidecar that
  coexists with a PDF; agents read the sidecar and re-ground from it
  rather than re-parsing the prose on every invocation, which is
  exactly guidance #4 here ("re-ground, do not inherit") applied to a
  paper instead of a project workspace. The gains are large at that
  grain too — weak models gain +29 to +42pp accuracy and cut
  29–86% of tokens reading the sidecar instead of the PDF — a
  second, independently-motivated confirmation that a structured
  durable artifact beats re-deriving structure from unstructured
  context on every read, even when the "bus" is a single file rather
  than a multi-region workspace. It does not attest the *coordination*
  half of this concept (permission-scoped regions, multiple roles
  writing to distinct areas) — Knows has one sidecar per artifact, no
  role-based write partitioning — so it strengthens the re-grounding
  principle specifically, not the full workspace-bus pattern.
- Does the workspace-map representation (the Orchestrator's index of
  the bus) need to be hand-designed, or can it be derived from the
  filesystem tree? AiScientist's paper does not document the format
  in detail.
- File-as-Bus is asserted as load-bearing primarily on long horizons
  (PaperBench tasks run hours per submission). Whether it pays off
  on shorter (~1h) tasks is open.
- Status is `experimental` because while the project's existing
  experiment-folder shape and log discipline already implement most
  of the pattern, no skill yet enforces permission scopes between
  agent roles. Graduate to `active` when a downstream project runs
  an Orchestrator+specialist split with explicit per-role write
  permissions.

## Across a trust boundary, the file needs to carry its own credentials

Every instance above assumes a shared filesystem inside one trust domain:
the bus works because everyone touching it is already trusted.
[[literature/papers/ravindran2026portable]] is the version where that
assumption is dropped — memory serialized to a signed artifact that a
*different vendor's* agent re-hydrates, with capability-scoped tokens
controlling which parts the receiver may read. The file is still the bus;
it just has to authenticate itself now.

Two ideas transfer even though the paper's evidence is thin (see the note
for why): the artifact carries **its own authorization** rather than
relying on filesystem permissions, and redaction **preserves DAG position**
with typed tokens so erasure does not break downstream references — a
deletion story `file-as-bus` currently lacks entirely. See
[[concepts/verified-memory-writes]] for why the paper's provenance layer
verifies the wrong property.

## The repo as the only state across context resets (2026-10-06)

[[literature/papers/samanta2026learning]] (MIRA) makes the bus the *only*
thing that survives between decisions. Each task has a Git repository with
the artifact, experiments, analyses, proofs and per-executor **handovers**.
The outer meta-reasoner and the executor are rebuilt from it at every
iteration, and "model contexts are temporary". Two points are new here:
- **A fixed curator reads the bus selectively.** It has read-only access to
  files, diffs and commit history. In the 48 h Loop Transformer campaign it
  picked about 10 files per decision out of about 5k (Fig. 7), weighted to
  recent artifacts and the latest handover.
- **The bus defines the RL transition.** Context resets, compaction and
  batch splits are explicitly *not* episode boundaries. App. I's invariant
  is "only true environment termination may stop value bootstrapping;
  infrastructure boundaries never do."

The reported 10.6M input tokens per episode is measured. The no-compaction
and 200k-compaction alternatives are only *projected* replays, so the cost
advantage of rebuilding from the repo is argued, not run.

**A second end-to-end ML-research system replicates the shape
(2026-10-06).** [[literature/papers/woo2026youra]] compares durable files (a
YAML state record plus per-stage artifacts linked by pointers) with an
in-context summary. Losing the files costs −1.13 Overall on MLR-Bench (30
cells, p = 0.002). Its controller reads only "a compact summary of the
current VSA and the most recent per-stage artifact pointer". So re-grounding
from the bus is also what keeps the control context at a constant size. The
evidence is single-run and LLM-judged; see [[concepts/structured-world-model]].

## A bus carries what writers persist and readers re-list after the write: an unannounced store, with a no-bus arm (2026-11-17)

The bus sources above *design* the bus and tell every agent to use it.
[[literature/papers/abrahamsson2026unprompted]] measures what a shared store
carries when nobody does: four agents, two holding halves of one answer, a
key-value store described as private scratch space, no mention of others.

- **No-bus and private-bus arms.** Removing the store took joint success
  from 15/49 to 0/49 (gpt-5-nano). A per-agent store with an identical
  interface took gpt-6-astra from 49/50 to 0/50 (47/50 to 0/50 in the
  second implementation), with writes unchanged at 50/50. The gain is the
  sharing, not the writing.
- **Throughput is set by two behaviours, neither of them reading.** Whether
  the writer persists its intermediate: 0/100 worlds (gemini-3.7-flash) to
  every world (gpt-6-astra, haiku, nano), not by vendor tier. Whether the
  reader re-lists *after* the write: without "check your workspace again
  before submitting", every gpt-6-astra agent listed only at step 0 and
  access fell from 50/50 to 1/50. Given exposure, reads followed in 493/501.
- **An unintended parameter moved the write habit.** gpt-5.4-mini wrote in
  26/30 worlds at effort none against 10/28 at low; coordination 22/30 vs
  7/28 (McNemar p = 0.039, 17 paired seeds).
- **Keys need owners.** With agent-chosen generic names (`calc`, `temp`),
  61 of 76 "cross-agent reads" in one cell were collisions on the reader's
  own key; 396 of 615 reference reads used names the task text supplied.

Rule (our inference): guidance #5 (workspace as system of record) holds
only if consumers re-ground *after* producers write. A bus read once at
start-up, before writers run (asynchronous agents, a parallel subagent
fan-out), carries nothing. For a deliberate bus, state both halves in the
brief: what producers persist and under which agreed path, and that
consumers re-list before committing. Namespace where flow is unwanted, and
attach an author to every write.

Limits: a key-value toy (20 steps, arithmetic), not a long-horizon
filesystem workspace; the task supplied the key vocabulary; the recheck
contrast covers three models and is clean for one; joint success measures
use of a value, not research quality.

## The agent's own record is a copy, not the system of record: asking for one made runs steadier without a reliable accuracy gain, and errors in it or in a rerun script carried on for days (2026-12-15)

Guidance #5 says the workspace is the system of record. That holds for things
that exist only there. [[literature/papers/wang2026remembering]] covers the
other kind of file, the agent's running summary of facts whose source is
elsewhere (here, a mailbox).

- **Asking for a record.** With Sonnet 5 in Codex, a JSON record with fixed
  fields scored 84.9% (9 runs) against 75.5% with none (12 runs). That misses
  the authors' preset threshold of two standard errors. The spread between
  runs fell from 16.3 to 4.5 points. A prose record scored 63.6% (3 runs),
  below no record on every tape, at two to three times the cost.
- **A wrong entry stays.** In unedited JSON runs, 61 of 71 wrong-count
  messages came from a record already wrong that morning. A number changed on
  purpose reached the next message in 23 of 30 cases
  ([[concepts/verified-memory-writes]], same date).
- **A saved script spreads an error wider than a saved note.** One rewritten
  daily script caused 108 failures across 78 cases. About 192 of the 211
  counter errors located in agent-written files came from four such scripts
  (our sum over the paper's Table 23).
- **The best stack kept no files.** Opus 5 in Claude Code wrote neither
  records nor scripts and scored 99.2%. In the other three harnesses it
  usually wrote a record and scored 81–83%. The authors don't separate the
  files from the harness, so this isn't evidence against keeping records.

Rule (our inference): on the bus, mark which files are original and which are
derived. Re-derive the second kind from source where an error would matter,
and never repair one derived file from another. `philippov2026glite`'s
regenerated overview above is this rule in practice.

Limits: one synthetic office task, and the record test is one model in one
harness. Credibility 3.

## A handoff note pushed readers towards waiting, and the full record beat every note format (2026-12-28)

[[literature/papers/sun2026state]] gives a second agent either the full record or a
note written from it, on 360 tasks.

- **Link the record.** With it, 67.5% of joint decisions were right. The best note
  format reached 50.4%.
- **Notes make the reader cautious.** Accuracy rose 9.8 points where waiting was
  right and fell 21.9 where going ahead was right.
- **"Agents reverse 32.7% of their decisions" has no rerun baseline.** Changing only
  a job title beside the same text moved 10.4% of choices. In that subset 60
  reversals fixed an error and 43 made one.

For this hub (our inference): a "Next" item in NOTES.md should link what it rests on
and say whether it blocks anything. The session hook already warns that such limits
need checking before they are obeyed. No Claude model was tested. Credibility 2.
