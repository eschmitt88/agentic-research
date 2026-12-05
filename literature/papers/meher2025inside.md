---
kind: paper
title: "Inside CORE-KG: Evaluating Structured Prompting and Coreference Resolution for Knowledge Graphs"
authors: ["Dipak Meher", "Carlotta Domeniconi"]
institutions: ["George Mason University (Department of Computer Science)"]
year: 2025
venue: "arXiv 2510.26512 (cs.CL), v2 2025-11-08, 10 pages. arXiv comment field: \"ICDM 2025\"; the PDF itself carries no venue mark"
peer_reviewed: unknown    # ICDM 2025 rests on the authors' arXiv comment only; main track vs. an ICDM workshop is not stated. The CORE-KG paper it ablates [7] appeared at a workshop (Structured Knowledge for LLMs, 2025)
url: "https://arxiv.org/abs/2510.26512"
code_url: "https://github.com/dipakmeher/corekg-ablation-study"    # footnote 1; repo exists (50 KB: core-kg, ablation1/2, graphragbaseline dirs). The 20 Nexis Uni cases and the expert annotations do not appear to be in it (not inspected in depth)
citations: null
source: "raw/papers/meher2025inside.pdf"
added: "2026-12-05"
relevance: 3
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/write-time-structure-commitment]]"
  - "[[concepts/verified-memory-writes]]"
tags: ["knowledge-graph-construction", "coreference-resolution", "entity-resolution", "pre-extraction-resolution", "structured-prompting", "graphrag", "ablation", "legal-documents", "node-duplication", "no-gold-standard", "single-expert-annotation", "mean-of-ratios", "small-n"]
---

# Inside CORE-KG: Evaluating Structured Prompting and Coreference Resolution for Knowledge Graphs

## TL;DR

A two-arm ablation of CORE-KG, the authors' own pipeline for building
knowledge graphs from U.S. court opinions about human smuggling. CORE-KG
has two parts:

- **Coreference before extraction.** Llama-3.3-70B rewrites each
  document's text seven times in sequence, once per entity type (Person,
  Location, Routes, Organization, Means of Transportation, Means of
  Communication, Smuggled Items), replacing mentions with a canonical
  form.
- **A structured extraction prompt.** It replaces GraphRAG's default
  prompt with type definitions, type-by-type extraction order and an
  in-prompt rule that drops government and legal entities.

GraphRAG v0.3.2 then extracts triples from 300-token chunks. Nodes are
merged by **exact string and type match** only.

Each arm is run once (temperature 0) on **20 case opinions of about
2,000 words each**, and each document gets its own graph of 21–103 nodes.
**There is no gold standard.** Duplicates are found by RapidFuzz
`partial_ratio` ≥ 75 within a type, and then **one domain expert** refines
the clusters. Noisy nodes are whatever that expert marks as irrelevant
(court, appeal, judicial proceedings). Neither metric has an LLM judge, a
second annotator or a recall measure.

The headline numbers are relative changes in per-case mean rates, against
the full pipeline (Table II):

| Arm | Duplicate-node rate | Noisy-node rate | Mean nodes / case |
|---|---|---|---|
| CORE-KG (both modules) | 20.28% | 16.65% | 41.25 |
| no coreference | 26.01% (+28.25% rel., +5.7 pts) | 17.37% (+4.32% rel., +0.7 pts) | 45.85 |
| no structured prompt | 21.15% (+4.29% rel., +0.9 pts) | 28.86% (+73.33% rel., +12.2 pts) | 68.45 |
| GraphRAG (neither) | 30.53% | 27.43% | 77.15 |

So **one in five nodes is still a duplicate after write-time
coreference.** No arm resolves identity after extraction, so the paper
cannot answer write-time against post-hoc resolution.

## Claims

- LLM extraction from legal text yields fragmented graphs because
  coreferent mentions ("Defendant Stone", "Stone") and surface variants
  ("I-35", "Interstate Highway 35") become separate nodes.
- Resolving coreference one entity type at a time avoids "type drift" and
  "feature entanglement" (asserted; no arm resolves all types at once).
- Coreference mainly reduces duplication, and the structured prompt
  mainly reduces noise. The two are "essential and complementary".
- The paper's averaged figures of "38.83% more noise and 16.27% more
  duplication" are plain means of the two arms' relative changes. That is
  not a quantity either arm measures (our observation).

## Methods

- **Data.** The "Opinion" section of 20 U.S. federal and state
  human-smuggling cases (1994–2024) from Nexis Uni. These are the same 20
  cases as the original CORE-KG paper. Example names in the paper are
  fictionalized.
- **Model.** Llama-3.3-70B through Ollama, temperature 0, on one A100
  80 GB, used for both coreference and extraction. GraphRAG v0.3.2,
  embeddings unused.
- **Coreference module (Sec. III-A1).** Seven sequential full-text
  rewrites, one per type. Each prompt has a persona, a task, type-specific
  resolution rules and few-shot examples, and tells the model to resolve
  "without altering the input". Resolution is **within a document**.
  Cross-document coreference is named as future work.
- **Structured prompt (Sec. III-A2a).** One pass with three additions:
  type-ordered extraction before relations; a rule to delete
  government-related entities; and definitions plus examples for all
  seven types.
- **Arms (Sec. IV-C).** Full CORE-KG; no-coref (raw text with the
  structured prompt); no-str-prompt (coreference-resolved text with
  GraphRAG's default prompt); and a GraphRAG baseline (default prompt
  plus "a few in-domain examples"). All arms share the same model and
  GraphRAG build.
- **Metrics (Sec. IV-D).**
  - **Duplication** = Σ(|Cᵢ| − 1) / total nodes, over duplicate clusters
    Cᵢ. The clusters are fuzzy-string candidates refined by one expert.
    The qualitative section counts "Nissan Maxima", "Car" and "Vehicle" as
    one cluster, so the expert merged beyond string similarity.
  - **Noise** = expert-marked irrelevant nodes / total nodes.
  - Rates are computed per case and then averaged over the 20 cases.
  - The paper does not say whether the expert was blind to the arm.
- **Graph-level check.** Node count, edge count and edges-per-node ratio
  for one case (Case 6, Table III), plus a visual inspection of its graphs
  (Fig. 2).

## Results

- **Duplication, per case (Table I; our recount).** Removing coreference
  raises the duplicate rate in 16/20 cases. It is lower in cases 9, 12, 16
  and 20, and in case 9 the gap is large (4.55% vs 14.71%), not "slight".
  Removing the structured prompt raises the rate in only 13/20 cases. The
  paper lists six exceptions, but the table has seven (5, 11, 12, 15, 16,
  19, 20), and one of the paper's six, case 6, actually goes up.
- **Duplicate counts tell a different story from rates (our
  arithmetic).** Mean duplicate nodes per case: CORE-KG 9.05, no-coref
  12.4, no-str-prompt 14.7, GraphRAG 23.9. **Coreference alone
  (no-str-prompt) leaves more duplicate nodes than the structured prompt
  alone (no-coref)**: 14.7 vs 12.4 on average, and more in 14/20 cases.
  Its lower rate comes from having more nodes in the denominator. The
  paper says this about its six exceptions but not about the average.
- **The small effects are fragile under pooling (our arithmetic).** Pooled
  over all nodes rather than averaged per case, duplicate rates are
  CORE-KG 22.2%, no-coref 27.7%, no-str-prompt 21.5% and GraphRAG 31.0%.
  **Pooled, removing the structured prompt *lowers* duplication.** The
  +4.29% figure is a mean-of-ratios effect. Pooled noise is CORE-KG
  15.2% against no-coref 15.6%, so coreference has about no effect on
  noise. Per case, no-coref has noise at or below CORE-KG in 10/20 cases.
  The paper says 5.
- **The noise result is robust.** No-str-prompt is noisier than CORE-KG in
  all 20 cases. It extracts 68.45 nodes per case on average against
  41.25.
- **Whole pipeline against GraphRAG.** Duplicate nodes fall from 23.9 to
  9.05 per case and noisy nodes from 21.55 to 6.25. Most of that comes
  from extracting fewer nodes (77.15 → 41.25). The paper does not measure
  whether the dropped nodes were wanted.
- **Case 6 (Table III).** Nodes / edges / ratio: CORE-KG 32 / 92 / 2.88,
  no-coref 59 / 107 / 1.81, no-str-prompt 76 / 127 / 1.67. That is one
  hand-picked case.
- **Residual duplicates in full CORE-KG (Fig. 2a, case 6).** Examples are
  "Blue Nissan Maxima" with "Vehicle", and "Undocumented Alien" with
  "Aliens". In no-coref, "Antonio" and "San Antonio" stay apart because
  "the merging step relies on matching written names". The authors call
  this a weakness of the post-extraction merge.

## Critique / open questions

- **Against the candidates entry (item 4).** The numbers match the
  abstract: 28.25% duplication without coreference, 73.33% noise without
  structured prompts. ICDM 2025 matches the arXiv comment. Three things
  need correcting or adding:
  - Both figures are **relative** increases in per-case mean rates. In
    points they are +5.7 and +12.2.
  - The 28.25% sizes the effect of *this* coreference module. It does not
    size the duplication problem. The residual duplication with the
    module on (20.3%) is the larger fact.
  - Code is released (footnote 1), although the entry says "not stated".
- **Internal inconsistencies in Table I and the text.**
  - Table I's arithmetic does not always hold. CORE-KG case 6 shows 4
    duplicates out of 32 nodes as 6.25% (4/32 = 12.5%). No-str-prompt case
    11 shows 6/30 as 13% (6/30 = 20%). No-coref case 16 noise shows 6/42
    as 4.29% (6/42 = 14.29%). CORE-KG case 2 has 41 nodes in the
    duplication block and 42 in the noise block.
  - Taking the counts as correct, CORE-KG's mean duplicate rate is 20.60%,
    and the no-coref degradation becomes about +26%, not +28.25% (our
    arithmetic).
  - The text cites "Case 6 … 6.25% to 35.82%" and "Case 13 … 3.57% to
    19.44%". In the table, 35.82% is case 7's no-coref rate (case 6's is
    32.2%), and 3.57% and 19.44% are case 14's.
- **The measurement is thin.** It covers 20 short documents and graphs of
  about 20–100 nodes. One unnamed expert, with no agreement figure and no
  stated blinding, decides both the duplicate clusters and what counts as
  noise. Each arm has one run, and there are no variance or significance
  tests.
- **Noise is partly built into the metric (our inference).** Noise is
  defined as legal and government boilerplate. The structured prompt
  contains an explicit rule to delete government-related entities. So
  most of the 73.33% is the prompt's filter list agreeing with the
  annotator's definition. **Recall is never measured.** The authors
  concede that the unfiltered arm kept useful detail ("Passenger Side
  Backseat", "Bushes" hiding agents) that CORE-KG drops.
- **What the ablation says about write time against after (our
  inference).**
  - CORE-KG resolves identity **before extraction**: it rewrites the
    source text. After extraction there is only an exact-string merge.
    No arm runs a post-extraction resolver such as fuzzy merge, LLM merge
    or candidate selection, and no arm uses a resolver on both sides.
    The study therefore cannot separate *when* identity is resolved from
    *whether* it is.
  - The evaluator itself (RapidFuzz ≥ 75 within type, then human review)
    is a post-hoc resolver. Run as a merge step, it would catch most of
    the residual pairs the paper shows ("San Antonio" / "San Antonio,
    Texas", "Artesia" / "Artesia, New Mexico", "Undocumented Alien" /
    "Aliens").
  - So the residual 20% suggests that resolving before extraction and
    merging afterwards are complements. The duplicate counts above also
    suggest that the extraction prompt matters for identity as much as
    the coreference pass does: a coreference pass under a loose
    extraction prompt leaves more duplicates than a tight prompt with no
    coreference.
- **Rewriting the source has a provenance cost (our inference).** The
  coreference module alters the text that extraction reads. No check is
  reported that the seven rewrites changed only mentions. A wrong merge
  at this stage cannot be seen in the graph, because the graph is built
  from the rewritten text. If the rewrite is kept as the evidence, it
  breaks the "keep the raw source" rule in
  [[concepts/write-time-structure-commitment]] and the auditable-evidence
  rule in [[concepts/verified-memory-writes]].
- **Single-document scope.** Each case becomes its own graph. For an
  agent building one store from a collection, identity across documents
  is the harder problem, and it is untested here (future work, Sec. VI).
- **No downstream task.** Graph quality is never tied to QA or analyst
  use. That is also future work.

## Trust signals

- **Credibility:** 2. An academic group (GMU, DHS-funded) with pipeline
  code released, and a claimed ICDM 2025 placement. That placement rests
  on the arXiv comment alone, with the track unstated. The evaluation is
  20 documents labelled by one expert with no agreement figure. Table I
  has arithmetic errors that move the headline number, and the text cites
  per-case figures that do not match the table. The smaller effects flip
  sign under pooling.
  - Not 3: the internal errors and single-annotator, no-gold metric
    outweigh the venue claim and the code.
  - Not 1: authorship and code are verifiable, and the per-case table is
    published, which is what made the recount possible.

## Follow-up

- **Relevance:** 3. A domain-document ablation of identity resolution
  before extraction, with numbers. It qualifies
  [[concepts/write-time-structure-commitment]]: resolving before
  extraction cut duplicates by about a quarter, but left one node in five
  duplicated, and it has no post-hoc arm. Not 4: the evidence is thin,
  confined to single documents and unanchored to any downstream task, and
  the system is a fixed pipeline, not an agent.
- **Checks a future reader can run cheaply.**
  - Re-run the four arms with the paper's own RapidFuzz ≥ 75 step applied
    as a post-extraction merge, with and without the coreference rewrite.
    That is the missing write-time against post-hoc comparison.
  - Diff each coreference rewrite against the source to count changes
    that are not mentions.
- **Candidates** (cited, not yet in the graph):
  - Meher, Domeniconi and Correa-Cabrera 2025, "LLM-driven knowledge
    graph construction for human smuggling networks" (the original CORE-KG
    paper, Structured Knowledge for LLMs workshop). It reports CORE-KG
    against GraphRAG: −33.28% duplication and −38.37% noise.
  - Zhang and Soh 2024, "Extract, Define, Canonicalize" (arXiv
    2404.03868). Already listed as a candidate from bai2025autoschemakg.
  - Le and Ritter 2023, "Are large language models robust coreference
    resolvers?" (arXiv 2305.14489).
