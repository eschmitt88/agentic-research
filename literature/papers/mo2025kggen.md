---
kind: paper
title: "KGGen: Extracting Knowledge Graphs from Plain Text with Language Models"
authors: ["Belinda Mo", "Kyssen Yu", "Joshua Kazdan", "Joan Cabezas", "Proud Mpala", "Lisa Yu", "Chris Cundy", "Charilaos Kanatsoulis", "Sanmi Koyejo"]
institutions: ["Stanford University", "University of Toronto", "Independent", "FAR AI"]
year: 2025
venue: "NeurIPS 2025 (39th Conference on Neural Information Processing Systems), per the camera-ready footer of arXiv 2502.09956v2 (cs.CL, 2025-11-06); track not stated. 10-page main text, 24 pages with appendices A–D and the NeurIPS checklist"
peer_reviewed: true    # the v2 PDF carries the NeurIPS 2025 camera-ready footer and checklist
url: "https://arxiv.org/abs/2502.09956"
code_url: "https://github.com/stair-lab/kg-gen"    # abstract; not checked. The PDF does not name a PyPI package
citations: null
source: "raw/papers/mo2025kggen.pdf"
added: "2026-12-05"
relevance: 3
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/write-time-structure-commitment]]"
  - "[[concepts/verified-memory-writes]]"
tags: ["knowledge-graph-construction", "entity-resolution", "relation-normalization", "predicate-clustering", "blocking", "llm-select-duplicates", "post-hoc-resolution", "benchmark", "mine", "llm-as-judge", "graphrag", "openie", "dspy"]
---

# KGGen: Extracting Knowledge Graphs from Plain Text with Language Models

## TL;DR

KGGen is an open-source text-to-KG package. It runs in three stages. An
LLM extracts entities, then triples over those entities, separately for
each source text, through two DSPy signatures. The per-source graphs are
then lowercased and unioned. Finally a **batch resolution pass** merges
duplicate entities, and separately duplicate edge labels (predicates).
The pass clusters items with S-BERT k-means into groups of 128. Within a
group it retrieves each item's 16 nearest items (BM25 and embedding
fused) and asks an LLM which are duplicates and what the canonical alias
is. It repeats until the group is empty, and keeps a cluster map from
alias to members. The paper also releases MINE, a two-part benchmark.

Five results matter for this graph:

1. **Resolution runs after extraction and aggregation, not during
   extraction** (Sec. 4, Fig. 1). The extractor never sees the
   existing node set. Calling it "resolve-while-extracting" is inaccurate.
   It is build-time batch resolution, the same timing as DEG-RAG
   ([[literature/papers/zheng2025less]]). The difference is that it ships
   inside the builder.
2. **The merges are never scored against gold clusters, and there is no
   with/without-resolution ablation.** The evidence for the resolution
   step, which the paper calls its "key innovation", is merge counts on
   one novel (Table 2: entities 4,602 → 3,573 and edge types 3,180 →
   2,448 at 1M characters). Beyond that there is one anecdote ("Olympic
   Winter Games" / "Winter Olympics" / "winter Olympic games"), graph
   pictures (Fig. 6) and a relation-reuse curve (Fig. 7). Sec. 6.6 says
   resolution cuts redundancy "without information loss". Nothing
   measures that. Sec. 8 concedes "over or under de-duplication".
3. **The resolver sees only name strings.** The prompt (App. A) asks for
   items "the same in meaning, such as with variation in tense, plural
   form, stem form, case, abbreviation, shorthand". It gets no source
   text, type or neighbours. So it is surface-form canonicalization. It
   cannot separate two entities that share a name, the failure mode in
   [[literature/papers/amin2026beyond]], or link an alias that shares no
   form (our inference from the prompt).
4. **MINE-1 measures fact recall through retrieval, and the stated
   default model does not produce the headline number.** KGGen scores
   66.07%, against GraphRAG 47.80% and OpenIE 29.84% (Fig. 3). But Sec.
   4.1 names Gemini 2.0 Flash as the extractor, and Table 1a gives
   Gemini 2.0 Flash **44%**, which is below GraphRAG. GPT-4o gives 66% and
   Claude Sonnet 3.5 gives 73%. So the headline row is presumably GPT-4o
   (our inference). The paper does not say which model it used, or which
   model GraphRAG used.
5. **On MINE-2 (downstream RAG), KGGen ties GraphRAG**: 80.63% against
   81.20% "fully answered" (Fig. 5, error bars undefined). GraphRAG does
   no entity resolution, and 0 of 100 of its triples were judged valid
   (Table 1b). So this benchmark cannot see either resolution or triple
   form. The answerer also receives each triple's source text chunk
   (Sec. 5.2) (our inference).

## Claims

- Existing extractors (OpenIE, GraphRAG) lack entity resolution and
  relation normalization. They produce "nearly as many unique relation
  types as edges", which gives sparse graphs and under-specified KG
  embeddings (TransE, TransR) (Secs. 1–2).
- Clustering entities and edges yields denser, more reusable graphs.
  Relation types are reused more as the corpus grows, while GraphRAG
  stays at about 2 uses per type (Sec. 6.5, Fig. 7).
- MINE is "the first benchmark" to measure an extractor's ability to
  turn text into a useful KG (abstract, Sec. 5).
- v2 abstract: "comparable retrieval accuracy" with GraphRAG and "better
  information retention".
- The method generalizes across LLMs (Sec. 6.1.1). It is cheaper and
  faster than GraphRAG at 1M characters (Sec. 6.6).
- Adoption: 700+ GitHub stars and 12,000+ downloads (Sec. 7).

## Methods

- **Extraction (Sec. 4.1, App. A).** Gemini 2.0 Flash through DSPy.
  Step 1 extracts entities ("subjects or objects"). Step 2 extracts
  triples whose subject and object "must be from entities list". The
  authors say the two-step split improves consistency between entities
  and triples, but no comparison is shown.
- **Aggregation (Sec. 4.2).** Take the union of unique entities and edges
  across sources and lowercase everything. No LLM.
- **Resolution (Sec. 4.3, App. A).** Entities and edges are resolved
  separately.
  - Block: embed with S-BERT, then k-means into clusters of 128 items.
  - Within a cluster, for each item: retrieve the top-16 by a fused BM25
    and embedding score. The LLM picks the exact duplicates from that set
    and a canonical alias "similar to aliases that Wikidata uses". The
    item and its duplicates leave the cluster. Repeat until empty.
  - Record merges in cluster maps (alias → members).
  - Clusters run in parallel.
  - The prompt shows the anchor with its candidates and asks for all
    duplicates at once. That is the "select" framing of
    [[literature/papers/wang2024match]], but one-to-many, with no
    candidate-specific context, and with no threshold, verifier or
    abstain-calibration step.
  - Fig. 1 draws a different loop: "create a new cluster by grouping
    nodes and validate grouping using LLM" n times, then "process yet
    unclustered nodes in batches" m times. It does not match the text,
    and the text does not explain the gap.
- **MINE-1 (Sec. 5.1, App. B).**
  - 100 **LLM-generated** articles: mean 592 words, range 440–976, in
    five topic groups.
  - An LLM writes 15 facts per article ("how one object relates to
    another"), and the authors check them by hand.
  - Each extractor builds one KG per article. Each fact is embedded with
    all-MiniLM-L6-v2 and matched to the top-k KG nodes (k not stated).
    The match is expanded to all nodes within 2 hops, and the induced
    subgraph goes to an LLM judge (model not stated), which outputs 1 if
    the fact can be inferred from it.
  - Score: mean % of facts recovered.
  - Judge check: 60 fact–KG pairs scored by hand, 90.2% agreement,
    correlation 0.80.
- **MINE-2 (Sec. 5.2).**
  - Data: WikiQA, which the paper describes as "20,400 questions based on
    1,995 Wikipedia articles". One KG is built over all the articles.
  - Retrieval: rank triples by an equal-weight BM25 + MiniLM cosine score
    and keep the top 10. Add 10 more triples within 2 hops.
  - Answering: an LM answers from the 20 triples **plus their linked
    source text chunks**. An LLM judge checks whether the answer
    contains the expected one.
  - OpenIE is excluded because its triples carry no chunk links.
- **Other evaluations.**
  - SemEval-2010 Task 8 (Sec. 6.3), 100 sentences. Did both gold target
    entities appear among KGGen's entities? Judging allows
    more-specific spans.
  - Triple validity (Sec. 6.4, Table 1b): 100 random triples per method,
    manually checked against the subject–predicate–object form.
  - Scaling and cost (Secs. 6.5–6.6): runs on *The Name of the Wind*, 100
    characters to 1M characters.

## Results

- **MINE-1 (Fig. 3, Table 1a).** KGGen 66.07%, GraphRAG 47.80%, OpenIE
  29.84% (mean over 100 articles). Across extractor LLMs: Claude Sonnet
  3.5 73%, GPT-4o 66%, Gemini 2.0 Flash 44%. No per-article variance is
  reported, beyond the histogram.
- **MINE-2 (Fig. 5).** GraphRAG 81.20%, KGGen 80.63%. The bars have
  unexplained error whiskers that overlap.
- **SemEval-2010 entity capture.** 96/100 sentences had both target
  entities captured.
- **Triple validity (Table 1b).** KGGen 98/100, OpenIE 55/100, GraphRAG
  0/100. GraphRAG emits description sentences rather than
  entity–predicate–entity triples (Fig. 4).
- **De-duplication on the novel (Table 2).**

  | Chars | Entities pre → post | "Relations" pre → post | "Edges" pre → post |
  |---|---|---|---|
  | 10,000 | 90 → 78 (0.867) | 78 → 75 (0.962) | 62 → 57 (0.919) |
  | 100,000 | 727 → 604 (0.831) | 926 → 924 (0.998) | 498 → 424 (0.851) |
  | 1,000,000 | 4,602 → 3,573 (0.776) | 8,137 → 8,094 (0.995) | 3,180 → 2,448 (0.770) |

  "Relations" and "Edges" are not defined. The text's "23% reduction in
  edges" matches the Edges column, so Edges is presumably distinct
  predicate labels and Relations presumably triples (our reading). On
  that reading, each predicate is used 8,094 / 2,448 ≈ 3.3 times at 1M
  characters (our arithmetic).
- **Relation reuse (Fig. 7).** KGGen's uses per relation type rise from
  about 4.9 to about 5.8 to about 9.5. GraphRAG stays at about 2.1. The
  x-axis is in *tokens* (about 4×10⁴ to 4×10⁶), but Sec. 6.5 says 10k /
  100k / 1M *characters*. "An average of 10 times" in the text is the
  top endpoint, not an average (values read off the plot).
- **Cost on the 1M-character novel (Table 3).**
  - Extraction: 2.22M tokens, 273 s, $0.46.
  - Resolution: 3.15M tokens, 279 s, $0.38.
  - Total: 5.37M tokens, 551 s, $0.84.
  - So resolution takes 59% of the tokens and 45% of the cost (our
    arithmetic). The model is not stated.
- **GraphRAG on the same novel (Table 4).**
  - Output: 514 entities, 981 relations, 966 edge types.
  - Time: Table 4 says 2,079 s. The text says 2,319 s "for the
    extraction phase alone".
  - From 100k to 1M characters the time grows 10.1× (205 → 2,079 s).
    That is close to linear, though the text calls it "superlinear"
    (our arithmetic).

## Critique / open questions

- **Against the candidates entry (item 3).**
  - *"Far superior performance over existing extractors."* The v2
    abstract says "comparable retrieval accuracy" and better
    information retention. MINE-2 is a tie (80.63 vs 81.20). The MINE-1
    lead depends on the extractor model: 44% with the stated default
    falls below GraphRAG's 47.80%.
  - *"Iterative clustering of equivalent entities and edges"* is
    accurate. *"Resolve-while-extracting"* is not: resolution is a batch
    pass after all extraction.
  - *NeurIPS 2025*: confirmed by the v2 PDF footer. The track is not
    stated.
  - *`pip install kg-gen`*: not in the PDF. The GitHub URL is.
- **What MINE-1 measures.** It measures whether an LLM judge can infer a
  pre-chosen fact from a 2-hop neighbourhood retrieved around the
  fact's nearest nodes. It is recall only. A wrong or hallucinated
  triple costs nothing, and a larger or denser graph returns more
  context per query.
  - Resolution raises node degree, so it enlarges the retrieved 2-hop
    subgraph. Some of KGGen's gain may be retrieved-context size rather
    than "retention". The size of the retrieved subgraph is not reported
    or controlled (our inference).
  - The articles and facts are LLM-generated (topic-balanced, about 600
    words). The facts are restricted to "how one object relates to
    another", which suits triples.
  - k and the judge model are unstated, so the benchmark cannot be
    re-run exactly from the paper.
- **What MINE-2 measures.** The answerer receives the source chunks
  behind the retrieved triples. The graph mostly works as a chunk index.
  A tie between a resolved graph of valid triples and an unresolved
  graph with 0/100 valid triples says the benchmark is not sensitive to
  either (our inference).
  - "20,400 questions" may count WikiQA question–sentence pairs. To our
    recollection WikiQA has about 3,000 questions; not checked here.
- **Resolution, the claimed core contribution, is never evaluated on its
  own.** There is no gold-cluster precision/recall, no pairwise F1 on an
  ER benchmark, no MINE ablation and no error analysis of the
  over- and under-merging that Sec. 8 admits.
  - Merge counts are not merge quality. A 22.4% entity reduction is
    good only if the merges are right.
  - The name-only prompt means homonyms (two people with one surname)
    will be merged, and the cluster map is the only record.
  - k-means blocking is hard. Duplicates that land in different
    128-item clusters never meet (our inference). No recall estimate
    for blocking is given.
- **Predicate clustering is an induced relation vocabulary.** Merging
  edge labels gives a de-facto schema of relation types that grows from
  the data. That sits between designed relations and
  [[literature/papers/bai2025autoschemakg]]'s unmerged free phrases.
  Fig. 7 shows reuse rising with corpus size. Whether the merged types
  are *correct*, or consistent across runs or extractor models, is
  untested.
- **Internal inconsistencies.**
  - The default extractor (Gemini 2.0 Flash) does not match the headline
    score.
  - Fig. 1's loop differs from the Sec. 4.3 algorithm.
  - Fig. 7 is in tokens while the text says characters.
  - GraphRAG's time is 2,079 s in Table 4 and 2,319 s in the text.
  - Table 2's column semantics are undefined.
  - The checklist claims error bars "where possible". Only Fig. 5 has
    them, and they are undefined.
  - The SemEval-2010 Task 8 relation set is described as "5 broad
    categorical types". To our recollection it has 9 directed relation
    types plus Other; not checked here.
- **Our inference for the hub.** KGGen is the most-adopted reference
  implementation of a build-time resolver: block, then select duplicates
  with an LLM, keep a canonical alias, and keep a merge map. The design
  is reusable. The paper gives no evidence that the resolver is accurate
  or that it improves anything downstream.

## Trust signals

- **Credibility:** 3. The work comes from Stanford (Sanmi Koyejo's STAIR
  lab) with Toronto and FAR AI. It is NeurIPS 2025 per the PDF footer,
  with code released and visible adoption (700+ stars, 12k+ downloads,
  self-reported). Against that: the core resolution step has no
  isolated evaluation; both benchmark tasks are LLM-judged, and one runs
  on LLM-generated articles; several numbers are internally
  inconsistent, starting with the default model's 44% against the
  headline 66%; and there are no variance estimates.
  - Not 4: peer review and code are strong, but the evaluation does not
    support the paper's central method claim.
  - Not 2: top venue, an established lab, open code, and the judge was
    checked against human labels (90.2% on 60 pairs).

## Follow-up

- **Relevance:** 3. It is a widely used, concrete recipe for build-time
  entity *and* predicate resolution (blocking, LLM duplicate selection,
  canonical alias, merge map) for
  [[concepts/write-time-structure-commitment]]. It qualifies that
  concept rather than shifting it: it supplies no evidence that the
  resolution helps, and its own downstream benchmark ties a graph with
  no resolution. Not 4: no gold-cluster or ablation evidence. Not 2: it
  is the direct reference implementation the hub's KG-construction
  theme asked for.
- **Checks a future reader can run cheaply.**
  - Run MINE-1 with KGGen's resolution switched off, holding the
    extractor model fixed. Report the retrieved-subgraph size next to
    the score.
  - Score KGGen's entity resolver on a standard ER set with gold clusters
    (e.g. one of the datasets in [[literature/papers/wang2024match]]),
    with and without passing source context to the prompt.
  - Count cross-cluster duplicates that k-means blocking leaves unmerged
    on the released novel graph.
- **Candidates** (cited, not yet in the graph):
  - Zhang and Soh 2024, "Extract, Define, Canonicalize" (EMNLP 2024).
    Also flagged from [[literature/papers/bai2025autoschemakg]], so this
    is a second citation.
  - Wang et al. 2012, CrowdER (VLDB). The crowdsourced-ER design KGGen
    says it was inspired by.
  - Zhu et al. 2023, LP-Measure. Reference-free KG quality via link
    prediction, a possible gold-free check on merges.
