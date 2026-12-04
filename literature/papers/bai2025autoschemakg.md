---
kind: paper
title: "AutoSchemaKG: Autonomous Knowledge Graph Construction through Dynamic Schema Induction from Web-Scale Corpora"
authors: ["Jiaxin Bai", "Wei Fan", "Qi Hu", "Qing Zong", "Chunyang Li", "Hong Ting Tsang", "Hongyu Luo", "Yauwai Yim", "Haoyu Huang", "Xiao Zhou", "Feng Qin", "Tianshi Zheng", "Xi Peng", "Xin Yao", "Huiwen Yang", "Leijie Wu", "Yi Ji", "Gong Zhang", "Renhai Chen", "Yangqiu Song"]
institutions: ["HKUST (CSE)", "CUHK (CSE)", "Huawei Theory Lab"]
year: 2025
venue: "arXiv 2505.23628 (cs.CL), v3 2025-08-01, preprint (9-page main text, 26 pages with appendices A–G); the PDF names no venue"
peer_reviewed: unknown    # the v3 PDF is an arXiv preprint with no venue mark; a search listing claims ACL 2026, which neither the PDF nor the arXiv page confirms
url: "https://arxiv.org/abs/2505.23628"
code_url: "https://github.com/HKUST-KnowComp/AutoSchemaKG"    # footnote 1 of the PDF; not checked
citations: null
source: "raw/papers/bai2025autoschemakg.pdf"
added: "2026-12-04"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/write-time-structure-commitment]]"
  - "[[concepts/structured-world-model]]"
  - "[[concepts/llm-wiki-pattern]]"
  - "[[concepts/multi-granularity-memory]]"
tags: ["knowledge-graph-construction", "schema-induction", "schema-free-extraction", "conceptualization", "event-centric-kg", "no-entity-resolution", "graph-rag", "hipporag2", "think-on-graph", "bertscore-eval", "llm-as-judge", "web-scale", "dolma", "atlas-kg"]
---

# AutoSchemaKG: Autonomous Knowledge Graph Construction through Dynamic Schema Induction from Web-Scale Corpora

## TL;DR

AutoSchemaKG builds a knowledge graph with no schema designed up front.
Llama-3-8B-Instruct extracts open-vocabulary triples from each 1,024-token
chunk in three prompted passes: entity–entity, entity–event and
event–event. A **second, later pass** then asks the LLM for at least three
1–2-word "concept" phrases per entity, event and relation. Those phrases
*are* the schema: a node-to-concept map ϕ and a relation-to-concept map ψ,
stored as `concept` nodes and edges. Run over three Dolma 1.7 subsets
(English Wikipedia, Semantic Scholar abstracts, 3% of Common Crawl) for
about 78,400 GPU hours, it yields the ATLAS graphs: 937M nodes and 5.96B
edges for ATLAS-CC alone (Table 1). **No entity-resolution, coreference or
canonicalization step is described anywhere** (Secs. 3, B.1–B.2).

Five results matter for this graph:

1. **Schema induction is a post-hoc labelling pass, not joint with
   extraction.** The abstract says the LLM "simultaneously" extracts triples
   and induces schemas. Sec. 3.2 and App. B.2 say induction runs
   "following triple extraction" on the serialized graph, element by
   element, in batches of B_s = 5. Entities get one sampled predecessor
   and one successor as context (N_ctx, App. B.2.2). Events and relations
   get their text only. The extractor never sees a type inventory, so the
   induced types cannot constrain what gets extracted.
2. **The "induced schema" is tens of millions of free phrases.** ATLAS-CC
   has 31.07M concepts, and conceptualization edges are 4.178B of its
   5.958B edges, 70% (our arithmetic; Table 1). Post-processing only
   "aggregates these phrases to compute the unique concepts" (App. B.2.3).
   No hierarchy, merging of synonyms or type consolidation is described.
   One part of the schema *is* designed up front, though: the event–event
   prompt fixes five relation types (before, after, at the same time,
   because, as a result; Fig. 4).
3. **The schema-quality number is BERTScore similarity to gold type
   labels, and the headline figure is not in any table.** The abstract
   says 95% semantic alignment with human-crafted schemas, and the intro
   and the candidates summary say 92%. Table 4 reports BS-R and BS-C,
   token-level BERTScore with RoBERTa embeddings (App. C.2). These compare
   the induced phrases with the gold types of test instances in FB15kET
   (3,584 types), YAGO43kET (45,182), wikiHow events (625) and FB15kET
   relation domains (607; App. C.1). Values run from 58.86 (8B, YAGO43kET,
   BS-C) to 99.41 (70B, wikiHow, BS-R). All 24 cells average 90.4, and the
   70B rows average 92.7 (our arithmetic). Neither 92 nor 95 is derived in
   the paper.
4. **Adding the concept layer barely moves multi-hop QA, and no arm
   compares an induced schema with a fixed one.** With HippoRAG2 (Table 5),
   Full-KG (with concepts) against Entity-Event-KG scores EM/F1 31.8/47.3 vs
   31.6/47.3 on MuSiQue, 65.3/73.9 vs 65.2/73.7 on 2Wiki and 61.8/78.3 vs
   60.0/77.0 on HotpotQA. With HippoRAG1, Full-KG is *below* Entity-KG on
   2Wiki (54.8 vs 57.7 EM). Everything in Table 5 is built by the same
   extractor. There is no arm that gives that extractor a predefined
   ontology.
5. **Events carry the information that entity triples lose.** In MCQ
   recovery (200 passages, 1,000 MCQs per corpus, written by
   Llama-3-70B; Table 3), Llama-3-8B scores 65.08 on ATLAS-Wiki
   entity triples, 92.69 on event triples and 93.30 on both. The bounds are
   46.29 with no context and 99.29 with the passage. The pattern holds on
   Pes2o (80.00 / 96.97 / 97.37) and CC (76.78 / 94.87 / 96.28).

## Claims

- KG construction need not depend on an expert-designed schema. An LLM can
  extract triples and induce types with "zero manual intervention".
- Treating events as first-class nodes keeps temporal, causal and
  procedural knowledge that entity-only graphs drop (>90% vs ~70% of
  passage content, Sec. 1).
- Conceptualization (abstracting instances to types at several levels)
  bridges disparate subgraphs, reduces sparsity and supports zero-shot
  inference (Sec. 1, Fig. 10).
- The induced schema reaches 92% (intro) or 95% (abstract) "semantic
  alignment with human-crafted schemas".
- A graph built with an 8B model, used with HippoRAG2, beats BM25 and
  Contriever by 12–18% on multi-hop QA and matches or beats the original
  HippoRAG2, which uses Llama-3.3-70B for construction (Sec. 5.2).
- ATLAS improves LLM factuality "by up to 9%" (FELM) and helps on
  knowledge-intensive MMLU subjects, even though the corpora overlap
  pretraining data (Secs. 5.3–5.4).
- To compete with parametric knowledge, KGs must reach "a critical mass
  of billions of facts" (Sec. 1; asserted, not tested by a scale sweep).

## Methods

- **Graph definition (Def. 1).** G = (V, E, C, ϕ, ψ), with V = V_E ∪ V_N
  (event and entity nodes, disjoint), E ⊆ V × V × R, and C the concept set.
  ϕ: V → P(C) and ψ: R → P(C) must be non-empty for every node and
  relation.
- **Extraction (Sec. 3.1, App. A, B.1).** English filter; chunks up to
  C_max = L_max − L_inst tokens (L_max = 1,024); batches of B = 16. Three
  sequential prompts over the same chunk:
  - P_EE: Head noun, Relation verb, Tail noun, entities "as specific as
    possible", no pronouns (Fig. 2).
  - P_EV: each event a single sentence plus its participating entities
    (Fig. 3).
  - P_VV: event pairs restricted to five temporal and causal relations,
    with a longer generation limit L_ext = α·L_max (Fig. 4).

  Malformed JSON is repaired, and an unparseable output becomes an empty
  list "to ensure pipeline continuity" (B.1.2). The triples are
  serialized to JSON with their source text and metadata.
- **Schema induction (Sec. 3.2, App. B.2).** One prompt per element type
  (Figs. 5–7) asks for ≥3 phrases of 1–2 words at different abstraction
  levels that do not repeat the input. Entities get N_ctx sampled
  neighbours as a context string. Results go to a CSV (element, phrases,
  type) and become concept nodes and edges. Sampling (N_sample) and slicing
  (S_total) options exist "to reduce processing time during
  experimentation" (B.2.3). The paper does not say whether the released
  ATLAS graphs were conceptualized in full or on a sample.
- **Identity handling.** None described. The paper defines no node-identity
  rule beyond the extracted string. Related work cites canonicalization
  (Dash et al. 2021) and extract-define-canonicalize (Zhang & Soh 2024) but
  adopts neither (Sec. 6, Sec. 1).
- **Compute (Sec. 4).** Llama-3-8B-Instruct on 80 GB GPUs: 14,300 GPU h
  (Wiki), 11,800 (Pes2o), 52,300 (CC).
- **Evaluations.**
  - Triple quality: DeepSeek-V3 reads the text and the triples, flags
    false positives and lists missed facts. The number of documents is not
    stated (Sec. 5.1, Table 2).
  - Information preservation: the MCQ protocol of Schuhmann et al. 2025
    (Table 3).
  - Schema quality: BS-R and BS-C on the typing sets, with three Llama-3
    sizes as the inducer (Table 4, App. C).
  - Multi-hop QA: 1,000 random questions each from MuSiQue, 2Wiki and
    HotpotQA. Graphs are built from each dataset's own passages
    (MuSiQue: 245,743 nodes), used through ToG, HippoRAG and HippoRAG2,
    with Llama-3.3-70B answering (Sec. 5.2, Table 5).
  - FELM factuality and MMLU subject groups, with Llama-3.1-8B over the
    billion-scale ATLAS graphs. Retrieval uses LargeKGRetriever
    (HippoRAG2 plus random-walk sampling, Alg. 3) or ToG (Secs. 5.3–5.4,
    Tables 6–7, 10, 12).

## Results

- **Scale (Table 1).** Nodes / edges: ATLAS-Wiki 243.9M / 1.492B,
  ATLAS-Pes2o 174.4M / 1.150B, ATLAS-CC 937.3M / 5.958B. Text chunks across
  the three: 9.599M + 7.918M + 35.040M = 52.56M (our arithmetic). Table 1
  gives no document count.
- **Triple quality (Table 2, DeepSeek-V3 judge).** Precision 95.65–100.0
  and recall 84.64–94.29 across the nine corpus × triple-type cells. The
  weakest cell is CC entity–entity (95.65 / 84.64 / F1 88.82). Event–entity
  precision is 100.0 on Wiki and Pes2o and 99.93 on CC.
- **Schema typing (Table 4, BS-R / BS-C).**

  | Inducer | FB15kET entity | YAGO43kET entity | wikiHow event | FB15kET relation |
  |---|---|---|---|---|
  | Llama-3-8B | 88.57 / 86.54 | 80.67 / 58.86 | 99.18 / 99.26 | 88.75 / 88.41 |
  | "Llama-3-13B" | 89.25 / 88.59 | 94.26 / 90.56 | 98.97 / 99.33 | 88.58 / 88.66 |
  | Llama-3-70B | 89.49 / 87.30 | 94.61 / 92.64 | 99.41 / 99.15 | 88.70 / 90.33 |

  The large-vocabulary set (YAGO43kET, 45,182 types) is where the 8B
  inducer falls (BS-C 58.86). Meta released no Llama-3 at 13B. The row
  label is unexplained (our observation).
- **Multi-hop QA (Table 5, EM / F1, best AutoSchemaKG row = HippoRAG2
  Full-KG).**

  | | MuSiQue | 2Wiki | HotpotQA |
  |---|---|---|---|
  | BM25 | 20.3 / 28.8 | 47.9 / 51.2 | 52.0 / 63.4 |
  | NV-Embed-v2 (7B) | 34.7 / 45.7 | 57.5 / 61.5 | 62.8 / 75.3 |
  | GraphRAG | 27.3 / 38.5 | 51.4 / 58.6 | 55.2 / 68.6 |
  | HippoRAG2 (70B-built) | 37.2 / 48.6 | 65.0 / 71.0 | 62.7 / 75.5 |
  | AutoSchemaKG + HippoRAG2, Full-KG | 31.8 / 47.3 | 65.3 / 73.9 | 61.8 / 78.3 |
  | AutoSchemaKG + ToG, Full-KG | 20.1 / 31.2 | 40.0 / 47.7 | 48.2 / 60.5 |

  Against BM25 the margins are +9.8 to +17.4 EM and +14.9 to +22.7 F1, in
  points. Against the original HippoRAG2 it loses on MuSiQue
  (−5.4 EM, −1.3 F1) and on HotpotQA EM (−0.9). It is below NV-Embed-v2 on
  MuSiQue EM and HotpotQA EM. Retrieval recall@2/@5 is below the original
  HippoRAG2 on MuSiQue (49.12/72.48 vs 56.1/74.7) and 2Wiki
  (68.46/84.6 vs 76.2/90.4; Table 8).
- **FELM (Table 6, balanced accuracy / F1).**
  - No retrieval: 54.08 / 26.79.
  - Best text retrieval: Wikipedia BM25, 56.15 / 30.43.
  - ATLAS-Wiki + HippoRAG2: 56.43 / 30.48, +0.28 accuracy over BM25.
  - ATLAS-Pes2o, 55.30, is below Pes2o dense retrieval at 55.43.

  "Up to 9%" matches the best per-domain F1 gain over no retrieval:
  science/tech, ATLAS-Pes2o, 27.89 vs 18.94 = +8.95 points (Table 10; our
  matching).
- **MMLU (Tables 7, 12).**
  - Mean over 8 knowledge-heavy groups: none 72.10, Freebase-ToG 72.34,
    best ATLAS 73.28 (Pes2o + ToG).
  - Overall MMLU: none 69.18, best ATLAS 69.19, Freebase-ToG 70.36.
  - Math falls from 57.31 to 48.74–55.46 with ATLAS retrieval.

## Critique / open questions

- **Against the candidates summary.**
  - *"Extracts triples and induces the schema together."* The abstract
    says so, but the method is sequential: induction labels an
    already-extracted graph (Sec. 3.2, B.2).
  - *"50M+ documents."* The paper never counts documents. The ~52.6M
    figure matches the **text-chunk** total in Table 1 (our inference).
  - *"92% semantic alignment."* The paper gives 92% (intro) and 95%
    (abstract). Neither number appears in a table or is derived.
  - *"Beats baselines on multi-hop QA."* True against BM25, Contriever,
    GraphRAG, LightRAG, MiniRAG and RAPTOR. It is not uniform against
    HippoRAG2 or NV-Embed-v2 (Table 5).
- **What "alignment with human-crafted schemas" measures.** It is
  per-instance label similarity. For each test entity, event or relation,
  the induced 1–2-word phrases are scored against that instance's gold
  type strings by BERTScore with RoBERTa token embeddings. There is no LLM
  or human judge.
  - **Direction.** Eq. 4 averages over the *induced* phrases, each matched
    to its nearest gold type. That is precision-like, although it is
    labelled recall (our reading of App. C.2).
  - **Saturation.** No baseline rescaling and no null baseline are
    reported. BERTScore between short English phrases runs high even when
    they are unrelated (our inference), so 88–99 cannot be read as a
    percentage of correct types.
  - **What it leaves out.** It never tests the properties that make a
    schema a schema: consistent typing of like instances, coverage of the
    gold inventory, closure, or hierarchy.
- **No test isolates induction against a fixed schema.** Every QA,
  factuality and MMLU arm uses AutoSchemaKG's open extraction. Two
  contrasts come closest, and neither isolates it.
  - Full-KG vs Entity-Event-KG (Table 5) adds concept nodes on top of the
    same open triples. It is worth ≤1.8 EM, and its sign is mixed.
  - Freebase (Tables 6, 7, 12) is a different KG from different sources
    behind a different retriever (ToG). On overall MMLU it *beats* every
    ATLAS arm (70.36 vs ≤69.19).

  So the paper shows that an open graph without a designed schema is
  usable. It does not show that the induced schema matches or beats a
  designed one under the same extractor.
- **Weak evaluation elsewhere.**
  - Triple precision is judged by one LLM on an unstated number of
    documents, with no human audit.
  - The MCQ questions are written by Llama-3-70B and answered by the
    Llama-3 family.
  - All results are single runs, with no variance or significance tests.
    The FELM and MMLU gains are 0.3–1.2 points.
  - The baseline rows in Tables 5 and 8 are not stated to have been
    re-run. The paper does not say which reader model they used.
- **The store resolves nothing at write time (our inference).** Each chunk
  is extracted independently, and identity is whatever string the
  extractor emitted. The paper offers concept nodes as the bridge between
  "otherwise disconnected subgraphs" (Fig. 10). That makes a shared type
  label stand in for identity resolution, which can link look-alikes that
  are different entities. The authors concede "inconsistencies,
  contradictions, or information gaps" (Sec. 8). Pipeline errors fail open
  too: an unparseable chunk yields an empty list with no flag. This is the
  opposite of [[concepts/verified-memory-writes]].
- **Where it sits for [[concepts/write-time-structure-commitment]] (our
  inference).** It is the "induce, don't design; don't resolve" pole at
  web scale. It is cheap to start and needs no ontology work. What it buys
  is retrieval breadth and event-level recall, not a consolidated schema:
  31M concept phrases with no synonym merging. Its own small designed
  piece, the five event–event relation types, is the part a downstream
  reader can query reliably. Compare `goyal2026does`
  ([[literature/papers/goyal2026does]]), where a fixed-schema KG was the
  only representation immune to a writer swap. AutoSchemaKG's types are
  LLM-emitted strings, so an inducer change would rewrite them (untested
  here).

## Trust signals

- **Credibility:** 3 — HKUST KnowComp (Yangqiu Song's group, a long record
  on ASER and conceptualization) with CUHK and Huawei. Code and graphs are
  released. But no venue is confirmed from the PDF, the headline schema
  number is not derived and is inconsistent between abstract and intro, it
  rests on an unbaselined BERTScore, and triple quality rests on a single
  LLM judge with no reported sample size.
  - Not 4: the evaluation weaknesses and internal inconsistencies above.
  - Not 2: an established group with code released and an unusually large,
    reusable artifact.

## Follow-up

- **Relevance:** 4 — it seeds
  [[concepts/write-time-structure-commitment]] as the canonical
  schema-induced, no-resolution design at web scale, with its costs in
  numbers (78,400 GPU h; 70% of edges are concept labels). It also supplies
  the event-vs-entity preservation evidence for
  [[concepts/structured-world-model]]-style stores. Not 5: a KG
  construction pipeline, not a research agent, and it never runs the
  designed-vs-induced comparison the concept most needs.
- **Checks a future reader can run cheaply.**
  - Recompute BS-R and BS-C with baseline rescaling, and against a null
    inducer that outputs a fixed generic list ("entity, object, thing").
  - Count string-duplicate and near-duplicate entity nodes in a released
    ATLAS shard to estimate the cost of skipping resolution.
- **Candidates** (cited, not yet in the graph):
  - Zhang and Soh 2024, "Extract, Define, Canonicalize: An LLM-based
    Framework for Knowledge Graph Construction" (EMNLP 2024). The
    resolve-and-canonicalize counterpoint.
  - Ye et al. 2023, "Schema-adaptable Knowledge Graph Construction"
    (Findings of EMNLP 2023).
  - Gutiérrez et al. 2025, "From RAG to Memory: Non-parametric Continual
    Learning for Large Language Models" (HippoRAG2, arXiv 2502.14802).
  - Already in the 2026-12-04 kg-construction-gaps candidates file: KGGen
    (item 3), DEG-RAG (item 1) and TRACE-KG (item 8).
