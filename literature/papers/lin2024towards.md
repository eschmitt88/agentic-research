---
kind: paper
title: "Towards Accurate and Efficient Document Analytics with Large Language Models"
authors: ["Yiming Lin", "Madelon Hulsebos", "Ruiying Ma", "Shreya Shankar", "Sepanta Zeighami", "Aditya G. Parameswaran", "Eugene Wu"]
institutions: ["UC Berkeley", "Tsinghua University", "Columbia University"]
year: 2024
venue: "ICDE 2025 (41st IEEE Int'l Conf. on Data Engineering, Hong Kong, May 2025) per the senior author's publication list; the PDF read is arXiv 2405.04674 v1 (cs.DB, 2024-05-07, 16 pages), which carries no venue mark. The author's tech-report PDF (zendb-tr.pdf) is textually the same."
peer_reviewed: true    # ICDE 2025 per Parameswaran's papers.json; no proceedings page or DOI seen, camera-ready not read
url: "https://arxiv.org/abs/2405.04674"
code_url: null         # neither the PDF, the tech report nor the arXiv page links code
citations: null
source: "raw/papers/lin2024towards.pdf"
added: "2026-12-05"
relevance: 3
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/write-time-structure-commitment]]"
  - "[[concepts/multi-granularity-memory]]"
  - "[[concepts/citation-anchoring]]"
tags: ["zendb", "document-analytics", "sql-over-documents", "designed-schema", "lazy-attribute-extraction", "semantic-hierarchical-tree", "layout-induced-structure", "templatized-documents", "rag-baseline", "llamaindex", "tree-search", "per-document-evaluation", "no-entity-resolution", "gpt-4-32k", "small-query-workload"]
---

# Towards Accurate and Efficient Document Analytics with Large Language Models

## TL;DR

ZenDB answers SQL queries over collections of PDFs that share a layout
template. At ingest it builds a **Semantic Hierarchical Tree (SHT)** per
document from header formatting alone. It clusters phrases by visual
pattern (font, size, caps, numbering, centering), uses GPT-4 only to
drop non-header clusters, and does that for **one document per
template**. Other documents are matched to a known template without any
LLM call. A database administrator **designs** the schema: tables and
attributes, each with a natural-language description. ZenDB maps each
table to an SHT node and each tuple to a node under it, then fills
attribute values **lazily at query time**. It searches the tree top-down
over per-node summaries, like reading a table of contents.

On 3 collections (100 papers, 41 Malibu civic agendas, 80 US DOT
violation notices), 9 queries each, and GPT-4-32k for every arm:
- Mean precision and recall are 0.72 / 0.53, 0.73 / 0.84 and
  0.73 / 0.74.
- Whole-document GPT-4 (GPT_single) scores 0.74 / 0.38, 0.45 / 0.45 and
  0.71 / 0.77, at 10–29× ZenDB's tokens.
- The best LlamaIndex RAG arm scores at most 0.51 precision and 0.38
  recall on any dataset.

The headline "up to 61% / 80% over RAG" is in absolute points and comes
from the civic set only, each figure taken against a different RAG arm.

## Claims

- Templated documents put headers at the same semantic level in the same
  visual pattern. That pattern recovers a semantic hierarchy, and the
  hierarchy works as an index (§1, §3).
- **Theorem 3.1.** If a document's true SHT is "well-formatted", and the
  LLM correctly flags non-headers, `oracle_gen` recovers the true SHT.
  Well-formatted means:
  - siblings share a visual pattern, and
  - every visual pattern has one unique path of patterns back to the
    root.
- Users can "impose a schema … all via SQL". Attributes can be added at
  any time, and their values are computed only when a query needs them
  (§2, §4.1).
- ZenDB gets "up to 30× cost savings compared to LLM-based baselines,
  while maintaining or improving accuracy". It beats RAG "by up to 61% in
  precision and 80% in recall, at a marginally higher cost" (abstract).
- RAG's failure is that "relying solely on retrieving physical chunks
  based on embedding similarity … fails to accurately identify the
  appropriate text spans". ZenDB's gains are "thanks to the use of
  semantic structure" (§7.2, Exp. 2).

## Methods

- **What "templatized" means (§1, §3.1–3.3).**
  - Documents made from a shared template: same-venue papers, one
    county's agendas, one agency's notices.
  - The operational requirement is visual. Each phrase gets a pattern
    `[size, font name, type, all_cap, num_st, alpha_st, center]`, taken
    from pdfplumber word features. So input must be rich-text PDF or
    Word; plain text carries no signal.
  - Templates are not assumed rigid or unique. A document matches a
    known template if its patterns cover any non-empty **prefix** of the
    template's levels. The reason given: deeper headers vary more between
    authors.
  - Header filtering: for each visual cluster, sample k = 10 phrases and
    ask GPT-4 "Is the phrase [s] a header?". Drop the cluster if most
    answers are no. On a separate check (200+ documents from 16 datasets
    in 6 domains) this removed non-header clusters correctly on 97% of
    documents, for $0.37 in total.
  - The tree is then assembled deterministically, cluster by cluster, in
    phrase order.
- **Schema split (§4–5).**
  - *Designed by the user:* DTables, via
    `CREATE TABLE … WITH DESCRIPTION` and
    `ALTER TABLE ADD attr TYPE WITH DESCRIPTION`. Attributes can be added
    lazily.
  - *Extracted by the system:* the SHT (layout-induced, no semantics),
    plus hidden per-tuple attributes (`doc_id`, `text_span`, `node`).
  - At table-creation time, GPT-3.5 runs on **one document per
    template**:
    - `table_oracle` walks the SHT top-down to find the table node;
    - `tuple_oracle` marks which nodes below it are single tuples.
  - Every other document with that template is filled by two **rules**:
    - Rule 1: the table node is the node at the same depth whose header
      text is similar enough; otherwise the root.
    - Rule 2: every node at the tuple depth becomes a tuple; otherwise
      the table is flagged `multi_tuple`.
  - `multi_tuple` covers a leaf that holds many tuples, such as a
    references section. At query time one LLM call extracts all matching
    tuples from that node's text.
  - Attribute values stay NULL until a query reads them. Each predicate
    evaluation is cached as its own column, e.g.
    `[Projects.name|eq|Capital Improvement]`.
- **Query engine (§6).**
  - Supports non-nested SELECT / WHERE / GROUP BY with aggregates. Joins
    are allowed only on `doc_id`, i.e. within one document.
  - Predicates are reordered by cost × selectivity. Projections are
    pulled up so that attributes are extracted only for surviving tuples.
  - Execution runs document by document.
  - Tree search (Alg. 2): from the tuple's node, ask `search_oracle`
    whether each node's **summary** holds the information, and descend
    into the nodes that pass. On the survivors, `evaluate_oracle` or
    `extract_oracle` is called on the summary, not the full text.
  - A node summary has three parts:
    - (1) the node's header plus its ancestors' headers ("node-name");
    - (2) an NLTK extractive summary of the node (ES);
    - (3) the **single sentence in the node most similar to the
      expression**, by embedding similarity (DS, added at query time).
  - Provenance: each tuple keeps the list of text spans consulted to
    fill or check it.
- **Evaluation (§7.1).**
  - Datasets (Table 1):
    - Publication: 100 papers from 6 conferences, mean 13,230 tokens.
    - Civic: 41 Malibu agendas, 2022–24, one template, mean 3,185
      tokens.
    - Notice: 80 DOT/PHMSA violation notices, one template, mean 3,719
      tokens.
  - Queries: 9 per dataset (27 in all), in groups QG1–QG3 with 1–3
    predicates. Predicate attributes were drawn at random from
    author-defined tables, plus one projected attribute and `doc_id`.
    **Aggregations were omitted from the workload**, although the
    motivating Q1 is a COUNT.
  - Ground truth: Publication uses the human labels from a UC Irvine
    systematic review (20 research questions). For Civic and Notice,
    **who labelled the ground truth is not stated**.
  - Metric: tuple-level precision and recall per query per document,
    averaged. Accuracy comes from one run; latency is the mean of 3 runs.
- **Arms. GPT-4-32k answers in every arm, and all arms answer the same
  SQL; only the context differs.**
  - **GPT_single:** whole document, one call per predicate or projection.
    Every document fits the 32k window.
  - **GPT_merge:** whole document, all predicates in one call.
  - **RAG_seq:** LlamaIndex, 128-token chunks,
    top-k = max(1, 5% × doc_size / 128). So the retrieved context is at
    most about 5% of the document. By our arithmetic that is about 5
    chunks (about 650 tokens) per Publication document and **about one
    128-token chunk** per Civic or Notice document. The rounding rule and
    the embedding model are not stated.
  - **RAG_tree:** LlamaIndex tree index. Fixed-size leaf chunks with
    recursive LLM summaries above them; retrieval returns one
    root-to-leaf path. This is a hierarchy that ignores the document's
    own structure.

## Results

- **Main comparison (Table 2; P / R; tokens ×1000 per query per
  document).**

  | | PUB | CIVIC | NOTICE |
  |---|---|---|---|
  | GPT_single | 0.74 / 0.38, 16.2k | 0.45 / 0.45, 5.4k | 0.71 / 0.77, 5.3k |
  | GPT_merge | 0.63 / 0.40, 13.2k | 0.34 / 0.45, 3.2k | 0.66 / 0.72, 3.7k |
  | RAG_seq | 0.51 / 0.38, 0.40k | 0.12 / 0.13, 0.29k | 0.36 / 0.38, 0.18k |
  | RAG_tree | 0.51 / 0.38, 1.2k | 0.20 / 0.04, 0.66k | 0.20 / 0.17, 0.35k |
  | ZenDB | 0.72 / 0.53, 0.56k | 0.73 / 0.84, 0.53k | 0.73 / 0.74, 0.25k |

- **Where the RAG headline comes from (our arithmetic).**
  - +61 = Civic precision against RAG_seq (0.73 − 0.12).
  - +80 = Civic recall against RAG_tree (0.84 − 0.04).
  - Both are absolute points, and each uses the weaker RAG arm for that
    metric.
  - Against the stronger RAG arm per dataset, the precision / recall
    margins are:
    - Publication: +21 / +15;
    - Civic: +53 / +71;
    - Notice: +37 / +36.
- **Cost against RAG.** ZenDB uses 1.4× (PUB), 1.8× (CIVIC) and 1.4×
  (NOTICE) the tokens of RAG_seq. It uses **fewer** tokens than RAG_tree
  on all three sets (0.56 vs 1.2k, 0.53 vs 0.66k, 0.25 vs 0.35k).
- **Against whole-document GPT-4.**
  - ZenDB ties on Publication precision and Notice (within 0.03).
  - It is +15 points on Publication recall.
  - It is +28 precision and +39 recall on Civic. Civic has 40+ project
    tuples per document (§6.1), and the paper attributes the gain to its
    "complex semantic structure".
  - Stated token savings are "approximately 29×, 10×, and 4×". Table 2
    gives 29×, 10× and **21×** in tokens (33×, 11× and 15× in dollars).
    The Notice "4×" matches neither and is close to the latency ratio
    (6.1 / 1.7 s).
- **Summary ablation (Fig. 11; values read off bar charts, approximate).**
  - Dropping the query-specific top-1 sentence (no-DS) roughly halves
    accuracy or worse. Precision falls from about 0.73 to 0.29–0.37 and
    recall from 0.53 / 0.84 / 0.74 to about 0.19 / 0.36 / 0.32.
  - Dropping the header path (no-node-name) costs about 0.15–0.23
    precision on Publication and Civic, and little on Notice.
  - Dropping the extractive summary (no-ES) costs about 0.01–0.05.
  - There is **no arm that swaps the SHT for fixed chunks** inside
    ZenDB.
- **Ingest cost.**
  - SHT construction (Table 6, GPT-4): $0.05 / $0.01 / $0.01. Mean tree
    sizes are 13.4 / 32.1 / 8.9 nodes over 2.8 / 2.9 / 2.2 levels.
  - Table population (Table 7, GPT-3.5): $0.048 / $0.005 / $0.005, with
    span false-positive rates 0 / 0.08 / 0.04 and false negatives 0 / 0 /
    0. Denominators and the source of ground-truth spans are not given.
  - Publication costs most because it has 6 templates; the other two
    sets have 1 each.
- **ZenDB-light (Fig. 12).** With GPT-3.5-turbo answering instead of
  GPT-4-32k, the paper reports about 7% lower precision and 3% lower
  recall at about 100× lower cost. From the figure, Civic precision drops
  most (about 0.73 → 0.62).
- **Table inconsistency.** RAG_tree's Notice averages (P 0.20, R 0.17)
  do not match its own per-group values. 0.58 / 0.36 / 0.24 averages to
  0.39, and 0.39 / 0.50 / 0.17 to 0.35 (Table 5). This does not touch the
  headline, which is Civic.

## Critique / open questions

- **The gains are hierarchy-over-chunks, not tables-over-chunks.**
  - Every arm receives the same SQL, decomposed into per-predicate and
    per-projection LLM calls. What varies is the context the LLM sees:
    the whole document, 128-token chunks, a summary tree over chunks, or
    an SHT node.
  - The relational layer is held constant, so this paper cannot say
    anything about tables against chunk RAG as stores.
  - Within the context arms, a hierarchy by itself is not what helps:
    RAG_tree is a hierarchy and does no better than flat chunks
    (equal on PUB, worse recall on CIVIC and NOTICE).
  - What helps is (a) segments whose boundaries are the document's own
    sections, and (b) knowing in advance which node is which tuple
    (our reading).
  - The no-DS ablation adds a twist: ZenDB's accuracy depends heavily on
    one embedding-retrieved sentence *inside* the chosen node. So the
    winning recipe is **structure-scoped retrieval**, not structure
    instead of retrieval.
- **The RAG baseline was starved on exactly the set that produced the
  headline.**
  - By our arithmetic, on Civic and Notice RAG_seq retrieves about one
    128-token chunk per call.
  - A Civic query enumerates 40+ projects per document, so recall of
    0.13 is close to forced by the budget.
  - ZenDB spends 1.8× RAG_seq's tokens on Civic.
  - Not tested: a matched-token RAG, a larger k, or section-aware
    chunking (the cheap control).
  - The paper's line "RAG struggles … even for simple queries" is
    supported on Publication (QG1 0.73 vs 0.93 precision). On Civic the
    margin is mostly budget plus tuple enumeration (our inference).
- **How much the result depends on templates cannot be measured from
  this paper.**
  - No arm removes, corrupts or mixes templates.
  - No SHT accuracy is reported on the three evaluated sets. The 97%
    header-filter figure is from a different document set.
  - Two of three sets are single-template, one-publisher collections.
  - On the six-template Publication set, ZenDB only ties whole-document
    GPT-4 on precision and reaches recall of just 0.53.
  - Template dependence is strongest in table population. One LLM-labelled
    document per template, then rules that assume tuples sit at a fixed
    depth under a header with similar text. When a document breaks that
    assumption it falls back to `multi_tuple`, which is one big LLM call
    over a node.
  - The authors list "no templates or … very noisy" templates as future
    work (§9).
  - For heterogeneous collections, such as a research hub's PDFs from
    many venues, expect the Publication numbers, not the Civic ones (our
    inference).
- **A designed-schema data point, with value extraction deferred.**
  - The schema is fully user-designed: table and attribute names plus
    natural-language descriptions. Nothing is induced.
  - Evaporate, which infers a schema, is cited as related work (§8) but
    is not run.
  - The write-time commitments are only (1) the layout tree and (2) the
    table-to-node and tuple-to-node mapping. Attribute values are
    extracted at query time, so adding an attribute costs no
    re-extraction pass.
  - This is a third option between "designed and eagerly extracted" and
    "induced". No arm compares it with eager extraction on the same
    schema.
- **Identity is absent, and the motivating query needs it.**
  - Joins are within-document only. A tuple is a node, and the same
    project appearing in several meetings becomes several tuples.
  - Example 1.1 is "count the number of construction projects of a
    certain type, across meetings" over 41 agendas from one city. If
    projects recur across meetings, a COUNT over the collection
    double-counts them, and the paper has no mechanism to stop that (our
    inference; recurrence is not measured).
  - The paper also notes, and leaves out of scope, that an extracted
    value and a predicate evaluated on the same tuple can disagree
    (§4.2).
- **Evaluation is small.**
  - 27 queries over 3 datasets, all with random attribute choice.
  - Aggregates were excluded, the reason given being that they are
    applied relationally afterwards.
  - Accuracy comes from one run, with no variance.
  - Civic and Notice ground truth has no stated provenance.
- **Against the candidates entry (item 12).**
  - "Saves up to 30% cost" is wrong against the paper: the PDF and the
    tech report say **30×**, and Table 2 supports about 29× on
    Publication. The arXiv abstract-page text does say "30%", so the
    entry faithfully copied a metadata error.
  - "Up to 61% precision / 80% recall" is correct as quoted, but these
    are absolute points, from Civic only, each against the weaker RAG
    arm.
  - The reason line, "direct evidence for tables over chunk RAG", is a
    mischaracterization: tables are held constant across arms (see
    above).
  - "Code: not stated" is confirmed. None is linked anywhere.
  - Venue: the PDF is the 2024 arXiv preprint. The paper appeared at
    ICDE 2025 per the senior author's list.

## Trust signals

- **Credibility:** 3. Strong database groups (Parameswaran and Shankar at
  Berkeley, Wu at Columbia) and peer-reviewed at ICDE 2025, but no code
  or data release, and a 27-query evaluation with one run.
  - For:
    - A correctness theorem for SHT recovery, with its assumptions
      stated.
    - Per-query-group breakdowns (Tables 3–5).
    - Ingest cost reported separately from query cost.
    - The summary ablation shows where the accuracy comes from.
    - Datasets come from real users (Big Local News journalists, a
      systematic review).
  - Against:
    - No code.
    - Ground truth for 2 of 3 sets is not described.
    - The RAG retrieval budget is tiny.
    - One stated cost multiple (Notice 4×) and one RAG_tree average
      contradict the tables.
    - No SHT accuracy measured on the evaluated sets.
    - The arXiv abstract metadata says "30%" where the paper says "30×".

## Follow-up

- **Relevance:** 3. Useful prior art for
  [[concepts/write-time-structure-commitment]]. It adds a designed
  schema with query-time value extraction, a layout-induced
  segmentation, and evidence that document-native segment boundaries beat
  fixed chunks and chunk-summary trees. Not 4:
  - it never compares tables with chunk RAG as stores;
  - it never compares designed with induced schemas;
  - it does no entity resolution;
  - its strongest numbers rest on one single-template collection against
    a budget-starved baseline.
  - It is a database system, not an agent, though agent-built stores face
    the same choices.
- **For a store an agent builds from papers (our inference).**
  - Segment on the source's own section structure rather than fixed
    chunks, and keep the header path with every segment (no-node-name
    cost up to about 0.2 precision).
  - Query-time extraction against a designed schema is a cheap way to
    defer schema commitment.
  - Pair it with identity resolution if any query aggregates across
    documents.
- **Cheap checks a future reader could run.**
  - RAG_seq with a matched token budget and section-aligned chunks on
    Civic. This separates "structure" from "budget".
  - ZenDB with its SHT replaced by fixed chunks, keeping the tuple
    oracles. This isolates the hierarchy.
- **Candidates** (cited, not yet in the graph):
  - Arora et al. 2023, "Language Models Enable Simple Systems for
    Generating Structured Views of Heterogeneous Data Lakes" (Evaporate,
    PVLDB 17(2)). Schema *inferred* by the LLM, then rule-populated: the
    induced counterpart this paper does not run.
  - Sarthi et al. 2024, "RAPTOR: Recursive Abstractive Processing for
    Tree-Organized Retrieval" (ICLR 2024), the recursive-summary
    hierarchy RAG_tree approximates.
  - Hättasch et al. 2023, "WannaDB: Ad-hoc SQL Queries over Text
    Collections" (BTW 2023).
  - Later systems from the same group (DocETL, and "twix" and "bargain"
    on the author's page) continue this line. Not checked.
