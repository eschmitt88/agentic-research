---
kind: paper
title: "Ground, Iterate, Trace: Decomposing AI Research Ideation"
authors: ["Samson Yu", "Qiran Zou", "Jing Yu Lim", "Rushi Shah", "Anirudh Goyal", "Dianbo Liu"]
institutions: ["National University of Singapore", "Meta Superintelligence Labs"]
year: 2026
venue: "arXiv 2611.24887 (cs.CL), v1 2026-11-18, preprint marked 'Under review' (9-page main text, 56 pages with appendices A–K)"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.24887"
code_url: null    # Reproducibility statement: "We will release code, the per-keyword paper identifiers and knowledge graphs, all generated ideas with their operator traces, all judge outputs". No URL in the PDF.
citations: null
source: "raw/papers/yu2026ground.pdf"
added: "2026-12-05"
relevance: 3
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/write-time-structure-commitment]]"
  - "[[concepts/typed-enforcement]]"
  - "[[concepts/citation-anchoring]]"
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/web-grounded-literature]]"
tags: ["research-ideation", "idea-generation", "knowledge-graph-construction", "literature-grounding", "creative-operators", "tool-boundary-validation", "procedural-provenance", "name-normalized-entity-merge", "designed-entity-types", "open-relation-vocabulary", "llm-as-judge", "judge-validation", "methodological-novelty", "holm-correction", "ablation-null", "liveideabench", "fml-bench", "bioxarena", "ai-scientist-v2-executor"]
---

# Ground, Iterate, Trace: Decomposing AI Research Ideation

## TL;DR

CAR (Creative AI Researcher) is a research-ideation agent. Per topic it
retrieves up to 20 full-text papers from Semantic Scholar, has an LLM
extract a typed knowledge graph from each, merges the per-paper graphs by
exact normalized name and type, and freezes it. An ideation agent then
reads the graph through three tools and must make at least three accepted
"creative operator" calls (bisociate, analogize, explore, elaborate). Each
call is a graph edit checked against structural acceptance conditions
before it is applied. The proposal declares the literature nodes it builds
on. CAR beats single-shot prompting and The AI Scientist on a
retrieval-grounded methodological-novelty (MN) judge, ties RIA (Si et al.
2025) and is more feasible than it. It has the best pairwise win rate
among AI methods when its ideas are fed to The AI Scientist-v2's executor
on 8 FML-bench-Lite and 9 BioXArena tasks. **The paper's own ten-condition
ablation does not show that the operators, the validator or the relation
labels improve ideas**: no MN contrast survives Holm correction (smallest
p = .076). The authors say the operators buy an inspectable trace, not
measured quality. That is the paper's honest headline.

## Claims

- Decomposing ideation into grounding, iteration and explicit operators
  makes each part testable inside one implementation (§1, contributions).
- CAR's MN is significantly above Base and The AI Scientist on both
  backbones (Holm p < .01). It is not significantly different from RIA or
  The AI Scientist-v2, "so we do not claim that it leads on novelty"
  (§5.1).
- With a shared executor, CAR's ideas win more pairwise comparisons than
  The AI Scientist-v2's own ideas on both execution benchmarks (§5.2).
- "The results do not establish a consistent quality benefit from
  explicit operators beyond free-form iteration" (abstract, §5.3, §6).
- Validation "establish[es] structural validity, not scientific
  correctness". Traces give "procedural provenance, not causal
  necessity" (§5.3, §6, App. J).
- Originality and feasibility trade off across methods and in expert
  ratings. No method leads on both (§5.1, App. F.3).

## Methods

- **Corpus (§3.1, App. C).** An LLM runs RIA-style Semantic Scholar
  queries (keyword, similar-paper, references), scores relevance, and keeps
  the top 20 papers whose full text it can get. 38 of 40 keywords reached
  20; some PDFs were fetched by hand through institutional subscriptions
  (App. J). Cut-off 2026-06-16 for LiveIdeaBench.
- **Extraction and schema (§3.1, App. K.1.2).** One LLM call per paper
  returns a fixed JSON layout: a paper node, problems, methods,
  experiments, results, claims, limitations, formulas, and "concepts"
  typed as method / metric / task / material / assumption / hyperparameter
  / implementation detail / concept. So **entity types are designed up
  front**. Relation labels are **open vocabulary**: the prompt lists six
  illustrative families (taxonomic, compositional, mechanistic,
  methodological, evidential, evaluative) and asks for "domain-native
  terms" plus a written description per edge. R is "the relation
  vocabulary produced by extraction".
- **Repair and entity resolution (App. A).**
  - *Relation repair, within a paper.* If fewer than 80% of non-paper
    nodes touch a non-paper edge, an LLM proposes extra edges among
    existing entities. A new edge is accepted only if both endpoints
    exist, its label and description are present, and it is not a
    duplicate. No new entities.
  - *Entity resolution, across papers.* After all papers are inserted,
    names are lowercased, trimmed and stripped of punctuation. **Nodes
    with matching normalized names and the same entity type are merged.**
    No embeddings, no LLM, no blocking or candidate selection. The paper
    says this "can leave synonyms with different names as separate
    nodes". Merge counts, precision and recall are not reported, and
    extraction accuracy is not measured against any annotation (App. J).
  - The graph is built once per topic and frozen. Every idea starts from
    the same G0. Proposed nodes are discarded after each idea.
- **Graph read path (§3.2, App. K.2.5).** Three tools:
  - `ask_knowledge_graph_exploration_agent`: an ARK-style keyword and
    one-hop explorer run on DeepSeek-V4-Pro. It is capped at **one new
    natural-language query per idea** for cost.
  - `get_entity_details`.
  - `get_edges_by_entity`.
- **Operators (Table 1, §3.3).** Every new edge needs a written
  justification, every new entity a type and description, and no operand
  may be a paper node.
  - *Bisociate* joins two existing, unlinked nodes through a **new**
    bridge node (two edges).
  - *Analogize* copies a relation from a source pair (which may come from
    the model's own knowledge) to a disjoint target pair with at least
    one endpoint in the graph.
  - *Explore* adds one edge with exactly one new endpoint.
  - *Elaborate* rewrites a proposed node's description, optionally with
    one grounding edge to a literature node.
  - A failing call returns an error naming the violated condition.
- **Proposal and trace.** AI Scientist-v2 idea format, plus declared
  literature node indices. Accepted and rejected calls, with their
  arguments and errors, are stored.
- **Ideation evaluation (§4.2, App. C.1, D).**
  - LiveIdeaBench critics: a fixed three-judge panel (Claude Sonnet 4.6,
    Gemini 3.1 Pro, DeepSeek-V4-Pro). GPT-5.4 is excluded "to reduce the
    risk of self-preference". They score 100-word conversions 1–10 for
    originality, feasibility and clarity, and fluency on all 10 pairs of a
    method's 5 ideas per keyword.
  - **MN judge:** each idea is rewritten as a ~250-word abstract by
    GPT-5.4. Up to 11 rounds of Semantic Scholar retrieval (date cut-off)
    are run, and the top 10 papers by LLM relevance are kept. The same
    three judges rate 0–10 how much of the method already appears there,
    and MN = 10 − mean overlap. Ideas with no eligible paper are excluded,
    not scored as maximally novel.
  - **No human rates any CAR idea.** Judge validity rests on 98 NLP
    proposals from Si et al. 2025 with 2–4 expert ratings each.
- **Execution (§4.3, App. C.2–C.3).** CAR's three ideas go into The AI
  Scientist-v2 executor's external-ideas input on GPT-5.4.
  - FML-bench-Lite: 8 tasks × 3 runs, 100 steps.
  - BioXArena human-comparison pilot: 10 tasks × 1 run, with a nominal
    2 h budget including ideation.
  - Other FML-bench and BioXArena entries are published numbers. FML-bench
    is the same group's benchmark ([[literature/papers/zou2026fmlbench]]).
  - Scores are rounded to three decimals before comparison; ties count as
    a win for neither.
- **Ablation (§5.3, App. E.2).** Nine conditions against full CAR, on 40
  keywords × 5 ideas × 2 backbones (GPT-5.4, GLM-5.2):
  - **Floor:** one step, no creativity prompt.
  - **Direct:** one step, the four processes named in the prompt.
  - **Freeform:** iterative, graph tools kept, operators replaced by a
    free-text "creative reason" tool.
  - **Relation-label shuffle:** labels permuted; entity content and
    topology kept.
  - **No operator validation.**
  - **Leave-one-operator-out**, ×4.
  - All arms share CAR's corpus, graph and harness. Floor and Direct log
    about 190–225k input tokens per idea, so they read the graph too.
    **No arm removes the graph.**
  - Statistics: two-sided Wilcoxon over 40 keyword differences, Holm
    within backbone over 9 conditions.

## Results

- **LiveIdeaBench, main comparison (Table 2, Table 14).** MN, CAR minus
  comparator, Holm over 4 within each backbone:

  | Comparator | GPT-5.4 Δ (p) | GLM-5.2 Δ (p) |
  |---|---|---|
  | Base | +1.27 (< .001) | +1.86 (< .001) |
  | RIA | −0.25 (.211) | +0.16 (.558) |
  | The AI Scientist | +0.83 (.005) | +0.58 (.001) |
  | The AI Scientist-v2 | +0.40 (.058) | +0.30 (.558) |

  - Originality / feasibility for CAR: 6.75 / 4.97 (GPT-5.4) and
    6.89 / 4.59 (GLM-5.2).
  - RIA: 7.16 / 4.37 and 6.45 / 3.40.
  - The AI Scientist: 4.69 / 7.90 and 5.66 / 6.29.
  - CAR has the highest fluency on both backbones (8.28, 8.80) and the
    lowest clarity on GPT-5.4 (6.80).
  - CAR is on the originality–feasibility Pareto front on both backbones
    (point estimates).
  - The AI Scientist-v2 finalized only 153 of 200 ideas on GLM-5.2. 44 of
    the misses spent all three rounds on literature search.
- **Ablation (Tables 5, 16).** CAR-minus-condition MN, GPT-5.4 / GLM-5.2:
  - Floor +0.40 / +0.36 (Holm p .168 / .133).
  - Direct +0.31 / +0.20.
  - **Freeform −0.02 / +0.37 (p 1.000 / .076).**
  - **Relation-label shuffle −0.04 / +0.19 (p 1.000 / 1.000).**
  - **No validation −0.05 / +0.10 (p 1.000 / 1.000).**
  - Single-operator removals: within ±0.20 on GPT-5.4. On GLM-5.2, no
    explore +0.34 (p .133) and no elaborate +0.30 (p .081).
  - So the only consistent direction across backbones is "iterate with
    tools vs one-step", and even that is non-significant after
    correction. Every structural component splits sign or size by
    backbone.
  - On the critic dimensions (App. E.2), six GPT-5.4 contrasts survive
    Holm. Originality is higher for CAR than no-validation (+0.19), no
    elaborate (+0.18), Direct (+0.18) and Floor (+0.21). Clarity is
    *lower* than no-bisociate (−0.19) and Floor (−0.21). None survive on
    GLM-5.2 (smallest p .146).
- **Validator behaviour (§5.3, App. G, Table 17).**
  - 218 of 1,656 attempted operator calls were rejected: GPT-5.4 16/721
    (14 of 200 ideas), GLM-5.2 202/935 (126 of 200 ideas).
  - Most GLM rejections are malformed arguments: 90 bisociate calls lacked
    a new entity's type or description. "Endpoint not in graph" accounts
    for 37.
  - 176 rejections were followed immediately by an accepted call of the
    same operator. Removing the validator did not move MN (above).
- **Declared provenance (App. G).** In 1,600 audited ideas, 16,819 of
  16,820 declared node indices appear in the idea's log before submission.
  But only 657/1,652 (39.8%, GPT-5.4) and 715/1,999 (35.8%, GLM-5.2) of
  CAR's declared nodes are operands of accepted operations. The rest were
  read but not operated on. The authors: appearing in a tool result "does
  not establish that the agent used it meaningfully".
- **Execution (Tables 3–4).**
  - FML-bench-Lite, pairwise win rate: CAR 75.0%, autoresearch and
    OpenEvolve 58.3%, TAS-v2 56.2%, AIDE 50.0%. Mean normalized
    improvement: CAR 0.167, AIDE 0.165, TAS-v2 and autoresearch 0.160.
    Both means are dominated by PrivacyMeter and ART. CAR loses
    DomainBed-CM, OpenOOD and ART.
  - BioXArena, 9 valid tasks, one run: CAR 64.8% / 0.810, TAS-v2 53.7% /
    0.806, other AI entries 25.9–40.7% / 0.792–0.802, human 72.2% /
    0.821. A 10th task leaks labels through a `cluster` column and was
    excluded after CAR scored 1.000 on it. The results use the original
    release; 6 of the tasks were rebuilt on 2026-10-07 and are to be
    re-run.
  - OpenOOD case (App. H.2): CAR's proposed training-time mechanism was
    not found in any of 100 saved code snapshots, yet the run scored test
    AUROC 0.981. On that task the score does not reflect the idea.
- **Judge validation (App. D).**
  - On 98 Si et al. proposals, idea-level Spearman ρ against the expert
    mean: originality panel 0.362 / 0.383 (by converter), feasibility
    panel 0.379 / 0.328, MN panel 0.391 ± 0.017.
  - Split-half expert reliability for novelty, Spearman–Brown adjusted:
    0.415, 95% CI [0.113, 0.605]. For feasibility: 0.219 [−0.172, 0.472].
  - MN minus the human reference: −0.008, 95% CI [−0.30, +0.25].
  - **The same 98 proposals were used to choose the MN retrieval and
    ranking configuration**, so this is a development-set check. Agreement
    across the 40 multidisciplinary keywords is unmeasured.
- **Judge evidence overlaps the generation corpus (App. D.2).**
  - Graph-using arms (CAR, Freeform, Direct): 9–13% of judged paper slots
    are corpus papers, and 59–68% of ideas see at least one.
  - Baselines: 0.4–1.9% of slots, and 4–12% of ideas.
- **Cost (App. I).**
  - Per idea on GPT-5.4: CAR $0.185, RIA $0.160, The AI Scientist and v2
    $0.046. Graph construction is excluded.
  - The explorer uses ~70% of CAR's tokens and ~12% of its cost.
  - Freeform costs about the same as CAR ($0.193). Floor and Direct are
    35–37% cheaper.
  - FML-bench execution: median 35 h per 100-step run on one A100
    (803 h total).
- **Graph distance (App. F.4, exploratory).** Larger operator hop distance
  went with *lower* originality on GPT-5.4 (ρ = −0.44, raw p .005, Holm
  .098). Distance is unresolved for 125 of 127 GPT-5.4 analogize calls.
  Nothing survives correction.

## Critique / open questions

- **On entity resolution, the search snippet is technically true and
  substantively thin.** Appendix A is titled "Knowledge graph repair and
  entity resolution", and the method does merge across papers. But the
  merge is exact string equality after lowercase, trim and punctuation
  removal, gated on identical type. There is no candidate comparison of
  the kind [[literature/papers/wang2024match]] tests, and it is
  unevaluated: no merge count, no gold clusters, no synonym rate. A
  mention typed differently by two papers' extractions also stays split
  (our reading).
- **The graph is never ablated, so the paper says nothing about graph vs
  no graph.** Every ablation arm reads the same graph. The only
  graph-free comparators are different systems (Base, The AI Scientist,
  and The AI Scientist-v2 with its own search). RIA reads the *same 20
  papers* as text, not as a graph, and ties CAR on MN (−0.25, +0.16, ns)
  while being less feasible. Our inference: that is the nearest thing
  here to a graph-vs-text contrast, and it shows no novelty gain from the
  graph. It is confounded by RIA's different prompts, its batched seed
  generation, and the fact that 2 of RIA's 5 ideas per keyword use no
  retrieval.
- **The relation-label shuffle is a clean, cheap probe of whether the
  open relation vocabulary matters to this consumer, and it did not move
  MN.** The read path is thin, though: one explorer query per idea, plus
  entity and edge lookups. Labels may simply not be read much. This is a
  null for this read path, not evidence that relation schema is
  irrelevant (our inference).
- **Validation is a tool-boundary type check that bought form, not
  quality.** It catches malformed calls, mostly on GLM, which the model
  then repairs. The no-validation arm scores the same on MN. This matches
  [[concepts/typed-enforcement]]'s 2026-11-17 finding ("the code bought
  fidelity, not better answers").
- **Judge-validation caveats the authors state, plus one they don't
  resolve.**
  - Stated: development-set agreement; NLP-only proposals; no human
    ratings of CAR ideas; the human reference is extrapolated.
  - Unresolved: the corpus overlap. The MN judge sees CAR's own source
    papers roughly 5–30× more often than the baselines' (by share of
    judged slots). The paper declines to
    sign it. Our inference: showing the judge the papers an idea
    recombined should *raise* measured overlap, so the bias probably runs
    against CAR. If so, the Base and The AI Scientist margins are
    conservative. Untested.
- **The execution comparison is single-executor and partly
  self-benchmarked.** FML-bench is the same group's benchmark. Baseline
  numbers are published, not re-run. BioXArena is one run per task on a
  release since partly rebuilt, and the mean gap to TAS-v2 is 0.004.
  The OpenOOD case shows the executor can ignore the idea and still
  score. Win rates over 8 and 9 tasks are not significance-tested.
- **Compute is unmatched.** CAR spends about 4× The AI Scientist per idea
  on GPT-5.4, and graph construction is excluded. Iteration budgets
  differ (≥3 accepted operations vs ≤3 rounds); App. C.1 says so.
- **Against the candidates-file entry (item 5).**
  - Correct: semantic KG plus graph-retrieval tools; the ten-condition
    ablation; "no MN contrast survives correction"; the quoted sentence;
    no code in the abstract.
  - Addition: code is promised in the body ("We will release code…"),
    with no URL.
  - The unverified snippet "resolves entities across papers" is true
    only as exact normalized-name-and-type merging (App. A). Read
    against the hub's entity-resolution gap, it overstates.
  - Missing from the entry: the graph itself is never ablated, and the
    relation-label shuffle is the one schema probe (null).

## Trust signals

- **Credibility:** 3. NUS with a Meta Superintelligence Labs co-author.
  An unreviewed preprint; code, graphs and judge outputs promised but not
  released.
  - For:
    - Unusually careful statistics: Holm-corrected Wilcoxon over
      keywords, available-case accounting with every exclusion counted
      (App. E.1), three-draw variability on the MN instrument.
    - The paper reports its own null prominently, in the abstract.
    - The judge panel excludes the generator's vendor.
    - A benchmark label leak was found and excluded, and the executor's
      omission of an idea is shown as a failure case.
  - Against:
    - No human evaluation of the generated ideas. The judge is validated
      on a development set from a different domain.
    - FML-bench is self-authored, and baselines are not re-run.
    - Two backbones disagree on most component effects.
    - Extraction and entity-merge quality are unmeasured.
    - Graph construction relied partly on manual PDF retrieval.

## Follow-up

- **Relevance:** 3. An on-mission ML-research ideation agent with a
  well-powered component ablation whose answer is a null. That confirms
  rather than shifts [[concepts/typed-enforcement]] (structural checks buy
  trace and fidelity, not quality) and [[concepts/citation-anchoring]]
  (declared provenance resolves but is mostly not operated on). For
  [[concepts/write-time-structure-commitment]] it is thin: name-only
  merging, never evaluated, and the graph is never ablated. Not 4: no
  concept changes direction, and the KG half is under-specified as
  evidence.
- **Cheap checks a future reader can run once artifacts are released.**
  - Count the merges App. A made, and sample synonyms left unmerged.
  - Re-run MN with corpus papers masked from the judge's evidence, to
    sign the overlap bias.
  - Add a no-graph arm (CAR's loop over the raw 20 abstracts or full
    texts), which the ablation lacks.
- **Possible future concept (held, one source):** "operator trace as
  procedural provenance". Typed creative moves logged as graph edits give
  an auditable idea lineage without a quality gain. Wait for a second
  source.
- **Candidates** (cited, not yet in the graph):
  - Si, Yang, Hashimoto 2025, "Can LLMs Generate Novel Research Ideas?"
    (ICLR 2025), the expert-rating dataset everything here is validated
    on.
  - Audran-Reiss et al. 2025, "What does it take to be a good AI research
    agent? Studying the role of ideation diversity" (arXiv 2511.15593).
  - Shen, Druckmann, Zou 2026, "Unlocking LLM creativity in science
    through analogical reasoning" (arXiv 2605.11258), source of the
    Stratified Novelty Judge.
  - Dong, Li, Lin 2026, "Evolving Idea Graphs with learnable
    edits-and-commits" (arXiv 2605.04922), which also validates graph
    edits.
  - Polonuer et al. 2026, ARK, "Autonomous knowledge graph exploration
    with adaptive breadth-depth retrieval" (ACL 2026).
