---
kind: paper
title: "Unstructured Data Analysis using LLMs: A Comprehensive Benchmark (UDA-Bench; published as Bench-U)"
authors: ["Qiyan Deng", "Jianhui Li", "Chengliang Chai", "Jinqi Liu", "Junzhi She", "Kaisen Jin", "Zhaoze Sun", "Yuhao Deng", "Jia Yuan", "Ye Yuan", "Guoren Wang", "Lei Cao"]
institutions: ["Beijing Institute of Technology", "University of Arizona", "MIT"]    # v1 author block; the PVLDB version adds Hunan University (Xu Zhou) and BIT (Yuping Wang) as authors
year: 2025
venue: "arXiv 2510.27119 (cs.DB) v1, 2025-10-31, the only arXiv version, titled '[Experiments & Analysis]'. Published as 'Unstructured Data Analysis Using LLMs: A Comprehensive Benchmark', PVLDB 19(9): 2398–2410, 2026, doi:10.14778/3819518.3819559"
peer_reviewed: true    # the PVLDB version is peer-reviewed; the raw file read here is the arXiv v1 preprint, and several of its numbers differ (see Critique)
url: "https://arxiv.org/abs/2510.27119"
code_url: "https://github.com/BIT-DataLab/Bench-U"    # not named in v1; PVLDB artifact page https://bit-datalab.github.io/bench-u-page; github.com/BIT-DataLab/UDA-Bench resolves to Bench-U (README read via fetch, MIT, 6 datasets, 608 queries, evaluate.py); not cloned
citations: null
source: "raw/papers/deng2025unstructured.pdf"
added: "2026-12-05"
relevance: 3
credibility: 4
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/write-time-structure-commitment]]"
tags: ["document-to-table", "unstructured-data-analysis", "semantic-operators", "benchmark", "relational-ground-truth", "designed-schema", "attribute-extraction", "llm-query-engine", "palimpzest", "lotus", "docetl", "quest", "zendb", "uqe", "evaporate", "chunking-vs-full-document", "join-on-extracted-keys", "inter-annotator-agreement", "llm-judge-matching", "author-conflict-of-interest"]
---

# Unstructured Data Analysis using LLMs: A Comprehensive Benchmark (UDA-Bench; published as Bench-U)

## TL;DR

A database-group benchmark for LLM "query your documents like a
database" systems. The authors **designed a relational schema per
dataset up front**: 147 attributes over five collections, chosen by 6
domain PhD students. Graduate students then hand-filled the tables as
ground truth, which v1 puts at "over 10,000 hours" by 30 students. Any
system can then be scored on SQL-like queries by comparing its output
tuples with the gold tuples, whatever its interface. Seven systems
were run with GPT-4.1-mini: Evaporate, Palimpzest, LOTUS, DocETL,
ZenDB, QUEST and UQE.

Read for this hub, four results matter:

1. **Even with the schema handed over, extraction tops out near 0.5 F1
   on long or specialist documents.** On extract-only queries, the six
   LLM-reading systems average 0.83 F1 on WikiArt and 0.86 on NBA. On
   Legal they average 0.62, on Finance 0.49 and on Healthcare 0.47 (our
   arithmetic from bar readings, Fig. 2). Filter queries are 0.12–0.23
   lower again (Fig. 3).
2. **Dataset difficulty, not system choice, sets the score.** Among
   the six LLM-reading systems, the spread on a given dataset is at
   most 0.14. The spread across datasets is about 0.4. Feeding the
   whole document (Palimpzest, LOTUS, UQE) beats chunk retrieval
   (QUEST, ZenDB) on long documents, by up to 0.14 F1 on Healthcare
   (Fig. 2e).
3. **Joining on an extracted key is the weakest operation.** In the
   join ablation, Disease ⋈ Drug on Healthcare scores about 0.18 F1,
   against about 0.51 for extraction alone on the same collection, and
   NBA joins score about 0.64 (Fig. 11, five queries). The join key is
   a name string the system extracted (Disease.name = Drug.disease).
   So this is cross-document identity resolution under another name,
   and the benchmark has no gold for it beyond the join result (our
   reading).
4. **The 10,000-hour figure is not stable.** The peer-reviewed PVLDB
   version of the same benchmark, on the same five collections plus a
   200-document CSPaper set, reports **4,110 hours (≈0.5 h per
   document)**. It also adds what v1 lacks: an inter-annotator
   agreement study and a stated tuple-matching rule.

## Claims

- No existing benchmark covers LLM-powered unstructured-data-analysis
  (UDA) systems at volume. Prior evaluations used 221 documents and 27
  queries (ZenDB), 1,000 emails and one query (Palimpzest/UQE), or one
  or two attributes per dataset (DocETL).
- A relational view built over the documents is "sufficient to cover
  the evaluation needs of all existing systems", whatever their
  interface (Sec. 1, Example 1).
- For complex datasets, systems that feed entire documents to the LLM
  are most accurate. Chunk-based strategies miss relevant information
  (Summary I).
- For filters, extracting the attribute first and then testing it is
  more accurate than asking the LLM for a boolean (Summary II).
- On long documents, attribute-targeted chunk retrieval is more
  cost-effective "without sacrificing accuracy much" (Summary IV).
- Per-document filter ordering (QUEST) is cheapest among four
  reordering strategies (Fig. 4). Trans-Join beats filter pushdown on
  cost (Fig. 5).

## Methods

- **Datasets (Table 2).**

  | Dataset | Attributes | Files | Tokens max / min / avg | Multimodal |
  |---|---|---|---|---|
  | WikiArt | 19 | 1,000 | 1,665 / 619 / 789 | yes |
  | NBA (Wikipedia; 4 tables) | 28 | 225 | 51,378 / 73 / 8,047 | no |
  | Legal / "LCR" (AustLII, 2006–09) | 19 | 566 | 45,437 / 340 / 5,609 | no |
  | Finance (Enterprise RAG Challenge, 2022 reports) | 30 | 100 | 838,418 / 7,162 / 130,633 | yes |
  | Healthcare (MMedC; 3 tables) | 51 | 100,000 | 63,234 / 2,759 / 10,649 | no |

  147 attributes in total, typed categorical, numerical or string. PDFs
  are parsed with MinerU. Healthcare's 100,000 documents are sampled
  from 680,000. An LLM classifies documents into disease, drug,
  medical institution or other, which yields 6,100 in-category
  documents. **Out-of-category documents get NULL ground truth by
  construction.**
- **Schema (Sec. 3.3).** Designed, not induced. Six PhD students from
  the relevant fields read documents and pick attributes "that pose
  different levels of challenges". Examples: Judge_name is easy.
  Business_cost (Finance) must be summed from industry-specific
  components. Style (WikiArt images) needs art expertise.
- **Labeling (Sec. 3.3, v1).** 30 graduate students, "approximately
  10,000 human hours". Several LLMs (DeepSeek-V3, GPT-4.1,
  Claude-sonnet-4) also extract the attributes, and humans
  "double-check the manually labeled ground truth based on the results
  provided by LLMs". v1 reports no agreement figure and no error rate.
- **Queries (Sec. 3.4).** Five templates per dataset, written by PhD
  students in SQL-like and Python forms, are instantiated by script.
  There are 240 queries: 220 single-table and 20 multi-table. Filter
  counts of 1–5 are set at 20/30/30/10/10%, and operators and literals
  are sampled to vary selectivity. Join paths are fixed per dataset,
  for example Disease.name = Drug.disease and Players ⋈ Teams ⋈
  Managers.
- **Metric (Sec. 4.1).** Per query, precision is |T ∩ GT| / |T| and
  recall is |T ∩ GT| / |GT| over output tuples, averaged across
  queries. **v1 does not say what makes a returned tuple "match" a gold
  tuple**: exact, normalized, LLM-judged or within numeric tolerance.
  Aggregation ablations use relative estimation error.
- **Systems and setup.** Evaporate, Palimpzest, LOTUS, DocETL and
  QUEST run from their own code, with modifications. **ZenDB and UQE
  have no public code, so the authors reimplemented them.** GPT-4.1-mini
  and Qwen3-Embedding-0.6B are the defaults. Each configuration is a
  single run. Optimization and ablation studies use five queries per
  cell, mostly on NBA, WikiArt or Legal, inside QUEST.

## Results

All per-system numbers below are read from bar charts (±0.01), because
v1 prints no accuracy table.

- **Extract-only F1 (Fig. 2).**

  | | Evaporate | Palimpzest | LOTUS | DocETL | ZenDB | QUEST | UQE |
  |---|---|---|---|---|---|---|---|
  | WikiArt | 0.44 | 0.84 | 0.83 | **0.85** | 0.82 | 0.83 | 0.83 |
  | NBA | 0.34 | 0.88 | 0.87 | **0.89** | 0.83 | 0.84 | 0.86 |
  | Legal | 0.31 | **0.67** | 0.66 | 0.57 | 0.57 | 0.58 | 0.65 |
  | Finance | 0.24 | **0.52** | **0.52** | 0.43 | 0.48 | 0.49 | **0.52** |
  | Healthcare | 0.05 | **0.51** | **0.51** | 0.39 | **0.51** | 0.37 | **0.51** |

- **Filter-query F1 (Fig. 3).**

  | | Evaporate | Palimpzest | LOTUS | DocETL | ZenDB | QUEST | UQE |
  |---|---|---|---|---|---|---|---|
  | WikiArt | 0.11 | 0.56 | 0.53 | **0.62** | 0.54 | 0.55 | 0.50 |
  | NBA | 0.16 | 0.69 | 0.66 | **0.73** | 0.68 | 0.70 | 0.62 |
  | Legal | 0.12 | 0.54 | 0.53 | **0.55** | 0.43 | 0.44 | 0.36 |
  | Finance | 0.08 | **0.39** | 0.37 | 0.29 | 0.35 | 0.36 | 0.30 |
  | Healthcare | 0.04 | **0.30** | 0.28 | 0.28 | 0.25 | 0.26 | 0.23 |

- **Cost (Table 3, extract-only, k tokens per document per query).**
  On Finance: DocETL 818.1, LOTUS 297.9, Palimpzest 138.9, UQE 124.0,
  ZenDB 32.3, QUEST 29.3. Evaporate's LLM cost is not reported. Its
  latency is the lowest everywhere (0.16–3.50 s per document). DocETL
  takes up to 1,509 s per document on Finance.
- **By attribute and document type.** Neither v1 nor the PVLDB version
  reports accuracy per attribute or per attribute type (categorical,
  numeric, string, image). Difficulty is shown only per dataset and
  through named examples: first_judge (Legal), Business_cost (Finance)
  and Style (WikiArt). The usable gradient is short and regular
  (WikiArt, NBA: ~0.85) → domain reasoning (Legal: ~0.62) → very long
  (Finance, avg 131k tokens: ~0.49) → noisy mixed collection
  (Healthcare: ~0.47).
- **Operator ablations (five queries each).**
  - Join on NBA (Fig. 11): Extract-All ≈0.64 F1, with-Search ≈0.62. On
    Healthcare: ≈0.18 / ≈0.17.
  - LLM swap inside QUEST on Legal (Fig. 14): extraction ranges from
    0.53 (GPT-4.1-nano) to 0.63 (GPT-4.1). Claude-sonnet-4 and
    DeepSeek-V3 score ≈0.61.
  - Embedding and chunking swaps move F1 by ≤0.08 (Figs. 12–13).
  - Parallelism cuts latency in proportion, with F1 fixed at 0.53
    (Fig. 9).
- **Published version (PVLDB, read for comparison, not the raw file).**
  The six datasets add CSPaper (200 papers, 26 attributes, cross-modal
  attributes). NBA is renamed Player and WikiArt is renamed Art. There
  are 608 queries (10 per subcategory, chosen by human experts) and 175
  attributes, although its Table 2 sums to 173 (our arithmetic). The
  table "Overall Performance across 6 datasets" reports accuracy over
  all queries:

  | | Art | CSPaper | Player | Legal | Finance | Healthcare |
  |---|---|---|---|---|---|---|
  | Palimpzest | **0.58** | **0.56** | 0.69 | **0.52** | **0.39** | 0.24 |
  | QUEST | 0.44 | 0.44 | 0.66 | 0.45 | 0.35 | **0.27** |
  | DocETL | 0.45 | 0.45 | **0.70** | 0.51 | 0.29 | 0.21 |
  | Evaporate | 0.08 | 0.23 | 0.18 | 0.14 | 0.07 | 0.01 |

  LOTUS sits 0.01–0.02 below Palimpzest throughout. Pairwise
  inter-annotator agreement on 191 documents (3,445 values, three
  annotators) ranges from 0.88 (Finance, Healthcare) to 0.98 (Player).
  Tuples are matched by an **LLM-as-judge for semantic equivalence**
  ("Los Angeles Lakers" = "Lakers"). MIN and MAX need an exact match.
  SUM, AVG and COUNT score 1 − min(1, |x−gt| / (min(|x|,|gt|)+ε)).

## Critique / open questions

- **Against the candidates entry.**
  - *"Five datasets."* True of v1. The published version has six.
  - *"Over 10,000 annotation hours."* True of v1, but the authors' own
    peer-reviewed version says 4,110 hours. That covers about 8,191
    labeled documents (our arithmetic: 1,000 + 200 + 225 + 566 + 100 +
    6,100, which matches its "≈0.5 h per document"). The v1 figure
    covers nearly the same documents at 2.4× the hours.
  - *"Code: not stated."* Correct for the v1 PDF. Artifacts are now
    released (code_url above).
  - *"An evaluation template for document-to-table extraction
    accuracy."* Partly. Gold is scored at the query-tuple level, not
    per cell, and v1 never defines a match.
- **The benchmark tests extraction under a designed schema, not the
  schema commitment.** Every system receives the attribute names, and
  often descriptions. Nothing tests whether a system could have chosen
  the attributes, or whether an induced schema would cover the
  designed one. For [[concepts/write-time-structure-commitment]] this
  is the "designed" arm in isolation (our reading).
- **No identity gold.** Join keys are extracted strings, and the gold
  is the joined result. A wrong join cannot be traced to resolution or
  to extraction. The published version's LLM-judge matching quietly
  resolves lexical variants at scoring time. So a system that writes
  "Lakers" in one table and "Los Angeles Lakers" in another is
  forgiven on output, though its own join would fail (our inference).
- **The gold is LLM-touched.** In v1, three LLMs pre-extract and humans
  "double-check". In PVLDB, an LLM ensemble retrieves the candidate
  chunks, humans label with LLM assistance, and an LLM judge flags
  labels for re-check. Healthcare's category split, and therefore which
  documents have NULL gold, is an LLM classifier's output. The authors
  assert the gold "reflects objective facts rather than LLMs outputs".
  No audit separates the two, and errors correlated with the
  GPT-family systems under test are possible (our inference).
  Agreement of 0.88 in the specialist domains also caps how much any
  system score there can mean.
- **Conflict of interest.** Seven of the twelve v1 authors wrote QUEST
  (ref [30]), and Lei Cao co-authored Palimpzest (ref [17]). These are
  the cheapest and the most accurate systems respectively. Every
  ablation runs inside QUEST. ZenDB and UQE, the closest competitors
  to QUEST on cost, were reimplemented by the authors. The PVLDB
  version concedes these results reflect "algorithmic designs rather
  than a definitive verdict on the original systems".
- **The text overstates its own figures.**
  - Summary II says extract-then-filter beats LLM-boolean filters. Yet
    DocETL, which asks the LLM directly, is best on three of five
    datasets in Fig. 3. Palimpzest beats LOTUS by only 0.01–0.03.
  - Summary IV says chunk retrieval loses little accuracy. QUEST trails
    full-document systems by 0.14 on Healthcare and 0.09 on Legal.
  - Fig. 10's bars show Extract-All with the *higher* aggregation error
    (WikiArt 0.76 vs 0.60, NBA 0.84 vs 0.58). The text says Cluster's
    error "is very high". Either the legend or the text is wrong.
- **v1 errors.**
  - An appendix is cited four times, but the PDF ends at the
    references.
  - Healthcare is "10,000" documents in one sentence and 100,000 in
    others.
  - Legal is 570 cases in the text and 566 files in Table 2.
  - A "Llama" output appears in an all-GPT cascade.
  - "UDA-Bench again uses the E5 model" sits inside the description of
    QUEST.
  - All results are single runs with no variance, and the ablations
    use five queries each.

## Trust signals

- **Credibility:** 4. The PVLDB 2026 version is peer-reviewed. The
  groups are Beijing Institute of Technology and Arizona/MIT (Lei Cao,
  a Palimpzest co-author). Datasets, gold tables, queries and
  evaluation scripts are released under MIT, and the published version
  adds an inter-annotator study.
  - Not 5: the authors wrote the system that most ablations run inside
    and reimplemented two competitors. The v1 read here has an
    undefined match rule, figure–text contradictions and an annotation
    figure the authors later cut by 59%. Citations not established.
  - Not 3: peer review plus a released, reusable gold artifact.

## Follow-up

- **Relevance:** 3. It is the reference design for "score an
  extractor against a hand-built gold table". It shows that a designed
  schema does not rescue extraction on long or specialist documents
  (~0.5 F1), and that joins on extracted keys are the worst case.
  Not 4: no agent, no schema-design or induction arm, and no identity
  gold, so it qualifies the concept without testing either of its
  commitments.
- **What to borrow as an evaluation template (our synthesis).**
  - Humans fix the schema and fill gold for a sample.
  - Measure annotator agreement *before* scoring systems.
  - State the equivalence rule: exact for categorical values and
    MIN/MAX, bounded relative error for numbers, a recorded judge for
    strings.
  - Report per attribute, which this benchmark does not.
  - Add identity gold (which mentions are the same entity) if joins
    matter.
- **Re-ingest candidate.** The PVLDB version (doi
  10.14778/3819518.3819559) or the repo's `technical_report.pdf`
  supersedes this raw file. The numbers here are v1 unless marked.
- **Candidates** (cited, not in the graph): Palimpzest (Liu et al.
  2024, arXiv 2405.14696), LOTUS semantic operators (Patel et al. 2025,
  arXiv 2407.11418), DocETL (Shankar et al. 2025, arXiv 2410.12189),
  ZenDB (Lin et al. 2024, arXiv 2405.04674), QUEST (Sun et al. 2025,
  arXiv 2507.06515), and Evaporate (Arora et al., arXiv 2304.09433), an
  LLM-writes-extraction-code design that scored worst here.
