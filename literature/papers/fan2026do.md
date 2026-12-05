---
kind: paper
title: "Do We Still Need GraphRAG? Benchmarking RAG and GraphRAG for Agentic Search Systems"
authors: ["Dongzhe Fan", "Zheyi Xue", "Siyuan Liu", "Qiaoyu Tan"]
institutions: ["New York University Shanghai"]
year: 2026
venue: "arXiv 2604.09666 (cs.IR), v1 2026-04-01, preprint (ACM template left unfilled: 'Conference acronym XX', placeholder CCS terms, 'Trovato et al.' running head)"
peer_reviewed: false
url: "https://arxiv.org/abs/2604.09666"
code_url: "https://github.com/FanDongzhe123/RAGSearch"    # exists (checked 2026-12-05: 17 stars, last push 2026-08-25); wrappers for Search-o1, GraphSearch, Search-R1, Graph-R1 and the five graph backends. Corpora, built graphs and run outputs are not in the repo.
citations: null
source: "raw/papers/fan2026do.pdf"
added: "2026-12-05"
relevance: 3
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/write-time-structure-commitment]]"
tags: ["graphrag", "dense-rag", "agentic-search", "search-r1", "graph-r1", "search-o1", "graphsearch", "hipporag2", "multi-hop-qa", "benchmark", "unmatched-arms", "corpus-confound", "best-of-variants-selection", "contain-em", "single-run"]
---

# Do We Still Need GraphRAG? Benchmarking RAG and GraphRAG for Agentic Search Systems

## TL;DR

A benchmark ("RAGSearch") that runs one dense-RAG backend and five
GraphRAG backends (Microsoft GraphRAG, RAPTOR, HippoRAG2,
HyperGraphRAG, LinearRAG) under four settings: single-shot retrieval,
two training-free agents (Search-o1, GraphSearch) and RL-trained agents
(Search-R1 on dense, Graph-R1 on graphs). There are six QA sets, full
test/dev splits, and Qwen2.5-7B as the main backbone. The headline: in
Contain-EM, the best graph backend leads dense by +27.23 points
averaged over the three multi-hop sets with single-shot retrieval, by
+21.58 / +31.60 under the two training-free agents and by +25.58 under
RL. On general QA the lead is about 0.5–5 points. The paper reads this
as "agentic search narrows the gap; GraphRAG still wins multi-hop".

The arms are not matched in the way the abstract claims. By the
paper's own appendix and its code, dense retrieves from the 2018
Wikipedia dump with e5-base-v2. The graph arms are built per dataset
from "the context of each question" with GPT-4o-mini, and HippoRAG2
uses NV-Embed-v2. The multi-hop gap therefore mixes graph structure
with corpus size and scope, embedder and extraction model (our
reading).

## Claims

- Agentic search "substantially improves dense RAG and narrows the
  performance gap to GraphRAG, particularly in RL-based settings"
  (abstract).
- GraphRAG "remains advantageous for complex multi-hop reasoning,
  exhibiting more stable agentic search behavior when its offline cost
  is amortized" (abstract; Obs. 6).
- The benchmark standardizes "the LLM backbone, retrieval budgets, and
  inference protocols" and reports full test sets (abstract, §1).
- Entity-centric HippoRAG2 gives the largest gains over dense, under
  both training-free (Obs. 4) and RL (Obs. 5) agents.
- Larger backbones shrink the GraphRAG–dense gap: 14.70 → 9.75
  (RL, 3B → 7B) and 7.80 → 7.19 (training-free, 7B → 32B) (Obs. 8).
- A well-designed training-free workflow (GraphSearch) beats the RL
  agents (Obs. 3).
- For general QA, dense RAG with a good agentic workflow is "a
  practical and competitive alternative" given GraphRAG's offline cost
  (§5.2).

## Methods

- **Data (§5.1.1, App. A, Table 6).** FlashRAG versions of NQ (test
  3,610), PopQA (test 14,267), TriviaQA (test 11,313), HotpotQA (dev
  7,405), MuSiQue (dev 2,417) and 2Wiki (dev 12,576). RL training uses
  5,000 sampled examples from the HotpotQA and NQ train sets, so those
  two are "in-domain" (†) and the rest cross-domain (★).
- **Retrieval corpora (§5.1.2, App. B).**
  - Dense: "the 2018 Wikipedia dump" (DPR's wiki-18, about 21M
    passages). The repo's dense launch script uses e5-base-v2 with
    `--topk 3` (`Search-R1/retrieval_launch.sh`). The paper names no
    retriever model.
  - Graph: "we utilize the context of each question as the document and
    organize the corpus by the official settings. For retrieval, we set
    the top-k as top-5" (App. B). In the code, each graph is built per
    dataset from `corpus_train_increment_5000.jsonl` (`node_scale`
    5000) with GPT-4o-mini and, for HippoRAG2, the NV-Embed-v2
    embedder. A commented-out first stage is named
    `corpus_train_1000_w_test.jsonl`. The corpus files are not in the
    repo, so whether test questions' gold paragraphs are in the graph
    corpus cannot be checked. The paper's sentence suggests they are.
  - GraphSearch's runner defaults to `top_k=5` for every backend,
    dense included.
- **Graph construction (§5.1.3).** GPT-4o-mini for all graph builds.
  The agent backbone is Qwen2.5-7B-Instruct (also 32B for
  training-free, 3B for RL). HippoRAG2's retrieval server also loads
  GPT-4o-mini, and the paper itself describes HippoRAG2 as using
  "stronger online LLM usage" (App. B). Our reading: the graph arm can
  spend a stronger model at query time as well as offline.
- **Agents (§4, App. B, G).** One ReAct-style interface; the "agentic
  control remains unchanged" across backends (§4.2). Search-o1
  summarises each retrieval (Reason-in-Documents). GraphSearch
  decomposes, verifies and expands queries, with a separate
  triple-style decomposition prompt for KG backends (Fig. 9). RL: GRPO,
  3 epochs, batch 32, max 5 search turns; outcome plus format reward,
  the same for all backends. Search-R1 and Graph-R1 are two different
  codebases with different prompts (Figs 13, 14). The training-free
  search limit is a template variable whose value is not given.
- **Metrics (App. C).** Contain-EM (gold string appears anywhere in the
  output) in the main text; token F1 in App. D for four datasets.
- **Reporting.** In Table 1, "GraphRAG♠" is the best of the five graph
  backends **per column**, set against one dense backend. Per-backend
  numbers exist only for the training-free agents (Table 2); the RL
  per-backend comparison is a radar plot with no numbers (Fig. 3).
- **Runs and seeds.** Not stated. Every table reports one number per
  cell. Table 3 gives "mean ± variance" for 4 configurations on 2
  datasets without saying over how many runs. Fig. 4 (GRPO vs PPO vs
  "RPP") shows one point per cell, 3B only. On 2 × A100 80GB.

## Results

- **Contain-EM gap, best graph backend minus dense (Table 1; means are
  our arithmetic, which reproduce the paper's +0.47 and +27.23).**

  | Setting | NQ | PopQA | TriviaQA | HotpotQA | 2Wiki | MuSiQue | General mean | Multi-hop mean |
  |---|---|---|---|---|---|---|---|---|
  | Single-shot | +1.69 | +0.68 | −0.95 | +27.70 | +27.03 | +26.96 | +0.47 | +27.23 |
  | Search-o1 | +0.14 | +2.44 | +0.76 | +8.99 | +35.92 | +19.82 | +1.11 | +21.58 |
  | GraphSearch | +2.95 | +8.48 | +3.77 | +20.42 | +32.45 | +41.93 | +5.07 | +31.60 |
  | RL (Search-R1 vs Graph-R1) | −2.01 | +3.13 | +2.25 | +17.66 | +32.69 | +26.40 | +1.12 | +25.58 |

  - The paper's "+27.23 → +26.59" for training-free is the mean of the
    Search-o1 and GraphSearch rows. Under GraphSearch alone the
    multi-hop gap *widens*. "Particularly in RL-based settings" is a
    1.65-point narrowing (27.23 → 25.58). The "reduced by 32.3%
    relative to the second-best GraphRAG variant" (§5.2.2) is not
    derivable from any table.
- **What agentic search does for dense (Table 1, our means).**
  - Multi-hop mean: 25.17 single-shot, 25.34 Search-o1, 32.99
    GraphSearch, 27.91 RL.
  - General-QA mean: 45.79 single-shot, 40.84 Search-o1 (a drop),
    54.42 GraphSearch, 48.59 RL.
  - Dense **MuSiQue drops under every agent**: 20.99 → 12.62 / 13.33
    / 14.42. HotpotQA is the only multi-hop set where every agent helps
    dense (19.00 → 33.76–38.22).
  - So "substantially improves dense RAG" holds for GraphSearch and
    for HotpotQA, not in general.
- **Best-of-five vs the typical graph backend (Table 2, our
  arithmetic).** Gap of the *mean* of the five graph backends over
  dense:
  - Search-o1: NQ −3.08, PopQA −0.07, TriviaQA −2.21, HotpotQA
    +1.17, 2Wiki +22.20, MuSiQue +16.57. Only 1 of 5 graph backends
    beats dense on NQ and on TriviaQA.
  - GraphSearch: NQ −4.08, PopQA +7.53, TriviaQA +1.13, HotpotQA
    +7.68, 2Wiki +26.05, MuSiQue +38.92.
  - So the robust graph lead is on **2Wiki and MuSiQue**: all five
    backends beat dense under both agents. On HotpotQA it is mostly
    HippoRAG2's lead (+8.99 / +20.42; the other four average about
    −0.8 / +4.5).
- **Under F1 the picture changes (Table 7, 4 datasets).**
  - Single-shot: graph is **−11.38 (NQ) and −11.87 (TriviaQA)** where
    Contain-EM gave +1.69 / −0.95, and +13.60 / +12.05 on HotpotQA /
    MuSiQue rather than about +27.
  - Search-o1: HotpotQA +2.49, MuSiQue +19.55.
  - GraphSearch F1 is 2.36–14.18 for both arms against 38–79
    Contain-EM. Its answers are evidently long, and Contain-EM rewards
    length. Under F1 GraphSearch's gap is −0.54 (HotpotQA) and +1.85
    (MuSiQue).
  - RL: HotpotQA +5.12, MuSiQue +19.10.
  - Only MuSiQue keeps a large graph lead under both metrics.
- **Scale (Tables 4, 5).** RL gap 3B → 7B: HotpotQA 19.08 → 15.99,
  MuSiQue 26.77 → 24.18, NQ 7.22 → −4.23, PopQA 5.74 → 3.05.
  Training-free 7B → 32B: 7.80 → 7.19 mean, with MuSiQue *growing*
  (19.82 → 23.42).
- **Stability (Table 3).** Search turns about equal (HotpotQA 2.20 vs
  2.03 for Search-o1 dense vs HippoRAG2). Recall is 79.38 vs 80.27 and
  81.67 vs 83.50. The "variance" term is ±1.03 vs ±0.22 (Search-o1) and
  ±0.95 vs ±0.18 (RL) on HotpotQA. The number of runs behind ± is not
  given.
- **Offline cost (Table 8, NQ, per 1M corpus tokens, GPT-4o-mini).**
  Construction 0.68 h / $0 (LinearRAG, spaCy NER) to 1.72 h / $13.19
  (Microsoft GraphRAG). HippoRAG2 is 1.19 h / $2.85. Retrieval 0.77–8.4
  s per call. Average context 814 (RAPTOR) to 22,160 (GraphRAG) tokens
  per retrieval. **There is no dense row**, no total corpus size, no
  per-query agent token counts and no amortization analysis, though the
  abstract's stability claim is conditioned on amortization.

## Critique / open questions

- **The arms differ in more than structure (our reading of App. B and
  the code).** The paper says it standardizes "retrieval budgets", but:
  - **Corpus.** Dense searches about 21M Wikipedia passages. Each graph
    is built from that dataset's question contexts. HotpotQA, 2Wiki and
    MuSiQue ship 10–20 gold-plus-distractor paragraphs per question.
    A graph over those paragraphs is a small store that very likely
    contains the gold evidence. This alone could produce a large
    multi-hop gap with no structural effect. It also fits where the
    gap is biggest: 2Wiki and MuSiQue, where open-Wikipedia retrieval
    is hardest and agentic search *lowers* dense MuSiQue.
  - **Embedder.** e5-base-v2 (about 110M parameters) for dense,
    NV-Embed-v2 (about 7B) for HippoRAG2, the backend that drives most
    ♠ cells.
  - **Extraction and online model.** GPT-4o-mini builds every graph
    and runs inside HippoRAG2 at query time. Dense uses no LLM outside
    the Qwen agent.
  - **Top-k and tokens.** top-3 (repo's Search-R1 dense script)
    against top-5 for graphs. Per-call context ranges from 814 to
    22,160 tokens across graph backends and is not reported for dense.
    "Matched budget" means at most matched item counts in some
    pipelines, not matched tokens.
  - **Selection.** Best-of-five per column against one dense arm, with
    the dense arm not tuned.
  - The control that would isolate structure: build dense over the
    same per-dataset corpus with the same embedder and token budget.
- **The RL comparison is between two systems.** Search-R1 and Graph-R1
  have different codebases and prompts. "RL narrows the gap" compares
  their gap with single-shot, not one policy over two backends.
- **No seeds, one number per cell.** Full test sets make per-cell
  sampling error small (n = 2,417–14,267). RL training variance and
  agent sampling variance are unmeasured. The ± in Table 3 has no
  stated n.
- **Internal inconsistencies.**
  - Table 1 and Table 4 both report 7B RL on HotpotQA, MuSiQue, NQ and
    PopQA but disagree on 7 of 8 cells. Examples: Search-R1 NQ 48.72
    vs 46.35; Graph-R1 MuSiQue 40.82 vs 36.53; Graph-R1 NQ 46.71 vs
    42.12. Only Search-R1 HotpotQA matches.
  - Search-o1 dense PopQA is 25.57 in Table 1 and 25.78 in Table 2.
    25.57 is HyperGraphRAG's Table 2 value.
  - Table 3's Graph-R1-HippoRAG2 HotpotQA is 53.71, against 53.42 in
    Table 1.
  - Appendices E and F are headings with one sentence and no content.
  - GraphSearch is cited as [22], the authors' own unrelated 2026 paper
    on zero-shot graph learning, in Related Work and as [34] (Yang et
    al. 2025, the one actually run) elsewhere.
- **Nothing on tables or typed stores.** "Graph vs agentic search"
  here means graph indexes vs dense passages. There is no SQL or typed
  arm, and no entity resolution is studied. The graph backends' own
  extraction choices (HippoRAG2 synonym edges and so on) are taken as
  shipped.
- **Against the candidates entry.**
  - Correct: the abstract's claims as quoted, the code URL, and "GraphRAG
    ahead on complex multi-hop" in Contain-EM.
  - Overstated: "a standardized backbone and retrieval budget" and "the
    best-controlled test". The agent backbone is standardized. Corpus,
    embedder, extraction model and top-k are not.
  - Overstated: "more stable once its offline cost is amortized". No
    amortization is computed, and the stability evidence is Table 3's ±
    with unstated n.
  - Missing: under F1 the HotpotQA gap mostly vanishes under agentic
    search, and dense MuSiQue gets worse under every agent.

## Trust signals

- **Credibility:** 2 — NYU Shanghai group, unreviewed preprint in an
  unfilled template, code released as wrappers without corpora or
  outputs.
  - For:
    - Code and run scripts are public. They are what let us see the
      corpus, embedder and top-k differences.
    - Full test/dev splits.
    - Four agent paradigms, five graph backends, two metrics, three
      backbone sizes.
  - Against:
    - The central fairness claim ("standardized retrieval budgets") is
      contradicted by App. B and the code.
    - Best-of-five per column is reported against a single baseline.
    - No seeds or run counts.
    - 7/8 cells disagree between two tables of the same runs.
    - Empty appendix sections and a placeholder template.
  - Not 3: a reputable group and released code would earn 3, but the
    unmatched arms undercut the paper's own question.

## Follow-up

- **Relevance:** 3 — the only full-test-set study found of explicit
  graph retrieval vs agentic search over dense retrieval, which is the
  open question in [[concepts/write-time-structure-commitment]]. Not 4:
  corpus, embedder and extraction model differ between arms, so it
  cannot attribute the multi-hop gap to graph structure. It has no
  table arm and no entity-resolution arm. It does sharpen the question
  (see the staged concept section).
- **Takeaways for the hub (our inference).**
  - A store scoped to the right documents may be doing more work than
    the store's shape. Which documents enter the store is itself a
    write-time commitment.
  - Agentic search over a huge general corpus did not recover
    MuSiQue-style compositional questions here (it got worse), even
    with decomposition.
  - Report a graph-vs-flat comparison as typical backend vs baseline,
    not best-of-N vs baseline. On general QA the sign flips.
- **Cheap check a future reader could run with the repo:** serve the
  dense arm over the per-dataset graph corpus (same documents), with
  NV-Embed-v2 and top-5, and re-run Search-o1 on 2Wiki and MuSiQue.
  That separates corpus scope from structure.
- **Candidates** (cited, not yet in the graph):
  - Luo et al. 2025, "Graph-R1: Towards Agentic GraphRAG Framework via
    End-to-End Reinforcement Learning" (arXiv 2507.21892).
  - Yang et al. 2025, "GraphSearch: An Agentic Deep Searching Workflow
    for Graph Retrieval-Augmented Generation" (arXiv 2509.22009).
  - Gutiérrez et al. 2025, "From RAG to Memory: Non-Parametric
    Continual Learning for Large Language Models" (HippoRAG2, arXiv
    2502.14802).
