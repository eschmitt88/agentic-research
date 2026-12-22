---
kind: concept
name: "lossless-context-offload"
status: seedling
added: "2026-08-10"
sources:
  - "[[literature/papers/jia2026mark]]"
  - "[[literature/papers/xu2026selfinduced]]"
  - "[[literature/papers/sokolov2026testing]]"
  - "[[literature/papers/fan2026empirical]]"
  - "[[literature/papers/li2026acm]]"
  - "[[literature/papers/semenov2026beyond]]"
  - "[[literature/papers/hao2026selfgc]]"
  - "[[literature/papers/dang2026addressable]]"
  - "[[literature/papers/xu2026llm]]"
  - "[[literature/papers/mason2026missing]]"
  - "[[literature/papers/cheng2026agenticsts]]"
  - "[[literature/papers/zhu2026lossy]]"
  - "[[literature/papers/badhe2026skill]]"
  - "[[literature/papers/song2026string]]"
  - "[[literature/papers/goyal2026does]]"
  - "[[literature/papers/shen2026what]]"
  - "[[literature/papers/zhang2026correct]]"
  - "[[literature/papers/nguyen2026cliffcompaction]]"
  - "[[literature/papers/lencevicius2026when]]"
  - "[[literature/papers/salle2026benchmarks]]"
  - "[[literature/papers/busch2026ctxagent]]"
  - "[[literature/papers/sheshanarayana2026do]]"
  - "[[literature/papers/liu2026agents]]"
  - "[[literature/papers/chen2026compactbench]]"
  - "[[literature/papers/devoto2026letting]]"
  - "[[literature/papers/pham2026rethinking]]"
  - "[[literature/papers/srivastava2026you]]"
  - "[[literature/papers/wang2026remembering]]"
  - "[[literature/papers/chen2026catch]]"
used_by: []
related_concepts:
  - "[[concepts/context-eviction-policy]]"
  - "[[concepts/selective-memory-retrieval]]"
  - "[[concepts/agent-native-memory]]"
  - "[[concepts/file-as-bus]]"
related_experiments: []
tags: [memory, context-window, eviction, recall, addressability, runtime-policy, lossless]
---

# lossless-context-offload

## Definition

Eviction from the context window is an *offload*, not a deletion:
every compression step writes the raw evicted span to an external
store under a **stable address** (identifier, pointer, file path), and
the summary left in context carries that address so the agent can
recall the exact original content on demand. Eviction and retrieval
stop being independent policies and become the two halves of one
protocol — compress out / query back — whose invariant is that no
information is destroyed, only demoted.

## Why it matters here

[[concepts/context-eviction-policy]] establishes *what* leaves the
window and when; [[concepts/selective-memory-retrieval]] establishes
*when* to read from the substrate. This concept names the contract
that joins them: the evicted content must remain **addressable**, or
the read-side policy has nothing precise to read. Compaction without
addressable offload is the failure mode chen2026governance and
semenov2026beyond document — unpredictable lossiness, destroyed causal
structure, compression-induced hallucination — because the raw span is
gone by the time the agent discovers the summary dropped what
mattered.

Five independent attestations, five mechanisms, one invariant:

- **ACM** ([[literature/papers/li2026acm]]): `manage_context` assigns
  each summary a unique identifier mapping to the raw messages in
  external storage; `query_memory` recalls by identifier through a
  querier LLM. Explicitly billed as the "lossless" property that
  distinguishes it from ReSum/ACON/Mem1-style summary agents
  (Table 1), and the recall path is exercised in real trajectories
  (Fig. 6: `query_memory` probes interleaved with compression on a
  5-constraint multi-hop question the base model can never finish).
- **Self-GC** ([[literature/papers/hao2026selfgc]]): `fold` moves an
  exact payload to a sidecar and leaves a recovery pointer on the
  control plane; only `prune` is destructive, and it is reserved for
  provably obsolete content.
- **CWL** ([[literature/papers/semenov2026beyond]]): evicts action
  records whose effects are *already persisted in the environment* —
  the environment itself is the addressable store, and the episode
  annotation is the address.
- **ARC** ([[literature/papers/dang2026addressable]]): every tool
  observation hashed into an append-only content-addressed store;
  eviction leaves a `§id` citation the agent dereferences with a
  budgeted `_recall`. The only formal attestation: an (informal)
  theorem that the active view stays ≤ budget while every stored
  observation is exactly reconstructible, plus a lower-bound argument
  that linear external-memory growth is unavoidable for worst-case
  exact recovery. Also the first to price the invariant in serving
  cost: 38.8–73.5% HBM-traffic reduction alongside the accuracy gain,
  so lossless offload is cheaper to *serve*, not just safer.
- **VISTA** ([[literature/papers/xu2026llm]]): `archive(S, ρ)` leaves
  a handle carrying path, level, size, and checksum; recovery is an
  *ordinary file read* of the archive path — no third context tool,
  no retrieval oracle — and archiving is hierarchical (bundles
  re-archived into coarser handles as pressure grows). Its Prop. 1 is
  the invariant's formal floor: under budget pressure, any
  non-recovering method's correctness is information-theoretically
  bounded, regardless of how clever the compression is.

The disagreement between them is the open axis inherited from
context-eviction-policy — who initiates (trained agent vs
deterministic policy vs planner-under-harness) — but all five agree
on the invariant, which is therefore the more settled claim and the
one worth importing first. ARC sharpens the axis by *splitting* the
locus: its write side (compaction) is fully deterministic — no LLM
call — while its read side (recall) is agentic. The two policies the
protocol joins need not sit at the same locus, and ARC's framing
says why: "recovery is a decision that the agent makes," whereas
what-to-show under a hard budget is arithmetic a harness can do.

## Implementation guidance (provisional — seedling)

1. **Pair the tools.** An offload operation without its matching
   recall operation is truncation with extra steps. Ship
   `manage_context`-style and `query_memory`-style operations
   together, or neither.
2. **Addresses live on the control plane.** Self-GC attaches recovery
   pointers to user/harness messages, ACM to summary identifiers —
   never as assistant prose, which later turns will imitate.
3. **Recall is the residual lossiness.** ACM's querier LLM answers a
   query *about* the raw span rather than returning it verbatim;
   errors there are the new information loss. Audit the recall path,
   not just the storage path.
4. For this project: the `raw/` → `literature/` pipeline already
   implements the invariant at curation scale (raw immutable, notes
   addressable by citekey); the in-session analogue would be
   compaction summaries that cite the journal/transcript span they
   replaced.

## The handle resolves to *current* content, not archived content

[[literature/papers/mason2026missing]] adds a property the offload sources
so far have left implicit, and it is the one that makes handles safer than
archives. Its eviction summary — `[Paged out: Read /path/to/file.py (12,450
bytes, 287 lines). Re-read if you need its content.]` — was designed as a
space-saving marker (~200 bytes regardless of the original size) but
functions as a **late-binding retrieval handle**: it stores minimal metadata
and resolves on demand. Because it stores a *path*, not a payload, a file
edited since eviction materializes at its new state when faulted, so **stale
cached content is structurally impossible**. An offload that stores the bytes
has to solve invalidation; an offload that stores an address does not.

Two further observations transfer. The format is self-describing enough to
need no instruction: a fresh model instance resuming a session containing
paged-out content stated unprompted, "Let me re-read the files I need since
some were paged out, then create the task list and start implementing" —
it recognized the handles, inferred the recovery mechanism from the summary
text alone, and chose to fault content in before acting. And the paper's
cooperative side channel gives the *agent-side* half of the same protocol:
phantom tools `memory_release(paths)` (the model voluntarily releases cold
pages — a reference bit supplied rather than inferred) and
`memory_fault(paths)` (the model requests restoration from the proxy's
eviction cache, cheaper than a real Read round-trip). Paired with
[[literature/papers/li2026acm]]'s agent-initiated `manage_context` /
`query_memory`, the design space now has both directions instrumented, which
is the practical argument that the policy locus should be *both* — the
harness informs, the agent directs — rather than either alone.

Scale evidence, on a corpus that happens to be this project's own harness:
1,393,000 simulated evictions at a **0.0254% fault rate** over 8.49 GB of
evicted content, and 37.1% fewer effective input tokens in a controlled
paired run with the task still completing correctly. Lossless offload is not
a research aspiration at this point; a deliberately minimal FIFO policy
achieves it.

## An archive behind a summary tag was reopened after 3.5–19% of compactions, most by the model that compacted hardest and gained most (2026-12-01)

The sections from 2026-10-27 to 2026-11-17 record addresses offered and
rarely used. [[literature/papers/devoto2026letting]] gives the model a
`collapse` call whose originals are archived and retrievable by their
original tag, on document research (OfficeQA Pro v2) and MLE-bench Lite.

- **Reopen rate per compaction call (lower bound):** GPT-6.1 Sol 18.6%,
  Opus 5.5 14.1% (few calls, noisy), Kimi K3 6.9%, DeepSeek V4 Pro 3.5%.
- **It tracks compression.** Median shrink per call was 3.7× for GPT,
  2.1× Kimi, 1.8× DeepSeek, 1.5× Opus. GPT, which compacted hardest and
  reopened most, is also the model with the large accuracy gain (21% →
  56% at 32K on OfficeQA).
- **The task is one where re-observation is costly.** OfficeQA tool calls
  return long documents that stay in context (the surviving suffix is
  ~60% of the prompt), unlike the workspace-backed coding tasks in
  busch2026ctxagent and fan2026empirical.

For this page (our inference): an address gets used when the summary is
aggressive enough to drop things the model later needs. That fits the
counting-bound section: the archive matters in proportion to what the
summary cannot hold. It also suggests the "unused address" results above
partly reflect gentle compaction.

Limits:
- Correlational across four models; the archive was never ablated, so its
  share of GPT's gain is unknown.
- Retrieval counts are a lower bound; no per-task or per-budget split.

## Connections

- **[[concepts/context-eviction-policy]]** — the parent axis; this
  concept is the invariant a good eviction policy maintains.
- **[[concepts/selective-memory-retrieval]]** — the read-side policy
  that addressable offload makes precise: the gate can target an
  identifier instead of a similarity search.
- **[[concepts/agent-native-memory]]** — the substrate the offload
  lands in; provenance discipline there is what keeps addresses
  stable.
- **[[concepts/file-as-bus]]** — same move at inter-agent scope:
  durable addressable artifacts instead of ephemeral message passing.

## Mandatory offload: the same mechanism with the opposite default

This concept moves material to a colder tier while keeping it addressable —
an offload taken when the window is under pressure.
[[literature/papers/cheng2026agenticsts]] runs the same mechanism with the
default inverted: **"any information that survives across decisions must
first be written into a bounded store."** Nothing is offloaded because
nothing was implicitly resident; the store is the only path across a
decision boundary, and the prompt is rebuilt from typed slots each time.

The pair is worth holding together because it isolates what this concept's
real variable is. Both designs are lossless in the sense that matters
(material remains reachable), both are deterministic, and both bound
growth. They differ only on whether **residence is the default and offload
the exception**, or offload is the default and residence must be earned by
an explicit write. mason2026missing's page-fault restore is the reactive
form; this is the pre-emptive form.

For this box, the pre-emptive version is the stricter and more auditable
discipline — but note it comes from a closed-rule game with an enumerable
action space, and the paper never established that it performs better than
accumulation (its win-rate differences are directional, p ≈ 0.37, and the
same-codebase accumulating-context comparison was not run).

## Why addressability is a safety property, not an optimization

[[literature/papers/zhu2026lossy]] gives this concept the argument it has
been making on cost grounds a much harder form, and names it: the
**write-before-query barrier**.

Compression "forces irreversible retention decisions under uncertainty,
requiring a preemptive bet on saliency before the query distribution is
known." The consequence is stated as an impossibility rather than a quality
problem: **any fixed-budget summary admits a worst-case query it cannot
support with traceable evidence.** No better summarizer escapes it, because
the deficiency is in the ordering — the write happens before the query
exists. The paper's example is a "severe peanut allergy" compressed to
"dietary preferences"; the later question "is this snack safe?" is then
unanswerable *with a citable source*, which is a different and worse
failure than answering it wrongly.

That is why keeping offloaded material addressable is not a nice-to-have:
addressability is what makes taking the summary **safe in the first place**.
A lossy compaction with a live pointer back to the source is a bet you can
lose and recover from; the same compaction without the pointer is a bet you
cannot audit.

The measured scale of the problem: summary-centric memory systems on LoCoMo
carry **Unverifiable Omission Rates of 14.7–23.3%** — errors caused by the
evidence being absent rather than misread — rising to ~30% on the
longer-range LongMemEval. So roughly one error in five to one in three is
an omission the summary tier cannot even flag.

TierMem's resolution is the same shape mason2026missing's page fault takes,
one level up: default to the cheap tier, detect insufficiency at query
time, escalate to the immutable raw store, and — the addition — **write the
verified finding back with its provenance links intact**. Across three
replay epochs that moves queries onto the cheap path without losing
accuracy, which is what amortization of an offload looks like when it
works.

## The price of pruning without an address, measured per question

[[literature/papers/shen2026what]] measures what this invariant protects. Its
eviction is a true prune: whole session units are deleted from a capped
LongMemEval-S store (histories ≈102k tokens), no address is left, and a frozen
top-k ranker reads what remains. A *restore counterfactual* reinstates each
question's gold evidence and reruns the same reader; an error the restore fixes
is **irreversible** if any gold unit was evicted and **recoverable** if all of
it survived. Among such errors the irreversible share is 0.67–0.73 for FIFO,
random and redundancy-aware eviction at an 80k budget and ≈1.00 for every
policy at 30k and 8k. The loss is not latent elsewhere: handing the reader the
*entire* retained store recovers only 2% of irreversible cases.

Two consequences. The same FIFO rule that mason2026missing runs at a 0.0254%
fault rate *with* a fault path here loses 16% of answerable questions
irreversibly at 80k and 78% at 8k — different workloads, so not a controlled
comparison, but the rule is the same and what differs is whether the evicted
content stayed addressable. And at matched accuracy the tested policies are
indistinguishable on irreversible loss, which supports treating the invariant,
not the eviction rule, as the thing to import first. The instrument is also a
test for this concept: under a genuinely lossless offload the irreversible bin
is empty by construction, so a non-zero count means the "offload" is deleting.
It needs gold evidence labels, so it audits on benchmarks, not in deployment.

## The first matched test of the address — and it comes back null

Twelve sources argue this invariant from theory, from serving cost, and from
deployment scale. None ran the one ablation that isolates the address: **the
same eviction, with and without recoverability, everything else fixed.**
[[literature/papers/fan2026empirical]] runs it as a designed arm — T1 elides
and discards, T2 elides and stores the original behind a `recall_event(id)`
handle — and finds nothing. "T2 outperforms T1 in 15 settings, underperforms
in 14, and ties in three; the equal-weight mean difference is −0.36
percentage points." The tool is barely touched: of 64 recall-enabled
settings, "36 (56.3%) never call recall_event", and use concentrates in the
weakest model under the tightest budget — a cell that *loses*.

**Read this as a scope condition, not a refutation.** In a coding workspace
the environment is *itself* a lossless addressable store: a file can be
re-read, a command re-run. The harness says so and steers away from its own
tool — the T1 stub reads "Re-read or re-run to get it again."

Revised claim: **an explicit addressable store earns its keep only where the
evicted content is not re-derivable from the environment.** Where the
workspace can regenerate it, the address is redundant machinery. Where it
cannot — a completed experiment's stdout, a web capture, a non-deterministic
log, this project's own immutable `raw/` corpus — the invariant stands
untested by fan2026empirical. Ask the re-derivability question first.

[[literature/papers/nguyen2026cliffcompaction]] builds a production policy
on exactly that scope condition, and adds two things. First, the **address
can be the action itself**. A dropped tool result keeps only its call
signature (tool, path, key arguments, ~150 chars). Recovery means re-issuing
the call, so no store, identifier or recall tool is needed. The agent uses
it: +5.04 re-reads per instance, against +2.35 under summarization. Second,
**a visible gap is a better recall trigger than a plausible summary**.
Summarization is the only strategy that also opens *fewer* new files, which
the authors read as the paraphrase "discourag[ing] it from returning to the
ground-truth source". That is the behavioural counterpart of the
write-before-query barrier below: a lossy summary hides its own omission. It
also answers the open question about addresses outliving their summaries
with a blunt rule: the signatures are discarded along with the rest of the
block two compactions later. Past that, only the workspace and the agent's
own conditioned behaviour carry anything forward, and that still sustained
1M-token KernelBench runs. Limits: truncated thoughts (300 chars) have no
recovery path at all, so the invariant here holds for environment-backed
content only.

## A counting bound, and the archive that beats the summary

[[literature/papers/zhang2026correct]] supplies this concept's argument in
two forms. The bound: exact answers to any of N independently chosen values
over an alphabet of size d require at least `b ≥ N·log₂d` bits (its
Observation 3) — a summary sized below that cannot be lossless for an
unknown future query, whatever its selection rule.

The matching empirical split is the useful half. Under 40 consistent
identifier renamings, a bounded strict memory retains the late-reference
value in only **94/320** instances (78/320 for the label-equivariant repair),
while the dependency-closure **archive resolves all of them** — in the
author's words, "because it can access raw history after the new reference
appears." That is precisely this concept's claim: the archive wins not by
selecting better but by remaining addressable *after* the query that needed
the address is known.

Caveat: four source pairs in that family, synthetic generator, pilot scale.
Directionally supporting, not decisive.

## Re-observability, manipulated directly: a dropped fact costs success only when it cannot be looked up again (2026-10-27)

[[literature/papers/fan2026empirical]]'s null led to this page's scope
condition, that an address only earns its keep where the environment cannot
regenerate the evicted content. That condition was an inference from a coding
workspace. [[literature/papers/lencevicius2026when]] tests it head-on in a
synthetic probe (PersistGym-lite). The episode, model and window are fixed,
and the only thing that varies is whether a lookup action can re-show the
needed fact. With a 24k-token window that has dropped the evidence,
gpt-6-luna succeeds in 200/200 episodes when it can look the fact up (201
lookups in 200 episodes) and in 15/200 when it cannot, against 10% chance.
The penalty gap is +92.5 points (90% CI 89.5–95.5, 200 templates,
pre-registered, Holm across two tests). A replication on claude-haiku-5-5,
registered after the first model's results and outside the confirmatory
family, gives 200/200 against 0/200.

The not-recoverable collapse is expected by construction, and the paper
says so. The informative half is the recoverable arm. When re-observation
is available, one step away and exact, the model uses it and loses nothing in
success. It costs 1.31× the need-phase tokens. Read with fan2026empirical
and [[literature/papers/nguyen2026cliffcompaction]], the contrast is now
measured from both sides: an address is redundant where the environment
re-shows the content, and decisive where it does not.

Caveats:
- The lookup is an ideal address. It re-shows exactly the needed fact at a
  one-step cost, and the agent does not have to notice that something is
  missing first. Partial, costly or noisy re-observation is untested.
- One window size, a K = 10 forced choice, one model per provider, and the
  probe ran below its registered power (T = 200 against the 290 the power
  rule set).

Our inference for this project: `raw/` web captures, completed runs'
stdout and anything else that cannot be re-fetched in the same form are the
not-recoverable cell. A compaction summary in a long chain should point at
them by path rather than paraphrase them.

## A second null for the explicit archive in a workspace-backed task, this time with frontier models (2026-10-27)

[[literature/papers/salle2026benchmarks]] runs the offload as a designed
arm inside OpenCode. It keeps default self-summarization and also
serializes the full pre-compaction history to a JSON file whose path the
summary states. On PaperBench it is near baseline for Opus 4.6 and
GPT-5.4. It *lowers* GPT-5.3-Codex from 0.38 to about 0.24. On
ProgramBench it does not move any model. It is the second matched null
after [[literature/papers/fan2026empirical]], and the authors' reason is
this page's scope condition: the objective is fixed and progress lives on
disk, so "most of what compaction discards can be recovered" by re-reading
the workspace.

The paper does not report whether agents ever opened the archive, so the
null cannot be split into "unused" and "used, no help". Small n: 2 runs
per task × configuration, 3 PaperBench papers, accuracy conditional on a
valid submission.

The same paper names what the archive would have to carry to pay off:
user constraints that exist nowhere but the context. In Claude Code
sessions, process and scope instructions are dropped by the summary about
36% of the time, against about 6% for specs (see
[[concepts/constraint-pinning]]). Our inference: the re-derivability
question should be asked per item type, not per task. Specs and progress
are re-derivable from the workspace. Chat-only instructions are not, and
those are the content an archive, or better a pinned file, is for.

## Recall offered and almost never used, while non-re-observable values the agent had repeated survived every summary (2026-11-02)

[[literature/papers/busch2026ctxagent]] gives the agent a `recall` handle
for every tool result it compacts or curates away, and plants values that
cannot be re-read: the bench writes a file with a random id, the agent
prints it, and the file is deleted before the next turn. Seven models ran
three 101–115-turn sessions each with the tools enabled.

- `recall` was called 3 times by Opus 5.5, 2 by Haiku 5.5 and never by
  the other five models on the mixed sessions. On the hard sessions it
  was called once each by Haiku, Opus and Fable.
- The deleted-file values were still answered correctly in every
  distance × compaction cell of every arm, including Claude Code's own
  summary (301 observations with a cut between) and Opus's hand-offs
  (507).

This is the third time an address goes unused in a workspace-backed task,
after [[literature/papers/fan2026empirical]] (56% of settings never
recalled) and salle2026benchmarks (archive use not reported). The
non-re-observable values are the case this page says an address is for,
and here the summary carried them without it. Our reading, consistent
with [[literature/papers/lencevicius2026when]]: the agent had printed each
value in its own reply, which makes it look like task state to a
summarizer. The value existed in the agent's output, not only in an
observation, so this is not lencevicius's observed-only case.

Limits:
- Recall use is from three sessions per model, and the instrument was at
  ceiling, so "unused" cannot be split into "not needed" and "not
  noticed".
- The planted values are short tokens; long or structured outputs that
  cannot be re-read (a run's stdout) are untested.
- Claude Code's 301 observations rest on 3 compaction events.

## A judge's restore ladder: the exact span recovers about 80%, identities about half that, a re-ask about 28%, and an offered page-in was used 37% of the time (2026-11-17)

The three sections above found addresses unused or redundant where the workspace can
re-show the content. A verifier reading a frozen trace is the opposite case: it cannot
re-run anything. [[literature/papers/sheshanarayana2026do]] hides one block behind a
`BND-` id and then restores it, on the same trace, verifier and prompt. This is the
restore counterfactual of [[literature/papers/shen2026what]] applied to a judge.
- **Fidelity ladder** (RRR, the share of hidden-span failures fixed; Gemini-2.5-Flash and
  GPT-OSS-120B on two benchmarks):
  - re-ask with the same view: 22.5–33.1%;
  - ordered action and tool names without arguments or results: 34.0–53.9%;
  - the exact stored events: 73.6–82.5%.

  Pooled over 7 models and 4 protocols, the exact restore fixed 85.5% (compaction
  79.8%). It spoiled 5.2% of verdicts that had survived.
- **The page-in tool was under-used here too.** A verifier allowed to request one
  boundary did so in 37.4% of hidden-span cases (compaction 24.3%). Its failure rate
  stayed at 18–25%, above the forced judge's 14–17%. This is the fourth "address
  offered, rarely used" result after busch2026ctxagent and fan2026empirical, and the
  first where re-observation is impossible, so non-use cannot be put down to redundancy.
- **More hidden, more failure, mildly.** Hiding 25% → 75% of the block raised failure by
  3–8 points.

Rule (our inference): where a reader must *judge* evicted content (a parent verifying a
child, a session auditing its own pre-compaction work), the address has to resolve to
the raw span. A list of call signatures restores about half; nguyen2026cliffcompaction's
"the address can be the action" holds for an agent that can re-run the call, not for a
judge that cannot. Do not rely on the reader to page in: fetch the span for every claim
that rests on it.

Limits:
- Restore here is an oracle (the native view again), with no token cost reported.
- No native rerun baseline, so part of the "failure" is verdict instability.
- Verifiers are mid-tier, and the markers are synthetic, not compaction summaries.

## Hand the record to the writer, not the reader: a fresh agent with the raw record matched the one that lived it, and a writer forced to read it recovered most of a chain's loss (2026-11-23)

Four sections above find an offered address rarely used: 56% of settings
never recalled in [[literature/papers/fan2026empirical]], three calls in
[[literature/papers/busch2026ctxagent]], a 37% page-in rate in
[[literature/papers/sheshanarayana2026do]]. [[literature/papers/liu2026agents]]
tests the other placement. The raw record is *given* to whoever needs it,
by construction, and is never an option the agent may skip. The record is
screens and actions only, without the agent's reasoning.

- **The record is a full substitute for having lived it.** A fresh agent
  given the raw record of earlier lives scores like the agent that kept
  its whole history: Memory − Record relay is −0.49 [−1.00, −0.01]
  (astra; the fresh agent is better), −0.05 (sol) and +0.30 (terra), the
  last two with intervals spanning zero (10 worst worlds per model).
- **A writer with the record compresses far better at the same size.** A
  300-char note written with every earlier record in view recovers 70% and
  82% of the handoff loss for the two strongest models on their worst
  worlds, 61% for sol across all 56. Its notes state twice as many of a
  world's facts as notes written from the previous note (47% vs 24% for
  sol).
- **Telling the writer what to keep is not a substitute.** Ledger,
  verify-and-record and revise requests did not recover any of it.

The paper's recommendation is this concept's invariant, moved to the
write step: "keep the raw record outside the working context and give it
to whoever writes the next summary: this costs storage, not context."

Rule for this project (our inference): when a pipeline writes a successor
summary (a subagent brief, a hand-off, a wrap entry), make the raw record
an input the writer step always reads, in the skill or hook, rather than
an address the writer may follow. That is the placement the
"offered, rarely used" results leave open, and the one measured here.

Limits:
- The record fits the writer's window (eight short lives). At overflow it
  would not, and the paper has no arm where the writer must page it in.
- Toy worlds with checkable rules; no code or worlds released.
- Record relay was run on 10 outcome-selected worlds for three models only.

## The environment's share, measured across twelve compactors: a restored repository alone carried most of a coding run, and a re-derivable omission still cost actions (2026-11-24)

This page's scope condition says an explicit address pays only where the
environment cannot re-show the evicted content
([[literature/papers/fan2026empirical]],
[[literature/papers/lencevicius2026when]],
[[literature/papers/salle2026benchmarks]]).
[[literature/papers/chen2026compactbench]] measures the environment's share
directly. Its "without H_b" arm resumes from the replayed boundary state
with the task only: no history and no summary. Executor (Claude Opus 4.8)
and action budget are the same as for twelve compactors' 10% summaries.

| | 25% | 50% | 75% |
|---|---|---|---|
| Coding, initial repo, no history | 48.5 | 35.5 | 15.6 |
| Coding, boundary repo, no history | 66.7 | 58.1 | 71.9 |
| Coding, boundary repo + summary (12-model mean) | 64.0 | 72.7 | 86.1 |
| Search (open web keeps no task state), no history | 26.9 | 15.4 | 7.4 |
| Search + summary | 52.9 | 42.6 | 34.6 |

- **Once work is written to the workspace, the workspace is the larger
  carrier.** At the 75% Coding cut, the repository alone gives +56.3
  points over starting fresh, and the summary adds +14.2 on top. At 25%,
  where little has been edited, the summary adds nothing (−2.7). In
  Search, where nothing persists, the summary is the only carrier. It adds
  +26.0 to +27.2 at every cut.
- **Whether the work has been written to the environment predicts
  survival, not the domain.**
  - Coding tasks with a file edit before the cut score 86.9% against 53.0%
    without. This is observational: the share of tasks with an edit also
    rises with the cut (30% → 88%).
  - Prior test runs add nothing once an edit exists (86.5% vs 87.2%).
  - Case G marks the edge. A SWE-bench run had located the helper it
    needed (`dmp_diff_in`) but edited nothing. The four summaries that
    omit the name all fail, spending 4 of 8 actions re-finding it with the
    same grep-and-read the source used. Four of the eight that name it
    succeed.
- **Re-derivable is not free under a budget.** 92.0% of failed Coding
  continuations ran out of actions. Across domains, the executor tried to
  recover information in 95.1% of applicable failures. The environment
  made the omission recoverable, and the step budget made recovering it
  the failure.

This refines the 2026-10-27 advice to ask the re-derivability question per
item type. Ask it per item *state*. Even inside a coding workspace, these
live only in the context:
- a resource that was located but not yet written;
- a rejected candidate;
- an unverified lead;
- a verification plan.

A finished edit lives in the environment.

It also qualifies [[literature/papers/nguyen2026cliffcompaction]]'s "the
address can be the action". Re-issuing the calls works, but it costs
actions that a tight budget may not cover. A path or symbol name kept in
the summary is the cheaper address.

Rule for this project (our inference): before a compaction or a hand-off,
write work in progress to a file, rather than leaving it as a finding in
chat. That covers an edit, an experiment result, a located path. The
PreCompact hook already asks for this. The edit contrast is observational
support, and it comes from code edits, not notes.

Limits:
- The no-history arms cover Search and Coding only, with one executor.
  The summary arm is a 12-model mean at one generic prompt and a 10%
  ratio.
- The edit indicator is observational and confounded with stage. Late
  Coding runs are also nearly done: 41% of successes finish within two
  actions.
- There is no explicit archive or recall arm, so this measures the
  environment as the store, not an addressable offload.

## Open questions

- Identifier stability under long horizons and revision-heavy
  workloads (the lee2026minteval regime): what happens when the store
  itself is compacted or the identifiers outlive their summaries?
- Cost accounting: lossless storage is cheap, but the recall path
  (querier LLM per probe) is metered — is offload+recall actually
  cheaper than keeping content hot once cache effects
  (hao2026selfgc's CommitBenefit) are included?
- Does the invariant hold under adversarial content? An offloaded
  span recalled later re-enters the window without whatever screening
  applied at first ingestion ([[concepts/verified-memory-writes]]).

## A compiled index whose every field carries its source span, dereferenced by the harness on "not found": the fallback fired on 18% of questions, and the residual misses were pages that answered plausibly instead of abstaining (2026-12-05)

[[literature/papers/pham2026rethinking]] (Periplus, CIDR '27) applies
this invariant to a document index rather than a context window. The
compiled page is the summary. The evidence span recorded for every
extracted field is the address. The raw document is the store. The
placement differs from the sections above. Recall is not offered as a
tool the reader may skip. The harness **forces** it whenever the
answerer returns exactly "not found". The fallback re-reads only the
originating chunk, not the whole document.

- **It was used.** The fallback fired on 18% of questions, pooled over
  1,295 questions on screenplays and contracts. Compare the "offered,
  rarely used" results above: 56% of settings that never recalled in
  [[literature/papers/fan2026empirical]], and a 37% page-in rate in
  [[literature/papers/sheshanarayana2026do]]. This supports the
  2026-11-23 rule: make recovery a step the pipeline takes, not an
  option the reader may take.
- **The trigger is an abstention, and abstention misses the plausible
  case.** The reported residual errors are exact values: the page "keeps
  a clause's heading but drops the term within it". There are also
  *why/how* questions, where compression dropped connective detail. Our
  reading: in both cases the page holds something answer-shaped, so the
  model answers and never says "not found", and the address is never
  followed. This is [[literature/papers/nguyen2026cliffcompaction]]'s
  "a visible gap is a better recall trigger than a plausible summary"
  at the index level, and [[literature/papers/zhu2026lossy]]'s
  write-before-query barrier in its specific form. A trigger based on
  answer confidence, or on question type (exact value → always fetch
  the span), is the obvious next arm. It was not run.
- **Addresses exist only for what the schema captured.** Content that
  fit no discovered category has no page and no span, so the fallback
  cannot reach it except by a full rescan. So the address covers only
  what the schema captured (see
  [[concepts/write-time-structure-commitment]]).

Limits: the fallback is not ablated. There is no accuracy figure without
it and no count of how many triggered questions it answered correctly.
The 18% is pooled over both corpora. Single run, one model.

## Real Claude Code compactions kept 6% of exact details; the record beside the summary, plus one sentence telling the agent to search it, recovered 81–94%, and without the sentence a plausible summary left 48–90% of questions unsearched (2026-12-08)

The sections from 2026-10-27 to 2026-11-17 record an address offered and
rarely used: 56% of settings never recalled in
[[literature/papers/fan2026empirical]], three calls in
[[literature/papers/busch2026ctxagent]], a 37% page-in rate in
[[literature/papers/sheshanarayana2026do]]. The 11-23 and 12-05 sections
answered by forcing the read. [[literature/papers/srivastava2026you]]
tests a third placement: the read stays optional, and a standing rule in
the system prompt says when to make it ("Before answering anything about
earlier work in this session, search it. Do not say you cannot find
something until you have searched."). The setting is the cell this page
says an address is for: questions about a session's past (commands,
error lines, numbers from tool output) at 70–72 real Claude Code
compaction points from four engineers at one company.
- **What the summary held.** The summary text contained 2 of 174 exact
  answers. With Claude Code's kept messages and re-attached files, the
  post-compaction context held 6% of exact and 40% of 135 gist answers.
  Survival was 60% for current state and 0% for commands and error
  lines. This is lencevicius2026when's derived-vs-observed split on real
  compactions.
- **The record recovered it.** Same model, same 100 questions per
  family, same judge: summary only 22–35%, summary plus the record behind
  a recall tool and the rule 81–94% (Haiku 5.5, Sonnet 5.5, gpt-6-luna,
  gpt-6.1-sol), plain JSONL plus grep and the rule 77–94%. A Mem0 store
  of extracted facts kept 13–15% of exact details.
- **The sentence decided whether the address was used.** Without it,
  Claude with the transcript path (which Claude Code's summary already
  states) searched on >90% of exact questions, where the summary visibly
  lacks the string, but answered 60–62% of gist questions from the
  summary unopened. Codex's summary names no file; given one, Luna made
  no recall call in 90% of runs. The rule took no-search to 0–18% and
  added 5–8 points where skipping was rare and 22–47 where it was common.
  An agent with no summary at all searched on every gist run without the
  rule.
- **The interface shapes what is found.** The same rule over raw JSONL
  gave Claude 64–69% on gist against 78–82% from per-block rows.

For this page: this is the first positive matched result for the address
in the graph, and it locates the earlier nulls. The address goes unused
when the context holds something answer-shaped
([[literature/papers/nguyen2026cliffcompaction]]'s "a visible gap is a
better recall trigger than a plausible summary", now measured at 48–62%
skipping on gist). An unconditional rule, stated where compaction cannot
remove it, is a cheaper fix than forcing every read. It sits between
"offer" and "force": the pipeline does not fetch, but the reader is told
not to trust the summary about the past.

For this box (our inference, checked 2026-12-08): the PreCompact hook
prints the transcript path and says to read it "if after compaction the
summary looks like it dropped something". That conditional is the trigger
that failed on gist questions here. The paper's form is unconditional and
lives in the system prompt. Whether hook output survives into the
post-compaction context was not checked.

A further use, waiting for a second source: the team's transcripts kept
as one searchable store answered "what did an agent do next after X
failed with Y" for 70–72% of 60 questions with small models, against 0
for any summary and 12–13% for a favourable Mem0 store. The companion
paper on swarms is by the same author.

Limits:
- Recall questions and judged plans, not completed tasks; the
  workspace-backed nulls above measured task success.
- Four engineers at one company, 35 sessions per family sample, single
  runs; exact questions were sampled from the content compaction drops.
- Families differ in question sample (37 of 100 shared) and judge (Astra
  for Claude, Sol for Codex, grading its own answers). Lookup mixes tool
  versions.
- Single author whose company sells the recall backend; the grep control
  reproduces the main result. No code or data. Preprint; credibility 2.

## An unconditional instruction to reread the source halved accuracy when nothing freed the context, and raised it 9 points when the context was compacted daily (Terra in Codex, one run per tape) (2026-12-15)

The 12-08 section above found that one standing sentence, "search it", makes
an agent use the record behind a summary, at little cost.
[[literature/papers/wang2026remembering]] bounds that for work that goes on
for days. Terra was told to rebuild every case from the whole mailbox each
day before acting. Accuracy fell from 42.4% to 22.2% without compaction, and
rose from 75.9% to 84.8% with it (table in
[[concepts/context-eviction-policy]], same date).

The two instructions differ in size. The 12-08 rule fetches one answer for
one question. This one rereads everything, every day, into a context that is
already filling. So the address is worth using when the read is small or the
context has just been cleared. An unconditional rule needs a bounded read
(our inference).

Limits: one model, one harness, one run per tape and arm. The advice also
asked for a log of user requests. Credibility 3.

## A small note written before the question answered 0–26% of pairs, and the raw record searched after it 81–99%; with almost no shared words, plain search of the record fell to 14–21%, no better than a rolling summary (synthetic state questions, one model) (2026-12-15)

[[literature/papers/zhu2026lossy]] argued that a summary written before the
query must lose something. [[literature/papers/chen2026catch]] measures the
loss with exact scoring. Histories of 32K–128K tokens hide two to four events
that decide one action. Each history has a twin that differs in one event, and
both must be answered correctly. 160 pairs per split, GPT-5.6 Terra, one run:

| | Words shared with the question | Almost none shared |
|---|---|---|
| Rolling summary, history discarded | 26.3% | 29.4% |
| Five other early notes | 0–21.3% | 0–13.8% |
| Raw history, question used as the query (word match, BM25, dense) | 93.1–98.8% | 13.8–21.3% |
| Raw history, one query written by the model | 96.9% | **86.3%** |

- **What the first gap means.** It is the price of a contract: choose early,
  keep a small note, drop the history. The sides also differ in size. Both may
  show the answering model 16,384 tokens, but a summary call may write only
  1,024. The authors don't attribute the gap to timing.
- **What it doesn't mean.** It doesn't show that summaries are bad at what
  they were told to keep. No summary was checked against its instruction, and
  none was written after the question or at 16K tokens.
- **Keeping the record is only half of it.** On the hard items, searching with
  the question as given did no better than the rolling summary (intervals
  overlap). The query is covered in [[concepts/selective-memory-retrieval]],
  same date.

This is a second, independent source for the 12-08 section's direction: a note
alone loses what a later question needs, and the record has it. It does not
repeat that section's test. There the summary stayed and the record was added,
and the agent decided whether to search. Here it is one or the other, and the
search is forced.

Rule (our inference): keep the record *and* the summary, and have the agent
write the search query. Don't pass the question through as the only query.

Limits: synthetic updates in real logs, one question per history, one model in
the main tables. With the full history in context, the same model got 318 of
320 right on the easier split, so nothing had to be dropped at these lengths.
AAAI 2027, public code; credibility 4.

## Claude Code's summary kept 78% of key phrases on short staged material, so the 6% above is not a constant; a list of finished work belongs in a file (2026-12-21)

[[literature/papers/sokolov2026testing]] plants evidence and counts which
phrases survive compression, by exact string match.

- **Claude Code's own compaction kept 0.78 of them** over 85 runs on 17 cases,
  against 6% of exact details in the section on real compactions above. The
  material here is short and the planted phrase is its point. Loss depends on
  length and on whether the detail looks important when the summary is
  written.
- **The model was a poor witness to its own loss.** Its account of what was
  dropped was right in 35 of 85 runs. This supports telling it to search the
  record always, not when it notices a gap.

[[literature/papers/xu2026selfinduced]] adds a reason to offload progress as
well as evidence. With finished steps listed in the summary, the list grows
until the next step no longer fits: a scripted agent in the pi harness stalled
after 8 of 20 subgoals. With the list in a file it finished all 20.

Limits: a single-author preprint with released data, and a scripted model;
credibility 3 for both.

## Agents re-ran the call behind 36–41% of swept results, so a stub naming the command is what makes sweeping a cost question (2026-12-22)

In live SWE-bench runs, agents re-issued the tool call behind 36–41% of the
results a sweep removed ([[literature/papers/jia2026mark]]). A stub that names the command to
re-run keeps eviction a matter of cost rather than correctness.
