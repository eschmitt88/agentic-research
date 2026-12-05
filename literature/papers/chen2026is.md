---
kind: paper
title: "Is GraphRAG Needed? From Basic RAG to Graph-/Agentic Solutions with Context Optimization"
authors: ["Long Chen", "Ryan Razkenari", "Yuxuan Zhou", "Yuan Tian", "Rahul Ghosh", "Venkatesh Pappakrishnan", "Disha Ahuja", "Vidya Sagar Ravipati"]
institutions: ["Amazon Web Services (Generative AI Innovation Center)", "Cisco Systems"]
year: 2026
venue: "ACL 2026 GEM Workshop (arXiv 2606.25656, cs.CL, v1 2026-06-24; 'Accepted to ACL 2026 GEM Workshop' per the arXiv comments field; 15 pages incl. appendices A–D)"
peer_reviewed: false    # workshop paper; hub convention scores workshops as not peer-reviewed
url: "https://arxiv.org/abs/2606.25656"
code_url: null          # none named in the PDF or on the arXiv page (checked 2026-12-05). Built on managed AWS services (Bedrock Knowledge Bases, Neptune Analytics, OpenSearch Serverless).
citations: null
source: "raw/papers/chen2026is.pdf"
added: "2026-12-05"
relevance: 3
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/write-time-structure-commitment]]"
  - "[[concepts/llm-wiki-pattern]]"
  - "[[concepts/selective-memory-retrieval]]"
tags: ["graphrag", "agentic-rag", "modular-rag", "dense-rag", "stark-prime", "primekg", "semi-structured-kb", "denormalized-relations", "relation-grouped-serialization", "retrieval-generation-gap", "lost-in-the-middle", "context-deduplication", "react-rewoo", "matched-corpus", "single-model", "single-run", "small-n", "test-set-tuning"]
---

# Is GraphRAG Needed? From Basic RAG to Graph-/Agentic Solutions with Context Optimization

## TL;DR

An AWS/Cisco workshop paper that runs nine RAG "scenarios" over one
semi-structured biomedical knowledge base, STaRK-Prime (about 129K entity
documents plus 8.1M PrimeKG relations). Everything uses one LLM (Claude
3.7 Sonnet), one embedder (Titan Text v2) and 20 documents per retrieval
call. The test set is the human-written STaRK-Prime queries. The paper
never states how many; every 4-decimal Hit@1 is a multiple of 1/109, so
n = 109 (our arithmetic). Scores are computed on the entity IDs the LLM
returns, not on raw retrieval rankings.

The headline comparison: appending each entity's **1-hop neighbours,
grouped by relation type, to its document before indexing** (Scenario 2)
scored Hit@1 0.6972 (76/109). Vector search plus 2-hop traversal of the
same predefined KG (Scenario 5) scored 0.6422 (70/109). An autonomous
agent with one retriever (Scenario 8) scored 0.6881 (75/109), and the
same agent given a KG tool as well (Scenario 9) scored 0.6055 (66/109).
None of these gaps is more than 9 questions. Unpaired Fisher p is 0.26
to 1.0 (our computation; the per-query results needed for a paired test
are not given). It is one run per cell.

The second finding is a "retrieval–generation gap". Widening graph
retrieval raised gold-entity coverage from 77.5% to 83.5%, but the LLM's
answer recall stayed at 45–48%. Answer entities placed late in the
prompt were almost never returned.

## Claims

- Adding 1-hop relations to entity documents is enough to beat a more
  elaborate GraphRAG pipeline (§5, "Scenario 2 outperformed Scenario
  5"). The paper hedges that this "could also due to" triplet
  serialization and hyperparameters.
- Pure graph retrieval with no text performs poorly. Combining the
  vector index with a predefined KG is the best GraphRAG variant. A KG
  computed from the documents underperforms documents alone (§5).
- "Autonomous Agentic RAG with minimal specialized tools achieves
  superior results across the board" (§6). Thinking mode and adding the
  KG tool "doesn't seem to help" (§5).
- Context optimization cuts tokens by 19–53% "while maintaining or
  improving performance" (abstract, §6). It has three parts:
  relation-grouped graph serialization, a deduplicated session subgraph
  and content-hash document deduplication. A batched ReAct/ReWOO
  retrieval loop is added on top.
- Expanded retrieval does not improve generation in proportion, so
  "retrieval-oriented metrics overstate the benefit of advanced
  retrieval strategies" (abstract). Three causes are named: positional
  attention decay, the LLM's preference for canonical entities over
  exhaustive lists, and singular query phrasing that suppresses
  multi-entity answers (§5, App. C).

## Methods

- **Data (§4).** STaRK-Prime: one entity document per entity (disease,
  drug, gene/protein and so on) and 8.1M PrimeKG relations, imported into
  Neptune Analytics. Official human-generated test queries; n is not
  stated (109 by the 1/109 granularity). There is no dev split, and
  hyperparameter variants are reported on the test set.
- **Metrics (§4).** Hit@1, Hit@5, Recall@20 and MRR, computed on the
  LLM's ordered list of returned entity IDs. "RoR" (Recall of Retrieval)
  is gold-entity coverage in the context before generation. #Tokens is
  the mean per query. Retrieval-only rows are given for Scenarios 1, 2
  and 4.
- **The scenarios (§3).**
  - S1: description documents only, vector top-20.
  - S2: each document has its 1-hop neighbours appended, grouped by
    relation type (Fig. 2), *before indexing*. So the embedding sees the
    relations too.
  - S3: KG only. The LLM extracts entity names from the query, then a
    2-hop traversal returns at most N paths as triplets.
  - S4: Bedrock Knowledge Bases' managed GraphRAG over the documents
    (NER, relation extraction, "entity resolution and relation
    consolidation", hybrid retrieval). No extraction model, prompt or
    graph statistics are given.
  - S5: vector search on the description index, then 2-hop subgraphs
    (h = 2, max 100 paths) for the top-5 retrieved entities, serialized
    as triplets after the documents.
  - S6: a fixed pipeline of reformulate, retrieve and rerank (LLM
    reranker).
  - S7: the same three components offered as agent tools (Strands
    Agents, ReAct).
  - S8: an agent with only the retriever, prompted to reformulate and
    rerank itself (prompt in App. Box B).
  - S9: S8 plus the S3/S5 KG retriever.
- **Model.** Claude 3.7 Sonnet for every LLM role, temperature 0. The
  authors note the agents are still non-deterministic. One run per
  configuration.
- **Context optimization (§3.5, Alg. 1, App. D).**
  - Relation-grouped serialization: `e1 - (r1|r2|r3) - e2`.
  - One deduplicated subgraph per session.
  - Hash-based document deduplication.
  - "Nonredundant" retrieval that fills 20 slots with unseen documents.
  - Batch retrieval: several sub-queries per tool call inside a ReAct
    outer loop.

## Results

- **Table 1, Hit@1 (counts out of 109 are our arithmetic):**

  | Scenario | Hit@1 | /109 | MRR |
  |---|---|---|---|
  | S1 docs, retrieval only | 0.4404 | 48 | 0.5455 |
  | S1 docs + LLM selection | 0.6147 | 67 | 0.6769 |
  | S2 docs + 1-hop, retrieval only | 0.5596 | 61 | 0.6647 |
  | **S2 docs + 1-hop + LLM** | **0.6972** | **76** | **0.7531** |
  | S3 KG only | 0.1376 | 15 | 0.1542 |
  | S4 computed KG + LLM | 0.5596 | 61 | 0.6162 |
  | S5 vector + KG (4 variants) | 0.6147–0.6514 | 67–71 | 0.6831–0.7072 |
  | S6 full modular pipeline | 0.6239 | 68 | 0.7030 |
  | S7 agent with modular tools | 0.6514 | 71 | 0.7235 |
  | S8 agent, retriever only | 0.6881 | 75 | 0.7549 |
  | S8 with thinking | 0.6296 | (68.6; not a multiple of 1/109) | 0.7160 |
  | S9 agent + KG tool | 0.6055 | 66 | 0.6834 |

  - S2 also leads on Hit@5 (0.8257 vs 0.7798 for the best S5). S8 leads
    on Hit@5 overall (0.844) and on MRR by 0.002.
  - Relations helped when they arrived as document text. S1 to S2 is +9
    questions with LLM selection and +13 retrieval-only, the largest
    effect in the table. The graph *retriever* added +0 to +4 over S1
    (S5) and −9 when given to the agent (S9).
  - The extracted KG (S4) was 6 questions *below* documents alone (S1).
    The retrieval-only S4 row has Hit@1 0.0000 with R@20 0.634, which
    suggests a ranking artifact of the managed pipeline. The paper does
    not explain it.
- **Context optimization (Table 2).**
  - S5: 49.1K → 23.0K tokens (−53%) at 69 vs 70/109. The best S5-Opt
    variant (100 paths, 20 subgraphs, 33.3K tokens) reaches 72/109,
    still below S2's 76.
  - S8: −19% tokens, but Hit@1 0.6881 → 0.6330 (75 → 69) and MRR
    0.7549 → 0.7220. The paper calls this "marginal trade-offs", and the
    conclusion's "maintaining or improving" does not hold for this row.
  - S9: −24% tokens with 66 → 68. With 500 paths, −42% tokens and
    70/109.
  - Agent cost per query: 237K tokens (S8) and 466K (S9) unoptimized,
    against 49.1K for single-shot S5. S1 and S2 token counts are not
    reported.
  - Batch variants: highest coverage (RoR 88.0–94.4%) and fewest tool
    calls (1.8–2.8), but the lowest Hit@1 in Table 2: 59/109 for S8
    nonredundant batch and 57–58/109 for S9 batch.
- **Retrieval–generation gap (Table 4, S5-Opt).**
  - Document-retrieval gold recall is a fixed 73.9%.
  - KG gold recall rises from 54.9% to 83.5% as paths and subgraphs
    grow. Combined Doc+KG recall rises from 77.5% to 83.5%.
  - LLM answer recall stays at 45.4–48.2% and is lowest for the 20-subgraph
    variants.
  - So 2-hop expansion adds at most about 10 points of gold coverage
    beyond what the documents already held (83.5 − 73.9, our
    arithmetic), and none of it reaches the answer.
- **Position analysis (App. C, Tables 3, 6, 7; S5-Opt, 500 paths, 20
  subgraphs).**
  - Of 237 gold entities present in prompts, 136 were returned (57.4%).
    Prompts average 538 unique entities and 14,862 tokens, with
    documents first and graph triplets after.
  - Hit rate is 85.5% in the first token decile, 26.3% at 30–40% and 0%
    in the last two deciles. By rank it is 97.9% at rank 1, 43.5% at
    ranks 6–10 and 0/19 beyond rank 50.
  - Extracted entities sit at mean token position 10.5% against 36.8%
    for missed ones.
  - Two case studies. In the gum-disease query, 18 of 21 gold entities
    were retrieved and 4 returned; the LLM skipped specialist subtypes
    at ranks 4–6. In the hypertension-drug query, 14 of 14 were
    retrieved and 1 returned. Its singular phrasing ("What is an...")
    seems to cap the answer at one even when correct answers sit at
    0.4–4.4% of the prompt.
- **Agent behaviour (Table 5, App. A, B).**
  - Deduplication made agents call the retriever *more* (4.2 → 5.3 for
    S8, 6.7 → 8.4 for S9) while total tokens fell.
  - The unoptimized S8 case trace hit context-window overflow on 6 of
    13 tool calls.
  - The KG tool added "+9 answers" of unique retrieval but degraded the
    agent's reranking (App. B).

## Critique / open questions

- **How well the arms are matched (our reading).** The matching is much
  better than in [[literature/papers/fan2026do]]. Every scenario draws
  on the same 129K documents and, where relations are used, the same
  PrimeKG edges. All use the same embedder, the same 20 documents per
  call, the same LLM at temperature 0 and the same scoring on returned
  IDs. What still differs between S2 and S5:
  - **Where the relations enter.** S2 puts them into the indexed text,
    so they change *what is retrieved* (retrieval-only Hit@1 48 → 61).
    S5 retrieves from the description-only index and appends relations
    afterwards. S2 vs S5 is "relations denormalized at write time" vs
    "relations traversed at read time". That is a real design contrast,
    but it is not "graph vs no graph": both arms carry the KG's edges.
  - **Hop depth, breadth and format.** S2 gives 1 hop for all 20
    documents, grouped by relation. S5 gives 2 hops for the top 5
    entities only, as triplets, capped at 100 paths. The authors' own
    excuse (triplet format) is partly tested: S5-Opt uses a grouped
    format and still reaches only 69–72/109.
  - **Token budget.** Not matched or reported for S1 and S2. With 1-hop
    neighbours appended, S2's hub-entity documents could be long.
  - **Missing arms.** No S2-index + KG arm, and no agent over the S2
    index. The best single-shot arm and the best agent were never
    combined.
- **Small n, one run, variants chosen on test.** With n = 109, one
  question is 0.92 Hit@1 points. Apart from S3's collapse (15/109),
  every interpreted difference is within 9 questions, and none reaches
  p < 0.05 unpaired. S2 vs S5 is p ≈ 0.47; S8 vs S9 is p ≈ 0.26
  (our computation). Paired McNemar could be tighter, but the per-query
  data is not released. The four S5 variants and the Table 2 variants
  are swept on the test set.
- **"Agentic achieves superior results across the board" is not
  supported.** S8 ties single-shot S2 (75 vs 76) at about 237K tokens
  per query. S9 trails S2 by 10.
- **The S4 arm is a black box.** It uses Bedrock's managed GraphRAG,
  with no extraction model, graph size, resolution statistics or merge
  audit. "Computed KG is worse than documents" therefore applies to that
  product configuration, not to KG extraction in general.
- **Internal inconsistency in App. C (our arithmetic).** It says
  "entities appearing only in the graph triplet section have zero
  extraction rate". But Table 3 puts 3.7% of the 136 extracted entities
  (about 5) outside the document section. Table 4's numbers imply about
  27 graph-only gold entities (9.6% of about 284). So roughly 5 of 27
  graph-only entities, about 19%, *were* returned. The qualitative point
  survives (graph-only entities were returned much less often), but the
  "zero" is wrong as stated.
- **Position is confounded with source.** Documents always come first
  and graph triplets after. "Positional decay" and "the LLM ignores
  triplet-serialized graph content" predict the same tables. There is
  no arm that reverses the order.
- **Mixed precision in Table 2.** Several rows are 3-decimal values
  padded to 4 (0.6330, 0.6060, 0.8260). S8-with-thinking's 0.6296 is
  not a multiple of 1/109 (68/108?). Possibly a dropped query or a
  different denominator; unexplained.
- **What the gap measures.** The "retrieval–generation gap" is partly a
  scoring artefact. STaRK-Prime gold sets are exhaustive lists (21
  diseases for the gum query), while the LLM is asked to answer a
  question. App. C's case studies say this themselves. The gap is real
  as a utilization loss. Calling it evidence that "retrieval metrics
  overstate" also depends on gold sets the generator was never told to
  enumerate.
- **Against [[literature/papers/fan2026do]]: different measurements,
  not a direct conflict.**
  - *Task:* STaRK-Prime entity retrieval with textual and relational
    constraints, scored on returned ID sets, against open-domain
    multi-hop QA with short answers scored by Contain-EM.
  - *Graph:* a curated KG (PrimeKG) here, with the one extracted arm
    being S4, against LLM-extracted graphs only in fan.
  - *Baseline corpus:* the same knowledge base here, against 21M
    Wikipedia passages in fan.
  - Where they touch, they point the same way. With the corpus held
    fixed, graph *retrieval* adds little or subtracts: S5 vs S1 is +0
    to +4/109, S9 vs S8 −9, and S4 vs S1 −6. That fits the reading that
    corpus scoping drove much of fan's 20–30 point multi-hop gap. It is
    weak corroboration, not a test: n = 109, one domain, STaRK-Prime
    queries are mostly 1–2 hop, and nobody has run the same-documents,
    structure-only control on fan's multi-hop sets.
- **Nothing on tables or SQL.** STaRK's relational constraints are
  set intersections. The failure analysis says "queries requiring set
  intersection across structured attributes" defeat both vector search
  and graph augmentation (App. B). That is the case a typed table or
  Cypher-filter arm would address, and no such arm was run.

## Trust signals

- **Credibility:** 2 — AWS Generative AI Innovation Center with Cisco,
  accepted at an ACL 2026 workshop. No code; built on managed AWS
  services. n is unstated (109), there is one run per cell and
  variants were picked on test.
  - For:
    - Corpus, embedder, LLM and retrieval depth are held fixed across
      arms, far better matched than fan2026do.
    - Negative results are reported: thinking hurt, the KG tool hurt
      the agent, batch retrieval hurt, and an optimization row lost
      accuracy.
    - Limitations section names the single dataset, single model and
      untuned hyperparameters.
    - App. C's position tables are internally consistent on totals
      (136/101 in all three).
  - Against:
    - No code, prompts beyond S8 or per-query outputs.
    - S4 is a managed service with no internals.
    - Every interpreted difference is within noise at n = 109.
    - The conclusion overstates the agent result and the "maintaining"
      claim for token savings.
    - App. C's "zero extraction" contradicts Table 3.
  - Not 3: a reputable group and a workshop acceptance would put it at
    3. But with no artifacts and n = 109 single runs, none of its
    comparisons can be checked or separated from noise.

## Follow-up

- **Relevance:** 3 — the first matched-corpus comparison in the hub of
  flat RAG, relation-enriched documents, graph traversal and agentic
  search over one knowledge base. This is the open graph-vs-agentic
  question in [[concepts/write-time-structure-commitment]]. Not 4: every
  difference is within a few questions of 109, in one domain with one
  model, so it qualifies the concept rather than shifting it.
- **Takeaways for the hub (our inference).**
  - "Graph vs no graph" conflates two things. Relational *information*
    helped (+9). The graph *retriever* did not. Denormalizing a
    neighbour list into the entity's own page at write time is a cheap
    alternative to read-time traversal. A concept page in this hub that
    lists its related concepts is the same move.
  - Extra retrieved context that lands late in the prompt or in a
    second format may simply not be used. Gate and order retrieval
    rather than widen it.
  - An agent with one retrieval tool matched the best fixed pipeline,
    at about 5× the tokens of single-shot graph RAG. Adding a second
    store as a tool made it worse.
- **Cheap check a future reader could run (STaRK is public):** S2's
  relation-enriched index under the S8 agent, and S2 index + S5
  traversal. Report McNemar on paired per-query outcomes, with doc/graph
  order swapped in the prompt to separate position from source.
- **Suggested concept (held for a second source):** relation
  denormalization at write time vs graph traversal at read time. It may
  fold into write-time-structure-commitment rather than stand alone.
- **Candidates** (cited, not yet in the graph):
  - Wu et al. 2024, "STaRK: Benchmarking LLM Retrieval on Textual and
    Relational Knowledge Bases" (NeurIPS 2024 D&B, arXiv 2404.13207).
  - Xia et al. 2024, "Knowledge-Aware Query Expansion with Large
    Language Models for Textual and Relational Retrieval" (arXiv
    2410.13765).
