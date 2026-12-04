---
kind: paper
title: "Less is More: Denoising Knowledge Graphs For Retrieval Augmented Generation"
authors: ["Yilun Zheng", "Dan Yang", "Jie Li", "Lin Shang", "Lihui Chen", "Jiahao Xu", "Sitao Luan"]
institutions: ["Nanyang Technological University", "Nanjing University", "Mila - Quebec AI Institute", "University of Montreal"]
year: 2025
venue: "arXiv 2510.14271 (cs.CL), v1 2025-10-16, preprint (9-page main text, 22 pages with appendices A–D)"
peer_reviewed: false
url: "https://arxiv.org/abs/2510.14271"
code_url: "https://github.com/157114/Denoise"    # named in the abstract; the reproducibility statement also says supplementary material; not checked
citations: null
source: "raw/papers/zheng2025less.pdf"
added: "2026-12-04"
relevance: 3
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/write-time-structure-commitment]]"
  - "[[concepts/verified-memory-writes]]"
tags: ["graph-rag", "knowledge-graph-construction", "entity-resolution", "blocking", "entity-merging", "synonym-linking", "triple-reflection", "llm-as-judge", "kg-denoising", "lightrag", "hipporag", "ms-graphrag", "ultradomain", "post-hoc-consolidation"]
---

# Less is More: Denoising Knowledge Graphs For Retrieval Augmented Generation

## TL;DR

DEG-RAG is a **post-hoc cleanup pass** over a knowledge graph that an LLM
has already extracted chunk by chunk. It has two steps. **Entity
resolution** blocks entities, matches them by embedding similarity and
merges each group into one node. **Triple reflection** has an LLM score
each triple from 0 to 1 and drops those below δ_TR = 0.2. The authors
apply it to four Graph-RAG systems built in the DIGIMON framework
(LightRAG, HippoRAG, and local and global MS GraphRAG). They test on four
UltraDomain sets of 125 questions each. Qwen3-235B-A22B does the
extraction and answering. The metric is a pairwise LLM-judge win rate of
cleaned against original graph.

The **40% entity reduction is a setting, not an outcome.** The matching
threshold is tuned so that exactly 40.00% of entities go in every cell
(Sec. 5.1, Table 6). What the paper measures is whether QA judged that
way gets better at that compression.

Five results matter for this graph:

1. **Cleaned graphs win the judge's comparison in 61 of 64
   system×dataset×criterion cells, by modest margins** (Table 1; all 48
   for the three non-HippoRAG systems, our count).
   LightRAG Overall is 57.6 / 58.4 / 51.6 / 54.0% (Agriculture / CS /
   Legal / Mix). LGraphRAG is 52.8 / 53.2 / 55.2 / 57.6%. GGraphRAG is
   52.6 / 51.8 / 52.4 / 50.6%. HippoRAG, whose graph has entity names but
   no descriptions, is flat: 51.8 / 50.4 / 50.0 / 51.6% Overall, and it
   loses Diversity on Mix (48.4%). The authors explain this by the missing
   descriptions (Sec. 5.2).
2. **Entity resolution, not triple filtering, carries the gain**
   (Fig. 5, LightRAG, values read off the bars). Full method: about 57.5 /
   59.5 / 51 / 55.5 (Agriculture / CS / Legal / Mix). Without entity
   resolution, i.e. triple reflection alone: about 50 / 53.5 / 50 / 50.
   Without triple reflection: about 52 / 55.5 / 50.5 / 53.5. **Random
   merging** of the same 40% scores about 49.5 / 47.5 / 47.5 / 48. That is
   only 0.5–2.5 points below the unmerged graph.
3. **Destructive merging beats non-destructive linking, and the hybrid
   is worst** (Fig. 3, merge type). Direct merging (random canonical,
   descriptions concatenated and summarised past 4,000 tokens; Sec. 4.1,
   App. C.3) scores about 59.5 / 51.5 / 57.5 / 55.5 (CS / Legal /
   Agriculture / Mix). Synonym edges only score about 52.5 / 55 / 51 /
   45.5, so linking wins on Legal. Merging plus synonym edges scores about
   46 / 47.5 / 47 / 52.5, which is **below 50%, worse than no
   resolution**, on three of four sets.
4. **Using the entity type as a blocking key helps on two of four sets,
   not "consistently"** (Fig. 3, blocking). Entity-type blocking scores
   about 64 on CS and 63 on Agriculture, against about 59.5 and 57.5 for
   semantic blocking. On Legal and Mix, structural blocking is highest
   (about 52.5 and 59.5 against 52 and 58.5 for type). Sec. 6 nevertheless
   calls type-aware blocking "consistently strong". Where the types come
   from (τ, Sec. 4.1) is not stated. LightRAG's extractor emits types;
   LGraphRAG runs with types disabled (App. C.1).
5. **Match on the entity's own embedding; neighbourhood-only matching
   hurts** (Fig. 3, similarity). Ego-node similarity scores about 59.5 /
   51.5 / 57.5 / 55.5. Neighbour-only scores about 46 / 42 / 42.5 / 55,
   and type-aware neighbour-subset scores about 46.5 / 43 / 39.5 / 54.
   Adding neighbours to ego helps only on Legal and Mix. Classic KG
   embeddings are competitive: ComplEx scores about 60.5 against 57.5 for
   Qwen3-Embedding-8B on Agriculture, and 52.5 against 51.5 on Legal. But
   it scores 46.5 against 55.5 on Mix. TransE is the worst on every set
   (about 38.5–51).

## Claims

- LLM extraction run chunk by chunk does not keep track of entities it
  has already emitted. So it writes variants (case, morphology,
  abbreviation, multilingual, typos; Fig. 1). The string-match
  deduplication in LightRAG and MS GraphRAG leaves these unresolved
  (Secs. 1, 4).
- Denoising (entity resolution plus triple reflection) gives a smaller
  graph that improves Graph-RAG QA across four systems and four datasets
  (abstract, Sec. 5.2).
- The paper calls itself "the first comprehensive exploration of entity
  resolution in LLM-generated KGs" (abstract, Sec. 1).
- Component findings: type-based blocking is best, classic KG embeddings
  can rival LLM embeddings, ego similarity is essential, and direct merging
  beats synonym linking (Secs. 5.3, 6).
- Graph-RAG tolerates aggressive merging "so long as coarse-grained
  semantics are preserved", up to 70% entity reduction on Legal and Mix
  (Sec. 5.4).
- Proposition 1: without entity resolution, Graph-RAG degrades to
  vanilla RAG. So every benefit of Graph-RAG comes from the connectivity
  that resolution creates (Sec. 4.3). App. D calls the proof "not a
  formal proof but rather an intuitive argument".

## Methods

- **Pipeline** (Secs. 3–4, after Christophides et al. 2020). Raw triples
  per chunk → deduplication map φ → canonical entities with merged
  descriptions (Eqs. 3–5).
  - **Blocking.** Three options: semantic (k-means on description
    embeddings, k = sqrt(|E|/10)); entity type (k-means within
    oversized type blocks); structural (one block per neighbour set of
    any entity with ≥2 neighbours).
  - **Matching.** Six embeddings: TransE, DistMult, ComplEx, CompGCN,
    R-GCN, Qwen3-Embedding-8B. Five similarity modes: ego, neighbour mean,
    type-aware neighbour mean, ego+neighbour, ego+type-aware neighbour.
    Pairs above δ_ER are grouped.
  - **Merge.** Three options: direct merge; synonym edges only; merge
    plus synonym edges.
  - **Triple reflection.** Commonsense-reasonableness prompt, scored
    0.0–1.0 (App. C.4); threshold 0.2.
- **Defaults** (Sec. 5.1). 40% entity reduction, semantic blocking, LLM
  embeddings, ego similarity, direct merge. Chunks of about 1,200 tokens
  with 100 overlap, top-5 retrieval, fixed token budgets per system
  (App. C.1).
- **Data** (App. A, Table 2). UltraDomain Agriculture (12 docs, 1.95M
  tokens), CS (10 docs, 2.05M), Legal (94 docs, 4.87M) and Mix (61 docs,
  0.61M); 125 questions each. Graphs have 8.9k–42.4k entities. HippoRAG's
  have roughly twice as many entities as the others and no descriptions.
- **Evaluation** (Sec. 5.1, App. C.5). Pairwise LLM judge on
  Comprehensiveness, Diversity and Empowerment, plus Overall, following
  the LightRAG protocol. There are two passes with the order swapped, and
  ties are recorded. The judge model is not named. The only LLM named for
  "LLM API calling" is Qwen3-235B-A22B, served on 8×H20. There are no gold
  answers and no gold entity clusters.
- **Extra runs.** Other answering backbones on LightRAG (GPT-4o-mini,
  Gemini-2.5-flash; App. B.1, Table 3). Token use at 20–80% reduction
  (App. B.2, Table 4). A qualitative case study (App. B.3, Fig. 6, Table 5).

## Results

- **Graph shrinkage (Table 6).** Entities fall exactly 40.00% in every
  cell, by construction. Relations fall 26.1–61.6% (e.g. GGraphRAG Legal
  36,507 → 14,025). The intro says "approximately 40% of entities and
  relations" and the conclusion says "around half".
- **Main QA comparison (Table 1).** See TL;DR item 1. The largest margins
  are on Diversity: GGraphRAG Agriculture 63.86%, HippoRAG CS 64.46%,
  LGraphRAG Legal 63.2%. Diversity is the criterion most open to
  verbosity effects (our inference).
- **Reduction sweep (Fig. 4, LightRAG, ratios 0.1–0.8).**

  | Dataset | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 |
  |---|---|---|---|---|---|---|---|---|
  | CS | 49.4 | 52.7 | **64.3** | 59.6 | 55.7 | 53.0 | 48.8 | 39.6 |
  | Legal | 48.3 | 49.5 | 51.9 | 51.3 | **53.5** | 50.9 | 51.3 | 40.4 |
  | Agriculture | 57.1 | **64.9** | 58.1 | 57.6 | 54.5 | 46.3 | 46.9 | 49.9 |
  | Mix | 55.2 | 53.7 | 52.2 | 55.5 | **60.7** | 57.0 | 56.6 | 41.7 |

  The peak falls at 0.2–0.5 depending on the dataset, so the 0.4 default
  is the peak for none of them. Agriculture drops below 50 from 0.6. All
  four drop at 0.8. The x-positions are inferred from the 0.4 values
  matching Fig. 3's defaults (our reading).
- **Case study (App. B.3).** Correct merges include "ARIMA methodology"
  → "ARIMA model". The paper also shows "K-means Algorithm" → "Clustering
  models", and "Naive Bayes Model" and "Support Vector Machine Model" →
  "Decision Tree". It describes these as "merges driven by semantic
  similarity" and calls the process "generally reasonable". They are
  wrong identity merges.
- **Backbones (Table 3).** On LightRAG, cleaned graphs also win with
  GPT-4o-mini (Overall 66.3 / 58.1 / 52.4 / 54.4) and Gemini-2.5-flash
  (53.2 / 56.0 / 58.8 / 58.0).
- **Tokens (Table 4, LightRAG).** At 40% reduction, total tokens change
  +20.2% on Mix (1,126,360 → 1,353,409), +1.9% on CS, +1.8% on
  Agriculture and −1.8% on Legal (our arithmetic). The text reads this as
  "no significant differences". Prompt tokens fall only at 60–80%.

## Critique / open questions

- **Against the candidates summary: right on scope, overstated on
  "consistently".**
  - "First systematic evaluation" is the authors' own claim. The grid
    is as described: 3 blocking × 6 embeddings × 5 similarity × 3 merge
    options. But each axis is varied one at a time from the default,
    on LightRAG only (our inference: Fig. 3's default bars equal
    LightRAG's Table 1 four-criterion means, e.g. CS 59.6, Legal 51.3).
  - "Shrinks graphs" is true by fiat. The 40% is a target the
    threshold is tuned to hit, so the method has no stopping rule of
    its own.
  - "Consistently improves QA across Graph-RAG variants" holds for
    LightRAG and the two MS GraphRAG variants, but by 0.6–8.4 points in
    a judged win rate (Overall, above 50%). HippoRAG is at parity on Legal (50.0% in all
    four rows) and loses Diversity on Mix. Within the component grid,
    "consistently strong" type blocking leads on only two of four
    sets.
- **Entity-resolution quality is never measured.** There are no gold
  clusters and no pairwise precision or recall, only downstream judged
  QA. The case study shows category-collapsing merges: an SVM merged into
  a decision tree. Random merging of 40% of entities costs only 0.5–2.5
  points against the original graph (Fig. 5). That says the judge metric
  is weakly sensitive to identity errors (our inference). It also means
  "less is more" may partly be "shorter, denser context reads better" and
  not "correct identities".
- **Weak evaluation.**
  - 125 questions per dataset and a single run. No variance, confidence
    intervals or significance tests.
  - The only metric is an unnamed LLM judge scoring comprehensiveness,
    diversity and empowerment. These criteria reward longer and broader
    answers. There is no accuracy against gold answers.
  - The judge is plausibly the same Qwen model that extracted and
    answered (our inference; the paper does not say).
  - Many component readings are differences of 1–3 points in
    LLM-judged win rate. Fig. 3 and Fig. 5 values above are read off
    bars.
- **Table errors.**
  - In Table 1, LightRAG's Legal "Orig." column (43.60 / 41.60 / 42.00 /
    42.40) is identical to Agriculture's. Its cells sum to 92.8–94.4%,
    where every other cell sums to 100%.
  - Table 3 repeats Agriculture's Qwen values for Legal (Clean 56.40 /
    58.40 / 58.00 / 57.60), which contradicts Table 1's 50.80 / 51.20 /
    51.60 / 51.60.
  - At least one Legal LightRAG result is therefore a copy error.
- **Proposition 1 does not cover the baseline it is used against.** It
  assumes deduplication is the identity map. But every baseline already
  merges exact string matches across chunks, so the original graphs are
  connected. The proposition shows that some resolution is needed. It
  says nothing about whether embedding resolution beats string matching,
  and App. D concedes it is informal.
- **For [[concepts/write-time-structure-commitment]] (our reading).**
  - **Entity identity.** The paper diagnoses a write-time failure: the
    extractor cannot "recall and connect new concepts to previously
    identified entities" across chunks (Sec. 1). It then fixes this in
    a separate batch pass after extraction. It does not test resolving
    at write time (e.g. showing the extractor the existing entity
    list). So it is evidence that unresolved identity costs something,
    not that post-hoc beats write-time.
  - **Schema.** There is no schema designed up front. Types, where
    present, are whatever the extractor emitted. Their usefulness as a
    blocking key on CS and Agriculture is weak evidence that even a
    light induced type layer pays at consolidation time.
  - **Merge vs link.** Destructive merging beat keeping both nodes plus
    a synonym edge on three of four sets. Merge-plus-link was worse
    than doing nothing on three. A store that keeps aliases as separate
    nodes pays for it at retrieval time.
- **For [[concepts/verified-memory-writes]].** Triple reflection is a
  context-free LLM plausibility check, not verification against the
  source. It asks whether a triple "belongs to commonsense knowledge"
  (App. C.4). On its own it gives about 50% against the original on
  three of four sets (Fig. 5). Its Table 5 examples reject things like
  "Michael Scott is involved in the SEC lawsuit" as fictional, with no
  look at the source document. A filter like that can delete true
  domain-specific facts that sound implausible (our inference). The
  authors note the calibration bias (Sec. 6).
- **Scale.** The graphs have at most 42k entities, and the authors call
  them "non-large-scale" (Sec. 6). The cost of resolution (k-means,
  pairwise similarity, 4,000-token summarisation of merged descriptions)
  is not reported.

## Trust signals

- **Credibility:** 2.
  - For: NTU, Nanjing University and Mila authors. Code named. The
    pipeline and prompts are fully specified (App. C). The authors
    state their limits: small graphs, judge calibration, dependence on
    descriptions.
  - Against: preprint, not peer reviewed. The code was not checked. The
    only evaluation is an unnamed LLM pairwise judge on 125 questions per
    set, run once with no variance. Entity resolution is never scored
    directly. The headline reduction is fixed by the setup. Proposition 1
    is informal. Two tables contain copy errors in the Legal LightRAG
    cells.
  - Not 3: a reputable group with code would sit at 3, but the
    evaluation cannot tell correct merges from compression, and the
    tables have errors.

## Follow-up

- **Relevance:** 3. It is the most direct measured evidence the hub has
  that an LLM-built graph without cross-chunk entity resolution retrieves
  worse. It also has a component grid (type as blocking key, merge vs
  link) that bears on [[concepts/write-time-structure-commitment]].
  - Not 4: the resolution is post-hoc, not at write time. There is no
    schema arm. And a judged win rate that random merging barely moves
    is weak evidence for any concept to lean on.
- **Checks a future reader can run cheaply.**
  - From the released code, score the merges against a hand-labelled
    sample of ~200 merged pairs on CS. Precision at 40% reduction is the
    number the paper lacks.
  - Re-run the original-vs-clean comparison with a gold-answer metric
    (UltraDomain has none, so use a multi-hop set with answers), several
    seeds, and an outside judge.
  - Compare the post-hoc pass with write-time resolution: give the
    extractor the current entity list for each chunk, at matched token
    cost.
- **Candidates** (cited, not yet in the graph):
  - Zhou et al. 2025, "In-depth Analysis of Graph-based RAG in a
    Unified Framework" (DIGIMON, arXiv 2503.04338), the framework the
    experiments run on.
  - Christophides et al. 2020, "An overview of end-to-end entity
    resolution for big data" (ACM Computing Surveys 53(6)), the
    blocking/matching/merging taxonomy used here.
  - Huang et al. 2024a, "Can LLMs be good graph judge for knowledge graph
    construction?" (arXiv 2411.17388).
