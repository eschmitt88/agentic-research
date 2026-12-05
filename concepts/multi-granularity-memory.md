---
kind: concept
name: "multi-granularity-memory"
status: seedling
added: "2026-06-23"
source_papers:
  - yu2026hmem
  - sun2026rethinking
  - omri2026agent
  - pham2026memorai
  - kerestecioglu2026human
  - xu2026single
  - lin2024towards
  - pham2026rethinking
sources:
  - "[[literature/papers/yu2026hmem]]"
  - "[[literature/papers/sun2026rethinking]]"
  - "[[literature/papers/omri2026agent]]"
  - "[[literature/papers/pham2026memorai]]"
  - "[[literature/papers/kerestecioglu2026human]]"
  - "[[literature/papers/xu2026single]]"
  - "[[literature/papers/zhou2026ready]]"
  - "[[literature/papers/ji2026memory]]"
  - "[[literature/papers/xu2025amem]]"
  - "[[literature/papers/gao2026mempoison]]"
  - "[[literature/papers/tang2026memory]]"
  - "[[literature/papers/lee2026minteval]]"
  - "[[literature/papers/mason2026missing]]"
  - "[[literature/papers/zhu2026lossy]]"
  - "[[literature/papers/yu2026recursive]]"
  - "[[literature/papers/goyal2026does]]"
  - "[[literature/papers/li2026autorecsys]]"
  - "[[literature/papers/lin2024towards]]"
  - "[[literature/papers/pham2026rethinking]]"
used_by: []
related_concepts:
  - "[[concepts/agent-native-memory]]"
  - "[[concepts/selective-memory-retrieval]]"
  - "[[concepts/context-eviction-policy]]"
  - "[[concepts/structured-world-model]]"
  - "[[concepts/verified-memory-writes]]"
related_experiments: []
tags: [memory, granularity, retrieval, knowledge-organization, consolidation, multi-store]
---

# multi-granularity-memory

## Definition

An agent's memory is stored at **several coexisting levels of grain
simultaneously** — raw segments / turns, atomic facts, synthesized
summaries, keywords; or working / episodic / semantic tiers — and
retrieval *selects or weights across those grains per query* rather than
reading a single flat store at one fixed resolution. The two load-bearing
moves are (1) **constructing** the same experience at multiple
granularities and associating them, and (2) **routing** retrieval to the
grain that fits the current query.

## Why it matters here

Single-granularity memory is a recurring failure mode. Store everything
raw and retrieval drowns in noise and token cost; store only summaries and
the fine detail a later query needs is already gone. Across six
independent attestations the same fix recurs — keep multiple grains and
decide which to read at query time:

- **xu2026single (MemGAS, ICLR 2026)** is the cleanest anchor: four
  co-stored granularities (session / turn / summary / keyword), a
  cross-granular GMM **association graph**, and an **entropy-based router**
  that weights each grain by the certainty of its similarity distribution.
  It shows single-granularity retrieval is the failure mode and supplies
  the canonical mechanism.
- **kerestecioglu2026human** gives the cognitively-motivated version: three
  biological tiers (PFC hot-cache → hippocampal episodic → neocortical
  semantic graph) with **consolidation between tiers** and lifecycle
  mechanisms (sleep-phase consolidation, engram maturation,
  reconsolidation).
- **yu2026hmem**, **sun2026rethinking** (raw segments / atomic facts /
  synthesized granularities), **omri2026agent** (per-turn / session / topic
  construction granularity), and **pham2026memorai** (multi-granularity +
  graph retrieval) are the corroborating attestations from distinct groups
  and venues.
- **xu2025amem (A-Mem, NeurIPS 2025)** attests the *write-side* half
  (guidance #1) from the Zettelkasten direction: every stored experience
  is constructed at multiple representations up front (raw content +
  LLM-generated keywords, tags, and contextual description, jointly
  embedded), and its 85–93% per-question token reduction vs flat-context
  baselines is the efficiency case for paying construction cost at write
  time.
- **ji2026memory (MRAgent, ICML 2026)** adds the third routing paradigm:
  where MemGAS routes by entropy and H-MEM by hierarchy, MRAgent
  *reconstructs* — the grains (episodic / semantic / topic layers over a
  Cue–Tag–Content graph) are traversed by LLM reasoning inside the
  retrieval loop, with intermediate evidence redirecting which grain is
  read next and a sufficiency judgment deciding when to stop. Comes with
  an expressivity proof (active/stateful retrieval strictly contains
  passive) and a cost result worth quoting: tag-gated access to grains
  *cut* per-sample tokens to 118k vs 245–632k for flat or
  summarize-everything baselines — multi-granularity as an efficiency
  mechanism, not just a recall one.

For this project the pattern maps directly onto the knowledge graph: a
concept note already exists at several grains — the one-line `index.md`
pointer, the `## Definition`, the full body, the `sources:` list, the git
history. A retrieval policy that pulls the *right grain* for the query
(definition for a quick check, full body for synthesis, history for "how
did this claim change") is the read-side counterpart to
[[concepts/selective-memory-retrieval]].

## Implementation guidance

1. **Construct at multiple grains at write time.** When an experience is
   stored, also derive and link its coarser forms (a summary, keywords) so
   the coarse grain exists *before* it is needed — don't summarize lazily
   at read time.
2. **Associate across grains, don't silo them.** MemGAS's GMM graph and
   the human-memory consolidation links both make the point: the grains
   must be cross-referenced so retrieving one can surface its neighbors at
   other resolutions.
3. **Route, don't concatenate.** Weight or select grains per query
   (entropy of the match distribution is one concrete signal); dumping all
   grains into context reintroduces the single-store noise problem.
4. **Bound each grain independently.** The fine grain needs an eviction /
   consolidation policy ([[concepts/context-eviction-policy]]) or it grows
   unbounded; the coarse grain is cheap to keep. Different grains warrant
   different retention budgets.

## The hierarchy, with an eviction policy and a fault mechanism per level

[[literature/papers/mason2026missing]] states this concept in its strongest
form by borrowing the OS memory hierarchy wholesale. The granularity levels
are not just sizes; **each level has its own eviction criterion and its own
fault mechanism**:

| Level | Contents | Eviction | Fault |
|---|---|---|---|
| L1 | generation window | — | — |
| L2 | working set (pinned) | pressure-based | re-read |
| L3 | session history | age-based | summary expansion |
| L4 | cross-session memory | LRU / relevance | retrieval query |
| Storage | full corpus | none | search + ingest |

That table is the useful artifact. A granularity tier without a stated
eviction rule silently becomes permanent, and a tier without a fault path is
write-only — the two failure modes this concept exists to prevent. The
paper's framing of the payoff is also sharper than "more tiers help": "the
context limit does not disappear — it becomes the L1 cache size. The total
addressable memory is unbounded. System performance is determined by **hit
rates at each level**, not by L1 capacity alone." Which is the argument
against the field's actual response to context pressure: growing the window
from 4K to 32K to 128K to 1M "is the equivalent of building machines with
more physical RAM instead of inventing virtual memory. It works but does not
scale," because attention is quadratic and even million-token windows fill
and degrade.

Honest scope: L1 and L2 are implemented and evaluated, L3 (rolling
compaction with declared losses) is implemented but not evaluated at scale,
and L4 (cross-session persistent memory, retrieved by graph traversal or
similarity) is design only — which is precisely the tier this project's
`literature/` + `concepts/` graph occupies. The hierarchy above is therefore
a map with our own level unmeasured.

## Connections

- **[[concepts/selective-memory-retrieval]]** is the read-side dual:
  multi-granularity-memory says memory exists *at several grains*;
  selective-memory-retrieval says *when and which* to consult. MemGAS's
  entropy router is literally an instance of both — uncertainty-gated
  selection *across granularities*.
- **[[concepts/agent-native-memory]]** is the write-side substrate:
  agent-native-memory says memory is a first-class self-managing
  subsystem; multi-granularity is one axis along which that subsystem is
  organized.
- **[[concepts/context-eviction-policy]]** is what keeps the fine grain
  from exploding; consolidation-between-tiers (kerestecioglu2026human) is
  eviction reframed as promotion to a coarser grain.
- **[[concepts/structured-world-model]]** — the coarse semantic grain is a
  compressed world model the agent reasons over without re-reading raw
  history.

## Pick the granularity at query time, and make the tiers point at each other

[[literature/papers/zhu2026lossy]] runs this concept in its more
interesting form: the granularity is not fixed at write time but chosen
**per query**, framed as "an inference-time evidence allocation problem —
retrieve the lowest-cost memory granularity that still provides sufficient
evidence for faithful, auditable answering."

Two results are worth carrying:

- **The links between tiers matter more than the tiers.** With provenance
  pointers from summary units to their source raw pages, escalated queries
  score 81.7%; replacing them with global BM25 retrieval over the same raw
  store drops that to 77.5%, with the cheap path unchanged. A tiered store
  without back-pointers gets most of the cost saving and little of the
  fidelity.
- **A mediocre selector still captures most of the benefit.** The trained
  router's standalone classification F1 is only ~40.6% — it escalates 39%
  of queries to catch 71.7% of the hard ones — yet end-to-end accuracy
  lands at 0.851 against a 0.873 raw-only ceiling, at 54% fewer input
  tokens. The architecture is forgiving because the escalation path
  recovers what the summary tier lost. Useful calibration: the value here
  is in *having* an escalation path, not in routing to it precisely.

## Open questions

- **Who picks the grain set?** All six sources hand-design the granularity
  ladder (turn / summary / keyword, or working / episodic / semantic).
  Whether the optimal set of grains can itself be learned or evolved
  (cf. [[concepts/evolutionary-expansion]]) is open.
- **Grains can differ in *kind*, not only in resolution.**
  [[literature/papers/tang2026memory]]'s ladder is L1 grounded step
  traces → L2 induced procedural policies → L3 declarative environmental
  cognition. That is not a compression ladder: L2 is a *procedure* and L3
  is a *model of the environment*, neither of which is a summary of L1.
  It suggests the concept's framing (same content at several
  resolutions) may be a special case of a broader one — several
  representations of different type, associated by evidence links. Its
  flat-memory ablation is also the strongest quantitative argument in the
  cluster that the ladder is load-bearing rather than decorative:
  collapsing it drops information-retrieval Pass@1 from 26.15 to 10.77,
  below several baselines, while *increasing* cost.
- **Routing signal robustness.** Entropy of a similarity distribution is
  cheap but proxy; whether it degrades on adversarial or out-of-distribution
  queries (where confident-looking matches are wrong) is untested.
- **Cost accounting.** Constructing every experience at N grains multiplies
  write cost; none of the sources fully account for the construction
  overhead against the retrieval-quality gain.
- **Grain choice is also a security parameter — with an unresolved sign.**
  [[literature/papers/gao2026mempoison]] measures poisoning resistance
  across three substrates and finds it tracks granularity: a decomposed
  fact store is most robust (56.6% behavioral corruption), hierarchical
  notes intermediate (63.1%), flat chunks worst (67.9%). The mechanism is
  "decomposition-induced dilution" — breaking an entry into atomic facts
  dissolves an injected payload that survives intact in a raw chunk, and
  summarization attenuates it partially. That is a second, independent
  argument for a design this concept already favours on retrieval
  grounds.

  But the sign is not uniform, and the same paper supplies the
  counter-case: its hardest attack class works by *splitting* a payload
  across several individually plausible records that only become harmful
  when co-retrieved. Fine granularity dilutes single-record poisons and
  is the native medium for compositional ones. Whether decomposition is
  net protective depends on which attack class dominates, and no source
  yet measures the tradeoff directly — worth resolving before treating
  fine grain as a safety win.

## A hierarchy over a document helps only when its levels are the document's own sections, and the header path is the coarse grain worth keeping (2026-12-05)

[[literature/papers/lin2024towards]] (ZenDB) gives a non-agent but
controlled data point for the construction half of this concept, on
document collections rather than agent experience. Two hierarchies
competed under the same GPT-4-32k answerer and the same queries (27, over
3 PDF collections):
- **RAG_tree:** LlamaIndex fixed-size leaf chunks with recursive LLM
  summaries above them, retrieving one root-to-leaf path.
- **ZenDB's tree:** levels recovered from the documents' own header
  formatting. Each node's summary is its header path, an extractive
  summary, and the one sentence most similar to the query.

The chunk-summary tree did no better than flat 128-token chunks. Precision
and recall were 0.51 / 0.38 for both on papers. On civic agendas they were
0.20 / 0.04 against 0.12 / 0.13. The section-derived tree scored 0.72 /
0.53 and 0.73 / 0.84. It also used fewer tokens than RAG_tree on all three
sets.

- **Grain boundaries matter more than having grains.** A recursive-summary
  ladder whose leaves ignore semantic boundaries reproduces the
  flat-store failure. This refines guidance #1: derive the coarse grain
  from the source's own structure where it has one.
- **The cheapest grain carried most of the weight.** The ablation values
  are read off bar charts, so they are approximate. Dropping the header
  path (the node's and its ancestors' headings) cost about 0.15–0.23
  precision on two of three sets. Dropping the extractive summary cost
  about 0.01–0.05. Dropping the query-scoped top-1 sentence cost about
  0.35–0.45. So the best summary combined a structural grain with a fine
  grain retrieved per query, routed top-down. That is the
  [[literature/papers/zhu2026lossy]] pattern of escalating to finer
  evidence, applied inside one document.
- **For this hub (our inference).** Concept and literature notes already
  have stable `##` headers. A reader that descends by header path and
  then pulls the best-matching sentence within a section is the measured
  recipe. Embedding whole notes or fixed chunks is the recipe that lost.

Limits: one run, no chunk-swap ablation inside ZenDB, and the RAG
baselines retrieved at most 5% of each document. The paper's "hierarchy"
advantage is partly a budget advantage (ZenDB used 1.4–1.8× RAG_seq's
tokens).

## The grain set chosen by the LLM per document, top-down, beat embedding-clustered levels, and the hierarchy's construction cost is accounted in full (2026-12-05)

[[literature/papers/pham2026rethinking]] (Periplus, CIDR '27) is a
document index rather than agent memory. It speaks to two of this
page's open questions.

- **Who picks the grain set?** Here the LLM does, per document. Per-chunk
  proposals are merged into root overview → categories → (grouping
  nodes) → subjects with evidence-linked fields. Grains carry content at
  every level, so routing can stop early, like a covering index. In the
  one comparison reported, top-down LLM categories scored 55.5% against
  47.1% for levels built by recursively clustering leaf embeddings. The
  authors' explanation is that similarity "clusters nearby facts but
  scatters the context that jointly answers a single question". The
  dataset and n are not stated. Embeddings are still used *inside* a
  category to split and merge groups, so the design is "the LLM picks
  the top grains, similarity orders the rest".
- **Routing is per level, by reading.** Each step is a short LLM call
  over child descriptors of ~120 chars, with a 4,000-char routing budget.
  That fixes fanout at 33, so a descent reads logarithmically many
  pages. Subject-to-subject links let a query move sideways across
  categories without re-descending. This is a fourth routing paradigm
  beside entropy (MemGAS), hierarchy (H-MEM) and reconstruction
  (MRAgent): **a budgeted read-and-choose descent**.
- **Construction cost, accounted.** Build vs answer input tokens are
  reported separately: 6.4M + 4.4M for 885 narrative questions, and
  4.2M + 2.8M for 410 contract questions. The total is ~70% below a
  stateless pipeline at equal accuracy (within 1–4 questions, single
  run). This answers the "none of the sources account for construction
  overhead" open question for one system. Building the hierarchy cost
  more than answering from it.
- **Back-pointers.** Every field links to its source span, and a "not
  found" falls back to that chunk (18% of questions). This agrees with
  [[literature/papers/zhu2026lossy]]'s finding that links between tiers
  carry fidelity. The fallback is not ablated here, so it adds no
  effect size.

Limits: one document per hierarchy, one model, no intervals. Forcing
global balance across categories is said to hurt accuracy, but no
number is given.
