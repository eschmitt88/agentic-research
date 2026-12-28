---
kind: concept
name: "write-time-structure-commitment"
status: seedling
added: "2026-12-04"
source_papers:
  - wang2024match
  - zheng2025less
  - bai2025autoschemakg
  - amin2026beyond
  - goyal2026does
  - cao2026agentsk1
  - garimella2026context
  - meher2025inside
  - mo2025kggen
  - abolhasani2026traceable
  - yu2026ground
  - fan2026do
  - bian2025llmempowered
  - shankar2024docetl
  - chen2026is
  - deng2025unstructured
  - lin2024towards
  - pham2026rethinking
  - rameshbabu2026from
  - zhang2024extract
sources:
  - "[[literature/papers/switzer2026rag]]"
  - "[[literature/papers/wang2024match]]"
  - "[[literature/papers/zheng2025less]]"
  - "[[literature/papers/bai2025autoschemakg]]"
  - "[[literature/papers/amin2026beyond]]"
  - "[[literature/papers/goyal2026does]]"
  - "[[literature/papers/cao2026agentsk1]]"
  - "[[literature/papers/garimella2026context]]"
  - "[[literature/papers/meher2025inside]]"
  - "[[literature/papers/mo2025kggen]]"
  - "[[literature/papers/abolhasani2026traceable]]"
  - "[[literature/papers/yu2026ground]]"
  - "[[literature/papers/fan2026do]]"
  - "[[literature/papers/bian2025llmempowered]]"
  - "[[literature/papers/shankar2024docetl]]"
  - "[[literature/papers/chen2026is]]"
  - "[[literature/papers/deng2025unstructured]]"
  - "[[literature/papers/lin2024towards]]"
  - "[[literature/papers/pham2026rethinking]]"
  - "[[literature/papers/rameshbabu2026from]]"
  - "[[literature/papers/zhang2024extract]]"
used_by: []
related_concepts:
  - "[[concepts/verified-memory-writes]]"
  - "[[concepts/structured-world-model]]"
  - "[[concepts/llm-wiki-pattern]]"
  - "[[concepts/citation-anchoring]]"
  - "[[concepts/skill-library-lifecycle]]"
related_experiments: []
tags: [knowledge-organization, write-side, knowledge-graph-construction, schema-induction, schema-design, entity-resolution, entity-matching, information-extraction, graphrag, text-to-sql, provenance]
---

# write-time-structure-commitment

## Definition

When an agent turns a document collection into a knowledge structure (a
graph, tables or typed notes), two commitments decide what the store can
answer later: **the schema** (which types and relations exist, designed up
front or induced from the data) and **identity** (which mentions refer to
the same thing). Both are made at write time. They should be explicit,
recorded operations, not side effects of extraction, because neither can be
reliably repaired from the store afterwards.

## Why it matters

**Identity.** The strongest signal in the seed set comes from the failures.
In [[literature/papers/amin2026beyond]], on filings (20 questions, 3
attempts each, one model, one author), the graph arm solved 16/20 on all
three attempts, text-to-SQL 10/20 and vector retrieval 3/20. **All six
confident falsehoods came from text-to-SQL matching on a name** and
conflating different people who share a surname. The paper credits
resolving identity to an identifier before reading text. Our reading of its
appendix: both stores held the same authoritative IDs, taken from the
source data rather than built. The builder's own name-matched resolution
covered 0.12% of the graph. So the result does not separate graph shape from
an identify-first protocol. Graph retrieval also lost aggregation questions
(6/15 vs 15/15 for SQL) at about 12× the tokens.

How to resolve: [[literature/papers/wang2024match]] (COLING 2025, 8
datasets, 10 LLMs from 2024) found that showing the candidates together and
asking the model to **select** one or none beats pairwise yes/no matching.
Mean F1 rose from 64.02 to 81.60 (GPT-3.5) and from 67.80 to 82.26 (GPT-4o
mini), and selecting was also cheaper. A small filter model followed by a
stronger selector reached 85.61 / 86.42 at about 0.53× the cost. That
ordering is the durable result, not the absolute numbers. It is not
uniform: comparing beat selecting on GPT-4o mini.
[[literature/papers/zheng2025less]] merges duplicate entities in an
LLM-built graph after extraction. Merging beat keeping synonym edges, and
randomly merging the same fraction did slightly worse than no cleanup. But
the 40% reduction is a tuned setting, the gain is an LLM-judged win rate of
50.4–58.4%, there are no gold clusters, and its case study shows wrong
merges.

**Schema.** [[literature/papers/goyal2026does]] gives the durability
argument. Across a writer-model swap, a fixed-schema graph moved by +0.0004
± 0.0020, while model-written notes moved by up to 13 points. 80% of the
notes deficit was information lost at construction. The case for induced
schemas is weaker than its headline. [[literature/papers/bai2025autoschemakg]]
induces 31.07M free "concept" phrases after extraction, with no entity
resolution. Its "92% alignment" is a BERTScore figure that appears in no
table, and **no arm compares induced against designed with the same
extractor**. The concept layer adds at most 1.8 EM, with mixed sign.
[[literature/papers/cao2026agentsk1]] is the designed-schema counterpoint:
five fixed categories, with provenance stored per field.

## Implementation guidance

- **Write the schema down** (the [[concepts/llm-wiki-pattern]] schema file
  or typed frontmatter). Keep the raw source so that anything the schema
  drops can be re-extracted. goyal2026does found repair failed without it.
- **Resolve before you write:** block candidates, show them together, and
  select one or none. Prefer authoritative identifiers over name strings.
  Record each merge so it can be reversed. This is a write gate in the
  sense of [[concepts/verified-memory-writes]].
- **Score merges against gold clusters**, not only on downstream QA.
- This hub already does it (our inference). Citekey collision rules and
  `/curate`'s URL dedup are resolve-on-write for papers, and `/ingest`'s
  "match names loosely" step is resolve-on-write for concepts.

## Open questions

- No ingested source runs designed against induced schemas on one
  extractor **and scores them comparably** (still open after the
  2026-12-05 curation). zhang2024extract runs both modes but scores them
  differently; abolhasani2026traceable and garimella2026context compare
  schema against no schema, not designed against induced; candidate 9
  (DIAL-KG) was declined because it has no schema-guided arm.
- Does resolve-first still hold without authoritative IDs?
  amin2026beyond is explicitly silent on this. No 2026-12-05 source scores
  merges against gold clusters; abolhasani2026traceable's hand audit
  (4.4% false merges) is the closest.
- Graph vs tables vs agentic search: fan2026do (graph +20–30 on
  multi-hop, unmatched corpora) and chen2026is (matched corpus, within
  9/109) disagree in a way that points at corpus scope, not structure.
  pham2026rethinking adds a navigable index but has no working table arm.
  No source runs all three on one matched corpus.
- Retire or rewrite this concept if a controlled study shows post-hoc
  cleanup matching write-time resolution at equal cost.

## Schema-guided extraction discarded the relations QA needed; a schema-free graph under the same retriever did not (abstract only) (2026-12-05)

[[literature/papers/garimella2026context]] (AAAI Fall Symposium 2026,
**abstract only**, because the PDF was unreachable) has an LLM write a KG
schema from four tiers of context. On 50 MedHop questions with 1-hop
retrieval, the best schema-guided KG scored 14%, which is 7/50. The abstract
says a schema-free KG under the same retriever closes an 86-point gap to an
unstructured-retrieval ceiling. By our arithmetic that ceiling is about 100%.
The authors trace the gap to relations the schema-guided extraction dropped.

- **What it adds.** Retrieval was held fixed, so the loss sits in the schema
  commitment at extraction time, at every context tier tried. This supports
  the guidance to keep the raw source for re-extraction, and goyal2026does's
  finding that most of the deficit is information lost at construction.
- **What it does not settle.** It compares schema against no schema, not
  designed against induced. The abstract gives no QA arm for a designed
  schema. The open question above stands.
- **Weight.**
  - n = 50.
  - The schema-free score is not stated.
  - The ~100% ceiling may be an oracle setup (unverified).
  - The context-tier gain is three questions (4/50 → 7/50, Fisher p ≈ 0.52;
    our computation).
- **Intrinsic schema quality did not predict utility.** Edge conformance
  saturated at 78–80% from the second tier while QA still moved at the
  third. Full entity-type coverage added nothing. So schema scores like
  [[literature/papers/bai2025autoschemakg]]'s BERTScore alignment should not
  stand in for downstream evaluation.

## Resolving identity before extraction cut duplicates by about a quarter but left one node in five duplicated, and no arm tried resolving afterwards (2026-12-05)

[[literature/papers/meher2025inside]] ablates CORE-KG. CORE-KG resolves
identity **before extraction**: Llama-3.3-70B rewrites each court opinion
seven times, once per entity type, replacing mentions with canonical
forms. GraphRAG then extracts triples and merges nodes by exact string and
type only. The test set is 20 opinions of about 2,000 words, one graph per
document, with no gold standard. The duplicates are fuzzy-match clusters
refined by one expert.

- **Size of the effect.** Without the coreference pass, the duplicate-node
  rate goes from 20.3% to 26.0% (the abstract's "+28.25%" is relative). By
  count it is 9.05 against 12.4 duplicates per case. **With the pass on,
  one node in five is still a duplicate.** The examples are string
  variants ("San Antonio" / "San Antonio, Texas", "Artesia" / "Artesia,
  New Mexico") that the exact-string merge after extraction cannot
  catch.
- **It does not separate write-time from post-hoc resolution.** No arm
  runs a resolver after extraction. The paper's own evaluator (RapidFuzz
  ≥ 75 within a type, then human review) *is* such a resolver, and it was
  used only to score. Our reading: the residual suggests the two stages
  are complements, not substitutes. That leaves the retirement condition
  under Open questions untested in either direction.
- **The extraction prompt matters to identity too.** Run under GraphRAG's
  default prompt, the coreference pass leaves *more* duplicate nodes than
  the structured prompt does with no coreference (14.7 against 12.4 per
  case, and more in 14/20 cases; our arithmetic from Table I). Its lower
  duplicate *rate* comes from extracting more nodes (68 against 46). Pooled
  over nodes, rather than averaged per case, removing the structured
  prompt even lowers the duplicate rate. So that ablation's "+4.29%" is
  an artifact of the per-case mean.
- **Rewriting the source before extraction has a provenance cost (our
  inference).** A wrong merge in the rewrite is invisible in the graph,
  and no check is reported that the rewrites changed only mentions. If
  you resolve by rewriting text, keep the original next to the rewrite
  and record each substitution, as the reversible-merge guidance above
  already asks.
- **Scope.** The study is within-document only. Identity across
  documents, the case an agent building one store from a collection
  faces, is left as future work. It is also weak evidence: one expert
  with no agreement figure, one run per arm, and Table I cells whose
  rates do not match their counts.

## The most-used build-time resolver ships without any measure of its merges (2026-12-05)

[[literature/papers/mo2025kggen]] (KGGen, NeurIPS 2025, Stanford) is the
reference implementation the hub expected for resolving identity while
building a graph. Read in full, it resolves *after* extraction, not
during it. It extracts per source, unions the graphs, lowercases, and
then runs one batch pass over entities and, separately, over predicates.
The pass blocks items with S-BERT k-means into groups of 128, takes each
item's top-16 neighbours by fused BM25 and embedding score, and asks an
LLM which of them are duplicates and what the canonical alias is. Merges
are kept in an alias → members map. The prompt has the "select"
shape of [[literature/papers/wang2024match]] (anchor plus candidates,
pick the matches). But it sees **name strings only**, with no source
text, type or neighbours, and it asks only for variation "in tense,
plural form, stem form, case, abbreviation, shorthand". So it is
surface-form canonicalization. It cannot keep apart two entities that
share a name, the failure behind [[literature/papers/amin2026beyond]]'s
confident falsehoods (our inference from the prompt).

What the paper does not show matters more than the recipe:

- **No gold clusters, no ablation.** The evidence for the resolution
  step is merge counts on one novel (entities 4,602 → 3,573 and edge
  labels 3,180 → 2,448 at 1M characters), an anecdote and graph
  pictures. Merge *quality* is never scored, and no benchmark is run
  with resolution off. The authors concede "over or under
  de-duplication" (Sec. 8).
- **Its own downstream benchmark cannot see resolution.** On MINE-2
  (WikiQA RAG), KGGen scores 80.63% and GraphRAG, which does no
  resolution and had 0/100 valid triples, scores 81.20%. The answerer
  also gets the source chunks behind each retrieved triple.
- **MINE-1's lead is model-dependent and recall-only.** KGGen scores
  66.07% against GraphRAG's 47.80%. But with the paper's stated default
  extractor (Gemini 2.0 Flash) KGGen scores 44%. The metric is whether
  an LLM judge can infer a fact from a 2-hop neighbourhood. Merging
  raises node degree, so it also enlarges what gets retrieved, which
  is uncontrolled (our inference).

This reinforces "score merges against gold clusters": the most-used
resolver has never been scored that way, and downstream QA left a graph
with no resolution level with it. It adds two pieces of implementation
guidance. **Give the resolver context beyond the name.** **Check that
blocking does not split duplicates**: hard k-means partitions mean items
in different clusters never meet. On timing, KGGen is post-hoc like
[[literature/papers/zheng2025less]], so it does not answer this
concept's retire condition. **Predicate merging** is an induced relation
vocabulary. Reuse per relation type rises from about 5 to about 9.5 as
the corpus grows, against about 2 for GraphRAG (Fig. 7). It sits between
designed relations and [[literature/papers/bai2025autoschemakg]]'s
unmerged phrases, and like them it was never checked for correctness or
stability across extractor models.

## Resolving identity before relations are written, with a hand-audited 4.4% false-merge rate; designed vs induced is still not compared (2026-12-05)

[[literature/papers/abolhasani2026traceable]] (TRACE-KG, LoG 2026) is
the first source here that makes both commitments as explicit, ordered,
logged operations.

**The order.** Mentions are extracted per chunk. Entities are resolved.
Entity classes are induced over the resolved entities. Only then are
relations extracted, and they may connect only resolved entity IDs
present in the chunk. The relation schema is induced last. This is the
reverse of [[literature/papers/bai2025autoschemakg]], which labels an
already-extracted, unresolved graph.

**The resolver.** It follows the block-then-select pattern from
[[literature/papers/wang2024match]], run iteratively:
- HDBSCAN neighbourhoods over multi-field embeddings;
- the LLM picks MergeEntities, ModifyEntity or KeepEntity over explicit
  IDs;
- code validates and executes each action and logs it, applied or
  rejected;
- the loop re-clusters until a round has no accepted merges (at most 5
  rounds).

**Measured against people, not only QA.** On three ISO 55000-family
standards (83 pages), 222 of 249 audited actions were correct. 11 were
false merges (4.4%) and 16 were distorting edits (6.4%). 9 of 120 sampled
entities were missed duplicates (7.5%). Processing the three documents
jointly instead of separately cut resolved entities from 403 to 285
(−29.3%) on identical mentions. That is the only cross-document number
in the cluster. It measures compression; the audit is what speaks to
correctness. Removing iterative resolution cost 7.1 points of MINE-1
retrieval accuracy (91.4 → 84.3, 375 checks, one run). Removing schema
induction cost 3.2 (→ 88.2). On this benchmark identity mattered more
than types.

**Schema evaluation.** Across 19 DBpedia-WebNLG domains, an LLM verifier
labels each induced type against a held-out human ontology as
EQUIVALENT, NARROWER, BROADER or UNRELATED. This is a typed alignment, a
stricter test than AutoSchemaKG's BERTScore figure. Compatible coverage
is 98.3% for concepts and 89.9% for relations, but exact coverage is
50.2% and 56.8%. NARROWER counts as success, so a finer schema scores
better, and there is no null or competing schema under the same
protocol.

**What it does not settle.**
- No designed-schema arm. The Text2KGBench ontologies it evaluates
  against were never given to its own extractor, and no
  ontology-driven baseline appears anywhere.
- The claim that schema-free graphs fragment "especially in long
  technical documents" rests on citations. Its only baseline test is
  connectivity on 592-word LLM-written articles. There, AutoSchemaKG had
  the best primary score (95.1 vs 90.2), and KGGen, despite post-hoc
  consolidation, was the least connected (46.1%).
- Both "induced" systems keep a small designed core (our observation):
  TRACE-KG's 13 fixed relation-group hints and eight qualifier keys,
  AutoSchemaKG's five event relations.

The first item under "Open questions" above should now read: two induced systems, no
matched designed arm. The cheap experiment is TRACE-KG on Text2KGBench
with the reference ontology injected versus induced, scored on the same
gold triples.

## A research-ideation agent merged its literature graph by exact normalized name and type, never measured the merge, and a relation-label shuffle left idea novelty unchanged (2026-12-05)

[[literature/papers/yu2026ground]] (CAR) is the first source here where
an *agent* builds a graph from a document collection and then consumes it
for research ideation. It shows both commitments, as one research group
actually made them:
- **Schema: types designed, relations free.** One LLM call per paper
  fills a fixed JSON layout: problems, methods, experiments, results,
  claims, limitations, formulas, and "concepts" typed as method, metric,
  task, material, assumption, hyperparameter, implementation detail or
  concept. Relation labels are open vocabulary. The prompt gives six
  illustrative families, asks for "domain-native terms", and requires a
  written description on every edge.
- **Identity: exact normalized string match.** After all ≤ 20 papers per
  topic are inserted, names are lowercased, trimmed and stripped of
  punctuation. Nodes with equal names and equal types are merged. There
  is no embedding, LLM or candidate step. The authors say it "can leave
  synonyms with different names as separate nodes". **No merge count,
  gold clusters or extraction accuracy is reported.** A search snippet
  described this as cross-paper entity resolution, which is true in name
  only.
- **The one schema probe was null.** Permuting relation labels while
  keeping entity content and topology changed CAR's
  methodological-novelty score by −0.04 ± 0.12 (GPT-5.4) and +0.19 ±
  0.13 (GLM-5.2). Holm p = 1.000 on both, 40 topics × 5 ideas. The read
  path is thin: one natural-language explorer query per idea plus
  entity and edge lookups. So this says the open relation labels did not
  matter *to this consumer*. It does not say relation schema is
  irrelevant (our inference).
- **The graph itself is never ablated.** Every ablation arm reads the
  same graph. The nearest graph-vs-text contrast is RIA, which reads the
  same 20 papers as text and ties CAR on novelty (−0.25, +0.16, ns), but
  it differs in prompts and pipeline too.

For this concept: a research-agent builder working carefully on
everything else (Holm-corrected ablations, coverage accounting) still
treated identity as a string-normalization afterthought and did not
evaluate it. That supports the Definition's claim that identity has to
be an explicit, recorded operation to get measured at all. "Score merges
against gold clusters" stays unmet in the one agent-built literature
graph here.

Limits: preprint, code and graphs promised but not released. Novelty is
LLM-judged, with no human rating of the generated ideas. The shuffle
tests labels for one ideation read path only.

## The largest graph-vs-agentic-search benchmark keeps a 20–30 point multi-hop lead for graphs, but its graph arms also had a different, per-dataset corpus, a 7B embedder and GPT-4o-mini extraction, so it does not isolate structure (2026-12-05)

[[literature/papers/fan2026do]] (NYU Shanghai preprint, code released)
runs dense RAG and five GraphRAG backends under single-shot retrieval,
two training-free agents and RL-trained agents. It uses full test sets
of six QA benchmarks and Qwen2.5-7B as the agent. The best graph backend
leads dense by +27.23 Contain-EM on the multi-hop sets with single-shot
retrieval. Under agents the lead is +21.58 (Search-o1), +31.60
(GraphSearch) and +25.58 (RL). On general QA it is +0.5 to +5. On its
face, agentic search barely replaces a graph on multi-hop questions.

What qualifies it:

- **The arms do not hold the same documents.** Dense searches the 2018
  Wikipedia dump (about 21M passages) with e5-base-v2. Each graph is
  built per dataset from "the context of each question" with
  GPT-4o-mini, and HippoRAG2 also uses NV-Embed-v2 and GPT-4o-mini at
  query time (App. B and the repo). A small store that likely contains
  the gold paragraphs explains a multi-hop gap without any
  structure. The gap is most robust exactly where open-corpus retrieval
  is hardest: all five graph backends beat dense on 2Wiki and MuSiQue,
  and agentic search *lowered* dense MuSiQue under every agent
  (20.99 → 12.62–14.42).
- **The headline is best-of-five per column.** Averaged over the five
  graph backends, Search-o1's lead on HotpotQA is +1.17, and on NQ and
  TriviaQA it is −3.08 and −2.21. Under F1 rather than Contain-EM,
  graph trails dense by about 11 points on single-shot general QA, and
  the HotpotQA lead under agents falls to +2.49 / −0.54 / +5.12. Only
  MuSiQue keeps a large lead under both metrics.
- **No seeds, one number per cell**, and two tables reporting the same
  7B RL runs disagree on 7 of 8 cells.

For this concept (our reading): the study speaks less to "graph vs
agentic search" than to a third write-time commitment the Definition
does not name, **which documents enter the store**. A store scoped to
the task's sources may be doing the work credited to its shape. It has
no table arm and studies no entity resolution, so the open question
stays open. It does say what the missing control is: the same
documents, the same embedder and the same token budget, varied only in
structure. Until a source runs that, treat "graphs win multi-hop" as
"a scoped, LLM-indexed store beat open-Wikipedia dense retrieval on
multi-hop".

## A 2025 survey of LLM KG construction cites no designed-vs-induced comparison and treats identity only as fusion after extraction (2026-12-05)

[[literature/papers/bian2025llmempowered]] (single author, 50 references,
no quantitative content) maps the field as ontology → extraction →
fusion. Read against this concept:

- **Schema.** It splits *extraction* into schema-based (static, or dynamic
  and adaptive) and schema-free (structured generative, or open IE). It
  presents "static schemas to dynamic induction" as the field's direction
  but cites no study comparing the two on one extractor. So the first open
  question is unanswered in the survey literature too, not only in this
  hub. The nearest near-miss it names is EDC (Zhang & Soh, EMNLP 2024,
  arXiv 2404.03868). EDC runs one GPT-3.5 pipeline with a given target
  schema and without one, on the same three datasets. But the two modes
  are scored differently: token F1 against gold triples for the given
  schema, human precision and relation count for self-canonicalization.
  Rescoring EDC's self-canonicalized output against the gold triples
  would be a cheap matched comparison (our inference).
- **Identity.** Entity alignment appears only as instance-level *fusion*
  after extraction (KGGen, LLM-Align, EntGPT, ComEM). The survey never
  raises when to resolve, identity across documents, or evaluation
  against gold clusters. Our reading: the field's own map does not yet
  treat identity as a write-time decision. That is consistent with
  [[literature/papers/yu2026ground]] and [[literature/papers/mo2025kggen]].
- **Caution.** It describes [[literature/papers/bai2025autoschemakg]] as
  clustering-based, iterative and schema-guided. The full read found
  none of these. Check a survey's description of a system against the
  primary source before citing it.

## A document-pipeline optimizer inserts resolve before every group-by on LLM-made keys, but its one measured case merged event *types* (233 → 83), not entities, and no merge was scored (2026-12-05)

[[literature/papers/shankar2024docetl]] (DocETL, PVLDB 2025, Berkeley and
Columbia, open source) makes identity an operator in a declarative
pipeline. `resolve` has a pairwise comparison prompt and a resolution
prompt that writes a canonical value. Directive 9 rewrites
Reduce_K ⇒ Resolve_k → Reduce_K for any group-by key "derived from
LLM-powered operations", and the optimizer inserts it without being asked.
Three things are new for this concept:

- **Timing is set by the first consumer of identity, not by extraction.**
  Resolve runs after the map that extracts mentions and before the reduce
  that groups on them. In this concept's terms that is post-extraction,
  like [[literature/papers/mo2025kggen]], but pre-write for the
  aggregated store. The useful rule (our inference) is to resolve a key
  before the first operation that groups, joins or counts on it. Without
  that step the Black Vault baseline had 233 event types (164 in the
  table), mostly singletons, and aggregation was impossible.
- **The same operator handles identity and induced-vocabulary
  consolidation, and only the latter was measured.** The Black Vault
  merge (233 → 83) consolidates LLM-emitted *event-type labels*. It is
  closer to KGGen's predicate merging than to entity resolution. On
  police records, the one task where entity identity mattered (227
  documents, "Officer Smith" vs "J. Smith"), the paper gives no merge
  count and no merge accuracy. The synthesized resolve went into *every*
  arm, including the baseline, and the production team's own resolver
  (domain clustering plus human annotation) was not compared.
- **The resolver can see context, but its checks are circular.** The
  comparison prompt may include each record's source text, which KGGen's
  name-only prompt cannot. But comparison is pairwise yes/no, the shape
  [[literature/papers/wang2024match]] found weaker than selecting one of
  several candidates. The blocking threshold is set to keep 95% recall of
  the pairs *the comparison prompt itself* calls duplicates, so a
  systematic comparison error passes calibration. Values are replaced in
  place by default, so the pre-merge string is not kept unless the user
  adds a new key. Nothing like an alias map or merge log is described.

For the guidance above: DocETL confirms "resolve before you write" as a
default worth automating, and it is the most-deployed instance here.
It leaves "score merges against gold clusters" and "record each merge so
it can be reversed" unmet, like KGGen. The cheap test is DocETL's resolve
on one of wang2024match's gold-clustered sets, pairwise against select.
The ingested sources still have no controlled test of pre- vs post-write
resolution.

## With the corpus, embedder and model held fixed, relations written into each entity's document beat traversal of the same edges, and a graph tool made an agent worse, all within 9 of 109 questions (2026-12-05)

[[literature/papers/chen2026is]] (AWS/Cisco, ACL 2026 GEM workshop, no
code) runs nine RAG set-ups over one knowledge base, STaRK-Prime: about
129K biomedical entity documents plus the 8.1M PrimeKG edges. It uses
Claude 3.7 Sonnet, one embedder and 20 documents per call throughout. It
scores the entity IDs the LLM returns. The test set is n = 109 by our
arithmetic (the paper does not state it), with one run per cell. Unlike
[[literature/papers/fan2026do]], every arm searches the **same**
documents and, where relations are used, the same edges. That makes it
the closest the hub has to the control fan2026do lacked, on a different
task.

Hit@1, out of 109:
- Documents only: 67.
- **Each document with its 1-hop neighbours appended, grouped by
  relation, before indexing: 76.**
- Vector search plus 2-hop traversal of the curated KG, as triplets:
  67–71 (69–72 with a compact grouped format).
- KG only: 15.
- A KG extracted from the documents by Bedrock's managed GraphRAG: 61.
- Agent with one retriever: 75. The same agent with a KG tool added: 66.

What it adds here (our reading):

- **Relational information and graph-shaped retrieval are separate
  variables.** Putting the edges into the indexed text was the largest
  gain in the table. It changed what was retrieved as well as what was
  read: retrieval-only Hit@1 rose from 48 to 61. Traversing the same
  edges at read time added 0–4 questions over documents alone, and a
  graph tool cost the agent 9. So *where* the relations are stored is
  itself a write-time commitment, alongside schema and identity, and
  "graph vs no graph" comparisons should say which one they vary.
- **The extracted-graph arm lost to no graph** (61 vs 67) on the same
  documents. It is the arm closest to fan2026do's LLM-built graphs.
  This fits the reading above that fan2026do's 20–30 point multi-hop
  lead came largely from corpus scope, not structure. It is
  corroboration, not a test. The task is entity retrieval scored on ID
  sets, not multi-hop QA. The extractor is an undocumented managed
  service. No difference here reaches p < 0.05 (S2 vs S5 unpaired
  p ≈ 0.47; agent with vs without the KG tool p ≈ 0.26; our
  computation), and variants were picked on the test set.
- **No table arm, and no resolution arm.** Identity is given by the
  benchmark's IDs. The failure analysis names "set intersection across
  structured attributes" as something neither vector search nor graph
  augmentation handles. That is the case a typed or Cypher-filter arm
  would test.

For the open question on graph vs tables vs agentic search: there are
now three sources. This one is matched on corpus and small. fan2026do
is large and unmatched. [[literature/papers/amin2026beyond]] has n = 20.
None compares structures over the same documents at a sample size that
separates a few points from noise.

## With the schema designed and handed over, LLM table extraction still reached only about 0.5 F1 on long or specialist documents, and joins on extracted keys scored about 0.18 (2026-12-05)

[[literature/papers/deng2025unstructured]] (UDA-Bench, published as
Bench-U in PVLDB 2026, artifacts released) is the designed-schema arm
on its own. Domain PhD students fixed 147 attributes over five
document collections up front, and graduate students hand-filled the
tables as gold. Seven document-to-table systems were then given those
attribute names and scored by output-tuple F1 against the gold
(GPT-4.1-mini, single runs; v1 numbers read from bar charts).

- **A designed schema does not rescue extraction.** On extract-only
  queries, the six LLM-reading systems average about 0.83–0.86 F1 on
  short, regular collections (WikiArt, NBA). They average 0.62 on
  Legal, 0.49 on Finance (131k-token reports) and 0.47 on Healthcare
  (our arithmetic). Filter queries lose another 0.12–0.23. System
  choice spreads scores by at most 0.14 per dataset, against about 0.4
  across datasets. So the commitment this concept describes is
  necessary, not sufficient: what the store can answer is capped by
  per-cell extraction accuracy on the hard documents. That supports
  keeping the raw source for re-extraction.
- **Cross-document identity is the weakest operation, and it is not
  scored as such.** A join on extracted name keys (Disease.name =
  Drug.disease) scores about 0.18 F1 on Healthcare, against about 0.51
  for plain extraction there (five queries). The benchmark has gold for
  the joined result but none for which mentions are the same entity. So
  a failed join cannot be traced to resolution or to extraction. The
  published version also uses an LLM judge to accept lexical variants
  ("Lakers" = "Los Angeles Lakers") at scoring time. That resolves
  identity for the system after the fact and hides the failure an
  agent's own store would suffer (our inference).
- **What "score against gold" should look like (our synthesis from its
  design and gaps).**
  - Fix the schema and fill gold for a sample by hand.
  - Measure annotator agreement first. The published version's
    agreement is 0.88 in finance and healthcare, which caps what any
    score there means.
  - State the match rule per type: exact for categorical values,
    bounded relative error for numbers, a recorded judge for strings.
  - Report per attribute. This benchmark reports per dataset only.
  - Keep identity gold separate from field gold. This extends "score
    merges against gold clusters" from the graph case to tables.

Limits: it tests extraction given a designed schema, never schema
choice or induction, so the designed-vs-induced question above stays
open. Seven of its authors built QUEST, inside which every ablation
runs. The gold was produced with LLM assistance throughout. v1 reports
10,000 annotation hours, while the authors' peer-reviewed version
reports 4,110 for nearly the same documents.

## A designed schema whose values are extracted only at query time beat chunk RAG on templated PDFs, but every arm queried the same tables, so the gain is segmentation, not tables, and identity was never resolved (2026-12-05)

[[literature/papers/lin2024towards]] (ZenDB, ICDE 2025, Berkeley and
Columbia, no code) splits the two commitments differently from every
other source here:
- **Schema: designed, but filled lazily.** An administrator declares
  tables and attributes in SQL, each with a natural-language description.
  At write time the system commits to only two things:
  - a section tree recovered from header formatting (font, size,
    numbering);
  - which tree node holds each table and which node is each tuple.
  An LLM labels one document per layout template, and rules copy that
  labelling to the rest. Attribute values stay NULL until a query reads
  them. So a new attribute costs no re-extraction pass. That is a third
  option alongside designed-and-eager and induced.
- **Identity: none.** Joins are only allowed within one document, and a
  tuple is a tree node. The paper's motivating query counts construction
  projects "across meetings" over 41 agendas from one city. A project
  that recurs across meetings would be counted once per meeting. Nothing
  in the design merges it (our inference; recurrence is not measured).

The headline is "up to 61% precision / 80% recall over RAG". It does not
bear on the tables-vs-chunks question under Open questions:
- **Tables were held constant.** All five arms answer the same SQL
  through per-predicate GPT-4-32k calls. Only the context changes: the
  whole document, 128-token chunks, a LlamaIndex summary tree, or a
  section node.
- **The figures are absolute points, on one single-template set, each
  against the weaker RAG arm.** Civic precision is 0.73 against RAG_seq's
  0.12, and recall 0.84 against RAG_tree's 0.04. Against the stronger RAG
  arm, the precision / recall margins are +21 / +15 on the six-template
  paper set, +53 / +71 on Civic and +37 / +36 on Notice.
- **The RAG budget was tiny.** At most 5% of the document was retrieved,
  which is about one 128-token chunk per Civic document. Civic documents
  have 40+ tuples each. ZenDB spent 1.8× RAG_seq's tokens.
- **Whole-document GPT-4 tied ZenDB** except on Civic (+28 / +39 points
  there), at 10–29× the tokens.

What it does support: segment on the source's own section boundaries,
and fix tuple boundaries at write time. A summary tree over fixed chunks
did no better than flat chunks.

Designed against induced is still unmatched. The paper cites Evaporate,
which infers its schema, but does not run it. The template dependence is
also untested: no arm uses non-templated documents. A collection of
papers from many venues should expect the six-template set's numbers
(precision 0.72, recall 0.53), not Civic's.

## A per-document schema discovered up front and then frozen ties the strongest stateless pipeline within 1–4 questions, but the "tables" arm in that comparison is a RAG strategy selector, so graph vs tables vs navigable index is still untested (2026-12-05)

[[literature/papers/pham2026rethinking]] (Periplus, CIDR '27, University
of Michigan, code released) adds a third shape to the graph-or-tables
question: a **navigable plain-text page tree** per document. It makes
both commitments, in this order:

- **Schema: induced, then frozen before extraction.** One LLM call per
  ~30K-char chunk proposes categories and field templates; proposals are
  merged by exact dedup and the schema is fixed ("categories remain
  fixed while subjects accumulate"). This is the opposite order to
  [[literature/papers/bai2025autoschemakg]], which labels an
  already-extracted graph. Content that fits no category has no page and
  no evidence span; the authors call it a limitation. That is the
  [[literature/papers/garimella2026context]] loss (the schema drops what
  a later question needs) in a third system.
- **Identity: co-presence, not a resolver.** A second extraction pass
  re-reads every chunk with the whole merged record in context, so a
  passage can attach to a subject another chunk introduced. Merging is
  exact-string dedup and first-value-wins; near-duplicates are left
  open. Nothing is counted or scored, and it works only while the record
  fits the window. For the single documents tested it does; for a
  collection it would not.
- **One structural ablation.** Building the hierarchy top-down from the
  LLM schema scored 55.5% against 47.1% for recursive embedding
  clustering of leaf passages ("local similarity clusters nearby facts
  but scatters the context that jointly answers a single question").
  The dataset and n are not stated. It is induced-by-reading against
  induced-by-similarity, not designed against induced.

**The comparison.** GPT-5 builds and answers for every arm, on the same
documents (30 screenplays / 885 Qs; 10 contracts / 410 Qs). Periplus
scores 59.7 / 57.9 against DocETL (stateless, re-reads per question)
59.8 / 58.8, full-document reading 56.0 / 57.3, GraphRAG 44.9 / 57.2 and
"Doctopus" 54.3 / 55.4, at 70% / 72% fewer input tokens than DocETL.
This is the same-documents control [[literature/papers/fan2026do]]
lacked. Three qualifications:

- **No table arm actually ran (our reading of the released code).** The
  Doctopus runner treats each question as a "cell" and picks, per
  question under a token budget, between an extractive sentence and RAG
  over 1–10 chunks. No attribute table is extracted. It is also scored
  on a ~60% test split, with its operating point chosen on that split.
- **Ties.** Single run, no intervals. The gaps to DocETL are about 1 and
  4 questions; on contracts Periplus, Naive and GraphRAG are within
  about 3 questions. Unpaired 95% half-widths are ±3.2 / ±4.8 points
  (our arithmetic).
- **The graph lost on narratives and tied on contracts.** GraphRAG is
  15 points behind on screenplays and 0.7 behind on contracts, at 3.5×
  Periplus's build cost on contracts. The authors read this as question
  locality: contract questions are "local and templated".

For the open question on graph vs tables vs agentic search: add
"navigable index" as a candidate third structure, and record that the
first source to test it had no working table arm and is per-document
only. The controlled experiment is unchanged: same documents, same
model, a real extracted-table arm, and a corpus rather than one
document, so that cross-document identity is in play.

## A fixed schema with mandatory fields pulled defaults, model-known constants and user-typed values into a 37-column table, filed under source tiers (2026-12-05)

[[literature/papers/rameshbabu2026from]] (JHU, preprint, prompt and
ground truth released as arXiv ancillary files) is a designed-schema
extractor at its simplest. One chat prompt gives Gemini 3 Pro 37 fixed
columns per shock experiment, eleven physics formulas, and a source
priority: text/table, then derived, then figure. On 30 materials papers
it reports 94.93 / 92.04 / 83.49% accuracy by tier against a hand-built
ground truth.

Two points for this concept come from the released artifacts, not the
paper:

- **Mandatory fields push the extractor to write values the source does
  not hold.** The prompt says "Compulsory Extraction … Don't leave it
  empty", and it says to use the "standard value" for density and melting
  point and room temperature for initial temperature when the paper is
  silent. The evidence log shows assumed room temperatures in at least
  18 of 30 papers, standard melting points in at least 7, and
  literature sound speeds in one. Two papers also got values typed in by
  the user during the chat. Most of these are labelled as direct or
  calculated. The ground truth carries the same kinds of defaults, so
  they score as correct. In [[literature/papers/garimella2026context]]
  the schema cost was relations the extractor *dropped*. Here it is
  values it *added*. Both happen at the moment of the schema commitment
  (our inference).
- **Provenance has a grain, and this pipeline's is the column.** The
  evidence log has one row per column per paper (1,102 rows ≈ 30 × 37),
  so every shot in a paper inherits one source label per field. The
  paper says each entry is tagged. Compare
  [[literature/papers/cao2026agentsk1]], which stores ⟨doc, section/page,
  span⟩ per field value.

Implementation guidance this adds:
- A designed schema should **allow an explicit "absent" and an explicit
  "default / external" state per field**, separate from extracted values.
  Do not make fields compulsory.
- Record provenance at the grain of the stored value. Column-level
  provenance cannot say which record a wrong value came from.

Weight: one domain, one scored model, single runs, prompt tuned on the
same 30 papers, and an overall accuracy (94.69%) that the paper's own
tier counts cannot produce. It does not bear on designed vs induced
schemas, since only a designed schema is run.

## EDC runs designed and induced schemas on the same data with one extractor but never scores them comparably; with a designed schema, giving it to the extractor beat aligning afterwards by about 4 F1 (2026-12-05)

[[literature/papers/zhang2024extract]] (EDC, EMNLP 2024, NUS, code
released) is the lead that [[literature/papers/bian2025llmempowered]]
and [[literature/papers/meher2025inside]] point to. Read in full, it
does not answer the first open question above.

- **The setup is matched, the scoring is not.** Target Alignment and
  Self Canonicalization share the same GPT-3.5 open-IE prompt, the same
  definition and canonicalization prompts, and the same samples of
  WebNLG, REBEL and Wiki-NRE. In the released code the only difference
  is one flag. Target Alignment is scored by token F1 against gold
  triples. Self Canonicalization is scored by two annotators on
  precision only (number of triples unstated), plus an automatic
  relation count and an embedding redundancy score. Recall is never
  measured for it. The authors call token scoring "unsuitable" for the
  induced mode. A matched rerun needs one judge for both modes, or a
  mapping from induced to gold relations, and the outputs are not
  released. So "rescore the induced output" is not as cheap as it
  sounded.
- **What can be lined up.**
  - The designed schema is the set of relations in each test sample's
    gold triples (159 / 200 / 45), an oracle-sized schema rather than a
    schema written ahead of time.
  - The induced schema came out larger on every dataset: 200 / 225 / 106
    relations.
  - Canonicalizing the open graph (529 / 667 / 204 relations) cost 1.1–3.6
    points of human-judged precision.
  - The induced mode's few-shot examples use the dataset's own relation
    names, so it is primed with the designed vocabulary. This is the
    same small designed core found in
    [[literature/papers/abolhasani2026traceable]] and
    [[literature/papers/bai2025autoschemakg]] (our observation).
- **Timing within the designed mode.** Plain EDC applies the schema only
  after extraction. Refinement retrieves the relevant schema relations
  into the extraction prompt. With GPT-3.5 this raised Partial F1 by
  4.8 / 5.3 / 4.6 points. With the retrieved relations removed, the gain
  was only 0.6 / 1.1 / 0.6. On tiny schemas (4 and 7 relations), post-hoc
  alignment roughly tied prompting with the full schema. Target
  Alignment also *drops* every triple with no matching relation, the
  same kind of loss as in [[literature/papers/garimella2026context]],
  and the paper never counts it. Our reading: a designed schema should
  reach the extractor, not only a later alignment pass, and any
  alignment pass should log what it rejects.
- **Identity.** EDC canonicalizes relations only. Entity de-duplication
  is future work. One appendix probe of post-hoc entity dedup (CESI)
  moved REBEL F1 by 0.004. That is too small and too indirect to bear on
  the retire condition.

The first open question now reads: three induced systems (AutoSchemaKG,
TRACE-KG, EDC), still no matched designed arm. EDC's repo is the
cheapest place to build one.

## Merging documents into topic pages did not raise recall on multi-document questions, and neither did putting each question's documents in one file (2026-12-28)

On 62 multi-hop questions, recall was 0.827 on raw documents, 0.833 with each
question's documents stapled together and 0.798 on an LLM-compiled wiki
([[literature/papers/switzer2026rag]]). So for an agent that can search,
co-location was not what limited recall. The wiki used about half the tokens.
Links were not isolated, and there was one build per corpus. Credibility 3.
