---
kind: paper
title: "Testing Context Compression for Long AI Agent Runs: An Evidence-Retention Benchmark"
authors: ["Anton Sokolov"]
institutions: ["Tyche Institute", "Tallinn University of Technology"]
year: 2026
venue: "arXiv 2612.22551 (cs.CR), v1 2026-12-14, preprint, 17 pages + 24-page supplement"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.22551"
code_url: "https://osf.io/s8mvg/?view_only=5d3d340d160d4fb19d61da4fdab86ddb"    # view-only link; not opened by us
citations: null
source: "raw/papers/sokolov2026testing.pdf"
added: "2026-12-21"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/context-eviction-policy]]"
  - "[[concepts/lossless-context-offload]]"
tags: ["context-compression", "evidence-retention", "compaction", "native-compaction", "claude-code", "codex-cli", "llmlingua-2", "truncation", "keyword-filter", "model-written-summary", "fabricated-identifiers", "frozen-predictions", "llm-judge", "human-review-of-judges", "random-baseline", "swe-bench-verified", "single-author"]
---

# Testing Context Compression for Long AI Agent Runs: An Evidence-Retention Benchmark

## TL;DR

Seven ways of cutting context by about two thirds were scored on which
pre-listed evidence phrases survived. **Which method kept most depended on
where the evidence sat**, and tokens saved did not predict it. Cutting the
middle kept nothing in marked logs and 88% in long agent traces. A generic
model-written summary did the reverse: everything in marked logs, 25% in
traces.

Two results matter more here than the headline. **Claude Code's own
compaction kept 78% of the phrases word for word**, and answers afterwards
were almost as complete. And on the agent traces **random lines kept 75%**, so
the traces hardly separate the filters. The random-line result is only in the
supplement.

17 cases, one author, one-turn answers.

## Claims

- Evidence retention, not tokens saved or task score, is what separates
  compressors (§1).
- No compressor is best in general. The form of the evidence decides (§5.1).
- A phrase that survives is what lets the agent state the answer it supports
  (§3.7, §4.6).
- A model's own account of what compaction lost is unreliable, so the summary
  itself has to be logged (§5.4).

## Methods

- **Cases.** Nine short ones (211–4,262 tokens, six written by the author) and
  eight SWE-agent traces from SWE-bench Verified (22,012–44,642 tokens). They
  hold 63 and 32 evidence phrases.
- **Conditions.** Full context, edge truncation (keep start and end), keyword
  filter, selective filter, whole-record preservation, LLMLingua-2, a summary
  by nemotron-3-super-120b, and the same summary given keywords. Budget is 35%
  of the case tokens. The filters and one summary see a keyword list. On the
  traces that list is derived from the answer key.
- **Runs.** Batch 1: 270 runs (June 2026), Codex CLI with gpt-5.4-mini and
  Claude Code with Sonnet 4.6. Batch 2: 1,360 runs (October), Claude Code
  2.1.292 with Sonnet 5.5 and with Haiku 4.5. Tools off, one answer per run.
- **Compaction arm.** Material fed in eight parts to Claude Code with Sonnet
  5.5, compacted after part 6, question asked afterwards. 85 runs and 17
  controls. Automatic in 11 cases, `/compact` in 6, all of them traces.

### Who judged retention

**Nobody. It is a string match.** Retention R is the share of listed phrases
found word for word (ignoring case) in the compressed text, before any model
reads it (§3.5). A looser variant counts a phrase if 55% of its words appear.
Judges scored only the *answers*:

- **Batch 1:** gpt-oss-20b and nemotron-3-super on all 270, agreement α 0.921.
- **Batch 2:** gpt-oss-20b, minimax-m3.1-flash and claude-haiku-4.5 on all
  1,360, α 0.814.
- **Compaction arm:** step-5-preview in place of the Claude judge, α 0.81.
- **Two human raters** did not rate independently. They saw the judges'
  verdict on 80 answers and could overturn it. Each overturned 9 of 327
  (2.8%), rarely the same ones (κ 0.20). One rater's first pass matched every
  verdict, was set aside as indistinguishable from not reading, and was redone
  against the protocol (§S13).

So the phrase "by a lexical rule and by blind language-model judges" in the
abstract applies to answers only.

## Results

- **Retention by evidence type (Table 3; without a runner).**

  | Method | Marked logs, code (3 cases) | Records (2) | Dispersed prose (4) | Agent traces (8) |
  |---|---|---|---|---|
  | Edge truncation | 0.00 | 0.50 | 0.27 | **0.88** |
  | Keyword filter | 1.00 | 0.50 | 0.66 | 0.82 |
  | Selective filter | 0.94 | 0.71 | 0.65 | **0.88** |
  | Whole records | 1.00 | **1.00** | 0.66 | 0.82 |
  | LLMLingua-2 | 0.11 | 0.14 | 0.50 | 0.51 |
  | Model summary | 1.00 | 1.00 | 0.53 | **0.25** |

- **Tokens saved did not predict retention:** ρ = −0.11 over 102 cells (§4.2).
- **A fixed cap breaks everything on traces.** At 1,200 tokens (96% removed)
  the best method kept 0.475 (Table S21).
- **Random lines on the traces kept 0.749 at the same 35% budget** (Table
  S22). On short cases they kept 0.388, against 0.231 for edge truncation and
  0.74–0.76 for the two filters.
- **The summary of a trace added names.** 137 of 870 identifier-like strings
  in the eight summaries are in neither the trace nor the task. None were
  added on short cases (§4.2). Most of the invented *numbers* are line numbers
  the summary gave itself (§S12.2).
- **Claude Code's own compaction (Table S8, §4.7).**

  | | Phrases kept | Looser match | Answer, lexical | Answer, judges |
  |---|---|---|---|---|
  | No compaction (17 runs) | – | – | 0.99 | 0.85 |
  | Automatic (55) | 0.83 | 0.93 | 0.93 | 0.92 |
  | `/compact` (30) | 0.68 | 0.82 | 0.96 | 0.71 |
  | All compaction (85) | **0.78** | 0.89 | 0.94 | 0.84 |

  Rows cover different cases. Within a case, judges put the control ahead by
  0.01 or less on average. Summaries averaged 1,513 and 1,674 tokens.
- **The model's own statement of what it lost was right in 35 of 85 runs.**
- **Codex's compaction could not be scored.** Its summary is encrypted (§4.7).
- **Full context against every compressor** survives correction over 28 pairs
  (+0.13 to +0.36 in quality, Table S12). No contrast among the three filters
  does, nor edge truncation against any of them.

### The six frozen predictions

Written 12 October 2026, after batch 1 and before batch 2. The file and its
hash are in the author's own packet (Table S6).

| | Prediction | Outcome |
|---|---|---|
| P1 | Marked material: keyword filter beats edge truncation and at least matches the selective filter | Inconclusive (+0.205 [−0.014, 0.460]) |
| P2 | Records: whole-record preservation beats the keyword filter | Held on quality, tied on retention in one of 2 cases |
| P3 | Dispersed facts: every rule-based method keeps at most 0.75 and scores at least 0.15 below full context | Held on quality; retention was 0.80 and 0.78 in two cases |
| P4 | The two models differ by less than 0.05 | Not supported (0.061) |
| P5 | Dispersed facts: the model summary beats the best rule-based method | Not supported (0.623 vs 0.700) |
| P6 | Records: whole-record preservation keeps at least as much as LLMLingua-2 and the summary | Held, by a tie at 1.000 with the summary |

## Critique / open questions

- **The one prediction that held as written could not fail.** P6 says "at
  least as high", and whole-record preservation already kept 1.000 on both
  cases in batch 1 (Table S20). The method is deterministic (our reading).
- **P2 and P3 reuse the same cases and the same compressed text as batch 1.**
  Only the answering model was new. The predictions that needed new material
  or a new comparison (P1, P4, P5) are the ones that did not hold.
- **The "reproduced order" is about answers, not compression.** The 45 shared
  contexts are identical byte for byte. The paper says this in Table 4. The
  abstract does not.
- **The trace advantage of edge truncation is mostly redundancy.** Random
  lines get 0.749 against its 0.875, with 32 phrases in all. The article
  itself reports random lines only for the short cases (§6).
- **Quality Q is half retention by definition**, so a method that loses
  phrases loses quality even when answers hold up. For the trace summary, −0.43
  in Q works out to about −0.06 in the lexical answer score but **−0.31 in the
  judged one** (our arithmetic from Table 3).
- **The thesis is tested only on batch 1's short cases** (ρ 0.87). Batch 2
  has a counterexample. LLMLingua-2 kept 0.39 of the phrases and whole-record
  preservation 0.83, with the **same judged answer score, 0.696** (Tables S7,
  S9). Word-for-word matching undercounts what a reader can still use.
- **"Model-written summaries lose traces" is one open model with a blind
  prompt.** Claude Code's `/compact` kept 0.68 on six of the eight traces, in
  about 1,700 tokens. The paper does not put the two side by side. The setups
  differ, so this is our comparison and only a hint.
- **The compaction arm is easier than real use.** One document in eight parts,
  about 50–65K tokens, one compaction, then one question. On real sessions
  [[literature/papers/srivastava2026you]] found 2 of 174 exact answers in the
  summary. Here the listed phrases are the point of the material.
- **In that arm the lexical answer score is a poor guide** (ρ 0.16 with the
  judges).
- **No run without context.** The traces are public SWE-bench cases, so a
  model may answer from memory. The author says so (§6).
- **Two of the three short groups have 2 and 3 cases.** The author calls the
  guidance for them hypotheses.
- **One turn, no tools.** A real agent can reopen the file, which is the case
  [[concepts/lossless-context-offload]] is about.

## Trust signals

- **Credibility:** 3. Data, prompts, run records and frozen note released;
  correction for multiple tests; unusually frank about its own faults,
  including an earlier "manual" audit that a script had produced. Held at 3:
  one author, unreviewed, 17 cases, the author's own filters and answer keys,
  and the random-line result left to the supplement.

## Follow-up

- **Relevance:** 4. Measures what Claude Code's compaction keeps on fixed
  material with an answer key, beside the real-session counts already here, plus a
  random-line baseline that any trace-compression claim should have to beat.
  Agrees with [[literature/papers/kumar2026turncost]] and
  [[literature/papers/nguyen2026cliffcompaction]] that cheap rule-based
  dropping is hard to beat on coding traces.
- **What would change this note:** a random-line arm with a runner; the
  compaction arm on real sessions with several compactions; a second
  summarizer on the traces.
- **For this box (our inference).** Do not ask a session what its compaction
  lost. Check the transcript. Treat names in a summary as unverified until
  found in the source.
- **Candidates** (cited, not in the graph):
  - Lindenbauer et al. 2025 (The Complexity Trap, arXiv 2508.21433): masking
    old observations against summarizing them.
  - Kang et al. 2026 (ACON, arXiv 2510.00615, ICML 2026).
