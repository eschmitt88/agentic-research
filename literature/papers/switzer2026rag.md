---
kind: paper
title: "RAG over Compiled LLM-Wikis vs. Raw Documents: Per-Stage Failure Attribution and Cost-Scaling"
authors: ["Callin M. Switzer", "Juan Pablo De la Cruz Weinstein"]
institutions: ["Amazon"]
year: 2026
venue: "arXiv 2612.35420 (cs.IR), v1 2026-12-21, preprint, 47 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.35420"
code_url: null    # pipelines, logs and verdicts "available from the authors upon request, subject to institutional release approval" (p.23)
citations: null
source: "raw/papers/switzer2026rag.pdf"
added: "2026-12-28"
relevance: 5
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/llm-wiki-pattern]]"
  - "[[concepts/write-time-structure-commitment]]"
  - "[[concepts/selective-memory-retrieval]]"
  - "[[concepts/multi-granularity-memory]]"
tags: ["llm-wiki", "karpathy", "compile-time-curation", "rag", "agentic-retrieval", "claim-recall", "failure-attribution", "compilation-loss", "cost-scaling", "break-even", "index-reread", "context-window-overflow", "multi-hop", "co-location-control", "enterpriserag-bench", "claude-sonnet-4.6", "qwen3-32b", "llm-judge", "holm-correction"]
---

# RAG over Compiled LLM-Wikis vs. Raw Documents: Per-Stage Failure Attribution and Cost-Scaling

## TL;DR

An agent compiles 150–600 enterprise documents into a Karpathy-style wiki.
The same file-browsing agent then answers questions from the wiki or from
the raw files. The wiki gives no systematic recall gain. With the strong
compiler (Claude Sonnet 4.6) the wiki scored **lower at all four sizes, by
0.1 to 3.0 points**, significant after correction only at 600 documents
(Table 8, p.36). On 62 multi-hop questions recall was 0.798 for the wiki
and 0.827 for raw (no significant difference), at **65,945 against 139,474
tokens per question** (p.19).

On the three questions asked of this paper:

- **How compiled:** one document at a time by a tool-using agent that reads
  the whole index first, told to preserve every fact, merge by topic and cite
  sources. No lint pass, no later revision pass, one prompt.
- **Corpus size in tokens:** given only for the multi-hop corpus: 239
  documents, **502,274 tokens raw, 1,109,367 as a wiki** (Table 13, p.43).
  The 150–600 document corpora are described by count only.
- **Break-even: the paper gives none.** It says savings must offset the
  build. From its tables, we get roughly **1,700 to 15,700 single-hop
  questions** at the four sizes, before any caching. The build grew 10-fold
  (19.7M to 200.9M billed input tokens) for a 4-fold larger corpus.

## Claims

- No systematic claim-recall advantage for the wiki across corpus sizes; two
  of eight comparisons significant, in opposite directions (§3.1.2).
- No significant recall difference on multi-hop questions, for the wiki or
  for simply putting each question's documents in one file (§3.2.1).
- Wiki queries use about half the tokens on multi-hop questions (§3.2.2).
- Compile cost grows faster than the corpus because the index and related
  pages are re-read for every document; a fixed token budget per document
  would make it linear (§3.1.3, App. A; not tested).
- A design that reads the full index is capped by the compiler's context
  window (§6, Fig. 10).
- Sequential-failure attribution (source, compile, retrieve, generate)
  applies to any pipeline where one agent reads another's output (§4.4).

## Methods

- **Compiler (§2.2, App. F).** One fresh context per document, up to 20
  turns. Tools: read the index (every title with a one-line summary), BM25
  search, read a page, write a page, replace a page. Prompt rules: preserve
  all facts, organize by topic, keep both sides of a contradiction and note
  it, cite the source inline, one topic per page.
- **Answering agent (§2.4).** The same for every corpus: regex file search,
  read file, list directory, find by name. It is told nothing about the
  wiki's index or links (App. H). No embeddings or reranking.
- **Experiment A.** 100 single-hop questions, one source document each; the
  100 needed documents plus 50, 150, 300 or 500 distractors. Compiler and
  answerer are the same model: Claude Sonnet 4.6 (1M window) or Qwen3-32B
  (16K usable input).
- **Experiment B.** 62 multi-hop questions over 239 documents, **no
  distractors**, Sonnet only. Third arm: each question's documents stapled
  into one file.
- **Data.** EnterpriseRAG-Bench, synthetic company documents. Reference
  answers were written from the raw documents (p.42).
- **Scoring.** Claim recall: share of reference facts found in the answer,
  judged by Sonnet 4.6, which also compiled and answered.
- **Statistics.** Paired Wilcoxon tests, Holm-corrected within model. One
  compile and one answering run per cell.

## Results

- **Recall, wiki minus raw, in points (Table 8, p.36).**

  | Documents | Sonnet 4.6 | Holm p | Qwen3-32B | Holm p |
  |---|---|---|---|---|
  | 150 | −3.0 [−7.6, −0.7] | .118 | +18.8 [+9.7, +28.2] | .002 |
  | 250 | −0.1 [−2.1, +3.0] | .610 | +8.7 [−0.8, +18.2] | .286 |
  | 400 | −2.0 [−4.8, −0.6] | .076 | −0.2 [−7.5, +6.5] | .882 |
  | 600 | −3.0 [−6.7, −1.4] | .018 | +3.9 [−4.7, +12.5] | .622 |

- **Where the wiki loses facts.** Sonnet's compile loss was 3.0, 3.2, 4.0
  and 3.6% by size (p.20), with no trend; 7.6% on the multi-hop corpus
  (Table 6, p.27). Qwen lost 17% at 150 and 53% at 600; the growth
  comes from documents skipped when the input overflowed (2% of facts at
  150, 51% at 600; p.10, Fig. 9).
- **The 600-document gap is small and partly the judge.** 89 of 100
  questions tied; of 16 facts that differed, 3 were compile losses, 3
  retrieval misses, 1 a generation failure, and 9 were judge inconsistency
  or unclear reference facts (p.13–14).
- **Multi-hop (Table 4, p.25).** Recall 0.827 raw, 0.833 stapled, 0.798
  wiki (p = 0.59). Mean tokens 139,474, 132,935, 65,945; medians 81,996,
  93,758, 46,148. Compile loss of 130 facts is mostly offset by facts the
  judge called lost but the answer still had (p.17).
- **Single-hop query cost (Table 5, p.26).** Wiki means are 0.53, 0.72, 0.38
  and 0.61 of raw, but significant only at 600. **The median question cost
  363 to 938 tokens *more* on the wiki at 150–400 documents** and 612 fewer
  at 600 (p.25). The savings come from a tail of expensive raw questions.
- **Compile cost, Sonnet (Table 3, p.15).** 19.7M, 42.7M, 93.5M and 200.9M
  billed input tokens; exponent 1.67 [1.42, 1.92] on four points. At 600
  documents 37.1% is index re-reading and 54.6% wiki reads. Wall-clock 4.6,
  7.3, 11.8 and 17.1 hours, sequential (p.14).
- **Window limit.** Extrapolated: at about 2,120 documents one step in
  twenty overflows a 872K input window (Fig. 10, p.32).
- **Wiki shape (App. N, p.43).** 534 pages from 239 documents, mean 2,077
  tokens a page. About 43% of tokens are citations, navigation, headings and
  links; the prose alone is about 1.25 times the sources. A third of pages
  draw on two or more documents.

### Break-even (our arithmetic, not the paper's)

Build tokens divided by mean tokens saved per question, input only, no
prompt caching:

| Documents | Build | Saved per question | Questions to repay |
|---|---|---|---|
| 150 | 19.7M | 11,388 | about 1,700 |
| 250 | 42.7M | 6,087 | about 7,000 |
| 400 | 93.5M | 22,518 | about 4,200 |
| 600 | 200.9M | 12,799 | about 15,700 |

Only the 600-document saving is significant, so the other rows rest on noisy
means. For the multi-hop corpus the paper gives 73,529 tokens saved per
question and a 12.9-hour build but no build tokens. Guessing 41M (from the
cost curve) to 102M (from hours) gives roughly 560 to 1,400 questions.

## Critique / open questions

- **The abstract is fair but softer on the wiki than the table is.** "Two of
  eight, in opposite directions" averages over two very different systems.
  The Qwen gain comes from an answerer that opened no file on about half its
  questions and overflowed on 9 raw ones (p.12–13). For a capable model all
  four differences favour raw, three with intervals that exclude zero.
  Against that, the judge accounts for much of the 600-document gap.
- **"About half the query tokens" is the multi-hop result.** The abstract
  states it without that limit. On single-hop questions the typical question
  saved nothing.
- **Costs are uncached.** Index re-reading is the case prompt caching helps
  most, though a page-by-page wiki changes the index often. Dollar cost and
  break-even would shift; the paper does not estimate it.
- **The wiki was not used as a wiki.** The answerer was not told of the index
  or links, so guided navigation is untested. Raw search was also basic.
- **The setting favours raw recall.** Reference answers come from raw text,
  and Sonnet's raw answers were already near the ceiling (473 of 501 facts
  at 600 documents, p.13), leaving little room for a gain.
- **No revision, no conflict, no staleness.** The authors expect wikis to
  help when documents supersede each other and did not test it (p.21). Only
  one multi-hop question is of the conflicting-information type (p.35).
- **One compile per cell**, so differences between builds are unknown.

### Against [[concepts/llm-wiki-pattern]]

| Claim on that page | This paper |
|---|---|
| Organizing once amortizes across queries ("economic core") | **Partly supported, and priced.** Multi-hop queries cost half. The build repays only after hundreds to thousands of questions, and gets worse with size |
| Compile-time curation beats re-assembling per query | **Contradicted for recall.** No gain on single-hop or multi-hop |
| Compilation "matched per-query reading and did not beat it" | **Supported**, now at corpus scale |
| Links and co-location carry multi-hop value | **Not seen.** Neither the wiki nor stapled files raised recall. Links were not isolated |
| Flat indexes fail at scale (about 4,000 concepts) | **Supported in direction**, by another route: re-reading the index at ingest dominates cost, with a projected limit near 2,120 documents |
| Compilation drops detail | **Supported, small.** 3–4% of facts single-hop, 7.6% multi-hop |
| Append-only wikis drift; lint, reconciliation and refresh are needed | **Open.** Nothing was maintained or revised |

- **Beside [[literature/papers/pham2026rethinking]].** Periplus repaid its
  build after about 180 and 80 questions, on single documents and against a
  baseline that re-reads the whole document each time. Here the baseline is
  an agent that searches, which is far cheaper, so the break-even is much
  later. The two agree that compiling ties on accuracy.
- **Beside [[literature/papers/chen2026is]].** There, writing neighbours into
  each entity page beat traversal by a non-significant margin with embedding
  search. Here co-location did not help an agent that searches by regex.

## Trust signals

- **Credibility:** 3. Amazon authors, a co-location control, corrected
  paired tests, full prompts and unusually open error analysis. Held at 3 as
  an unreviewed preprint with nothing released, one run per cell, and one
  model as compiler, answerer and judge.

## Follow-up

- **Relevance:** 5. The first controlled test in this graph of the pattern
  the hub is built on, at a document count near its own.
- **For this hub (our inference).**
  - Do not justify the wiki by recall. Its measured benefit is cheaper
    multi-document questions. What it is also for here (judgement, critique,
    links across papers) was not tested.
  - The saving was credited to short single-topic pages, about 2,100 tokens
    each (p.21). Pages here are much longer: concept pages average about
    17,000 tokens (characters / 4) and `hce-evaluation.md` is near 89,000.
    Splitting or indexing by section is the cheap test.
  - Do not make ingest read a full index. Bound what each ingest reads.
  - Keep `raw/` reachable from every note, since 3–8% of facts did not
    survive compilation here.
- **What would change this note:** a compile cost with prompt caching; an
  answerer that uses the index and links; a corpus with superseding
  documents; repeated compiles.
- **Candidates** (cited, not in the graph): Huerta 2026 (WiCER, compile,
  evaluate and refine a wiki, arXiv 2605.07068); Sun et al. 2026
  (EnterpriseRAG-Bench, arXiv 2605.05253).
