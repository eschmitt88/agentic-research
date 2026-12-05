---
kind: paper
title: "Rethinking Document Indexing for LLM-based Analysis"
authors: ["Donna Pham", "Zhongwei Xu", "Siyuan Dong", "Haotian Gong", "Lin Ma"]
institutions: ["University of Michigan"]
year: 2026
venue: "CIDR 2027 (17th Conference on Innovative Data Systems Research, Amsterdam, Jan 24–27 2027); arXiv 2611.31679v2 (cs.DB), 2026-12-02; 6 pages + references"
peer_reviewed: true    # CIDR '27 per the PDF's licence footer and running header; a short vision-style systems paper with a "preliminary evaluation"
url: "https://arxiv.org/abs/2611.31679"
code_url: "https://github.com/umich-db/periplus"    # stated on p.1; checked 2026-12-05: exists, Apache-2.0, created 2026-11-05, includes all baseline runners; datasets, built indexes and answers excluded
citations: null
source: "raw/papers/pham2026rethinking.pdf"
added: "2026-12-05"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/write-time-structure-commitment]]"
  - "[[concepts/llm-wiki-pattern]]"
  - "[[concepts/multi-granularity-memory]]"
  - "[[concepts/lossless-context-offload]]"
tags: ["document-indexing", "hierarchical-index", "b-plus-tree", "plain-text-index", "schema-discovery", "per-document-schema", "llm-routing", "evidence-spans", "source-fallback", "compile-time-curation", "amortization", "graphrag", "raptor", "docetl", "doctopus", "narrativeqa", "cuad", "llm-as-judge", "single-run", "cs-db"]
---

# Rethinking Document Indexing for LLM-based Analysis

## TL;DR

Periplus compiles **one document** into a tree of plain-text pages,
shaped like a B+ tree: a root overview, LLM-discovered categories
(e.g. characters / events / facts), optional grouping nodes, and
subject pages whose fields each link to the source span that produced
them. At query time a fixed harness (not a tool-using agent) has the
LLM read child descriptors level by level, follow subject-to-subject
links, collect up to 12,000 characters, answer or say "not found", and
on "not found" re-read the originating chunk. With GPT-5 building and
answering, on 30 NarrativeQA screenplays (885 Qs) and 10 CUAD contracts
(410 Qs), it scores 59.7% and 57.9% (GPT-6.1 Sol judge), 0.1 and 0.9
points below the stateless DocETL pipeline, at 70% / 72% fewer total
input tokens than DocETL. Single run, no intervals. At these n the top
three or four systems on each corpus are statistical ties (our
arithmetic). The released code shows the "structured extraction"
(tables) baseline is a per-question RAG strategy selector, not a
table, so the paper does not test graph vs tables vs navigable index
as cleanly as its framing suggests.

## Claims

- Index design knowledge from databases (B+ trees) should inform
  LLM document analysis; precomputing reusable state beats re-reading
  per query (Sec. 1).
- Three departures from a B+ tree suit LLM readers: content at every
  level (internal summaries answer some questions, like a covering
  index), plain-text pages (model-independent, no rebuild on model
  change), and semantic routing by relevance judgment instead of key
  comparison (Sec. 1, 3.1).
- The organization should be **discovered per document** by the LLM,
  not taken from section headers (ZenDB) or a user schema (Evaporate,
  Doctopus) (Sec. 2).
- Top-down schema discovery beats bottom-up embedding clustering:
  55.5% → 47.1% accuracy with the clustering variant (Sec. 3.2).
- Periplus "is the only indexed system in the top two on both
  datasets" and repays its build after ~180 NarrativeQA and ~80 CUAD
  questions versus DocETL (Sec. 4.2).

## Methods

- **Build (Sec. 3.2–3.4, Fig. 2).**
  - Clean, chunk at ~30,000 chars with 2,000 overlap.
  - *Discover:* one LLM call per chunk proposes categories, field
    templates and a partial overview. Proposals are merged by fixed
    rules (exact-content dedup, first non-empty description). The
    schema is then **frozen**: "categories remain fixed while subjects
    accumulate." Near-duplicate reconciliation is listed as open.
  - *Extract, two passes:* pass 1 reads each chunk against the schema
    and adds subjects to a running merged record. Pass 2 re-reads each
    chunk **with the whole merged record in context**, attaching
    passages to subjects another chunk introduced and filling empty
    fields. This requires the record to fit the context window ("which
    holds on the corpora we evaluate"). List fields union with exact
    dedup; single-value fields keep the first non-empty value. Every
    field records its evidence span.
  - *Revise root:* one call rewrites the overview from the full record.
  - *Write:* one plain-text file per subject (cap 2,400 chars), root
    overview, a ~120-char routing descriptor per internal node, and
    lateral links between related subjects.
  - *Balance:* fanout cap f = ⌊C/S⌋ = ⌊4,000/120⌋ = 33, window
    [17, 33] per non-root internal node. Splits order children by
    projecting their embedded descriptors onto the first principal
    component (local all-mpnet-base-v2; embeddings discarded after
    build) and cut into near-equal groups; underfull groups borrow from
    or merge with the most similar sibling. Balance is per category,
    not global. Widest raw node: 73 children.
- **Query (Sec. 3.5).** Root overview + question first; at each level
  a short LLM call reads the children's descriptors and picks relevant
  ones; subjects can be left sideways via links "when the model judges
  a linked subject relevant". Pages accumulate to a 12,000-char
  answering budget; the model returns a concise answer or exactly
  "not found". "Not found" triggers a **source-grounded fallback** to
  the chunk named by the evidence spans; it fired on 18% of questions
  (pooled over both corpora).
- **Evaluation (Sec. 4.1).** GPT-5 builds and answers for every system
  (the RAG, GraphRAG and Doctopus runners name gpt-5). GPT-6.1 Sol judges answer
  equivalence; on CUAD no-answer questions a "not found"-style phrase
  check replaces the judge for all systems. Judge validated on 112
  blind-labelled verdicts (7 per method per dataset), 98% agreement.
  Cost = input tokens, split into one-time build and recurring answer.
  Baselines: Naive (whole document per question), DocETL (without its
  MOAR optimizer, since each question is asked once), Doctopus, RAG,
  GraphRAG, RAPTOR, LEANN.

## Results

Judge accuracy (%) and total input tokens (M, answer + build), read
from Fig. 3 at 300 dpi; the colour-to-system mapping is ours, checked
against every number the text states.

| System | NarrativeQA acc | NarrativeQA tokens | CUAD acc | CUAD tokens |
|---|---|---|---|---|
| DocETL (stateless) | **59.8** | 36.2 | **58.8** | 25.1 |
| **Periplus** | 59.7 | 4.4 + 6.4 = 10.8 | 57.9 | 2.8 + 4.2 = 7.0 |
| Naive (full doc) | 56.0 | 36.4 | 57.3 | 25.1 |
| Doctopus | 54.3 | 5.6 + 1.4 = 7.0 | 55.4 | 1.9 + 0.7 = 2.6 |
| LEANN | 51.6 | 17.1 | 55.4 | 8.5 |
| RAG | 45.1 | 4.9 + 1.4 = 6.3 | 56.6 | 2.4 + 0.7 = 3.1 |
| GraphRAG | 44.9 | 8.0 + 2.4 = 10.4 | 57.2 | 4.1 + 14.6 = 18.7 |
| RAPTOR | 36.0 | 1.6 + 1.4 = 3.0 | 55.6 | 0.8 + 2.5 = 3.3 |

- **Against the strongest baseline.** 10.8M vs 36.2M is 70.2% fewer
  input tokens on NarrativeQA; 7.0M vs 25.1M is 72.1% on CUAD (our
  arithmetic, matching the paper). Per question: ~5K (Periplus answer)
  vs ~41K (DocETL) on NarrativeQA, ~7K vs ~61K on CUAD.
- **Break-even vs DocETL.** 6.4M / (41K − 5K) ≈ 178 questions (≈6 per
  screenplay); 4.2M / (61K − 7K) ≈ 78 (≈8 per contract). After that each
  question costs about one eighth. Against RAG, RAPTOR or Doctopus,
  Periplus is the *more* expensive system on both corpora; its case is
  accuracy among indexes, not cost.
- **Against full-context reading.** Periplus beats Naive by +3.7 points
  on NarrativeQA and +0.6 on CUAD, at 30% / 28% of Naive's tokens.
- **Corpus dependence.** Vector and graph indexes collapse on
  narratives (GraphRAG 44.9, RAPTOR 36.0) and recover on contracts
  (57.2, 55.6). The authors' reading: CUAD's questions are "local and
  templated".
- **Error modes (qualitative, no counts).** NarrativeQA misses
  concentrate on *why/how* questions, "where compression drops the
  connective detail". CUAD misses concentrate on exact values, where
  "consolidation keeps a clause's heading but drops the term within it."
- **Discovery ablation.** Top-down LLM schema 55.5% vs bottom-up
  recursive embedding clustering 47.1% (Sec. 3.2). The dataset, question
  count and model are not stated; 55.5 matches neither headline number.

## Critique / open questions

- **The tables arm is not tables (checked in the released code).**
  `methods/doctopus/run.py` describes itself as an adaptation in which
  "each *question* is a cell" and the strategies are an answer ladder:
  extractive sentence (no LLM) or RAG with k = 1/3/5/10 chunks, chosen
  per question by Doctopus's group knapsack under a token budget. No
  attribute table is ever extracted. It also calibrates on 40% of each
  document's questions, scores only the remaining ~60%, and picks its
  reported operating point (cheapest budget within 1% of peak) from the
  curve on that same test split. The paper's prose ("its edge is
  organizing scattered facts into a table") describes the original
  system, not what ran. So the figure has graph, vector, tree,
  full-context and stateless-pipeline arms, but no structured-table arm,
  and the Doctopus number sits on a different denominator. (Assumes the
  released runner produced Fig. 3; the README says the release contains
  the "benchmark and baseline source code".)
- **Statistical ties.** No seeds or intervals. A 95% binomial half-width
  at ~59% is about ±3.2 points at n = 885 and ±4.8 at n = 410 (our
  arithmetic, unpaired). The 0.1- and 0.9-point gaps to DocETL are 1 and
  ~4 questions. On CUAD, Periplus vs Naive vs GraphRAG is 57.9 / 57.3 /
  57.2, about 3 questions apart. "Within 0.1–0.9 points" is accurate;
  "the only indexed system in the top two" rests on 3-question margins.
- **Navigation is a harness, not an agent.** Routing is one short LLM
  call per level over child descriptors, with model-judged lateral hops
  and a fixed 12,000-char budget. There is no tool loop, no re-planning
  and no search inside pages. The "agent navigation" framing in our
  candidates file overstates it.
- **One document per index.** Corpus-level indexing (lifting roots into
  a higher node, or merging related documents) is future work, as are
  insert, delete and concurrency (Sec. 3.6). Cross-document identity, the
  hard part of building one store from a collection, is not touched.
- **Identity is handled only by having the whole record in context.**
  Pass 2's "carry the merged record" is resolve-on-write by
  co-presence, with exact-string dedup and first-value-wins; it is not
  measured (no duplicate counts, no gold), and it only works while the
  record fits the window.
- **The cross-reference for local balancing points at the wrong
  experiment.** Sec. 3.1 and 3.4 say forcing global symmetry "degraded
  accuracy (Section 3.2)", but Sec. 3.2 reports the bottom-up clustering
  ablation, not a global-balance arm. No global-balance number is given.
- **Baseline configuration.** RAPTOR at 36.0% on NarrativeQA is far
  below Naive and below every other index, on the benchmark RAPTOR was
  originally shown on; the repo has a `raptor_forced` variant, and the
  paper does not say which RAPTOR configuration was reported. The
  GraphRAG runner produces both local and global search answers; the
  paper reports one number without saying which.
- **Variant selection.** The repo's `methods/` holds many Periplus
  variants (`wiki_v6`, `wiki_v7_{aug,balanced,bigbudget,collapse,guess,
  guess5,sem,window}`, `wiki_v8`). The paper reports one, with no account
  of how it was chosen or whether selection used the evaluation
  questions (our observation; not checked further). The internal name
  "wiki" is telling for [[concepts/llm-wiki-pattern]].
- **The fallback is not ablated.** 18% of questions trigger it, but the
  paper gives neither accuracy without the fallback nor how many
  triggered questions it got right. It fires only on an explicit
  "not found", so a page that answers plausibly but incompletely (the
  CUAD exact-value misses) never dereferences its evidence span (our
  reading of Sec. 3.5 + 4.2).
- **Latency unreported.** Routing is sequential, one LLM call per
  level; the authors flag "substantial end-to-end delay" as open but
  report no wall time.
- **Cost counts input tokens only.** Output and reasoning tokens (GPT-5
  is a reasoning model) are excluded from the figure.

## Trust signals

- **Credibility:** 3 — University of Michigan DB group (Lin Ma);
  peer-reviewed at CIDR '27, but explicitly a "preliminary evaluation";
  code and all baseline runners released (Apache-2.0); single run, no
  intervals, one build/answer model, LLM judge validated on 112
  verdicts; one baseline (Doctopus) does not match its description, and
  RAPTOR's number looks misconfigured.
- Judge-human agreement 98% on 112 stratified verdicts is a real check
  but a small one (7 per method per dataset).
- New paper (arXiv v2 2026-12-02); no citation count established.

## Follow-up

- **Relevance:** 4 — the broadest same-document comparison in the hub
  so far: graph (GraphRAG), vector, tree (RAPTOR), full-context and a
  stateless agentic pipeline under one build/answer model, with build
  and answer tokens separated; it gives [[concepts/llm-wiki-pattern]]'s
  amortization claim a measured break-even and
  [[concepts/multi-granularity-memory]] an LLM-chosen grain set with an
  ablation. Held from 5 by the missing table arm, single-document scope
  and statistical ties.
- Is a navigable plain-text index a third option beside graph and
  tables? In form, yes: it is a typed, evidence-linked page tree with
  LLM routing, closer to this hub's own concept/MoC layout than to
  either a graph or a table. In evidence, not yet: the table arm is
  missing, and the graph arm loses on narratives but ties on contracts.
- Candidate hub concept (held for a second source): **navigable
  plain-text index** — a compiled page hierarchy sized to the reader's
  routing budget (fanout = budget / descriptor length), read by
  per-level LLM routing, with evidence-span back-pointers. Second-source
  candidates: ZenDB (Lin et al. 2024, arXiv 2405.04674), RAPTOR, and
  BookRAG (2512.03413, "read but not listed" in the kg-construction-gaps
  file).
- Cheap check for this hub (our inference): the fanout rule says a
  routing page should hold at most ~33 children at ~120 chars each in a
  4,000-char read. `_meta/index.md` and MoCs could be audited against a
  bound of that kind.
- DocETL (arXiv 2410.12189) is the baseline that wins; it was "read but
  not listed" in the candidates file and is now worth ingesting as the
  stateless per-query comparator.
