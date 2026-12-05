---
kind: paper
title: "LLM-empowered knowledge graph construction: A survey"
authors: ["Haonan Bian"]
institutions: ["Xidian University"]
year: 2025
venue: "arXiv 2510.20345 (cs.AI), v1 2025-10-23; the PDF header reads \"Published as a conference paper at ICAIS 2025\" (14 pages including references)"
peer_reviewed: unknown    # the ICAIS 2025 header is the only venue signal; its review process was not checked
url: "https://arxiv.org/abs/2510.20345"
code_url: null            # a survey; no code or artifacts
citations: null
source: "raw/papers/bian2025llmempowered.pdf"
added: "2026-12-05"
relevance: 2
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/write-time-structure-commitment]]"
  - "[[concepts/structured-world-model]]"
  - "[[concepts/agent-native-memory]]"
tags: ["survey", "knowledge-graph-construction", "ontology-engineering", "schema-based-extraction", "schema-free-extraction", "schema-induction", "knowledge-fusion", "entity-alignment", "entity-resolution", "taxonomy"]
---

# LLM-empowered knowledge graph construction: A survey

## TL;DR

A short, single-author survey (9 pages of text, 50 references) that sorts
LLM-based KG construction into the classical three stages: ontology
engineering, knowledge extraction and knowledge fusion. It is a reading
list with a taxonomy (Fig. 1), not a synthesis of evidence. **It reports
no numbers, has no comparison table, and cites no study that runs a
designed schema against an induced one with the same extractor.** Its
description of [[literature/papers/bai2025autoschemakg]] contradicts what
the hub found on a full read.

What it is useful for:

1. **The taxonomy.** The schema-based / schema-free split applies only to
   extraction (Sec. 4). Ontology is split top-down / bottom-up (Sec. 3),
   and fusion schema-level / instance-level / hybrid (Sec. 5). The
   abstract implies the split runs across all three stages. The body does
   not do that.
2. **A list of systems the hub has not read**, grouped by where they
   commit to a schema. Useful as leads (see Follow-up).
3. **Identity appears only as "fusion", after extraction.** Entity
   alignment, disambiguation and deduplication form Sec. 5.2. The survey
   never discusses resolving identity before or during extraction,
   cross-document versus within-document identity, or scoring merges
   against gold clusters.

## Claims

- LLMs move KG construction from rule-based, modular pipelines to
  "unified, adaptive, and generative frameworks" (Sec. 1, Sec. 7).
- Three trends: static schemas to dynamic induction, pipeline modularity to
  generative unification, and symbolic rigidity to semantic adaptability
  (Sec. 7). These are stated as narrative. No measurement or cited
  comparison backs them.
- Static schema-driven extraction gives "precision, logical consistency,
  and interpretability" but "restricts scalability and cross-domain
  generalization" (Sec. 4.1.1). No evidence is cited for either half.
- Nie et al. (2024) "demonstrated that explicit schemas can be effectively
  replaced by reasoning-driven organization" (Sec. 4.2.1). This is the
  survey's strongest statement on the schema question. It is attributed
  to a CoT extraction paper (PVLDB, cited without a usable identifier),
  and the survey quotes no comparison from it.
- LLMs in ontology generation reach quality "comparable to that of junior
  human modelers" / "novice human modelers" (Sec. 3.1.1–3.1.2, citing
  Lippolis et al. 2025b and Saeedizade & Blomqvist 2024).
- In fusion, LLMs "have evolved from simple matchers to adaptive reasoning
  agents" (Sec. 5.2).

## Methods

- Literature survey. The search method, inclusion criteria and time window
  are not stated. 50 references. About 30 of them are the LLM-era systems
  that make up the taxonomy (our count).
- **Taxonomy (Fig. 1).**
  - *Ontology construction.* Top-down, with LLMs as ontology assistants:
    CQ-based (Ontogenia, CQbyCQ, Lippolis et al. 2025b) and natural
    language-based (LLMs4OL, NeOn-GPT, LLMs4Life, LKD-KGC). Bottom-up,
    "KGs for LLMs": data-to-schema (GraphRAG, OntoRAG) and structured
    schema induction (EDC, AdaKGC, AutoSchemaKG).
  - *Extraction.* Schema-based, either static (Kommineni et al. 2024,
    KARMA, Feng et al. 2024, ODKE+, Bhattarai et al. 2024) or dynamic and
    adaptive (AutoSchemaKG, AdaKGC). Schema-free, either structured
    generative (Nie et al. 2024, AutoRE, Papaluca et al. 2024, ChatIE,
    KGGen) or open IE (EDC's extract stage).
  - *Fusion.* Schema-level: ontology-driven (Kommineni), data-driven
    (LKD-KGC type clustering), LLM canonicalization (EDC). Instance-level:
    KGGen, LLM-Align, EntGPT, Pons et al. 2025, ComEM. Hybrid: KARMA,
    ODKE+, Graphusion.
  - *Future directions.* KG-based reasoning, dynamic KG memory for agents
    (A-MEM, Zep), multimodal KGs, and KGs as a "cognitive middle layer"
    beyond RAG.
- The same system often appears in several branches. EDC is in three
  (bottom-up ontology, open IE, schema-level fusion), and AutoSchemaKG,
  AdaKGC, KARMA and ODKE+ are each in two. So the branches are roles a
  system plays, not disjoint classes (our reading).

## Results

- None. The survey contains no quantitative result, table or benchmark
  summary. Method descriptions are qualitative ("significantly improving
  alignment precision" for EntGPT, with no figure).

## Critique / open questions

- **Wrong on AutoSchemaKG, judged against the hub's full read of it.** The
  survey says AutoSchemaKG induces schemas "via unsupervised clustering and
  relation discovery", lets "the schema ... evolve iteratively with
  extracted content", "integrates schema-based and schema-free paradigms",
  and supports "real-time generation and evolution of enterprise-scale
  knowledge graphs" (Secs. 3.2, 4.1.2). [[literature/papers/bai2025autoschemakg]]
  describes a post-hoc labelling pass over already-extracted triples. It
  has no clustering and no merging of the concept phrases, and the
  extractor never sees the types. Its graphs come from web corpora
  (Dolma), and nothing in it is real-time or enterprise. The survey also
  files AutoSchemaKG under schema-*based* extraction (4.1.2), when the
  schema does not guide extraction there at all. Our inference: the
  survey is working from abstracts. Its system descriptions should not be
  cited as facts without checking the primary source.
- **KGGen and ComEM are described accurately.** KGGen is clustering after
  extraction (consistent with [[literature/papers/mo2025kggen]]). ComEM
  is a cascade from a small to a large LLM
  ([[literature/papers/wang2024match]]).
- **The open question is not touched.** No cited work compares a designed
  ontology with an induced one under one extractor. The nearest cited
  work, EDC, runs both modes but scores them differently (see Follow-up).
  The survey's closing trend, "static schemas to dynamic induction", is a
  claim about what the field publishes, not about which works better.
- **Sloppy references.** Kommineni et al. 2024 is cited as "Journal Name,
  2024", a template placeholder. Nie et al. 2024 is cited with "ISSN,
  2150:8097". ComEM (2024) is called "more recent" than KGGen (2025).
- The "dynamic knowledge memory for agentic systems" direction (Sec. 6.2)
  is two sentences on A-MEM and Zep. Nothing there is new to the hub.

## Trust signals

- **Credibility:** 2 — one student author at Xidian University. The PDF
  claims ICAIS 2025, but the venue's review process was not established
  and no citation count is known. No search protocol is given. There is
  a placeholder reference, and at least one core system (AutoSchemaKG) is
  mischaracterized against its own paper.

## Follow-up

- **Relevance:** 2 — it frames the area and supplies leads, but it adds no
  evidence on either write-time commitment (schema or identity), and its
  taxonomy is too coarse to seed a concept.
- **Leads for the designed-vs-induced question** (named in the survey,
  not ingested):
  - **EDC, Zhang & Soh, EMNLP 2024, arXiv 2404.03868.** This is the
    closest existing near-miss. The same pipeline, with GPT-3.5 doing
    open IE, runs with a given target schema ("target alignment") and
    without one ("self-canonicalization") on the same three datasets
    (WebNLG, REBEL, Wiki-NRE). Per the arXiv HTML, which we read only for
    this lead, target alignment is scored by token-level P/R/F1 against
    gold triples, and self-canonicalization by two annotators on
    precision, relation count and redundancy. No table puts the two side
    by side. Already flagged from bai2025autoschemakg and meher2025inside.
    It now has three pointers. Ingest it next.
  - **Feng, Wu & Meng 2024, arXiv 2412.20942** ("Ontology-grounded
    automatic KG construction ... under Wikidata schema"). It generates an
    ontology from CQs and grounds it in Wikidata relations. The abstract
    gives no designed-vs-induced arm. Read but not listed in the
    2026-12-04 candidates file.
  - **AdaKGC, Ye et al., arXiv 2305.08703.** Schema-adaptable extraction
    under schema change (SPI prefix plus schema-constrained decoding). It
    may hold a fixed-vs-evolved-schema evaluation on one model
    (unverified).
  - **ODKE+, arXiv 2509.04696**, and **KARMA, arXiv 2502.06472.** These are
    designed-schema production and multi-agent systems, possible
    designed-arm baselines.
  - **LKD-KGC, arXiv 2505.24163.** Type clustering for schema induction.
    Already cited from abolhasani2026traceable.
- **Leads for identity / fusion:** LLM-Align (arXiv 2412.04690, alignment as
  multiple choice, the "select" shape of wang2024match), EntGPT (arXiv
  2402.06738), Pons et al. 2025 (arXiv 2505.02737) and Graphusion (arXiv
  2407.10794).
- **Against the candidates entry (item 10).** The entry overstates. The
  schema-based / schema-free split covers extraction only, not "each" of
  the three stages. The survey is too thin to seed a concept on its own.
  The entry also omits the venue claim (ICAIS 2025, per the PDF header).
  "No code" is correct.
