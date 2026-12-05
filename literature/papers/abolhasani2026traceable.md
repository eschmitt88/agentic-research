---
kind: paper
title: "Traceable Context-Enriched Knowledge Graph Generation with Induced Schemas"
authors: ["Mohammad Sadeq Abolhasani", "Yang Ba", "Yixuan He", "Rong Pan"]
institutions: ["Arizona State University"]
year: 2026
venue: "LoG 2026 (Fifth Learning on Graphs Conference, PMLR 338); arXiv 2604.03496v3 (cs.AI), 2026-10-18; 9-page main text, 28 pages with appendices A–G"
peer_reviewed: true    # PDF footer: Proceedings of LoG 2026, PMLR 338
url: "https://arxiv.org/abs/2604.03496"
code_url: "https://github.com/mosadddeq01/TRACE-KG"    # exists (checked 2026-12-05): no license, last push 2026-02-15, top level has TKG_Experiment_1.py and _2.py only
citations: null
source: "raw/papers/abolhasani2026traceable.pdf"
added: "2026-12-05"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/write-time-structure-commitment]]"
  - "[[concepts/verified-memory-writes]]"
  - "[[concepts/citation-anchoring]]"
tags: ["knowledge-graph-construction", "schema-induction", "entity-resolution", "relation-canonicalization", "qualifiers", "provenance", "structured-actions", "deterministic-validation", "mine-1", "text2kgbench", "technical-documents", "multimodal-ingestion", "llm-judge"]
---

# Traceable Context-Enriched Knowledge Graph Generation with Induced Schemas

## TL;DR

TRACE-KG builds a knowledge graph from technical documents with no
ontology supplied. It runs a fixed sequence of stages. It extracts entity
mentions per chunk, **resolves them into entities**, induces entity
classes and class groups over the resolved entities, extracts relations
**only between already-resolved entities**, and then canonicalizes the
relations into a relation hierarchy. Every resolution stage works the same
way. Multi-field embeddings are clustered with HDBSCAN into neighbourhoods.
An LLM (gpt-5.1) picks typed actions (MergeEntities, SplitClass,
SetCanonicalRel, ...) over explicit IDs. Deterministic code validates
each action, executes it and logs it. Every node and edge carries a
justification excerpt, a confidence score and a link to its source chunk.
Relations also carry an eight-field qualifier dictionary.

Four results matter for this graph:

1. **Identity is committed before relations are written, and it was
   audited by hand.** On three ISO 55000-family standards (83 pages, 339
   chunks), 222 of 249 audited resolution actions were correct (89.2%).
   11 were false merges (4.4%) and 16 were distorting edits (6.4%). A
   separate sample of 120 resolved entities held 9 missed duplicates
   (7.5%; Table 8). This is the first ER audit against human judgement in
   this cluster from a working pipeline rather than a matching benchmark.
2. **No arm compares an induced schema with a designed one under the same
   extractor.** Experiment 1 (MINE-1) compares different extractors
   (OpenIE, KGGen, GraphRAG, AutoSchemaKG), none of which is
   ontology-driven. Experiment 2 maps the induced schema onto a held-out
   human ontology but runs no ontology-driven pipeline, even though its
   dataset (Text2KGBench) exists for exactly that. The "w/o schema
   induction" ablation removes the schema; it does not substitute a
   designed one.
3. **The induced schema was scored with a typed alignment judgement, not
   string similarity.** Across 19 DBpedia-WebNLG domains, induced classes
   cover 98.3% of the active reference concepts as EQUIVALENT or NARROWER,
   but only 50.2% as EQUIVALENT. For relations the figures are 89.9% and
   56.8% (Combined; Table 2). This is a stricter test than the BERTScore
   figure in [[literature/papers/bai2025autoschemakg]]. Its weak point is
   that NARROWER counts as success.
4. **The claim that schema-free graphs fragment "especially in long
   technical documents" is never tested against a baseline on long
   technical documents.** The only baseline comparison is MINE-1: 100
   LLM-generated articles with a mean of 592 words (per
   [[literature/papers/mo2025kggen]]). The two long technical corpora
   (ISO, 83 pages; a SEMI E10 standard) are run through TRACE-KG alone.

## Claims

- Ontology-driven pipelines enforce consistent typing but cost expert
  effort and exclude what the ontology does not cover. Schema-free
  pipelines fragment globally, with lexical-variant duplicate entities and
  relation vocabularies "nearly as large as the edge set" (Sec. 1, citing
  KGGen, a survey and Hofer et al. 2024).
- TRACE-KG "jointly constructs" a graph and an induced schema without a
  predefined ontology (abstract).
- Its graphs combine high retrieval accuracy with better structure than
  baselines: best EGU, RWA, SCI and AvgRank on MINE-1 (Table 1).
- The induced schema is "broadly compatible" with human-designed reference
  ontologies (Sec. 5.2).
- Processing documents jointly yields a more compact vocabulary and
  cross-document schema reuse (Sec. 5.3).
- Hallucination is not the dominant failure mode. Failed fact checks
  mostly trace to over-generalized or distorted elements (App. C.5).

## Methods

- **Ingestion (Sec. 4.1, App. D, F).** Documents become text streams with
  page- and region-level provenance. Figures, tables, diagrams and
  equations are textualized by a vision model (gpt-5.1) when present. The
  streams are cut into sentence-preserving chunks of 100–200 tokens
  (spaCy).
- **EntRec.** Chunk-local mention extraction, with up to four preceding
  chunks as disambiguation context. Mentions may come only from the focus
  chunk. Each mention records its chunk, span, name, description, a free
  "type hint", confidence, a justification excerpt and typed key–value
  intrinsic properties. No schema is imposed at this stage.
- **EntRes (Alg. 1, App. B.2–B.4, B.7).** Mentions are embedded field by
  field (bge-large-en-v1.5; weighted sum of name, description, type hint,
  properties and evidence) and clustered with HDBSCAN, with sub-clustering
  for oversized clusters. Batches hold at most 10 items per LLM call.
  Within each neighbourhood the LLM outputs a JSON array of MergeEntities,
  ModifyEntity or KeepEntity actions. Code checks IDs, format and
  operation constraints, executes the approved actions and logs every
  applied **and rejected** action. Representations are refreshed and
  re-clustered each round. The loop stops at a round with zero accepted
  merges or after five rounds.
- **Entity schema (Sec. 4.3).** The LLM proposes classes per
  neighbourhood of resolved entities, with a fallback pass for uncovered
  entities. Classes are then refined over up to six runs with
  MERGE_CLASSES, SPLIT_CLASS, CREATE_CLASS, REASSIGN_ENTITIES and
  MODIFY_CLASS. It stops after three consecutive runs with no accepted
  structural edit. Output: EntClsGroup → EntCls → entity.
- **RelRec (Sec. 4.4, App. B.4.3, B.5).** Per chunk, the extractor gets
  the text and the resolved entities supported by that chunk. It may emit
  only relations between those entities with evidence in the focus chunk.
  Each relation carries a raw predicate, a description, confidence,
  justification, provenance and a qualifier dictionary with exactly eight
  keys (Temporal, Spatial, OperationalConstraint, ConditionExpression,
  Uncertainty, CausalHint, LogicalMarker, Other). Absent keys are null.
  It must also give a coarse group hint from a **fixed 13-value list**
  (IDENTITY, COMPOSITION, CAUSALITY, ... ASSOCIATION).
- **RelRes (Sec. 4.5, B.6).** A single pass. Actions set canonical labels,
  relation classes and groups. MERGE_RELATIONS is allowed only for the
  same ordered entity pair with equivalent semantics. Otherwise instances
  are kept as separate evidence. When merged instances have conflicting
  qualifiers (e.g. different time windows), both are kept with a remark.
  Output: RelClsGroup → RelCls → canonical relation → instances.
- **Provenance storage (Sec. 3.3, 4.6, B.1).** Provenance, confidence,
  justification, qualifiers and schema assignments are **annotations on
  nodes and edges**, not separate graph elements. Each stage persists a
  JSONL artifact: chunks (id, text, provenance), mentions, resolved
  entities with aggregated evidence, candidate and resolved classes, raw
  relations, and resolved relations. For each resolution stage it also
  keeps the exact prompt, the raw LLM output per cluster and the action
  log. Merged relations merge their provenance.
- **Evaluations.**
  - *Exp. 1, MINE-1.* Statement → top-8 entities → 2-hop subgraph
    (≤250 nodes, ≤300 edges) → gpt-5.1 judge, the same model family as the
    builder. Ret.Acc is the primary metric. The authors add their own
    composites: RWA = Ret.Acc × Conn., EGU = RWA × (1 − Leak), and
    SCI = AvgDeg × Clust. × Conn. Leak is 4-gram overlap between the
    source and entity strings.
  - *Exp. 2, ontology held out.* 19 DBpedia-WebNLG domains, 4,860
    sentences (Text2KGBench/OSKGC). The schema is induced from the train
    sentences. Each active reference anchor gets its top-5 TRACE
    candidates, which an LLM verifier labels EQUIVALENT, NARROWER, BROADER
    or UNRELATED at temperature 0. Cases with confidence < 0.88 are
    human-audited; how many were audited is not reported.
  - *Cross-document consolidation.* ISO 55000, 55001 and 55002, run
    separately (outputs summed) vs jointly. Plus the manual ER audit.
  - *Ablation and backbone swap* on 25 of the 100 MINE-1 articles (375
    fact checks). Manual faithfulness audit of 64 relation instances.
  - *Multimodal ablation* on a SEMI E10 case-study subset.

## Results

- **MINE-1 (Table 1, 100 articles × 15 facts).**

  | Method | Ret.Acc | Leak | TriCR | Conn. | EGU |
  |---|---|---|---|---|---|
  | OpenIE | 56.0 | 2.3 | 3.201 | 74.0 | 40.5 |
  | KGGen | 63.6 | 0.0 | 0.494 | 46.1 | 30.1 |
  | GraphRAG | 48.4 | 0.0 | 0.394 | 91.5 | 45.1 |
  | AutoSchemaKG | **95.1** | 36.5 | 3.599 | 61.5 | 37.3 |
  | TRACE-KG | 90.2 | 1.3 | 0.956 | 88.5 | **78.5** |

  AutoSchemaKG wins on the primary metric. TRACE-KG wins only on the
  composites the authors define. Its graphs are tiny: an average of 63
  nodes and 90 edges per article (Table 4). Baseline backbones are not
  stated. KGGen's own paper reports 66.07 (KGGen), 47.80 (GraphRAG) and
  29.84 (OpenIE) on the same benchmark, so OpenIE nearly doubles under
  this retrieval and judge setup (our comparison).
- **Ablation (Table 9, 25 articles, 375 checks, single runs).** Full
  91.4. Without qualifiers 82.4, without iterative entity resolution 84.3,
  without relation canonicalization 86.0, without schema induction 88.2.
  The schema layer is worth 3.2 points, about 12 checks.
- **Backbone swap (Table 9).** Gemini 2.0 Flash 75.1, GPT-4o 83.2, Claude
  Sonnet 3.5 86.7, GPT-5 91.4. Appendix D says gpt-5.1 is used everywhere,
  and Table 9 says GPT-5.
- **Schema alignment (Table 2, macro over 19 domains).**

  | | Source | Held-out | Combined |
  |---|---|---|---|
  | Active concept / relation anchors per ontology | 11.2 / 28.4 | 12.8 / 31.1 | 14.3 / 42.7 |
  | Concept coverage, compatible / exact | 99.1 / 50.2 | 97.2 / 51.2 | 98.3 / 50.2 |
  | Relation coverage, compatible / exact | 92.4 / 61.8 | 84.8 / 49.7 | 89.9 / 56.8 |
  | Concept / relation MRR@5 | 0.889 / 0.885 | 0.877 / 0.694 | 0.883 / 0.795 |
  | Domain/range consistency | 91.0 | 82.7 | 88.1 |

  Accepted alignments land at the finest TRACE level for 64.2% of
  relations and 50.8% of concepts (Table 6).
- **Cross-document consolidation (Table 7).** The input is the same in
  both runs: 638 mentions. Separate → joint: resolved entities 403 → 285
  (−29.3%), entity classes 124 → 64 (−48.4%), canonical relations 229 →
  156 (−31.9%), relation classes 113 → 62 (−45.1%). In the joint run 39
  of 64 entity classes and 36 of 62 relation classes occur in ≥2
  documents.
- **ER audit (Table 8).** See TL;DR item 1. Who audited, and on which run,
  is not stated (presumably the joint run, by the authors).
- **Faithfulness audit (Table 10, manual, 64 relations × 3 elements).**
  Relations from successful checks: 88/96 elements grounded in the cited
  chunk, 6 over-generalized, 2 distorted, 0 hallucinated. From failed
  checks: 77/96 grounded, 9 over-generalized, 6 distorted, 4
  hallucinated.
- **Multimodal (Table 12).** Text only 214 entities and 336 relations;
  text plus VLM 241 and 389. 47 facts came from non-text regions, and
  42/47 were supported on inspection.
- **Cost (Table 11, ISO joint run, 0.61M characters).** 876 LLM calls,
  3.60M input and 0.42M output tokens, 2.8 h wall clock. Per 1M
  characters: 1,436 calls, 5.90M in, 0.69M out, 4.6 h.

## Critique / open questions

- **Against the candidates entry (item 8).** The entry is accurate: LoG
  2026 and the code URL check out, and the abstract has no numbers. It
  omits what matters most here: resolve-before-relate entity resolution
  with a manual audit. The concept's open question lists item 8 as
  claiming to address designed vs induced. Neither the entry nor the
  paper makes that claim, and the paper does not run the comparison.
- **"Jointly constructs" is a staged pipeline.** The stages run in a
  fixed order. Unlike AutoSchemaKG, though, identity and the entity schema
  exist *before* relation extraction, and relations can only connect
  resolved IDs. The paper does not say whether entity class labels are
  shown to RelRec, so whether the induced types constrain extraction is
  unclear. The relation schema is induced after the fact.
- **Parts of the schema are designed.** The 13 relation group hints and
  the eight qualifier keys are fixed up front. The relation layer's top
  level is a designed vocabulary that RelRes may revise. This matches
  AutoSchemaKG's five fixed event relations (our observation): both
  "induced" systems keep a small designed core.
- **What the fragmentation claim rests on.** In the intro it rests on
  citations: KGGen's observation of relation vocabularies close to edge
  count, and two surveys. In the experiments it rests on Conn., the size
  of the largest weakly connected component, on short LLM-written
  articles. There KGGen, which does post-hoc clustering, is the *least*
  connected (46.1%) and GraphRAG the most (91.5%, on 11-node graphs). The
  long technical corpora have no baseline. The ISO separate-vs-joint
  result shows that per-document processing fragments the vocabulary
  *within TRACE-KG*, which is an argument for cross-document resolution.
  It is not an argument for induced over schema-free.
- **Exp. 2 favours fine schemas.** NARROWER counts as compatible, and
  each reference anchor can match any of 5 retrieved candidates at any
  level of the hierarchy. A schema with very many fine classes would score
  well on compatible coverage. There is no null schema, no AutoSchemaKG
  schema under the same protocol, and no reported schema size per domain.
  Inputs are disjoint sentences, and there are only 14.3 concept anchors
  per ontology on average. The verifier model is not named (gpt-5.1 by
  the "unless otherwise specified" default).
- **Exp. 1 confounds.** The judge comes from the builder's model family.
  Baseline backbones are unstated, and with GPT-4o TRACE-KG scores 83.2,
  below AutoSchemaKG's 95.1 with an unknown backbone. The composite
  metrics are the authors' own; leakage directly penalizes AutoSchemaKG's
  long entity strings (6.6 words on average). All runs are single, with
  no variance.
- **Audits are small and author-run.** 249 actions, 120 entities and 64
  relations, with no inter-annotator agreement.
- **Repo vs paper (our check).** The repo's last push (2026-02-15)
  predates v3 (2026-10-18). Its top level holds scripts for Experiments 1
  and 2 only. No ISO, ablation or audit script is visible, and there is no
  license.
- **For [[concepts/write-time-structure-commitment]] (our inference).**
  This is the resolve-first, induce-second pole. Its resolver is the
  block-then-select pattern from [[literature/papers/wang2024match]],
  which the paper cites, run iteratively with an action log. The open
  question stays open: what the hub has on induced vs designed is two
  induced systems and no matched designed arm.

## Trust signals

- **Credibility:** 3. Peer-reviewed at LoG 2026 (PMLR 338), code public,
  manual audits of ER and faithfulness, and an honest report that
  AutoSchemaKG wins the primary metric. Against that: a small ASU group,
  headline wins only on self-defined composite metrics, a judge from the
  builder's model family, unstated baseline backbones, single runs, small
  author-run audits, and a repo that predates the final version.
  - Not 4: the evaluation weaknesses above, and the paper's central
    framing claim (fragmentation in long technical documents) is never
    tested against a baseline.
  - Not 2: peer-reviewed, with code and human audits that most papers in
    this cluster lack.

## Follow-up

- **Relevance:** 4. Material new evidence for
  [[concepts/write-time-structure-commitment]]: a working
  resolve-before-relate pipeline with a hand-audited false-merge rate
  (4.4%) and miss rate (7.5%), provenance stored per element, and a
  typed-alignment test of an induced schema. Not 5: KG construction, not a
  research agent, and it does not run the designed-vs-induced comparison
  the concept most needs.
- **The cheap missing experiment.** Text2KGBench ships the ontologies.
  Run TRACE-KG's extractor with the reference ontology injected as a
  closed class and relation list (designed), against its induced mode, on
  the same sentences, and score both on the gold triples. The repo makes
  this a prompt change plus a scorer.
- **Candidates** (cited, not yet in the graph):
  - Wikontic (Chepurova et al., EACL 2026): Wikidata-aligned,
    ontology-aware construction with qualifiers. A designed-schema
    counterpart with the same qualifier idea.
  - LKD-KGC (Sun et al. 2025, arXiv 2505.24163): induces an entity schema
    from a document repository and then uses it to guide extraction, a
    schema-before-extraction ordering.
  - OntoKGen (Abolhasani and Pan 2024, arXiv 2412.00608): the same
    authors' earlier ontology-first pipeline. It is the natural designed
    arm, and the paper does not compare against it.
  - Text2KGBench (Mihindukulasooriya et al., ISWC 2023): the
    ontology-driven benchmark, where errors persist even with a fixed
    schema.
