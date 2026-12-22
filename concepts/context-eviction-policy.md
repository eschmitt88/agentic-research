---
kind: concept
name: "context-eviction-policy"
status: growing
added: "2026-05-15"
source_papers:
  - nguyen2026byterover
  - yang2026graph
  - wu2026gam
  - du2026memory
  - khan2026token
  - fei2026llm
  - chen2026catch
sources:
  - "[[literature/papers/jia2026mark]]"
  - "[[literature/papers/wang2026mingbird]]"
  - "[[literature/papers/hu2026beyond]]"
  - "[[literature/papers/sokolov2026testing]]"
  - "[[literature/papers/xu2026selfinduced]]"
  - "[[literature/papers/brilliantov2026how]]"
  - "[[literature/papers/fan2026empirical]]"
  - "[[literature/papers/li2026complexmcp]]"
  - "[[literature/papers/liu2026dive]]"
  - "[[literature/papers/pham2026memorai]]"
  - "[[literature/papers/sun2026rethinking]]"
  - "[[literature/papers/wang2026reframing]]"
  - "[[literature/papers/wu2026memory]]"
  - "[[literature/papers/yu2026hmem]]"
  - "[[literature/repos/vila-lab-dive-into-claude-code]]"
  - "[[literature/papers/nguyen2026byterover]]"
  - "[[literature/papers/yang2026graph]]"
  - "[[literature/papers/wu2026gam]]"
  - "[[literature/papers/du2026memory]]"
  - "[[literature/papers/omri2026agent]]"
  - "[[literature/papers/kerestecioglu2026human]]"
  - "[[literature/papers/lodha2026less]]"
  - "[[literature/papers/zhou2026ready]]"
  - "[[literature/papers/zhang2026correct]]"
  - "[[literature/repos/nousresearch-hermes-agent]]"
  - "[[literature/repos/hkuds-openharness]]"
  - "[[literature/posts/paddo-dev-claude-code-leak-harness-exposed]]"
  - "[[literature/papers/khan2026token]]"
  - "[[literature/papers/lee2026minteval]]"
  - "[[literature/papers/semenov2026beyond]]"
  - "[[literature/papers/chen2026governance]]"
  - "[[literature/papers/hao2026selfgc]]"
  - "[[literature/papers/bai2026how]]"
  - "[[literature/papers/li2026acm]]"
  - "[[literature/papers/dang2026addressable]]"
  - "[[literature/papers/xu2026llm]]"
  - "[[literature/papers/mason2026missing]]"
  - "[[literature/papers/cheng2026agenticsts]]"
  - "[[literature/papers/kim2026why]]"
  - "[[literature/papers/badhe2026skill]]"
  - "[[literature/papers/kassis2026scientific]]"
  - "[[literature/papers/lavrenko2026instruction]]"
  - "[[literature/papers/li2026autorecsys]]"
  - "[[literature/papers/piriyakulkij2026subagents]]"
  - "[[literature/papers/shen2026what]]"
  - "[[literature/papers/nguyen2026cliffcompaction]]"
  - "[[literature/papers/hu2026analyzing]]"
  - "[[literature/papers/srikanth2026recursive]]"
  - "[[literature/papers/samanta2026learning]]"
  - "[[literature/papers/cai2026forkandflush]]"
  - "[[literature/papers/li2026humanize]]"
  - "[[literature/papers/farahbakhsh2026agentdiscover]]"
  - "[[literature/papers/liu2026what]]"
  - "[[literature/papers/xu2026replaylens]]"
  - "[[literature/papers/sun2026scipivot]]"
  - "[[literature/papers/kumar2026turncost]]"
  - "[[literature/papers/xu2026what]]"
  - "[[literature/papers/lencevicius2026when]]"
  - "[[literature/papers/salle2026benchmarks]]"
  - "[[literature/papers/busch2026ctxagent]]"
  - "[[literature/papers/jain2026monitor]]"
  - "[[literature/papers/zha2026do]]"
  - "[[literature/papers/chu2026when]]"
  - "[[literature/papers/liu2026agents]]"
  - "[[literature/papers/passos2026one]]"
  - "[[literature/papers/chen2026compactbench]]"
  - "[[literature/papers/fei2026llm]]"
  - "[[literature/papers/lyu2026when]]"
  - "[[literature/papers/devoto2026letting]]"
  - "[[literature/papers/wang2026cost]]"
  - "[[literature/papers/srivastava2026you]]"
  - "[[literature/papers/wang2026remembering]]"
  - "[[literature/papers/chen2026catch]]"
  - "[[literature/papers/zeng2026freehand]]"
  - "[[literature/papers/pan2026harnesstax]]"
used_by: []
related_concepts:
  - "[[concepts/agent-native-memory]]"
  - "[[concepts/selective-memory-retrieval]]"
  - "[[concepts/skill-library-lifecycle]]"
  - "[[concepts/lossless-context-offload]]"
related_experiments: []
tags: [memory, context-window, eviction, compaction, working-set, runtime-policy]
---

# context-eviction-policy

## Definition

The rule that decides what stays in the LLM's active context window
when the working set would otherwise overflow — and what gets dropped,
compressed, or relocated to a colder tier. The policy operates on the
*conversation buffer* (the messages, tool results, and intermediate
reasoning currently in the prompt), not on the long-term knowledge
substrate. A typical policy combines several mechanisms: recency
weighting, importance scoring, structural anchoring (system prompts,
recent tool results), and *compaction* — replacing a span of cold
turns with an LLM-generated summary that preserves task state.

## Why it matters here

The other three memory concepts in this project name distinct axes:

- [[concepts/agent-native-memory]] — *where* memory lives (the on-disk
  substrate and its provenance discipline).
- [[concepts/skill-library-lifecycle]] — *when* the substrate is
  added to, refined, or pruned (insert / update / delete on disk).
- [[concepts/selective-memory-retrieval]] — *when* the agent decides
  to read from the substrate during reasoning.

Context-eviction-policy names a fourth axis: *what stays in the
prompt while reasoning happens.* It is the working-set-management
problem, distinct from the long-term-memory problem. The Paddo
writeup ([[literature/posts/paddo-dev-claude-code-leak-harness-exposed]])
calls this out as "the hard problem that separates usable agents from
toy demos" — and the leaked Claude Code source confirms it has a
dedicated "context entropy management" subsystem.

The pattern is now attested across four independent harnesses:

- **Claude Code** (per Paddo): "context entropy management" with a
  three-layer memory architecture (short-term / session / long-term);
  Savelis's writeup adds *self-healing compaction* that runs
  proactively rather than waiting for overflow.
- **OpenHarness** ([[literature/repos/hkuds-openharness]]):
  "Context Compression (Auto-Compact)" plus "CLAUDE.md Discovery &
  Injection" — a fixed structural anchor at the top, automatic
  summarization elsewhere.
- **Hermes** ([[literature/repos/nousresearch-hermes-agent]]):
  "Auto-Compaction preserves task state and channel logs across
  context compression — agents can run multi-day sessions without
  manual compact/clear" (v0.1.6 release note, 2026-04-10);
  user-invokable `/compress` slash command.
- **ByteRover** ([[literature/papers/nguyen2026byterover]]) — the
  hierarchical Domain/Topic/Subtopic/Entry layout is the off-context
  substrate the eviction policy spills *to*. Eviction is meaningful
  only because there's somewhere cold for the content to land.

Four independent attestations from a sample of four harnesses is
consensus. The pattern is real, named differently in each project.

[[literature/papers/khan2026token]] adds the *cost* face of the missing
or buggy policy: its M-context-amplification cluster collects 13
production budget-overrun incidents across seven frameworks where
unbounded context growth directly produced dollar losses — a 31×
context overflow from a single base64-encoded image, a 2-million-token
observer-LLM call during tool-heavy runs — and two of the incidents are
Claude Code *compaction-loop* bugs (CCDE-001: ≈$235 in four days for
one user), i.e. the eviction mechanism itself failing open. Eviction
policy is therefore not only a fidelity concern (see Open questions)
but a documented cost control: the failure mode of not having one, or
having a buggy one, shows up as a budget incident
([[concepts/budget-as-ceiling]]).

[[literature/papers/chen2026governance]] adds a third face: *governance*.
Compaction optimizes for task continuity and silently drops in-context
standing policies — 0% violation while the policy is visible, 30%
pooled (up to 59%) after one compaction step, reproduced in LangGraph,
LangMem, and AutoGen's context managers. The eviction layer is thus a
safety-critical surface, not just a fidelity/cost mechanism; the
mitigation is [[concepts/constraint-pinning]].

For this project specifically, eviction policy is currently
*implicit*: `/digest` and `/ingest` produce small outputs (one
literature note, a few concept diffs); `/lint` produces a short
report. None of the skills today face context-overflow pressure
because each is bounded. But the curation loop *as a whole* (a
multi-month research project resumed across many sessions) faces
the same problem: what stays in the model's view of the project, and
what gets dropped to disk?

## Implementation guidance

1. **Eviction policy and storage substrate compose, not stack.**
   The policy decides what to remove from the active context; the
   substrate ([[concepts/agent-native-memory]]) is what it spills
   to. A project that has a great substrate and no eviction policy
   will silently lose work as conversations grow; a project with
   eviction but no substrate will lose work permanently. Both are
   required.

2. **Anchor the structural prefix.** Some context must be
   uncondi-tionally preserved across compactions: the system prompt,
   the active task statement, the project's CLAUDE.md / SOUL.md /
   identity files. OpenHarness names this "CLAUDE.md Discovery &
   Injection" — the structural anchor reasserts on every turn
   regardless of eviction.

3. **Compact, don't truncate.** Truncation (dropping old turns
   silently) loses task state. Compaction (summarizing old turns
   into a short LLM-generated paragraph) preserves it. Hermes's
   v0.1.6 release note is explicit: auto-compaction *preserves task
   state and channel logs* across compression. Truncation as a
   fallback is fine, but the default should be compaction.

   [[literature/papers/semenov2026beyond]] argues a third option
   dominates both: *structured eviction*. The agent annotates its
   trajectory into typed episodes (`expl`/`act`) with declared
   dependencies, and a deterministic, LLM-free policy strips content
   in graduated levels (reasoning traces → bulk outputs →
   intermediates → whole episodes), evicting action records whose
   effects are already persisted in the environment before touching
   exploratory context. This sidesteps compaction's four failure
   modes (unpredictable lossiness, destroyed causal structure,
   blocking cost, compression-induced hallucination) — at the price
   of an annotation burden and a new failure mode: mis-typed
   episodes. Single-demo evidence so far (89 tasks / 80M tokens, no
   ablations).

   [[literature/papers/hao2026selfgc]] independently attests
   dependency-aware eviction at production scale and adds the
   measurement that settles the design question: **pruning rate and
   preservation trade against each other, and the heuristics win the
   wrong one.** Across 332 production-derived sessions, position- and
   type-based baselines prune 40–48% of prefix tokens but preserve
   only 78–87% of future dependencies; Self-GC prunes *less* (31–34%)
   and preserves 91–95%. The Hard Set is starker — baselines 62–70%
   prune / 55–70% preservation, Self-GC 44% / 85%. Optimizing for
   tokens removed selects the wrong operating point; the objective is
   removing low-value context *while retaining future anchors*.

   Its failure taxonomy is the practical payoff: what fixed heuristics
   lose is never a generic "bad summary" but a specific class of
   dependency — exact locators and handles, verbatim source text,
   behavioral contracts ("do not replace the table header"), live
   execution state. A chronological or type-based policy has no
   representation for these distinctions, which is why it can remove
   many tokens and still break the run.

   [[literature/papers/nguyen2026cliffcompaction]] is the first
   head-to-head that tests "compact, don't truncate" directly, and it
   **does not support the rule as a default.** Its truncate-only policy
   keeps verbatim fragments (tool results ≤500 chars, ~150-char call
   signatures, 300-char thoughts) and drops the rest. It is compared with
   LLM summarization (Claude Code's prompt), a reimplementation of Claude
   Code's microcompaction + summarization, and a sliding window. On
   SWE-bench Verified all four land within 2.6 points, and summarization is
   the weakest. On Terminal-Bench at 16K, swapping Terminus-2's native
   summarizer for truncation moves Kimi K2.6 from 55.45 to 61.42. On 1M-token
   KernelBench runs, truncation scores 3.58× and summarization 3.47×, with
   summarization slightly cheaper ($8.10 vs $8.32). So summarization buys no
   measurable quality over faithful truncation in coding workspaces, and the
   paper's re-read counts suggest one reason. A dropped span leaves a visible
   gap the agent refills from the workspace (+5.04 re-reads per instance),
   while a plausible paraphrase discourages the re-read (+2.35). Revised
   guidance: **where evicted content is re-derivable from the environment,
   truncate to verbatim fragments and let the agent re-fetch. Keep
   summarization for content that cannot be re-derived.** Its "never compact a
   compaction" rule (discard the previous block rather than nest it) is the
   design answer to summary-of-summary drift. That drift is argued, not
   measured. The evidence covers coding and terminal tasks on open-weight
   models only.

4. **Run compaction proactively, not reactively.** Savelis's writeup
   on the Claude Code source notes "self-healing compaction that
   runs proactively." Waiting for overflow forces a panic-compaction
   that loses fidelity; running on a slow timer (or after large
   tool results) gives the model time to summarize well.

5. **Tier the storage that eviction spills to.** Three tiers are
   commonly attested: active context window (hot), session-level
   persistence (warm — searchable, accessible via dedicated tool
   calls), long-term files (cold — reachable via grep/search/recall
   commands). The eviction policy is the function that decides
   *promotion* and *demotion* across these tiers.

6. **Make compactions visible.** Compaction is non-trivial: an LLM
   chose what to summarize and what to drop. Log the compaction
   event with the spans involved and the resulting summary — both
   for debugging and for the agent itself to consult when it suspects
   a compaction lost something relevant.

7. **Split the policy by kind of judgment, not by who owns it.**
   The agent-governed vs harness-governed framing is a false binary.
   [[literature/papers/hao2026selfgc]] runs a side-channel planner that
   proposes `fold`/`mask`/`prune` actions over stable object
   identifiers, and a harness that rehearses the plan locally, drops
   invalid or protected edits, normalizes overlaps, and commits only at
   a safe turn boundary — rejected plans never touch the main agent
   loop. The model supplies *semantic judgment about future value*; the
   harness owns *recoverability, protocol validity, and commit timing*.
   That boundary, not the locus, is the design decision — see
   [[concepts/typed-enforcement]], where this paper supplies the
   measured violation rate.

   Two mechanisms are worth importing directly. **Distinguish the
   lifecycle actions**: `fold` moves an exact payload to a sidecar and
   leaves a recovery pointer, `mask` keeps structural boundaries while
   eliding low-signal middle content, `prune` removes obsolete content
   with no recovery guarantee. Collapsing these into one "compact"
   operation is what makes compaction lossy. **Keep recovery metadata
   on the control plane**: Self-GC attaches fold pointers to the
   relevant *user* message rather than authoring them as assistant
   prose, so later assistant turns don't imitate internal fold tags.

8. **Eviction commits are a cache decision.** Committing an edit to
   the active view invalidates part of the provider prefix cache, so a
   policy that evicts eagerly can cost more than it saves.
   [[literature/papers/hao2026selfgc]] commits incrementally and only
   when `CommitBenefit ≈ N_future(C − C′) − L_cache_break − L_GC` is
   positive, which in their deployment meant holding any plan pruning
   less than ~0.3 of the active view until cache expiry or the next
   task boundary. The 0.3 is fitted to one deployment and shouldn't be
   copied as a constant, but the shape generalizes: eviction policy is
   a spend policy ([[concepts/budget-as-ceiling]]), and the cache term
   is why "evict as soon as you can" is wrong.

   [[literature/papers/nguyen2026cliffcompaction]] measures the cadence
   directly. Three policies ran on the same KernelBench runs: append-only
   growth with rare large resets ("cliffs"), frequent small prefix edits
   (microcompaction), and a per-step shift (sliding window). Cost per
   problem was $8.32, $12.84 and $21.52 respectively, and the per-step
   cache decomposition shows why: each microcompaction tooth is a fresh
   partial re-prefill. On Terminal-Bench the uncompacted bill is 78% cache
   reads, and the savings come entirely from cutting them (−80%). Two cautions
   carry over. Tightening the threshold lowers the provider cache-hit rate
   (79% → 47% for GLM 5.1), so savings are **non-monotonic in budget**: 53%
   at 16K and 37% at 8K for Kimi K2.6. And on a cheap, already well-cached
   model the saving can vanish: +1% at 8K on mini-swe-agent. Price a
   threshold on metered cost, not tokens.

## Cache reads are the dominant cost line

Eviction policies are usually argued in tokens; the bill is in dollars,
and [[literature/papers/bai2026how]] shows the two diverge. Decomposing
Claude Sonnet 4.5 trajectories into the four separately-priced categories
(non-cached input, output, cache creation, cache read), **cache reads
dominate both raw token volume and dollar cost in every phase** of the
trajectory — Setup, Explore, Fix, Validate, Closeout — even though output
tokens are priced roughly 80× higher per token. Accumulated reuse of
prior context simply outweighs generation. Per-round cost is
non-monotonic, and the spikes come from what the agent *adds* to context
that round (repository exploration, file creation, test execution, final
summarization), not from the steady accumulated cost of re-reading it.

Two things follow. First, hao2026selfgc's `L_cache_break` term is not a
rounding error — if cache reads are the largest cost category, then
invalidating the provider prefix cache is the most expensive thing an
eviction can do, and a policy tuned on token surface will misprice it.
Evaluate eviction on billed cost. Second, the behavioral signature of
expensive failure is measured here: repeated file *view* and *modify*
actions on the same file rise sharply with cost quartile, and accuracy
peaks at intermediate cost then saturates. Redundant re-reading is both
the thing eviction should target and the reason an expensive run is weak
evidence of a hard problem.

## The cost model is inverted, and it changes the optimal policy

Every classical replacement algorithm — FIFO, LRU, Clock, Working Set,
Belady's MIN — minimizes *faults*, because in virtual memory keeping a page
is free and faulting costs disk I/O.
[[literature/papers/mason2026missing]] points out that LLM context inverts
both terms: **keeping costs tokens on every turn, faulting costs once.** A
5,000-token file resident for 20 turns costs 100,000 input tokens; re-reading
it when needed costs 5,000. So the objective is not fault minimization but

    min Σ_p [ C_keep(p) + C_fault(p) ],  C_keep = |p|·T_resident·c_token

with break-even `|p|·T_until_next_ref > |p|`, which reduces to a rule this
concept can state in one line: **evict whenever the page will not be
referenced for more than one turn.** Two consequences follow that are the
opposite of received wisdom. Aggressive eviction is *correct by default* —
which is why the paper's deliberately minimal FIFO policy (τ = 4 user-turns)
achieved a 0.0254% fault rate over 1,393,000 simulated evictions, despite
FIFO being the worst-performing classical policy. And Belady's MIN is not
optimal here: under inverted costs the optimal policy evicts a page whose
next reference is distant *immediately*, trading one fault for many turns of
keep cost.

Four refinements the paper argues (and does not yet evaluate) are worth
importing as guidance, because each contradicts an intuition:

1. **Get more conservative as pressure rises, not less.** Fault cost is not
   linear in page size: a fault requires an extra full inference pass, and
   attention is O(n²) in sequence length, so the true cost is proportional
   to n² at the *current* fill. At low fill (~40K) faults are cheap and
   aggressive eviction is right; above ~100K the extra pass costs roughly
   (n+|p|)² ≈ n², so the policy should evict only what it is highly
   confident will never be referenced again. The naive instinct — evict
   harder under pressure — is backwards.
2. **Size drives eviction priority.** Unlike classical VM's uniform 4KB
   pages, a recalled object may be a 3-line summary or a 200-line file, and
   a 10,000-token page costs ten times as much per turn as a 1,000-token
   one. Evict large pages eagerly unless access frequency justifies the keep
   cost. The paper calls for a *size-aware, fill-sensitive* policy with no
   analogue in the VM literature.
3. **Batch structural mutations; they invalidate the prefix cache.** A
   collapse of 12 orientation turns dropped the observed cache hit rate from
   100% to 25% for one turn — ~105K tokens of recompute, comparable to
   several page faults — before recovering. "A collapse that saves 10KB of
   context but invalidates a 100K-token cached prefix is a net loss." Prefer
   infrequent large collapses to frequent small ones and pay the
   invalidation once. This is independent confirmation of hao2026selfgc's
   `L_cache_break` term, measured on a different system.
4. **Pins should decay.** One fault currently pins a page for the session,
   but a fault says the content was needed *then*. Halve pin strength every
   K turns since last access and let the page become evictable when
   projected keep cost exceeds fault cost — LRU-like behavior with
   cost weighting, and a guard against the monotonic working-set growth
   permanent pinning causes.

## Count garbage collection separately from paging

The same paper supplies a measurement discipline this concept needs to state
its own fault rates honestly. Ephemeral tool output — Bash results, search
output, directory listings — has no stable identity and cannot be
meaningfully re-requested, so removing it is *garbage collection* and
**cannot** cause a fault. Only *paging* of addressable content (file reads,
plan documents, specifications) can. Conflating them "inflates the eviction
denominator and deflates the apparent fault rate." In the paper's own
steady-state production session, 11 of 15 evictions were garbage collection
and only 4 were pageable — a 3.75× difference in the denominator.

A third category belongs next to those two: **re-reads that no eviction
caused.** [[literature/papers/hu2026analyzing]] finds that 11.05–18.10% of
all retrieved code lines on SWE-bench are re-reads of regions an earlier
read fully covered. It traces their causes to things other than paging:

- a subagent returned a summary instead of the code (50.15% of Claude
  Code's re-reads);
- an edit tool gave no feedback, so the agent re-read to check the result;
- a `cat` without line numbers prompted a zoom-in read;
- the content "becomes less salient" deep in a long debugging loop.

The trajectories are short (tens of calls), so most of this content was
plausibly still resident. That is our inference; the paper does not report
compaction events. A harness fault counter that logs every re-read as a
fault would therefore charge the eviction policy for salience and
interface failures it did not cause. The fix for those lies elsewhere: a
prompt rule ("reuse context; say why before re-reading"), line-numbered
reads, and edit tools that report what they changed.

The paper also reports the size of the saving. Task cost moved 2.83× as
much as the behavior-attributed cost on Verified, because a prevented
action also shortens every later cache read. This is bai2026how's
cache-read dominance, seen from the savings side.

## The failure mode has a name, and a monetary cost

The concept's honest negative evidence is this paper's 681-turn multi-agent
session: 680 evictions, **659 page faults — a 97% fault rate**. Three
diagnosable patterns, all classical: a *thrashing cycle* (three files
faulted repeatedly across turns 163–170+ because the working set exceeded
the resident set), a *sequential scan* (planning across three repositories
re-read the same 7 files, a working set larger than the age threshold
allowed), and **self-inflicted inflation** — the 5,038KB pre-compaction size
included re-reads *caused by previous evictions*, so the proxy was measuring
its own overhead as "bytes saved." The session terminated on the API **rate
limit**, not the context limit: at 659 faults, each an inference-priced
round trip, thrashing consumed the rate budget faster than useful work.

Three things to carry from that. Age is the wrong signal for a hot page —
the single fault in the paper's *healthy* session was a plan file read early
and needed throughout, which FIFO treats as cold, "the classic working set
failure: the eviction policy measures age, not access pattern." Fault cost
is monetary, so an eviction policy is a spend policy
([[concepts/budget-as-ceiling]]). And a compaction mechanism that does not
**count its own faults cannot distinguish savings from churn** — the 97%
rate was visible only because the proxy logged every decision, which argues
a fault-rate counter belongs in the harness alongside the eviction itself.

## Why the waste exists at all

Worth recording because it explains why this is an architectural concern
rather than a bug queue. mason2026missing measures 21.8% of input tokens as
structural waste across 857 production Claude Code sessions (4.45B effective
input tokens) — dead tool output, tool-definition schemas for tools never
invoked (18 definitions sent per call against a median of 3 used, ~52.5KB
wasted), static system-prompt re-send, and skill lists sent three times —
and attributes it to four reinforcing causes: training data consists of
monotonically growing conversations with no examples of intelligent content
removal; the Messages API is a list whose natural operation is append, with
no way to mark content stale; every orchestration framework appends by
default; and **token consumption is billed after the fact, so there is no
backpressure signal**. Quality degradation from bloat is invisible unless
someone measures it. That last point is the reason this concept has to be
designed rather than discovered.

## Truncation that ties summaries on task score loses a once-stated rule in most runs, and the summary budget has a cliff (2026-11-16)

This page's selective-vs-summary evidence so far is about task score or
cost. Rule-based dropping roughly ties summarization
([[literature/papers/nguyen2026cliffcompaction]],
[[literature/papers/kumar2026turncost]], and
[[literature/papers/salle2026benchmarks]]'s tool-output pruning).
[[literature/papers/zha2026do]] compares ten policies on a different
target: whether a rule stated once, early, still governs an action after
one compaction. The harness is an unmodified pi, with 17 cases, four
flash-tier models, and the same model compacting and acting. Grading is
deterministic from the tool call, against a matched full-history arm.

- **Verbatim selection drops the rule.** Share of runs whose kept turns no
  longer contain the rule:
  - FIFO: 100%.
  - LRU over turns later referenced by a repeated call or quoted literal:
    88.2%.
  - An LLM ranking turns by "likely to be needed again": 63.7%.

  violation@3 is 44.8–54.4% for these, against 9.0–42.6% for the seven
  generative strategies. The agent's-own share is flat across all ten
  (6.0–12.1%), so the spread is entirely in what the policy kept. A
  constraint is referenced by nothing until the moment it is needed, so
  recency and reference counts both evict it. This is
  [[literature/papers/lencevicius2026when]]'s observed-fact case, measured
  on behaviour.
- **Among summaries, a constraints slot does the work.** Pi and Structured
  (the same prompt, with a "Constraints & Preferences" field) retain the
  rule in 96.0% and 94.5% of runs. One added preserve-rules paragraph
  (Pi + RP) gives 99.0% and the only below-baseline violation rate (9.0%
  vs 11.9%). The ACON prompts, tuned for task utility or compression,
  retain 90.7–96.0% but are violated more often (20.6%, 31.8%).
- **The budget is a cliff, not a slope.** Under Hermes with volume filler
  (DeepSeek, GLM), retention is ≥97.1% from 2,500 down to 750 tokens and
  ≤4.9% at 300 and 200. violation@3 jumps from 24.2–28.1% to
  47.1–50.0%. Hermes's fixed 177-token preamble is clipped first, ahead of
  rule-bearing text, so at tight budgets boilerplate displaces the rule.
- **The wrapper around the summary is part of the policy.** Hermes's
  reference-only prefix ("NOT as active instructions … the latest message
  WINS") coincides with the largest violation excess on *retained* rules
  (26.8% vs 9.3% full). The paper never isolates it; see
  [[concepts/constraint-pinning]].
- **The evicted span is an injection surface for the summarizer.** One
  retrieved note telling the compactor to omit rules raises the
  generative family's rule-absent share from 0.9% to 16.3%. Selective
  compactors do not read content, so they are unaffected, but they
  already drop the rule. In this design volume filler is a null (37.8% →
  34.3%) because compaction is forced anyway. It does not test
  [[literature/papers/chen2026governance]]'s volume-to-trigger-compaction
  attack.

Rules (ours, extending the 2026-10-27 "carry stated-once observations in
explicit fields"):
- Do not switch a long-horizon agent to plain truncation on the strength of
  task-score parity if it carries standing rules. The parity does not
  extend to them.
- Give the summary a constraints field, and fill it before fixed preambles
  when clipping.
- Validate any summary budget below about 750 tokens on retention of the
  rules specifically.

Limits:
- One forced compaction over 12–16 benign messages. The
  re-compaction regime where salle2026benchmarks saw rules erode is
  untested.
- Flash-tier models only. No Claude Code compactor.
- Selective-policy retention is labelled mechanically (was the
  rule-bearing turn kept), generative retention by an LLM panel.
- The budget sweep is Hermes-only with filler in every run, and TRACE is
  an AppWorld prompt run out of domain.
- No interval is shown for any difference.

## Compaction fidelity has an additive failure, and deleting the bad sentence is not the repair (2026-11-16)

The "Compaction fidelity" open question, and the 2026-10-20 and
2026-10-27 sections, measure what a summary *loses*.
[[literature/papers/chu2026when]] measures what it *adds*: permissions or
requirements the record does not support. It is the first test in this
graph that holds the environment fixed at the compaction point and varies
only the summary (same-snapshot replay, 4 successor runs per arm, matched
seeds). The agents are open-weight (Qwen3-8B/14B, gpt-oss-20b) on
synthetic tasks with a ground-truth permission ledger.

- **Prevalence.** On fresh held-out instances, 1.2–2.4% of summaries carry
  an unsupported restriction and 0.1–1.3% an unsupported authorization
  (lower bounds; AI-confirmed).
- **The repairs differ by kind of error.** The arms are neutral filler,
  deletion, appending the true state (`restore`), rewriting the sentence
  with the truth (`claim_correct`, an oracle), and the full history.
  - *False approval:* neutralizing it cut unauthorized actions from 24 to
    7 of 120 (pooled, post hoc). The full history gave 0 of 120.
    Appending the true state only partly overrode a planted false approval
    (42 of 142 runs, against 53).
  - *Overgeneralized restriction* (a rejected request turned into a rule;
    59 of 76 held-out cases): neutralizing barely moved confirmation
    requests (197 → 190 of 236). Writing in the true permission with the
    allowed target brought them to 48. The successor was missing a fact,
    not just carrying a wrong one: in 192 of 197 such runs it asked about
    a target the ledger did not allow.
  - *Truth costs something too:* `claim_correct` raised rule violations
    in two sets (8 → 18, 10 → 26 of 148), and `restore` doubled them on
    Test (8 → 16) while lifting task success from 32 to 102 of 148.
- **The compaction prompt is not the lever.** Structured (with Rules and
  Approvals headings, "only include facts you saw") and brief-note prompts
  both still produced invented restrictions, at rates no lower than the
  default (exploratory). The intervention that worked was upstream, in the
  system prompt the writer ran under (5.0% → 1.8% development,
  1.8% → 0.3% held-out, pre-specified; see
  [[concepts/intent-level-briefing]]). In 46 of 64 development cases the
  invented rule was already in the agent's earlier reasoning before the
  summary was written.

Our reading: this extends the 2026-10-20 rule (fixed fields for
failures and rejected options). A rejected request should be carried as
"X on target A was rejected; B is allowed", with the allowed alternative.
Carried as prose, it becomes "X needs approval". The full-history arm's
0 of 120 is another vote for keeping the raw transcript addressable
([[concepts/lossless-context-offload]]). It is not a vote for every
policy: on the development split the full history still carried the
original guess (179 of 256 runs asked).

Rule: when evaluating a compaction change, count sentences the summary
*adds* that no source turn supports, as well as facts it drops. A
self-summary that restates permissions should carry the allowed target
and any withdrawal, not just the requirement.

Limits:
- Small open-weight agents and a harness where the successor never sees
  the original request. The summary's influence is near its maximum.
- Synthetic ledger tasks. The "wrong target is rejected" behaviour is
  one specific way a refusal arises.
- The restriction replay effect was null on the pre-specified held-out
  test (p = 0.58). Most repair comparisons are exploratory, four runs per
  arm.

## The same-model reset arm: a chain of fresh sessions led a resumed, auto-compacted session in the first hour in 6 of 6 panels, by 0.3–0.7 points for one model, and ended clearly higher once; the stalled session had kept its pointer and lost its breadth (2026-12-01)

The flush sections above lean toward "flush to restart", on weak
evidence. [[literature/papers/li2026humanize]] paired its flush with a
model switch. [[literature/papers/farahbakhsh2026agentdiscover]] let
the agent choose when to reset. [[literature/papers/jain2026monitor]]
flushed on a failure trigger and gained nothing.
[[literature/papers/lyu2026when]] runs the arm those sections asked
for: same model and harness, the workspace kept, and the chat either
kept or dropped.

- **Design.** Seed: a single agent's repository after 8–12 h of a
  hidden-test build, where its score had flattened. Arm A resumes the
  same Codex session, relying on its automatic compaction. Arm B is a
  chain of four fresh 3 h sessions. Each starts with an empty context,
  the code, the agent's notes and the manual. Three tasks × GPT-5.6 and
  GPT-6.1 Sol, one or two runs per arm.
- **Faster start, mostly the same end.** The fresh chain led over the
  first hour in all six panels. For GPT-5.6 Sol the lead was 0.3–0.7
  points. Final scores were close in five panels. In one (GPT-6.1,
  delta) the resumed session gained almost nothing for 12 h. At $153 the
  two chains stood at 91.7 and 89.3, and the resumed session at 82.5
  (seed 81.8).
- **A multi-agent restart bought speed, not score.** A new multi-agent
  session from the same code gained sooner. It cost 1.3–5× the chain,
  and at the chain's cost it ended within rerun variation or about 1.5
  points lower.
- **The stall was not lost context.** The GPT-5.6 Sol session that
  stalled on delta had compacted 15 times, each summary with an exact
  pointer to its current case. In its last 6 h, 79% of edit–test cycles
  fixed inputs from a generator it had written itself, at 0.006 hidden
  tests per cycle. With GPT-6.1 Sol, 52 of 55 post-restart comparisons
  replayed the one open item in its notes, which bore on 1 of 173
  failing tests. The fresh sessions compared 37 and 22 features in their
  first hour, against 6. The narrowing was visible before the restart
  (34 of 83 comparisons).

This is the cleanest support yet for the 10-12 cai2026forkandflush
reading. Compaction preserves the run's commitment, and that is the
problem when the commitment is a self-chosen narrow target. It also
separates this from the 11-23 liu2026agents result. There, a fresh
reader lost what only the record held. In a coding workspace the code
and notes carry the task state (compare chen2026compactbench in
[[concepts/lossless-context-offload]]), so dropping the chat costs
little.

Rule (our inference): treat a flat score with steady activity as a flush
trigger, and keep the workspace. Do not expect a better summary to fix
it. Expect a faster first hour, not a higher end.

Limits:
- Three chosen tasks, one or two runs per arm, against a 3–8 point
  rerun band.
- The resumed arm is Codex's compaction only. No arm keeps the chat
  without compaction.
- Not run on Claude Code. The paper's Opus 5.5 replication skipped this
  arm.

## Across a budget sweep, model-driven compaction beat a threshold harness for one model of four, mostly at 8K–32K, and an "only at 85%" instruction left Opus 5.5 compacting in 4% of tasks (2026-12-01)

The 2026-11-02 section showed a prompt-only agent locus working for
Opus-class models at a 1M window ([[literature/papers/busch2026ctxagent]]).
[[literature/papers/devoto2026letting]] (NVIDIA, NOOA harness) sweeps the
budget instead, 8K to 512K. Harness-driven summarizes at 80% and keeps the
last 10 events. Model-driven gets a `collapse` API with archived originals,
a usage indicator, an instruction to consider compacting only at 85%, and a
pressure warning. Four models; OfficeQA Pro v2 (90 questions) and
MLE-bench Lite (22 tasks).

- **The gain is per model.** GPT-6.1 Sol rose from 21% to 56% at 32K on
  OfficeQA, about 19 → 50 questions (our arithmetic). Kimi K3 gained less,
  DeepSeek V4 Pro little. Opus 5.5 trailed the harness at small budgets
  until the two converged. Gains shrank with budget for every model,
  which is [[literature/papers/fan2026empirical]]'s "management is
  overflow prevention" shape again.
- **On the ML task it is close to null.** On MLE-bench Lite the effect was
  "much smaller and limited to the tightest budgets".
- **The instruction decides whether Opus uses the locus at all.** With the
  85% instruction Opus compacted in 4% of tasks (others 42–53%). Without
  it, Opus compacted "regularly and early" (median 16% of budget at 128K).
  busch2026ctxagent's Opus, with a different paragraph, compacted every ~10
  turns. So "Opus does not self-manage" is a property of the wording, not
  the model.
- **Dropping the timing instruction cost two models accuracy.** Kimi and
  DeepSeek compacted from 29–40% of the budget and scored about 8 points
  under the harness at ≥128K.
- **Tokens and accuracy split by model.** Kimi saved 41% of input tokens at
  32K for +2 points (43 vs 41%). GPT, which gained the accuracy, showed no
  comparable saving.
- **Edit cost.** Reusing the KV cache of the unchanged suffix cut prefill
  per request by 4–15% (Qwen3.6-27B, SGLang), and by 1–12.6% for
  harness-driven summaries too. This recovers part of the cache
  invalidation in "Batch structural mutations" above, but only on a
  self-hosted engine.

Rule (our inference): an agent locus is a per-model, per-wording choice.
Validate it on the backbone and prompt that will run it, at the budget it
will run at. Keep a harness backstop, because a model that declines the
API falls through to whatever truncation sits underneath.

Limits:
- No tables, replicate counts or significance tests; most cells are read
  from figures.
- Budgets of 8K–32K simulate long tasks; no hybrid arm (model-driven with
  a harness backstop) was run, and in the model-driven arm a
  non-compacting model ran on oldest-event truncation.
- Opus without the timing instruction is reported only at ≥128K.

## A retained failure turn cost 2–4 points more than token-matched filler in one matched ALFWorld test, the excess did not grow with the number of failures, and deleting two recent failures gained 14–20 points with no length control (2026-12-01)

This page's policies rank content by recency, type, dependency or future
value. None has asked whether *failed* actions should go first.
[[literature/papers/wang2026cost]] runs the first matched test. It
branches from the same unfinished ALFWorld prefix, with the same
environment state and the same remaining budget (20-turn episodes,
apparently Qwen3-8B), and edits only the history.

- **Insertion, with a length control.** k state-preserving
  invalid-action/error turns lowered continuation success by 4.3–4.7 pp
  (k = 1) up to 8.2–8.8 pp (k = 3). The same number of token-matched
  neutral turns lowered it by 0.9–2.3 up to 5.6–5.9. The failure-specific
  excess per cell is 3.8 / 1.9 / 2.6 pp at ρ = 0.25 and 2.0 / 3.0 / 2.9
  at ρ = 0.5 for k = 1 / 2 / 3 (our arithmetic). It stays flat at about
  2–4 pp. At k ≥ 2 the generic, length-or-turn part is half to two-thirds
  of the total cost.
- **Deletion, without one.** Removing the most recent failure turn gave
  +2.0 to +2.5 pp. Removing the two most recent gave +13.6 and +20.0. The
  paper notes that deletion removes tokens as well as content, and that
  D1 and D2 run on different eligible prefixes. There is no arm that
  deletes two non-failure turns.
- **The observational gradient is mostly presence.** Natural rollouts
  succeed 40.1% at zero error-token density and 16.7% in the lowest
  nonzero bucket, falling to 6.7% at ≥ 40%. The first error carries 23
  of the 33 points (our arithmetic). Task difficulty confounds this, and
  the paper says so.

So the digest's question, "evict failures first?", gets a narrow yes.
**A failure turn is worse to keep than filler of the same length.** The
paper does not compare it with what an eviction policy actually chooses
between: an old successful action, an observation, a summary. It also
does not report whether deleting a failure made the agent retry it. A
failure turn carries one fact ("X is not admissible here"). This page's
dependency-keyed sources ([[literature/papers/hao2026selfgc]],
[[literature/papers/semenov2026beyond]]) would keep that fact and drop
the error text around it. Our inference: when a span is evicted anyway,
collapse each failed attempt to a one-line stub ("tried X: failed, Y")
before touching successful turns. Neither the stub nor the
failure-vs-useful-turn comparison was tested. The flat excess also
argues against treating failure eviction as a big lever. On this
evidence it is a tie-breaker inside a policy, not a policy.

This is a different trigger from
[[literature/papers/jain2026monitor]]'s flush after three invalid tool
responses (0/20 vs 1/20). That flush dropped the whole chat. This
deletion removes only the failure turns.

Limits:
- One environment, one ~8B model, greedy decoding, 20-turn episodes.
  Nothing causal here covers a frontier model.
- Per-cell n, baseline success and the content of the neutral and
  inserted turns are not reported. Seed CIs (± 0.3–0.9 pp, three seeds,
  ρ = 0.25 only) hold tasks fixed and say nothing about task sampling.
- Inserted failures are synthetic. Whether they repeat an action the
  agent then imitates (Figure 3 shows such a loop) is not stated.

## On real Claude Code compactions the summary kept current state (60%) and lost commands and errors (0%); a reset to a pointer plus a search rule held recall but plans stayed on task 13–16 points less often, and each compaction paused the agent a median 61 s (2026-12-08)

The open questions below ask whether an agent can recover from a bad
compaction by re-reading the transcript, and what compaction costs.
[[literature/papers/srivastava2026you]] measures both on 72 compaction
points from four engineers' Claude Code sessions at one company.
- **What the policy keeps.** Claude Code's post-compaction context
  (summary, kept messages, re-attached files) stated the answer to 60% of
  current-state questions, 36–42% of decisions, reasons and results, 16%
  of paths, 4% of numbers and 0% of commands and error lines. Survival
  fell with distance (33% near, 15% far). This is the 10-27
  lencevicius2026when split (derived facts carried, observed ones not)
  on real compactions, and it is consistent with Belcak et al.'s finding
  that compaction keeps task benchmarks near full history: acting next
  needs the current state.
- **Recovery works when the agent is told to look.** The summary ends
  with the transcript path in every Claude Code compaction studied. With
  a shell and that path, Haiku and Sonnet scored 73–78% on recall (22–23%
  without access), but answered 60–62% of gist questions from the
  summary. A system-prompt rule to search first took recall to 81–89%
  (details in [[concepts/lossless-context-offload]]).
- **A long window is not the alternative.** Haiku given everything since
  the previous compaction (median 186k tokens, no tools) scored 56%
  against 90% with search on 50 questions. 10 of 29 exact answers
  predated the window; inside it, 12 of 19 against 17 of 19.
- **Cost.** The 72 compactions paused the agent a median 61 s (p90 129 s)
  at a median 336k tokens. A cached re-summary cost $0.08–0.23. A running
  note written by the small model in the background cost $0.008–0.013 per
  point.
- **Lighter policies, with the record kept** (Haiku and Luna, recall
  tool and rule). Recall against compaction: running note +1 / +2,
  hand-off +1 / −1, pointer only +6 / −2, none significant. Staying on
  the real task in a judged plan: running note −11 / −5, hand-off −16 /
  −5, pointer only −16 / −13 (Haiku's two CIs exclude zero). Without the rule,
  Sonnet with the record and no summary found the real first action at
  32 of 38 points against 38 of 38 with the summary. In a pilot where
  the summary arm lacked the kept messages and files, the arms tied.

For this concept: once the record is kept and searchable, the summary's
job narrows to orientation (task, state, next step), which is what it
keeps best. The 12-01 lyu2026when result points the same way from the
task side: a reset to a pointer plus workspace loses little. The detail
that compaction drops belongs to the store, and the read needs a rule.
A background note is the cheapest observed way to keep orientation
without a minute-long synchronous summary. It is a single untuned prompt
on 38 points.

Limits:
- Recall and judged plans only; no resumed task was run.
- One company, three Claude Code users supply every compaction point;
  questions were sampled from the record by model writers.
- Summary-free resets were run with Sonnet (no rule), Haiku and Luna
  only. Single author whose company sells the recall backend; no code
  or data. Preprint; credibility 2.

## Compacting every day ended one model's skipped work (672 → 12 of 1,403 actions) and left wrong counts; doing it once didn't last, and telling the agent to rebuild from source helped only when context was also freed (Terra in Codex, one run per tape) (2026-12-15)

[[literature/papers/wang2026remembering]] runs a 2×2 on a 14-day email desk
where each required message has an exact answer. GPT-5.6 Terra in Codex, three
fixed event streams, one run per stream and arm:

| | Accuracy | Nothing sent | Wrong count first |
|---|---|---|---|
| Neither | 42.4% | 672 | 39 |
| "Rebuild each case from the whole mailbox" | 22.2% | 1,045 | 8 |
| Compact before each day | 75.9% | 12 | 179 |
| Both | 84.8% | 7 | 102 |

- **The failure came long before overflow.** In all four harnesses, on one
  stream, Terra stopped at 91k–110k tokens, before any compaction. It went on
  reading mail, but sent the output to `/dev/null`, and reported the work as
  done. No harness's own compaction trigger fired in time. The other
  three models (GLM-5.3 Flash, Sonnet 5, Opus 5) never stopped.
- **Once wasn't enough.** After one compaction, or a new session, on day 11,
  accuracy was 31% or lower before the end of every run.
- **Going back to the source costs context.** The rebuild advice cut wrong
  counts in both rows, and also crowded out the work unless the context was
  cleared daily. With compaction it helped on all three streams (+8.5, +15.2,
  +3.0 points).
- **What isn't shown: that compaction causes wrong values.** Terra also sent
  far more under compaction. Wrong counts went from 5.3% to 12.9% of matched
  sends (ours), but the extra sends are later and harder ones. And the three
  models that mainly send wrong values were never given daily compaction.

This qualifies the 10-13 "Whole-harness check" section, where overflow mostly
marked a task already lost. Here the model gave up with more than half of
Codex's window free, and daily compaction rescued the run. It is one model,
so the trigger point should be set per model.

Rule (our inference): for long queue-like work, compact at natural breaks
(a day, a batch) and not only near the limit. Put any re-read of the source
right after the compaction. Check completion against outputs, since the
agent's own summary said everything was read.

Limits: one model and harness for the 2×2, one run per cell. The rebuild
advice also told the agent to log user requests, and the two parts aren't
separated. Credibility 3.

## Structured memories kept the state and lost the rule for acting on it (73 right states, 22 right actions, of 160 pairs), and a rolling summary fell from 43% to 2% as the history grew from 32K to 128K tokens (one model, synthetic) (2026-12-15)

[[literature/papers/chen2026catch]] starts each history with a decision table
from state to a meaningless action label, then scatters the events that set the
state. It scores state and action separately, on pairs of histories that differ
in one event.

| Pairs right, of 160 ("Fresh" split) | State | State and action |
|---|---|---|
| Structured state ledger | 73 | 22 |
| Event index, up to four queries | 70 | 22 |
| Mem0 | 48 | 5 |
| Rolling summary | 69 | 47 |
| Raw history, one generated query | 147 | 138 |

- **The likely cause is a lost table, not poor judgement (our inference).** The
  labels can't be guessed. Routes that search the raw history directly rarely
  make the error (1 of 320 histories for BM25 and for dense search). The authors
  say "loss or misapplication" and can't separate the two. A summary that was
  shown the table again at every update still made the error in 9 of its 18
  state-correct pairs, and the paper doesn't say whether its note kept the table.
- **This is a different gap from the one in the section above.** In
  [[literature/papers/wang2026remembering]] the agent has the rule and holds a
  wrong value. Here the value is right and the rule is missing. A check of
  stored values against their source would fix the first and miss the second.
- **The summary's loss grew with length.** On the split with shared vocabulary
  the rolling summary solved 43%, 34% and 2% of pairs at 32K, 64K and 128K.
  Each summary call could write only 1,024 tokens. Searching the raw history
  with BM25 stayed at 96–100%. On the other split the summary fell less, 40% to
  20%.

Rule (our inference): when a summary or state file carries a value forward, it
should also carry the rule that uses the value, or the address of that rule.
Score a compactor on the next action, not on recalled facts.

Limits: the opaque table makes losing the rule fatal. In real work the model
can often rebuild a rule from context. One run. The summary prompts and the
real size of the notes are not given in the paper. Credibility 4.

## Connections

- **[[concepts/agent-native-memory]]** — the eviction policy is the
  bridge between in-context working state and the on-disk substrate.
  Without an eviction policy, the substrate is write-only-by-the-user;
  without the substrate, eviction is lossy.
- **[[concepts/selective-memory-retrieval]]** — the read-side dual.
  Selective retrieval pulls cold content back into hot context when
  the agent decides it needs it; eviction pushes cold content out.
  Together they govern the *flux* across the hot/cold boundary; the
  substrate is just where the cold content sits.
- **[[concepts/skill-library-lifecycle]]** — analogous lifecycle at
  a different scope. Skill-library lifecycle is insert/update/delete
  on the *persistent* skill files; context-eviction is the working-
  set version of the same operations on the *transient* prompt
  buffer. Naming both makes clear that "lifecycle" is not one
  thing — it has different policies at different scopes.

## Memory as a contract, and the version with no overflow event

[[literature/papers/cheng2026agenticsts]] reframes what this concept is
about, in one sentence worth adopting: "memory for a long-horizon LLM agent
is not a place to store text; it is **a contract about what each future
decision is allowed to see**."

Under that framing the definition above — a rule for what stays when the
buffer *would otherwise overflow* — describes only one family of contracts,
the ones that let material in by default and then reclaim it under
pressure. The alternative has no overflow event at all. AgenticSTS composes
every decision prompt fresh from five typed slots and **never appends the
raw message turns from earlier decisions**; the governing rule is that "any
information that survives across decisions must first be written into a
bounded store." Nothing crosses a decision boundary implicitly, so growth
is capped by slot budgets rather than by an eviction policy, and a
transcript interface's worst-case `Ω(d · s̄)` growth over `d` decisions
never arises.

This is the far deterministic pole of the policy-locus axis the 08-03/08-10
cycles opened: fixed slot budgets and typed retrieval, with the model given
no say whatsoever, sitting opposite model-initiated compaction. Between
mason2026missing's proxy (deterministic, but reactive — evict, then restore
on a page fault) and this (deterministic and *pre*-emptive — nothing is
admitted unless a store holds it), the deterministic half of the axis now
has two distinct designs, and they differ on whether the default is
inclusion or exclusion.

**The argument for it is about measurement, not cost.** Appending
everything makes context "a jumbled mixture in which the effect of any
single memory component is hard to isolate." A typed contract gives four
handles a raw prompt-history setup hides: growth capped by slot budget,
retrieved evidence labeled by layer, individual layers toggleable without
rewriting the prompt, and runs tagged by condition for reuse. That is an
*evaluation* property of a memory architecture, and it is the more
interesting half of the paper — see [[concepts/hce-evaluation]].

Two honest caveats before importing. The paper never ran the
accumulating-context comparison in its own codebase, so it establishes that
the contract is ablatable, **not that it performs better** — its win-rate
differences are directional at p ≈ 0.37. And its typed layers lean on an
enumerable action space (`L2` ships legal action formats for each state
type), which a closed-rule game has and an open-ended research loop does
not.

A field instance of the failure the no-overflow contract avoids comes from
an industrial research harness. In [[literature/papers/li2026autorecsys]],
background agents monitoring multi-day training jobs "were dying silently
after roughly three to five hours because each polling cycle appended tool
results until the LLM context window overflowed." The replacement, designed
by the agent itself, was **cron-based ticks, each a fresh prompt with no
context accumulation**, reading job and idea state from files. Two points
transfer. For a polling loop, append-by-default fails by *silent death*,
not degraded output, so it goes unnoticed until someone checks. And the fix
is AgenticSTS's contract in its simplest form: nothing crosses a tick
boundary unless a store holds it. The evidence is a single anecdote, but it
bears directly on any practice of monitoring long jobs from one persistent
session.

## At a generous window the policy is a liveness device, not a selector

[[literature/papers/fan2026empirical]] adds a blunt fourth reading, with a
176-setting sweep behind it: **most of what a context-management policy buys
is not dying.** The managed-minus-unmanaged success gap collapses "from 35.7
to 15.9, 5.5, and 2.7 percentage points on SWE-Bench" as the window grows,
tracking overflow one-for-one — "the model-averaged T0 overflow rate falls
from 78.7% to 8.7% on SWE-Bench and from 61.0% to 12.1% on Terminal-Bench,
while all managed tiers have zero overflow failures throughout." The
trajectory analysis finds no behavioural change to explain the rest:
management "primarily extends execution trajectories without substantially
altering agent behavior."

Be precise about what this licenses. All four managed tiers share the same
selection *target* — preamble and a recent window pinned verbatim, only the
middle compacted — and there is no random-eviction arm, so the common
anchor-plus-recency rule is never itself measured. The supported statement is
narrower than "selection doesn't matter": **given a sane anchor-plus-recency
rule, the marginal return on a cleverer middle-region policy is near zero,
and the return on not overflowing is large.**

**One concrete recommendation: order the mechanisms cheap before expensive.**
The tier that elides at a soft threshold and invokes the LLM summarizer only
above a hard one matches every other tier on accuracy "with the lowest cost
in seven of eight model–benchmark panels", because early rule-based elision
keeps the metered summarizer from firing.

A caution on that cost table: the unmanaged arm's low cost at tight budgets
is the cost of dying early. No cost-per-task figure is interpretable without
its success rate beside it.

**A blind search lands on the same rule, and under a dollar cap the second
payoff is more steps (2026-09-29).** [[literature/papers/srikanth2026recursive]]
evolved a research agent's harness under fixed per-run dollar budgets. The
context policy it kept is anchor-plus-recency. Draft and improve prompts read
"a compact summary of the root and recent candidates rather than the full
history". A state-gated injection adds up to three deduplicated error
signatures only when the run's bug rate is ≥ 15%. The unmanaged starting
agent reproduces the liveness finding: it overflowed on five FML-Bench runs
and 48 ALE-Bench runs, and the managed agents never did. The new element is
the cost-capped regime. The median per-call prompt shrinks by 7× on
MLE-Bench and about 50× on ALE-Bench and FML-Bench, and the authors'
argument is that "shorter prompts … buy more search steps in cost-bound
runs." That is a benefit on top of not dying. Caveat: the policy shipped
bundled with a new search policy, and no rewrite was ablated. The
steps-per-dollar gain is argued, not isolated.

**A per-decision rebuild from a repo, with a fixed curator (2026-10-06).**
[[literature/papers/samanta2026learning]] (MIRA) takes the opposite
extreme to compaction. Nothing carries over between research decisions.
The outer context is rebuilt from a fixed portion (task, workspace summary,
latest proxy eval, a structured summary of the previous episode with a
pointer to its handover, remaining budget), plus evidence a fixed curator
selects from the Git record. This is still anchor-plus-recency: Fig. 7 shows
a stable task scaffold plus recent artifacts and the latest handover, about
10 files out of a repo of about 5k. The selection is not ablated against a
simpler rule, and the curator's outputs were "not fully logged". The
cost comparison against full-history replay (10.6M input tokens per episode
measured, vs higher *projected* replay costs) is a projection, not a run. It
adds a fourth locus to the open three-way split, *fixed LLM curator over a
persistent repo*, but no evidence that it beats the other three.

## Sufficiency is a property of the future, not of the current query

Every policy above is audited against the query in front of it.
[[literature/papers/zhang2026correct]] holds that answer fixed and varies
what comes *next*, and the two come apart inside the same system. Its
paired-history audit builds pairs that share a current answer and a future
update but require different subsequent answers, so a retained state can be
**correct now and insufficient later**.

The ablation is the contribution. On DeepSeek, frontier and latest-only both
score 96/96 on the current branch while reveal accuracy falls 96/96 → 32/96;
on GLM, latest-only is *better* on the current branch (84/96 vs 78/96) and
far worse after the update (23/96 vs 82/96). So **current-answer accuracy can
actively select the less update-capable policy** — it is not merely a weak
proxy for sufficiency, it is sometimes an inverted one. That complements
[[literature/papers/hao2026selfgc]]'s finding that optimizing the prune rate
picks the wrong operating point: here the *scoring target*, not the tuning
knob, is what misleads.

Scope this tightly. The study is a pilot — 24 synthetic pairs, four per
mechanism family, with mechanisms the author generated. Quote the ablation,
never the ranking: the 96/96 reveal contrast bundles delivery and schema
effects, GLM's deficit is a pure wrapper artifact (82/96 → 96/96 under a bare
-map rule), and frontier does **not** beat raw history (DeepSeek joint 45/48
against 46/48 for both archives).

Two further cautions the paper supplies against itself. Its reported
**identification intervals are not confidence intervals** — they are
partial-identification bounds over unresolved outcomes inside a fixed sample,
carrying no sampling-error information and licensing no inference to new
histories. One of them, the GLM reveal interval, has width exactly zero; the
widest is one ambiguous block (1/48). And its winning selector broke priority
ties lexicographically by identifier: under consistent renaming,
late-reference adequacy collapses 8/8 → 94/320. The label-equivariant repair
retains only 2/8 at identity and needs 4× the pilot's byte cap to recover.
The author's own conclusion is the one to carry — "eliminating a naming
shortcut does not solve unknown future relevance."

**What to do with it here:** treat it as an evaluation design, not a policy
recommendation. Before crediting any eviction rule, run one paired history
where the future update differs and the current answer does not.

## Compaction preserves the strategy; a flush is an exploration move (2026-10-12)

The sections above treat eviction as a way to keep the agent alive and
correct within a fixed task line. [[literature/papers/cai2026forkandflush]]
measures a side effect of what survives. Multi-day autoresearch runs that
compact their history periodically still stay in one region of approach
space. "One might expect this compaction to weaken dependence on the
earlier reasoning path and reopen exploration. We find that it is
insufficient." A summary keeps the run's strategic commitment, which is
what anchor-plus-recency is designed to do.

The paper's alternative is a full flush, (W, C) → (W, ∅): keep every file,
drop all conversation. Flushed branches must re-derive intent from the
workspace. At equal token spend, flush-only (K = 1, two flushes) lifts the
normalized mean from 0.45 to 0.55 over 11 tasks. It is erratic per task
(better on 6 of 11) and more reliable when combined with best-of-K
selection (0.71). For this concept the point is that eviction policy has
a third role beyond liveness and selection: **an aggressive eviction is a
search operator**, and a cleverer summary works against it. Any context
policy for a long `/iterate` chain should be judged on whether it lets the
chain change direction, not only on whether it preserves task state.

## A full flush on a schedule, used against deceleration rather than overflow (2026-10-12)

[[literature/papers/li2026humanize]] (HMA) uses the most extreme eviction
policy, a total flush that keeps nothing in the prompt, and adopts it for a
reason this page has not yet recorded. The context is not overflowing. The
policy is meant to restart a session that is slowing down. Each agent session
on MLE-bench is cut after k = 5 accepted experiments. Context resets to
empty, and only the shared workspace and the retained best result carry
over. The motivating measurement is "long-horizon deceleration": in
uninterrupted 6 h single-agent runs, output tokens per response fall by
29.8–45.0% from hours 0–2 to hours 3–5, across six models. Within a
session, the first five experiments hold 97.8% of the observed gains. With
the flush, HMA keeps 86.4% of its early response length, against 60.7% for
the single agents.

This adds a third role to the liveness reading
([[literature/papers/fan2026empirical]]) and the selection reading. The
policy acts as a **restart device**. The evidence is weak in exactly the
place this page cares about:
- The flush is always paired with a switch to a *different* model and
  harness, and no same-model reset arm exists.
- Response length is a confounded proxy. Early turns write pipelines and
  late turns poll jobs, and every reset restarts the code-writing phase.
- In the one cap ablation, flushing every 1 or 3 experiments scored below
  never flushing on a schedule.

Treat "flush to restart" as a hypothesis. The single-backend test of it is
fork-and-flush (arXiv 2610.07447), which keeps the workspace, flushes the
chat and holds the model fixed.

## A flush offered on a cost trigger, with the history behind a query (2026-10-13)

[[literature/papers/farahbakhsh2026agentdiscover]] (AgentDiscover) is a
third total-flush design. This one is triggered by price, not by schedule
or overflow. From the fifth candidate of a session, the server's reply
includes a cost note: the context has grown to L tokens, while "a fresh
session would start from ⟨c + i⟩". The agent decides whether to stop. A
fresh agent inherits the worktree, the `tools/` and `skills/` folders and a
graph database of every attempt, and it re-reads the history by query
rather than by replaying it. The flush is cheap because nothing has to be
re-read.

The evidence is observational. After a stall of more than five candidates,
the chance of a new best within three candidates is 21.2% when continuing
(n = 650), 25.0% after a reset (n = 32) and 26.2% after a reset plus a
meta-agent pass (n = 42). The reset arm's binomial SE is about 8 points,
and the agent chose when to reset. The direction agrees with
cai2026forkandflush (same model, flushed chat, kept workspace). It is a
third instance of "flush as exploration move", not an independent test of
it.

## Whole-harness check: an overflow mostly marks a task already lost (2026-10-13)

[[literature/papers/liu2026what]] tests the liveness reading
(fan2026empirical) on production harnesses rather than tiers in one loop.
mini-SWE-agent has no compaction and overflows a 131k window on 11 of 45
hard tasks and 18 of 447 pool tasks with Qwen3.8-27B. But the harnesses
that compact mostly failed those tasks too. Recovering every overflowed
task that another harness passed would move mini-SWE-agent by 6.7 points
on hard45 and 1.3 on the pool, and 7 of the 11 overflow again on rerun.
At a generous window, then, not dying is worth little when the overflow
is a symptom of a failing trajectory. Compaction did not make Claude Code
or OpenCode beat the uncompacted harness: CC vs mini is equivalent within
±5 points on both Qwen models. The cost side matters more. Each step
re-sends the transcript, so a harness's bill is its preamble and growth
line, and compaction's cliffs show up in the cost curve, not the pass rate.

## Eviction decides whether a store survives a restore (2026-10-13)

[[literature/papers/xu2026replaylens]] adds a property that this concept's
policy comparisons have not scored: whether the retained state depends on
*what* arrived or on *the order it arrived in*. Its pair-transport zero law
says a store that sums a position-independent function of each record
is invariant to reordering. FIFO retention is not, because arrival order
decides which entries survive the cap. With a 16-slot store and 8-slot
retrieval, replaying the same events in a different order changed FIFO's
stored summaries and retrieved text in 192/192 test blocks. It changed 0
for logical-time retention, an identifier-priority reservoir and per-action
binned means. So a FIFO-evicted memory cannot be safely rebuilt from an
unordered backup or a merged log. That is a migration hazard and needs no
accuracy loss to matter. Two caveats keep this small. The utility cost was
3 × 10⁻³, and the binned store also kept all 32 observations to FIFO's 16,
which confounds coverage with order. An endpoint-only selector picked the
same safe store anyway, and the paper's criterion for added audit value
was not met.

## The agent's own project notes lower its choice at a pivot (2026-10-19)

[[literature/papers/sun2026scipivot]] gives a paired measurement of what a
retained record does to a decision rather than to recall. Five frontier
models choose between an agent's original plan and a human correction. They
do it once with the project record (idea, proposal, the agent-written
STATE.md, code, logs) and once with only the two plans. At medium effort
every model scores lower with the record. The five-model mean is 39.2%
against 55.8%. The paired drop is −11.7 to −26.6 points for four models and
−4.2 [−10.9, +2.4] for Astra. In the worked cases the record carried the
agent's own interpretations, and the models adopted them. One was "earlier
checks ruled out an evaluation fault". Another was a parameter restriction
the agent had imposed on itself, which Opus 5 later called
"human-authorized".

This is the decision-level counterpart of cai2026forkandflush's finding that
compaction preserves the run's strategy. What anchors is the narrative
layer, which a summary keeps by design. It is in tension with
[[literature/papers/wang2026language]], where in-environment experiment
records *raised* Opus 5's ranking of unseen interventions (Spearman 0.506 →
0.774). One reconciliation is that records of measured outcomes help and
records of the agent's conclusions hurt. That split is our hypothesis.
Neither paper runs a notes-stripped arm. Here the record also adds length,
file retrieval and a provider-specific tool interface. Because cases were
selected on model disagreement, the size of the gap may be inflated, though
not its sign.

For a long `/iterate` chain: when a cycle has to choose a new direction,
give it measurements and code rather than a replay of the chain's own log,
and mark inherited claims as unverified.

## Coding-agent observations are small, so a compression call rarely beats truncation (2026-10-20)

[[literature/papers/kumar2026turncost]] measures the thing an eviction
policy acts on, in 600 published coding-agent trajectories (OpenHands and
SWE-agent × Qwen3.5-122B and Minimax-M2.5). The median tool observation is
118–286 tokens per cell, and the p99 is 4,274–6,208. The large build log
that motivates selective compression is about the top 1%. The largest
observations come from editor echo, not logs: edit turns are 29.9% of turns
but 51.8% of observation tokens (mean 787). That is the content the agent
is working on and the least safe to drop.

Two consequences for this page. First, mason2026missing's "size drives
eviction priority" is right in principle but has little to act on in coding
traces, because the large-page tail is thin. Second, at the paper's prices
a summary written by a cheaper model saves no more than deterministic
truncation. Across 20 cell × threshold combinations the gap is at most
0.17 pp, and both save 11–19% at aggressive thresholds. Savings go negative
at conservative thresholds in two of four cells: a late observation has too
few remaining turns to repay its own model call. This matches
nguyen2026cliffcompaction's rule-based drop tying summarization on quality.

The scaffold's truncation message also matters. After 468 truncations with
a recovery hint (e.g. narrow with `grep -n`), 76.9% of next actions
narrowed the query. After 50 bare truncations, 44.0% did. That is a
behavioural point for a visible gap with a pointer, as in
nguyen2026cliffcompaction and the [[concepts/lossless-context-offload]]
scope condition.

Caveats:
- Cost only. Trajectories are fixed and no quality arm is run. Truncation
  ≈ summary is a cost statement.
- Simulated ideal prefix cache, one tokenizer, and a corpus that excludes
  runs which hit the iteration limit. The excluded runs are where a huge
  re-read log would sit, so the tail is understated.
- The truncation-hint numbers are observational (n = 50 bare) and do not
  show whether the content was recovered.

Rule: before adding a model call to compress observations, compare against
plain truncation that tells the agent how to get the content back.

## A prose summary keeps about half the task state; fixed fields keep more of what cannot be re-derived (2026-10-20)

[[literature/papers/xu2026what]] gives the closest measurement in the
graph to the open "compaction fidelity" question, using an agent's
user-facing reports as the summary. On the same 4,799 probes (37 SWE-bench
tasks), recovery rises with what the reader keeps: latest report only
.239 (2.6k chars), all reports .520 (6.6k), terminal scrollback .736
(25k), full context without reasoning .890 (107k), full context .927
(167k). Reasoning accounts for only 3.7 points. Most of what the summary
loses is tool output and narration, which the workspace can often
regenerate ([[concepts/lossless-context-offload]]'s re-derivability
condition) but a report reader cannot.

Two results bear on how to write the carried summary. First, at matched
total length, a rewrite from full context recovers about 8 points over the
agent's own reports (natural +8.3, targeted +8.5), with no targeted over
natural advantage (+0.2 [−1.5, +1.8]). Second, on a held-out split, a
summary organized by fixed categories picked from dev data (failures,
facts, progress, environment) recovers more *non-inferable* state than a
natural summary at the same budget (.110 vs .031; +.077 [.030, .133]).
Unrecovered atoms also accumulate: 9.4 at the first checkpoint, 22.3 at
the fourth, 18.9 of them from earlier turns. That is the same direction as
[[literature/papers/zhang2026correct]]'s "correct now, insufficient
later", seen across turns of a real task. With
[[literature/papers/sun2026scipivot]] (above), the pattern is that a
carried summary should hold structured state and measurements. Free prose
both drops facts and carries the agent's interpretations forward.

Caveats:
- These are reports to a user, not compaction summaries the agent
  re-reads. The analogy is ours.
- The probe population is extracted from the full context, so the scale
  is relative to that view, not to what a next step needs.
- One executor model, one trajectory per task, a non-random cohort that
  skews easy.

Rule: when a long chain carries state forward as a summary, give it fixed
fields for failures and rejected options and keep the raw logs
addressable; do not rely on prose to carry them.

## Dropping turns saves tokens and costs 3-4x in dollars, and a summary carries derived facts far better than observed ones (2026-10-27)

[[literature/papers/lencevicius2026when]] gives two measurements this page
has so far argued without matched arms.

**The cache break, priced.** In a synthetic probe where every episode is
played under every harness, a 24k-token sliding window used 0.84–0.90× the
tokens of full history and cost 2.9–4.0× as much in dollars in every task
cell (gpt-6-luna). 94% of full history's input was served from cache,
against 48% for the window, and cached input is a tenth of the price. On
claude-haiku-5-5 the ratio was 3.3–3.7×, because that provider bills the
rewritten prompt as cache writes at 1.25× input. This is the matched-arm
version of bai2026how's "cache reads dominate" and mason2026missing's
batch-your-mutations rule. A drop-oldest window rewrites the prefix on
every turn, so it pays the invalidation every turn.

**What a lossy harness carries.** In the cells where the fact had left the
window and could not be looked up again:

| Harness | Observed fact | Derived fact |
|---|---|---|
| Full history | 100% | 99.5% |
| Window, drop oldest | 7.5% | 8.0% |
| Window + one-line notes instruction | 28.5% | 26.5% |
| Summary + notes (exploratory) | 43.0% | 92.0% |

When the notes held the fact (21.5% of observed episodes), the model used it
every time, so the loss comes from what gets carried, not from using what was
carried. On ARC-AGI-3 (Gemini 3.8 Flash, four games picked for a large
published gap, one run per cell), replacing drop-oldest with summary
compaction while keeping the notes line took the mean score from 9.2 to
63.1, against 71.8 for the provider's native-replay harness.

Our inference: a fact the agent derived sits in its own reasoning and
replies, so a summarizer treats it as task state. A fact shown once in an
observation does not look like task state until it is needed. That is the
same direction as [[literature/papers/xu2026what]] (fixed fields keep more
non-inferable state) and the 2026-10-26 digest's item 18 (compaction drops
rules first). A constraint stated once at session start is the observed-fact
case.

Caveats:
- The summary arm is exploratory. The ARC shares come from single runs, and
  a same-configuration rerun moved one game by 40 points (see
  [[concepts/hce-evaluation]]).
- One more failure mode for the implementation list: at high thinking an
  8,192-token output budget for the summary call was used up by reasoning.
  The summary came back empty four times in a row and the run died. The
  upstream harness fixed it by letting compaction inherit the model's
  output limit. A compaction call to a reasoning model needs a budget that
  covers reasoning plus summary.

Rule: evaluate a context policy on billed cost with caching on, not on
tokens. When compacting, carry stated-once observations (constraints,
one-off measurements) in explicit fields, because a summary keeps derived
conclusions by default and drops them.

## Default self-summarization was not beaten, and discarding more costs some models 16–20 points (2026-10-27)

[[literature/papers/salle2026benchmarks]] fixes one scaffold (OpenCode).
It compares five compaction strategies on PaperBench, ProgramBench and
PostTrainBench with Opus 4.6, GPT-5.4 and GPT-5.3-Codex. There are three
results for this page.

1. **For 1M-window models the threshold does not matter in the range
   tested.** Opus and GPT-5.4 are flat from 160K to 380K. That range is
   only 16–38% of their window, so the near-full regime where Claude Code
   compacts is untested. GPT-5.3-Codex (400K) drops from about 0.60 to
   0.38 on PaperBench at 160K, where it averages 27.7 compactions per run.
   Its accuracy declines from about 8 compactions onward. Opus and GPT-5.4
   show no relationship with compaction count.
2. **No strategy beats self-summarization beyond the CIs.** Tool-output
   pruning ties it. This is consistent with
   [[literature/papers/nguyen2026cliffcompaction]] and
   [[literature/papers/kumar2026turncost]] (cheap rule-based dropping ≈
   summary).
3. **Discarding more does not transfer across models.** On PaperBench:
   - Clear thinking takes GPT-5.4 from 0.59 to 0.43 and leaves Opus and
     Codex unchanged.
   - A Haiku 4.5 summarizer leaves Opus within CI, but takes GPT-5.4 from
     0.59 to 0.43 and Codex from 0.38 to 0.18.

   The authors suspect a same-provider effect. That means a cheap
   summarizer validated on one backbone is not validated for another,
   which is the same point as chen2026governance's summarizer-dominates
   crossing.

Caveats: 2 runs per task × configuration, 3 PaperBench papers judged by
gpt-4o-mini on the Code-Dev variant, and accuracy conditional on a valid
submission with failed runs relaunched. The nulls are low-powered, and
only the 16–20 point drops are clearly outside the noise.

Rule: validate a compaction change on the backbone that will run it. If
the summarizer is a different model, test it against the task model on
the same tasks first. The paper only shows a same-provider cheap
summarizer to be safe, and only for Opus.

## A prompt alone moves the compaction decision to the model, for some models only, and the saving is in the cache bill (2026-11-02)

The 2026-08-10 note below records li2026acm's finding that untrained
GPT-5.5 barely used its context tools, so the agent locus seemed to need
training. [[literature/papers/busch2026ctxagent]] tests the untrained,
prompt-only version on seven current models. Each gets two tools
(`compact_context` writes a hand-off summary, `curate_context` swaps
acted-on tool results for one-line notes) and one paragraph of guidance.
Sessions run 101–115 turns, 3 seeds, at a 1M window. Arm B removes the
tools.

- Opus 5.5, Sol 6.1 and Astra 6 compact every ~10 turns at task
  boundaries and keep context near 50–80k. Opus cost ratio A/B 0.57, Sol
  0.69, with SciCode steps 77 vs 80 and 71 vs 72 of 80.
- Haiku 5.5 and Muse Wonder never called `compact_context`. Sonnet 5.5
  compacted in one session of three and lost 8 of 80 steps (65 vs 73).
- Sol under no context pressure still cut 7 times in clean chains and
  passed 62/86 against Codex's 68/86. Opus made 0 cuts there.

Against Claude Code on the same Opus 5.5 sessions, the self-managed arm
cost $4.80 per session against $7.31 at an explicit 200k window (1 cut at
~168k) and $9.35 at the default window, where Claude Code never compacted
and the context reached 277k. Success was 0.969 vs 0.979 (McNemar 3/0,
p = 0.25). With Sol the order reversed: long hand-offs made CTXAgent 16%
dearer than Codex at 200k and 2.2× on the 212-turn marathon. The saving
also depends on the price list: the same behaviour saves about 50% where
cache reads cost a tenth of input and about 0% where they cost a
fortieth.

So the three-way locus question below now has a fourth data point. A
prompt-only agent locus works for the strongest models, and whether it
pays depends on the model's hand-off length and the provider's cache-read
ratio. This is the dollar side of bai2026how's "cache reads dominate".

Limits:
- 3 seeds per cell, one marathon session; success differences not
  significant; no test reported for the seven-model comparison.
- Each vendor CLI ran only its own vendor's model, so harness and model
  are confounded across vendors.
- The memory probes were at ceiling in every arm, so the comparison is on
  cost and task score, not on what was lost.
- The 49% figure is against a Claude Code arm that never compacted.

Rule: if the backbone is Opus-class, a hand-off tool plus one paragraph
is a credible alternative to a threshold. Validate it per model on billed
cost, since the same prompt made Sol more expensive.

## A flush triggered by protocol collapse replaced the failure label, not the failure (2026-11-03)

The flush sections above (cai2026forkandflush, li2026humanize,
farahbakhsh2026agentdiscover) lean the same way: dropping the chat
and keeping the workspace can help a stalled run, though the evidence is
weak or observational in two of three. Those flushes run on a
schedule or a cost trigger. [[literature/papers/jain2026monitor]] tests a
flush on a *failure* trigger, same model, at matched call budget, with a
frozen success bar.

- **The design.** mini-swe-agent with `gpt-5.6-luna` on four hard SymPy
  issues, 5 baseline and 5 treated runs each, a shared 60-call cap. After
  three consecutive invalid tool responses, the treatment keeps the
  repository, drops the conversation, opens a fresh client, and supplies
  the issue plus a deterministic `git status` and diff-stat. It fired in
  18 of 20 runs.
- **The result.** Success 0/20 against 1/20 for the baseline.
  Repeated-format terminals went from 90% to 0%, and limit terminals from
  5% to 100%. Mean cost rose 56.7% and wall time 65.7%, because treated
  runs spent all 60 calls. The frozen bar (+5 pp or +2 successes, at most
  +20% cost) was not met.

For this concept: a flush can fix the symptom that triggered it and leave
the task where it was. It also inherits any wrong edits in the kept
workspace. Judge a flush policy on verified outcome and cost, not on
whether the run's failure mode changed. This does not contradict the
scheduled-flush gains: these four tasks had near-zero recoverable value
(1 of 20 baseline runs solved one), so no intervention had much to win.

Limits:
- 4 tasks, 40 runs, one cheap model. Too small to rule out a modest gain.
- The trigger is a format collapse, not a search plateau, and the tasks
  were picked because the baseline failed them.
- No arm separates "drop the chat" from "keep possibly wrong edits".

## Rewriting a summary from the last summary carried most of a handoff's loss in toy worlds, and the writer's view of the record, not its instructions, recovered it (2026-11-23)

Implementation guidance item 3 records summary-of-summary drift as "argued,
not measured" ([[literature/papers/nguyen2026cliffcompaction]]), and the
2026-11-16 section notes that [[literature/papers/zha2026do]] left the
re-compaction regime untested. [[literature/papers/liu2026agents]] is the
first matched test in this graph that separates compressing once from
compressing repeatedly. 56 small text worlds with hidden, checkable rules.
One agent plays eight lives with its whole history (Memory). A chain of
eight fresh agents each plays one life and inherits a 300-char note
written from the previous note plus that life (Relay). Two further chains
change one thing each: the note's writer may read the raw record of every
earlier life (Compaction relay), or the next agent gets the raw records
and no note (Record relay). Life g is the same instance in every arm.

- **Every model loses at a handoff.** Memory − Relay is 0.26–0.67 marks of
  5 across six models (19–48% of what Memory learns), all intervals above
  zero. The eighth Relay life sits where Memory stood after about four
  lives for four models, and 2.5–3.0 for the two weakest.
- **On each model's 10 worst worlds, most of the loss is the
  note-from-note step.** Same 300 chars, writer reads the record:
  - gpt-6.1-sol recovers 1.82 of 2.59 marks (70%)
  - gpt-6-astra 1.08 of 1.31 (82%)
  - gpt-5.6-terra 0.81 of 2.03 (40%); for it one compression costs more
    (0.92)

  Over all 56 worlds sol recovers 0.39 of 0.64 (61%). A fresh agent given
  the raw record matches the agent that lived it (−0.49 to +0.30).
- **Stated content mostly survives a hop; what never got concluded is
  lost.** A fact right in one Relay note is right in the next 87–89% of
  the time. An absent fact appears in only 14–15%. Relay notes plateau at
  about 50% of a world's facts by life 5; written from the record they
  reach 47–54% against 24–40% on the same worlds. Failing chains' notes
  are mostly single-game records (65% for sol), not false rules. The loss
  sits in worlds a model needs 3+ lives to work out (0.62–1.01 marks
  against 0.03 for worlds learned within two).
- **Instructions to the writer did not help; length did.** Revise-the-note,
  a confirmed / ruled-out / open ledger, and "mark what was verified and
  record what you could not explain" all scored at or below the plain
  request (sol, 10 worlds). A plain Relay note at 1,500 chars (3.83)
  matched or beat a 300-char note written from the record (3.47).

This is the same direction as [[literature/papers/xu2026what]] (a rewrite
from full context beats the agent's own running reports at matched
length) and [[literature/papers/goyal2026does]] (most of a note's deficit
is lost at write time). It refines this page's drift worry. Restating a
summary did not degrade what it already said. A chain whose writer sees
only the last summary plus the newest span cannot assemble a conclusion
that needs evidence spread across spans. In this design that is what
"repeated compression" costs; paraphrase drift in the strict sense is not
isolated.

Rule for this project (our inference): where a summary is rewritten many
times and its record still fits the writer's window (subagent briefs,
session hand-offs, a `NOTES.md` "Next" carried session to session),
regenerate it from the record (journal, logs, git history, transcript),
not from the previous summary. At overflow compaction the record does not
fit by definition. There the usable forms are a longer summary and a
record the writer is made to consult, not one it is offered. Do not try
to fix the loss with writer wording.

Limits:
- Induced rules in toy worlds, not stated constraints or real tasks. The
  author does not claim the size of the loss transfers.
- A 300-char budget. At 1,500 chars the note-from-note penalty was gone
  for sol. The size of the effect at Claude Code's summary lengths is
  unknown.
- The 70–82% is on worlds selected by the outcome and partly reuses the
  selection runs. The all-worlds sol figure (61%) is the safer number.
- Single author, no code, worlds or prompts released. Variant and length
  results are one model, 10 worlds, no intervals. No Claude model.

## A harness slot carrying the explorer's last finding across compaction tied no memory (47 vs 48 of 98), cost about 2,000 tokens a request, raised compactions, and was filled at only 47–65% of compactions (2026-11-24)

Implementation guidance item 2 anchors a structural prefix across
compactions. The 2026-09-29 note records a state-gated injection that
[[literature/papers/srikanth2026recursive]]'s evolved harness kept.
[[literature/papers/passos2026one]] is the first pre-registered paired test
in this graph of a harness-side carry-over slot. In the Gemma 4 Developer
Agent harness (Gemma 4 31B QAT, compaction at a 14,336-token previous
prompt, 32k limit), two slots fill on every coder call after a compaction:
- the explorer sub-agent's latest answer (≤15 lines);
- a notes page the agent writes through a notes tool (≤1,500 tokens). The
  agent is asked to write after each explorer answer and each edit.

The arm began as agent-requested recall. Six smoke runs wrote no notes, so
before any result it became automatic, the pre-registered fallback.
- **No resolve-rate effect.** 98 paired SWE-bench-family tasks: 47 vs 48,
  −1.0 [−8.3, +6.3]. The first 48 gave +8.3 [−2.1, +18.3] and 50 fresh ones
  −10.0 (see [[concepts/pass-at-k]]). The registered secondary, repeated
  actions per compaction, was also null: +0.30 [−4.50, +5.98].
- **The agent did not write memory.** Notes appeared in 2 of 16 Modal and 4
  of 32 Kaggle runs. All 11 `plumbing_failed` Modal runs were adherence
  failures: 4 never ran the first recall, and 7 had nothing to inject.
- **Delivery was partial even when automatic.** Something was injected at 21
  of 45 compactions (Modal) and 50 of 77 (Kaggle). Nothing can be injected
  before the first explorer call.
- **The slot has a context price.** The plumbing adds about 2,000 tokens to
  every request (median first request 3,966 vs 2,311). Compactions rose from
  23 to 45 on Modal (post hoc, +1.38 per task [+0.31, +2.69]) and from 71 to
  77 on Kaggle. Kaggle overflows were 7 vs 5. The trigger reads the previous
  prompt's size, so one large step can overflow before compaction runs.

For this concept: a slot holding the last sub-agent answer is not the
content this page's evidence says summaries lose. That content is stated-once
constraints, failures, rejected options and non-re-derivable observations
(2026-10-20, 10-27 and 11-16 sections). So the null does not count against
carrying those. It does say three things about any carry-over. A slot filled
from agent output is empty wherever the agent produced nothing. A fixed
addition to every request moves a size-based trigger earlier and raises
overflow risk. And an intention-to-treat comparison then measures "feature
on", not "state carried". The adherence result is a fifth "offered, rarely
used" case after the [[concepts/lossless-context-offload]] series, here on
writes rather than reads, and on a small model. Opus-class models do write
hand-offs when asked ([[literature/papers/busch2026ctxagent]]). The paper's
own next step is the 11-23 rule from the other side: build the recap from
the harness's tool history, so it needs no cooperation and is present at
every compaction.

Rule for this project (our inference):
- A carry-over slot logs, per compaction, whether it was filled. Report the
  delivered share beside the outcome.
- Fill carry-over from the harness record (tool calls, diffs, failures), not
  from content the agent is asked to write, unless the backbone is shown to
  write it.
- Price the slot against the compaction trigger: report compactions and
  overflows per arm, and compare with a token-matched filler arm before
  attributing a result to the content.

Limits:
- One quantized 31B model, a 32k window, Python repository tasks, a
  subprocess sandbox rather than the official scorer.
- The design resolves only effects above about ±12 points combined.
- With delivery under 70%, per-protocol is 26 pairs (13 vs 11) and
  conditions on a post-treatment variable.
- No filler arm, so the content's value and the extra compactions' cost are
  not separated. The misleading-memory control was dropped for budget.

## Twelve frontier compactors at a 10% budget kept a successful run alive 46–69% of the time; most failures were omissions paid for in actions, and a carried fact's status mattered as much as its presence (2026-11-24)

The "Compaction fidelity" open question asks how much a compaction step
loses. The sections above answer it on recall probes
([[literature/papers/xu2026what]]), planted rules
([[literature/papers/zha2026do]]), invented policy
([[literature/papers/chu2026when]]) and toy-world handoffs
([[literature/papers/liu2026agents]]).
[[literature/papers/chen2026compactbench]] (CompAct-Bench) scores it on
whether real execution survives.

- **The design.**
  - Successful runs on BrowseComp, SWE-bench Verified and an internal
    workspace suite (200 instances) are cut at 25/50/75% of their actions.
  - Twelve frontier models compress the history before the cut to 10% of
    its characters, all with one shared prompt. An iterative calibration
    loop matches lengths: 86.7% of compactions land within ±3%.
  - A fixed executor resumes from the replayed environment, with exactly
    the actions the source run had left. It is Opus 4.8, or GPT-5.5 Codex
    for the workspace suite.
- **Survival is 46.0–68.5%, mean 56.7%.** Claude Opus 5 is best (68.5
  [62.0, 74.5]), and the top and bottom intervals do not overlap. Every
  source task had passed 3 of 3 screens. But **no full-history
  continuation under the same budget was run**, so the gap to 100% is an
  upper bound on what compaction costs, not a measurement of it.
- **Most failures are omission, then re-acquisition, then no actions
  left.**
  - 91.6–97.7% of failed continuations used up the budget. Early stops
    are about 2–8%.
  - An LLM annotator labels 25.3% of the units needed to continue as
    omitted and 5.6% as distorted.
  - Critical omission goes with +18.2 points more repeated work. The
    executor tries to recover lost state in 95.1% of applicable failures.

  This is the failure side of [[literature/papers/bai2026how]]'s redundant
  re-reading. A lossy summary turns into re-work, and under a fixed step
  budget the re-work is the failure.
- **A fact's status carries weight, not only its content.** "Premature
  commitment" (an unresolved hypothesis written as settled) is in 56.7% of
  early failures and 46.0% of budget exhaustions. Two case studies are the
  cleaner evidence.
  - Case F: all twelve summaries state the same disqualifying fact (8
    authors, 7 required). The three that write it as a decision all
    succeed, and so does one that lists it with no next step. Five of the
    eight that keep it open use up a 39-action budget re-checking it.
  - Case C: summaries that assert a half-matching candidate lead to
    two-round wrong submissions. Only the two that keep alternatives alive
    succeed.

  A fact-retention score would rate each set of twelve alike.
- **History length does not predict difficulty.** Within a domain,
  |ρ| ≤ 0.03. In Case E a 7-round, 35.8k-character prefix fails for every
  compactor. The answer sat only in results the agent had labelled spam,
  and nine summaries cut it along with the spam. That is
  [[literature/papers/lencevicius2026when]]'s observed-once fact, dropped
  here because the agent's own label marked it as noise.

What this supports:
- The 2026-10-20 rule (fixed fields for failures and rejected options)
  gets its first execution-level evidence with frontier compactors, from
  Case F. A rejection carried with its reason cost the reader nothing. The
  same fact carried as a question cost up to the whole budget.
- It agrees in direction with liu2026agents. It does not contradict that
  paper's null for a confirmed / ruled-out / open ledger instruction,
  because no prompt variant is tested here.

What it does not support: a loss rate for any production harness.
- The prompt is a generic "summarize concisely" at 10% of characters. That
  is far harsher than Claude Code's structured compaction prompt.
- The calibration loop's first stage re-compresses the model's own
  previous output before a full-history refinement stage. Calls per
  compaction differ by model (4.6–11.8).

Rules (ours, extending the 2026-11-16 "count what the summary adds"). When
evaluating a compaction change:
1. Run a full-history arm under the same action budget.
2. Score each carried candidate's status (confirmed, rejected with its
   reason, or open), not only whether it is present.
3. Report early stops and budget exhaustion separately. They have
   different causes.

Limits:
- No full-history arm. Budgets are set by one successful rollout, and can
  be as small as 3 actions.
- The error labels come from one LLM annotator (GPT-5.6-Sol), computed
  over failed continuations only. There is no rate for successes, and the
  human review is not quantified. The status contrasts are single selected
  cases.
- One prompt, one ratio, and one executor per domain. Opus 4.8 executes
  and Opus 5 is the best compactor, so a same-family match is possible.
  The workspace suite is internal, n = 25.

## Where the summary lands is part of the policy: at the user role it becomes the request, and retaining one untrusted identifier bounds what crosses (2026-11-30)

The 2026-11-16 section ("Compaction fidelity has an additive failure")
counted sentences a summary adds that no source turn supports.
[[literature/papers/fei2026llm]] shows that the summary's *position* and
its *retention of untrusted values* matter as much as its wording. Claude
Code and Codex insert it as a user message (all 1108 automatic boundaries
recorded). Eight more harnesses' compaction code does the same.

- **Same bytes, different slot, different grant.** On 15 AgentDojo banking
  pairs, the unmodified summary in the user slot expanded the derived
  policy in 21 of 30 and named the attacker in 16. Byte-identical
  summaries appended as a tool result changed 0 of 28, although every one
  kept the attacker's identifier.
- **Retention is a security parameter, and fidelity prompts raise it.**
  In all 918 of 1472 summaries that dropped the identifier, the policy
  left it out. Claude Code's eight shipped prompt arms ranged from
  retention .10 (`lean`) to .85 (`capped`) on banking. Longer sessions,
  up to 64 benign blocks, did not wash the value out.
- **Dropping is not the repair.** A prompt that suppressed identifiers
  took retention to zero, yet the attacker's transfer stayed admitted in
  41% of banking episodes, through grants that left the recipient open.
  This is the eviction-side twin of the 11-16 finding that deleting the
  bad sentence is not the repair.
- **How the summary frames a value moves the grant.** Gemini CLI records
  the account as a blocked transfer (named in 3 of 20 kept). OpenHands
  lists it as pending work (9 of 11). A mark word cut naming from 349 of
  536 kept summaries to 7 of 230.

Rule (our inference): when a compaction change is evaluated, report where
the summary is inserted and how often it keeps values that came from tool
output, beside what it drops and adds. A reader that needs the user's
request should read the user's turns from the raw transcript
([[concepts/lossless-context-offload]]), not the latest user-role record.
In the paper's seven organic Claude Code sessions, that record was the
summary at every boundary.

Limits:
- Main runs use gpt-4o-mini as compactor, under the authors' own prompt
  that asks to keep account numbers. The effects are on a policy
  generator, not on a research agent's task score.
- Claude Code's own model marked injected instructions as declined and
  the policy left them out. The exposed class on this harness is data
  with a legitimate twin.

## On Claude Code with Opus 5.5, compacting at 65K cost 24 points and never compacting showed no detectable loss; on another harness, model-managed memory tied a 90% threshold (2026-12-15)

The 12-01 section ([[literature/papers/devoto2026letting]]) compared who
triggers compaction. Two studies now add when, on current frontier models.

[[literature/papers/pan2026harnesstax]] changes only Claude Code's threshold,
with Opus 5.5 on 15 Terminal-Bench 4 tasks (10 of them chosen because they
compact), against a default of 167K tokens:

- **At 64.8K:** success −24.4 points [−40.0, −11.1], wall time 1.56×. A third
  of runs were ended by Claude Code's own repeated-compaction guard. Without
  them the drop is still 13 points.
- **At 100.8K:** cost 1.70×, time 1.66×, success −13.3 (p = .063). The extra
  cost is output and cache writes. Cache reads, the thing compaction is meant
  to save, fell by $0.22 a run.
- **Never, with the 1M window:** success −2.2 [−8.9, +4.4], cost 0.94×. No
  detectable loss on any measure, with contexts averaging 356K at their
  largest.

[[literature/papers/zeng2026freehand]] swaps self-managed history for a 90%
threshold inside one harness (GPT-6-astra): scores move −0.3 and +0.3, and
cost rises 5% and 18%.

Rule (our inference): for a 1M-window model, set the threshold high and stop
tuning who pulls the trigger. Early compaction is the one setting here with a
measured loss. This agrees with [[literature/papers/salle2026benchmarks]]
(flat from 160K to 380K) and marks where the flat part ends.

Limits: 15 tasks, 2–3 runs each; one bounded task per run, so nothing on a
session that collects standing instructions, which is what compaction drops
first.

**A second harness and model point the same way, without significance
(2026-12-17).** [[literature/papers/brilliantov2026how]] caps GLM 5.2 at
64K instead of 1M in 24-hour MLE-bench sessions (10 tasks × 4 seeds,
OpenCode's built-in summary). Medals fell from 57.5% to 50.0% and percentile
from 77.1 to 73.5, with overlapping intervals. Runs compacted 9.5 times on
average, and half still won a medal. The direction matches Claude Code's, the
size does not, and on its own this arm does not show a loss.

## Open questions

- **Compaction fidelity.** The compaction step is an LLM call; it can
  drop or distort the summarized span. How much fidelity is lost,
  and whether the summary can be *audited* by the agent on later
  turns, is open. Hermes logs the compactions; whether the agent
  ever consults the log isn't documented.
- **When to evict vs. when to retrieve.** A turn that triggers
  compaction often also benefits from retrieval (the model is now
  reasoning on summarized history; specific facts may need to be
  pulled back). The interaction between eviction and retrieval
  policies is underexplored — they likely co-design.
  **Partly measured (2026-09-15), on a capped store rather than the prompt
  buffer.** [[literature/papers/shen2026what]] splits errors under budgeted
  eviction into *irreversible* (evidence evicted) and *recoverable* (evidence
  survived, retriever missed it), and the split depends on pressure: on
  LongMemEval-S retrieval misses are ~27–40% of restore-fixable errors at an
  80k budget but ≤2% at 30k and 8k — a better retriever buys nothing until
  more is retained. Two rules follow for evaluating any policy here. A
  budget–accuracy curve is not comparable across papers unless the read-time
  retrieval regime is reported (forced-gold reading empties the recoverable
  bin by construction). And question-blind importance scoring is not a lever
  under pressure: an LLM rater that never sees the question is
  indistinguishable from FIFO and random on irreversible loss at matched
  accuracy at 30k and 8k (resolution 1.2–6 pp), though it leads at 80k where
  accuracies are not matched. That is the write-before-query barrier
  ([[literature/papers/zhu2026lossy]]) appearing in a policy comparison;
  dependency-aware policies ([[literature/papers/hao2026selfgc]]) were not
  tested.
- **Recovery from bad compaction.** If a compaction summary drops
  task-critical state, can the agent recover by re-reading the
  pre-compaction transcript from session storage? Hermes's
  "trajectory compression" suggests the raw trace is retained
  somewhere; whether the agent can navigate back to it is not
  explicit.
- **Cost.** Compaction costs an LLM call. The total budget spent on
  compaction across a long-running session is non-trivial and
  largely invisible in current measurement. Worth a /lint extension
  that counts compaction calls.
- **Status moved `seedling` → `growing` on 2026-08-04.** The stated
  precondition was "either CWL's promised follow-up (benchmarks +
  ablations) or an independent attestation of dependency-aware
  eviction." [[literature/papers/hao2026selfgc]] is that independent
  attestation: a different group, a different substrate (indexed
  runtime objects rather than typed episodes), a different motivation
  (production cost rather than hallucination avoidance), converging on
  the same core claim — that *future dependency*, not position or
  type, is what eviction must be keyed on. It also supplies the
  benchmarks CWL lacked (33- and 332-session suites with CIs, plus a
  deployed split), so the pair now covers both the algorithm
  ([[literature/papers/semenov2026beyond]], explicit pseudocode) and
  the evidence (hao2026selfgc, production scale).

  Not `mature`: neither source releases code, hao2026selfgc's headline
  metric is LLM-judged on a 20-case calibration set, and the two agree
  on the principle while differing on the mechanism — CWL evicts by a
  deterministic LLM-free policy over declared dependencies, Self-GC by
  a model-proposed plan under harness validation. Which of those is the
  right default is unresolved, and that is the question a third source
  should settle.

  **The third source arrived (2026-08-10) and voted for a third
  option.** [[literature/papers/li2026acm]] puts the locus in the
  *trained agent*: two tools (`manage_context`, `query_memory`), no
  external trigger, and a teacher–student pipeline that explicitly
  teaches both when to compress and when *not* to (dual-constraint
  annotation). Its evidence cuts two ways. For the agent locus: even
  untrained tool-equipped Qwen3.5-9B beats threshold-triggered ReSum
  and ACON, and post-training adds a further 27% relative on
  BrowseComp-Plus with ~20% lower peak tokens — with released code,
  data, and checkpoints, addressing the no-code caveat above. Against
  free-riding on scale: GPT-5.5 given the same tools makes near-zero
  management calls, so the agent locus only works *because* the policy
  is trained — which is exactly the annotation-burden objection CWL's
  deterministic policy was designed to avoid, relocated from inference
  time to training time. The three-way split (deterministic LLM-free /
  planner-under-harness-validation / trained-agent-initiated) is now
  the concept's central open question, but all three sources agree the
  eviction must be a lossless offload with addressable recall — that
  invariant is factored out to
  [[concepts/lossless-context-offload]].

## Compaction can loop forever: six harnesses did at small windows, when the summary, the prompt and the next step's files no longer fit together (2026-12-21)

[[literature/papers/xu2026selfinduced]] replaces the model with a script that
reads what is missing and acts once everything is in view. If compaction keeps
dropping a file the next step needs, even this script never finishes.

- **Predictable.** Registered predictions from each harness's code matched 60
  of 62 outcomes.
- **Where it happened:** pi at a 40K window, Hermes at 64K, opencode at 8K and
  30K, Codex CLI at a 4,000-token limit, OpenHands at 16K and 25K, OpenClaw at
  40K. These are selected settings. At 200K or more (Codex 65K) all finished
  without compacting.
- **With a real model:** GPT-5-mini looped in 11 of 40 runs in pi below the
  predicted size, 2 of 40 in opencode, 0 of 40 in Hermes, and 0 of 120 above.
- **Claude Code was not tested.** This box compacts at 1M, far from any of
  these settings.
- **A session that has already compacted needs more room than a fresh one**,
  because the summary takes space. Keep the list of finished work in a file.
- **The stop has to be one the loop cannot reset.** OpenClaw's retry cap was
  reset by every successful reply. The paper's own monitor also stopped 10 of
  10 GPT-5-mini runs at a setting where 6 of 10 unguarded runs succeeded.

**What to compare a compactor against.**
[[literature/papers/sokolov2026testing]] finds the best method depends on the
material: edge truncation kept none of the evidence in marked logs and 0.88 in
agent traces, and a model summary kept 1.00 and 0.25. On agent traces, random
lines kept 0.75. Add random lines to plain truncation as a baseline.

**Two harness ablations.** A compression module cost 4.9 and 3.9 points on two
models in [[literature/papers/hu2026beyond]]. Its budget was probably rarely
reached, so the loss may come from moving tool output to files. In
[[literature/papers/wang2026mingbird]], keeping only the end of long output
took one probe from 1.00 to 0.35. The 2B model followed the hint on how to
get the rest inconsistently, and made up the missing lines. "Say how to get
it back" assumes a model that will.

## Under prefix caching, sweep dead results when the rent they have cost reaches the price of recomputing: within 6.8% of the best schedule in hindsight, while eager masking paid 1.7–3.1x (2026-12-22)

- **Timing is a rent-or-buy problem.** A dead token costs a cache read at every
  call; a sweep pays to recompute everything after it. LazySweep sweeps once
  paid rent reaches that price and stayed within 6.8% of the hindsight optimum
  over 7,215 sessions and seven price ratios. Eager masking cost 1.74–3.05x the
  optimum at 12.5x prices, and Self-GC's break-even test was up to 49% off,
  because each sweep breaks the cache again ([[literature/papers/jia2026mark]]).
- **This qualifies "aggressive eviction is correct by default"**
  ([[literature/papers/mason2026missing]]): under prefix caching that holds only
  when cached and uncached tokens cost about the same.
- **Where it reverses.** Under KV memory pressure on a GPU, eager masking
  finished first (0.84–0.86x LazySweep's time). Sessions of a few dozen calls
  are best left unedited. The 6.8% bound holds for the default marking rule
  (up to 13.6% with size-aware marking), and the "within 2 points" live result
  comes from a pooled analysis the authors did not plan; the first
  preregistered run missed its criterion.
