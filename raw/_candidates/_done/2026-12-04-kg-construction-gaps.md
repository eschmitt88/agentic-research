---
kind: candidates
topic: "agent-built knowledge structures: entity resolution, schema up front vs emergent, extraction over domain or technical documents, typed graph vs tables + agentic search"
discovered: 2026-12-04
source: discover
n_requested: 20
n_returned: 18
partially_curated: 2026-12-04   # 4/18 ingested as concept seeds
curated: 2026-12-05
---

# Triage: knowledge-graph construction gaps

> **Partially curated — 2026-12-04.** Recommendation 1 was applied (Eric,
> by voice): [[concepts/write-time-structure-commitment]] was seeded from
> items 1, 2, 7 and 14, which are ingested (see `## Curation` at the end).
> Recommendations 2 and 3 are **held**: no harvest side-pass and no cs.DB
> category, and the digest skill is unchanged. Items 3–6, 8–13 and 15–18
> remain uncurated for the next `/curate` sweep.

The question: when an agent builds a knowledge structure from a document
collection, what does the literature say about (a) entity resolution across
documents, (b) a schema designed up front vs one that emerges from the model,
and (c) extraction over domain or technical document collections, and how
does a typed graph compare head-to-head with tables plus agentic search? The
hub could not answer any of the three parts or the head-to-head.

Scope: agent-built knowledge structures are in scope for the hub (Eric,
2026-12-04). Every entry below was checked against its arXiv abstract (export
API, 2026-12-04) unless marked otherwise. No numbers come from memory.

## Why the gaps exist

**Short answer: none of the three was surfaced and then declined. None was
surfaced at all.**

Counts:

- **Candidates.** Across 31 closed candidates files in `_done/` (200 ranked
  entries plus near-miss tables), zero entries mention entity resolution,
  entity linking, coreference, ontology, schema-guided or schema-free
  extraction, GraphRAG, text-to-SQL, or information extraction. "Knowledge
  graph" appears 7 times in 5 files, always meaning agent memory or this repo.
- **Queries.** Of the 28 queries recorded in `queries:` frontmatter (the May
  and June digests), 2 mention "knowledge graph", both as long-horizon agent
  memory. None of the scenario queries recorded in later digest bodies
  touches graph construction or extraction.
- **Declines.** None. The nearest are three memory-vs-naive-RAG papers
  (2610.29823, 2610.30755, 2610.34073), declined on 10-26 and 11-02 as
  chat-memory benchmarks. They compare designed memory with flat retrieval,
  not graphs with tables.
- **Library.** Of 410 literature notes, none mentions entity resolution,
  linking or coreference, schema-free or schema-guided extraction, or
  information extraction. Three mention GraphRAG-family systems, only as
  baselines. The only notes that bear on (b) and (c) are `goyal2026does`
  (a fixed-schema KG is immune to a writer swap) and `cao2026agentsk1`
  (a typed graph built from PDFs, with page-level provenance).
- **Missed in-window papers.** None of the papers found below is in the
  graph or in any candidates file. Two were inside a digest window and in a
  harvested category, so the digest dropped them: 2610.37728 (cs.IR, 27 Oct)
  and 2611.24887 (cs.CL, 18 Nov). 2611.31679 (23 Nov) is cs.DB only, a
  category the harvest doesn't pull.

Mechanisms, in order of weight:

1. **The digest's themes are self-referential.** `/digest` builds its fronts
   from existing `concepts/` tags and the NOTES.md tail. No concept is about
   building knowledge structures, so the theme never enters a query. Since
   September the fronts have been evaluation integrity, enforcement, stall
   and halt, compaction, and acceptance gates.
2. **The harvest filter excludes these papers by construction.** Since
   September the digest has pulled whole arXiv categories and kept only
   papers with an agent or harness term, **at least three research-loop
   terms**, and no domain-application term in the title. KG-construction and
   entity-resolution papers have no research-loop terms, and extraction
   papers usually name their document domain in the title.
3. **The category list leaves out cs.DB.** The harvest pulls cs.AI, cs.LG,
   cs.CL, cs.SE, cs.MA, cs.HC, cs.IR, cs.DL, cs.CY, cs.NE and stat.ML.
   Document-analytics work (ZenDB, DocETL, UDA-Bench, Periplus) is cs.DB
   primary.
4. **Scope wording.** CLAUDE.md scopes the hub to research-agent
   architecture and excludes only pure software-engineering agents. The
   knowledge-organization MoC explicitly invites "agent-readable
   knowledge-graph synthesis", but nothing named construction itself.

Verdict per gap:

- **(a) Entity resolution: blind spot.** It was never surfaced. It falls
  within scope as a write-side operation on an agent's knowledge store, next
  to `verified-memory-writes` and `skill-library-lifecycle`.
- **(b) Schema up front vs emergent: blind spot.** It is the substrate-layer
  question behind `structured-world-model`, the `llm-wiki-pattern` schema
  file and `goyal2026does`. It was never queried.
- **(c) Extraction over domain or technical document collections: blind
  spot.** How an agent turns a document collection into fields, tables or
  graph nodes with provenance, and how accuracy varies by source type, was
  never queried. **The graph-vs-tables-plus-agentic-search head-to-head is
  also a blind spot**: a general read-side architecture question that was
  never surfaced.

## Recommendation (1 applied 2026-12-04; 2 and 3 held)

1. **Seed the front, don't widen the filter globally.** The cheapest lever is
   a concept. Once a concept on schema commitment or resolve-on-write exists,
   the digest's self-referential theming picks it up by itself. Items 1, 7
   and 14, plus 2 for the entity-resolution side, are the natural seed
   sources.
2. **Add one capped side-pass to the harvest.** Run it on agent or LLM terms
   plus knowledge-graph construction, entity resolution, schema induction,
   GraphRAG or document-to-SQL terms, without the three-research-loop-terms
   rule, and give it 2–3 of the 20 slots.
3. **Add cs.DB to the harvest categories.**

---

## Ranked candidates

### (a) Entity resolution

## 1. Less is More: Denoising Knowledge Graphs For Retrieval Augmented Generation (DEG-RAG)

- url: https://arxiv.org/abs/2510.14271
- type: paper
- summary: Entity resolution plus triple reflection on LLM-built KGs. The
  authors call it the first systematic evaluation of entity resolution for
  LLM-generated KGs (blocking, embeddings, similarity, merging); it shrinks
  graphs and consistently improves QA across Graph-RAG variants. Code:
  github.com/157114/Denoise.
- reason: The direct evidence that an LLM-built graph without entity
  resolution is a worse graph. When an agent builds a graph, resolution is
  part of it, not an add-on.
- verified: page

## 2. Match, Compare, or Select? An Investigation of Large Language Models for Entity Matching (ComEM)

- url: https://arxiv.org/abs/2405.16884
- type: paper
- summary: COLING 2025. Across 8 entity-resolution datasets and 10 LLMs,
  selecting among candidates beats pairwise yes/no matching. A compound
  pipeline (a medium LLM filters, a strong LLM selects) is cost-effective.
  Code: github.com/tshu-w/ComEM.
- reason: An entity-resolution recipe that works on extracted table rows,
  with no graph needed.
- verified: page

## 3. KGGen: Extracting Knowledge Graphs from Plain Text with Language Models

- url: https://arxiv.org/abs/2502.09956
- type: paper
- summary: An LLM triple extractor with iterative clustering of equivalent
  entities and edges, plus the MINE benchmark. It reports "far superior
  performance" over existing extractors. Released as `pip install kg-gen`.
  NeurIPS 2025 per the conference listing.
- reason: A reference implementation of resolve-while-extracting.
- verified: page

## 4. Inside CORE-KG: Evaluating Structured Prompting and Coreference Resolution for Knowledge Graphs

- url: https://arxiv.org/abs/2510.26512
- type: paper
- summary: ICDM 2025, on legal case documents. Removing coreference
  resolution raises node duplication by 28.25%; removing domain-guided
  structured prompts raises noisy nodes by 73.33%. These are graph-quality
  metrics, not QA. Code: not stated in the abstract.
- reason: A domain-document ablation that sizes the duplication problem.
- verified: page

## 5. Ground, Iterate, Trace: Decomposing AI Research Ideation (CAR)

- url: https://arxiv.org/abs/2611.24887
- type: paper
- summary: A research-ideation agent that builds a semantic KG from
  retrieved literature and uses graph-retrieval tools. In a ten-condition
  ablation, no methodological-novelty contrast survives correction for
  multiple comparisons, and "the results do not establish a consistent
  quality benefit from explicit operators beyond free-form iteration". Code:
  not stated in the abstract.
- reason: On-mission (a research agent) and in the 11-23 window, but the
  digest missed it. The abstract does not describe its entity-merge step; a
  search snippet says it resolves entities across papers, and that is
  unverified.
- verified: page

### (b) Schema up front vs emergent

## 6. Context Matters: Evaluating LLM-Generated Knowledge Graph Schemas

- url: https://scholarcommons.sc.edu/aii_fac_pub/641/
- type: paper
- summary: Garimella, Marwah, Jain, Bansal and Sheth; AAAI Fall Symposium
  (ATRACC) 2026; no arXiv ID, no code found. Under the same 1-hop retrieval,
  a schema-free KG closes an 86-point gap between the best schema-guided
  condition and the unstructured-retrieval ceiling. The cause is relations
  discarded during schema-guided extraction. Data: BioRED (600 abstracts)
  and a 50-record MedHop QA ablation.
- reason: The sharpest measured cost of a fixed schema: it loses whatever it
  doesn't name. Small QA set.
- verified: page (abstract read by a fetch subagent; PDF not read)

## 7. AutoSchemaKG: Autonomous Knowledge Graph Construction through Dynamic Schema Induction from Web-Scale Corpora

- url: https://arxiv.org/abs/2505.23628
- type: paper
- summary: Extracts triples and induces the schema together from 50M+
  documents. Induced schemas reach 92% semantic alignment with human-crafted
  ones, and it beats baselines on multi-hop QA. Code:
  github.com/HKUST-KnowComp/AutoSchemaKG. An ACL 2026 listing appears in
  search; the abstract page does not state the venue.
- reason: The strongest case that an emergent schema can match a designed
  one.
- verified: page

## 8. Traceable Context-Enriched Knowledge Graph Generation with Induced Schemas (TRACE-KG)

- url: https://arxiv.org/abs/2604.03496
- type: paper
- summary: LoG 2026. A middle path: it induces a reusable schema from the
  data, with qualifiers for conditional relations and full traceability to
  source evidence. The abstract states that schema-free methods fragment
  "especially in long technical documents". No numbers in the abstract.
  Code: github.com/mosadddeq01/TRACE-KG.
- reason: Closest in shape to an agent building a graph over long technical
  documents with provenance.
- verified: page

## 9. DIAL-KG: Schema-Free Incremental Knowledge Graph Construction via Dynamic Schema Induction and Evolution-Intent Assessment

- url: https://arxiv.org/abs/2603.20059
- type: paper
- summary: DASFAA 2026. Incremental construction in which validated
  knowledge induces schema updates for later cycles. It claims SOTA graph and
  schema quality but is not compared against schema-guided pipelines. No
  code found.
- reason: How an emergent schema evolves as documents arrive, which matters
  for a growing document collection.
- verified: page

## 10. LLM-empowered knowledge graph construction: A survey

- url: https://arxiv.org/abs/2510.20345
- type: paper (survey)
- summary: Organizes LLM KG construction into ontology engineering,
  extraction and fusion, each viewed both schema-based (consistency) and
  schema-free (flexibility). No code.
- reason: A map of the area for seeding a concept.
- verified: page

### (c) Extraction over domain or technical document collections

## 11. From Papers to Property Tables: A Priority-Based LLM Workflow for Materials Data Extraction

- url: https://arxiv.org/abs/2604.07584
- type: paper
- summary: A 37-field fixed table schema with values tagged by source tier
  for traceability. Accuracy is 94.93% from text and tables, 92.04% for
  derived values and 83.49% from figures (11,967 data points, 30 papers).
  Code: not stated.
- reason: Per-field provenance tagging, and accuracy by source type, in a
  fixed-taxonomy table pipeline.
- verified: page

## 12. Towards Accurate and Efficient Document Analytics with Large Language Models (ZenDB)

- url: https://arxiv.org/abs/2405.04674
- type: paper
- summary: SQL over templatized document collections, with a user-imposed
  schema and an extracted semantic hierarchy. It beats RAG baselines by up
  to 61% in precision and 80% in recall, and saves up to 30% cost against
  LLM baselines. Code: not stated in the abstract.
- reason: Direct evidence for tables over chunk RAG when documents share a
  template, as many technical-report collections do.
- verified: page

## 13. Unstructured Data Analysis using LLMs: A Comprehensive Benchmark (UDA-Bench)

- url: https://arxiv.org/abs/2510.27119
- type: paper
- summary: Five datasets with hand-built relational ground truth (over
  10,000 annotation hours) for evaluating document-to-table LLM systems. No
  headline numbers in the abstract. Code: not stated in the abstract.
- reason: An evaluation template for document-to-table extraction accuracy.
- verified: page

### Head-to-head: typed graph vs tables, flat retrieval or agentic search

## 14. Beyond Similarity Search: Knowledge Graph Metadata Enrichment for Enterprise Retrieval-Augmented Generation

- url: https://arxiv.org/abs/2610.37728
- type: paper
- summary: SEC EDGAR (167K filings) and a 430K-node KG; text-to-SQL vs
  vector RAG vs two-stage GraphRAG on 20 questions, each asked 3 times.
  Questions solved on all three attempts: GraphRAG 16/20, text-to-SQL 10/20,
  vector RAG 3/20. GraphRAG lost on structured aggregation. **All six
  confident falsehoods were text-to-SQL conflating different people who
  share a surname**, which resolving identity first prevents. The authors
  claim nothing beyond this corpus. No code found.
- reason: The only three-way graph/SQL/vector comparison found. Its failure
  analysis says identity resolution, not graph shape, decided the outcome.
- verified: page

## 15. Do We Still Need GraphRAG? Benchmarking RAG and GraphRAG for Agentic Search Systems (RAGSearch)

- url: https://arxiv.org/abs/2604.09666
- type: paper
- summary: A standardized backbone and retrieval budget. Agentic search
  "substantially improves dense RAG and narrows the performance gap to
  GraphRAG, particularly in RL-based settings". GraphRAG "remains
  advantageous for complex multi-hop reasoning" and is more stable once its
  offline cost is amortized. Code: github.com/FanDongzhe123/RAGSearch.
- reason: The best-controlled test of "can agentic search replace a graph":
  partly, except on complex multi-hop.
- verified: page

## 16. Beyond Vector Similarity: A Structural Analysis of Graph-Augmented Retrieval for Industrial Knowledge Graphs

- url: https://arxiv.org/abs/2606.06003
- type: paper
- summary: Aerospace supply chain, eight retrieval architectures. Five query
  classes are unreachable for vector retrieval. An LLM planner with 9 typed
  traversal primitives beats bespoke handlers (F1 0.632 vs 0.472). Tiny:
  46 nodes, 23 queries. Per the paper, code and answer sets are included; no
  URL found.
- reason: The "operator vocabulary" point: structure helps through the tools
  the agent gets, and these could be SQL views as easily as graph traversals.
- verified: page

## 17. Is GraphRAG Needed? From Basic RAG to Graph-/Agentic Solutions with Context Optimization

- url: https://arxiv.org/abs/2606.25656
- type: paper
- summary: ACL 2026 GEM workshop. Nine standardized RAG scenarios (regular,
  graph, modular, agentic) over semi-structured knowledge bases. It finds a
  retrieval–generation gap: expanded retrieval does not proportionally
  improve answers. In its tables, a simple 1-hop RAG scenario outperformed a
  GraphRAG one. No code found.
- reason: A caution that graph retrieval metrics overstate the gain in
  answers.
- verified: page (body read by a fetch subagent)

## 18. Rethinking Document Indexing for LLM-based Analysis (Periplus)

- url: https://arxiv.org/abs/2611.31679
- type: paper
- summary: CIDR 2027. A hierarchical plain-text index, B+-tree-like, with a
  structure the LLM discovers per document. It comes within 0.1–0.9 points
  of the strongest baseline's accuracy with 70–72% fewer tokens (narrative
  and contract corpora; preliminary). Code: not stated.
- reason: A third option besides graph and tables: page-structured indexes
  for agent navigation. It is cs.DB only, so the harvest never saw it.
- verified: page

Read but not listed: 2502.11371 (RAG vs GraphRAG; its abstract reports
"distinct strengths" without numbers), 2506.05690 (GraphRAG-Bench; findings
not in the abstract), 2512.03413 (BookRAG), 2412.20942 (ontology-grounded KG
under Wikidata), 2410.12189 (DocETL: 25–80% more accurate plans than
baselines; open source).

## Curation

Partial, 2026-12-04. Only the seed items for recommendation 1 were handled;
the rest are left for `/curate`.

1. DEG-RAG (2510.14271): ingested → zheng2025less. Concept seed (identity).
   The 40% graph shrink is a tuned threshold, not a measured effect, and the
   "consistently improves QA" claim is an LLM-judged win rate of 50.4–58.4%.
2. ComEM (2405.16884): ingested → wang2024match. Concept seed (identity:
   the resolve recipe). Selecting does not win on every model; comparing
   beat it on GPT-4o mini.
7. AutoSchemaKG (2505.23628): ingested → bai2025autoschemakg. Concept seed
   (schema). Corrections to the entry above: induction runs after
   extraction, not jointly. "50M+" counts chunks, not documents. The
   92% (intro) / 95% (abstract) alignment is BERTScore and appears in no
   table. No arm compares induced and fixed schemas on one extractor.
14. Beyond Similarity Search (2610.37728): ingested → amin2026beyond.
   Concept seed (identity, graph vs tables). Corrections to the entry above:
   scoring is deterministic, not an LLM judge. A dataset repo is cited
   (ref [36]). The paper credits identity-first resolution, but it does not
   separate that from graph shape, and its IDs come from the source data.

Items 3–6, 8–13 and 15–18: open (closed 2026-12-05, below).

## Curation (2026-12-05)

This closes the file. The verdict was `go/high` throughout (22% weekly, resources idle), re-checked
between the two batches. All 14 open IDs were checked against the arXiv export API before
fetching, and all matched their entries. Each source was read in full by its own reader. The
main session applied the concept sections one at a time, insert-only, and one stale
open-questions block in `write-time-structure-commitment` was rewritten. No new concepts.

3. KGGen (2502.09956): ingested → mo2025kggen. Below the entry. The v2 abstract says
   "comparable", not "far superior": MINE-2 is 80.63 vs GraphRAG 81.20, and the MINE-1 lead
   depends on the model. Resolution runs as a batch pass after extraction, not while
   extracting, and it is never evaluated on its own. The code is at stair-lab/kg-gen.
4. CORE-KG (2510.26512): ingested → meher2025inside. Below. 28.25% and 73.33% are relative
   changes (+5.7 and +12.2 points) on 20 documents, labelled by one expert, one run each.
   20.3% of nodes are still duplicates with coreference on. Code is released.
5. CAR (2611.24887): ingested → yu2026ground. At. The cross-paper merge is on exact
   normalized name plus type and is never measured. Every ablation arm reads the same graph,
   so there is no graph-vs-no-graph test. Code is promised, with no URL.
6. Context Matters (scholarcommons 641): ingested → garimella2026context, **abstract only**,
   because the PDF sits behind a Cloudflare challenge. At the abstract. The 86-point gap is
   mostly the schema-guided arms near zero (best 7/50) against a ceiling of about 100%. The
   schemas are LLM-generated, so this is schema vs no schema, not designed vs induced.
8. TRACE-KG (2604.03496): ingested → abolhasani2026traceable. At. The entry leaves out that
   entity resolution runs before relation extraction, hand-audited at 4.4% false merges. It
   does not compare designed and induced schemas, and the fragmentation claim rests on
   citations.
9. DIAL-KG (2603.20059): declined. It claims SOTA graph and schema quality on its own metrics
   with no schema-guided arm and no code, so it can't speak to designed vs induced. 7 and 8
   cover induced schemas with stronger evidence.
10. LLM-KGC survey (2510.20345): ingested → bian2025llmempowered. Above on facts, since the
    entry missed the claimed venue (ICAIS 2025). Thin otherwise: a single student author, no
    numbers, and it mischaracterizes AutoSchemaKG. It cites no designed-vs-induced
    comparison. It is the source of the EDC lead below.
11. Papers to Property Tables (2604.07584): ingested → rameshbabu2026from. Below. Artifacts
    are released as arXiv ancillary files. Source-tier tags are per column per paper and set
    by the extractor itself. Defaults and model-known constants are filed as "direct", and
    the prompt was tuned on the scored papers.
12. ZenDB (2405.04674): ingested → lin2024towards. Mixed. The cost saving is **30×**, not
    30% (the entry copied an arXiv metadata error). 61/80 are points on one dataset against
    the weaker baseline. Every arm queries the same tables, so the gain is document-native
    segmentation, not tables over chunks. ICDE 2025 per the author page. No code.
13. UDA-Bench (2510.27119): ingested → deng2025unstructured. Above. Published in PVLDB 19(9)
    2026, with code and gold tables released (BIT-DataLab/Bench-U). But the published version
    reports 4,110 annotation hours, not 10,000+. With the schema designed and handed over,
    extraction F1 is 0.37–0.89 by dataset, and joins on extracted keys score about 0.18.
15. RAGSearch (2604.09666): ingested → fan2026do. Below. Only the agent model is shared
    across arms; corpus, embedder, top-k and graph-build model differ, and the graph headline
    is the best of 5 backends. So the 20–30 point multi-hop lead does not isolate structure.
16. Industrial KG retrieval (2606.06003): declined. 46 nodes, 23 queries, single author. The
    "operator vocabulary" point stays recorded in the entry above, too thin to move a concept.
17. Is GraphRAG Needed? (2606.25656): ingested → chen2026is. At. One dataset (STaRK-Prime),
    one LLM, n = 109 by arithmetic. 1-hop RAG scored 76 vs GraphRAG 70 (p ≈ 0.47). Its arms
    are matched, so it complements 15 rather than conflicting with it.
18. Periplus (2611.31679): ingested → pham2026rethinking. Below. The numbers are right, but
    navigation is a fixed routing harness, not an agent. The table arm is a RAG strategy
    selector, and the gaps to DocETL are 1–4 questions. Code is released (umich-db/periplus).

Read-but-not-listed (from the line above `## Curation`):

- DocETL (2410.12189): ingested → shankar2024docetl. Below. v3 says 21–80%, and the 80% end is
  against the authors' own LOTUS reimplementation. The resolve operator's one measured case
  merged event types, and no merge was scored. PVLDB 2025.
- 2502.11371 (RAG vs GraphRAG): declined. "Distinct strengths" with no numbers; 15 and 17 are
  the controlled versions.
- 2506.05690 (GraphRAG-Bench): declined. Findings are not in the abstract, and 15 and 17
  already cover the graph-vs-flat question.
- 2512.03413 (BookRAG): declined. Book-structure retrieval; 18 and 12 cover document-native
  structure. It is a candidate second source for `navigable-plain-text-index` if that
  concept is proposed.
- 2412.20942 (ontology-grounded KG under Wikidata): declined. Designed-ontology grounding
  with no induced arm. bian2025llmempowered also names it.

Lead surfaced while curating, not in the file:

- EDC (2404.03868): ingested → zhang2024extract. bian2025llmempowered and meher2025inside both
  point to it as the nearest designed-vs-induced test. It runs both modes on one pipeline but
  never scores them comparably. Its "designed" schema is the test sample's gold relations.
  With a designed schema, giving it in the prompt beat aligning afterwards by about 4 F1.
  EMNLP 2024, code at clear-nus/edc.

**Totals:** ingested 13 of the file's items plus 1 lead, declined 6, duplicates 0. Papers
404 → 418.

**Full text vs entry** (14 read): 6 below, 5 at, 2 above, 1 mixed. The "below" readings came
from released code the entry missed, from relative changes reported as headlines, and from
unmatched arms reported as controlled.

**Readers suggested these concepts; each waits for a second source:**
`predicate-vocabulary-induction` (mo2025kggen); operator trace as procedural provenance
(yu2026ground); store scoping (fan2026do); write-time relation denormalization vs read-time
traversal (chen2026is); `document-native-segmentation` (lin2024towards; pham2026rethinking
may be the second); `navigable-plain-text-index` (pham2026rethinking; lin2024towards and
BookRAG are candidates); `provenance-grain` (rameshbabu2026from; deng2025unstructured is
adjacent).

**Open after this file:** no source compares designed and induced schemas, scored comparably,
on one extractor; no source scores merges against gold clusters; no source runs graph vs
tables vs agentic search on one matched corpus. The PVLDB version of UDA-Bench is not in
`raw/` and could be re-ingested.
