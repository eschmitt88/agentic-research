---
kind: paper
title: "Beyond Similarity Search: Knowledge Graph Metadata Enrichment for Enterprise Retrieval-Augmented Generation"
authors: ["Fakabbir Amin"]
institutions: ["not stated (single author; title page gives only a personal gmail address)"]
year: 2026
venue: "arXiv 2610.37728 (cs.IR), v1 2026-10-27, preprint (title page dated September 2026; 19 pages incl. appendices A–B)"
peer_reviewed: false
url: "https://arxiv.org/abs/2610.37728"
code_url: "https://github.com/fakabbir/SEC-EDGAR-filings-dataset"    # cited as ref [36], the author's filings dataset; the retrieval arms, harness, question set and 180 stored answers are said to be "retained" (§9.3), not linked. Not checked.
citations: null
source: "raw/papers/amin2026beyond.pdf"
added: "2026-12-04"
relevance: 3
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/write-time-structure-commitment]]"
  - "[[concepts/citation-anchoring]]"
  - "[[concepts/llm-wiki-pattern]]"
tags: ["graphrag", "knowledge-graph", "text-to-sql", "vector-rag", "entity-resolution", "identity-resolution", "stable-identifier", "per-edge-provenance", "identify-then-expand", "fan-out-limit-trap", "metadata-filter", "deterministic-scoring", "confident-falsehood", "schema-documentation-sensitivity", "single-model", "small-n"]
---

# Beyond Similarity Search: Knowledge Graph Metadata Enrichment for Enterprise Retrieval-Augmented Generation

## TL;DR

A single-author systems study comparing three retrieval arms over one
public corpus of regulatory filings (12 monthly feeds, 2025-09 to 2026-08:
167,050 filings, 10,511 filers). The same data is loaded twice: a
PostgreSQL store (with 508,714 embedded risk-factor chunks) and a Neo4j
**projection** of it, 430,257 nodes and 561,144 edges, each edge carrying
the accession number of the filing that asserts it (§3.3, Table 1). The
arms are text-to-SQL over the full typed schema, dense-vector RAG (MiniLM,
HNSW cosine, k = 8), and a two-stage GraphRAG. In GraphRAG the model
writes only a stage-1 Cypher query that *identifies* entities and must
return company identifiers. Stage 2 is a fixed, system-authored expansion
per identifier, and passage text is then fetched by primary key (§4.3).
There are 20 questions in 4 shape categories of 5, each asked 3 times, so
180 attempts, one model (deepseek-v4-flash, T = 0).

Questions solved on all three attempts: GraphRAG 16/20, text-to-SQL 10/20,
vector RAG 3/20. Attempts passed: 50, 36 and 9 of 60 (Table 3). The paper
calls the aggregate "the least useful number" and states a rule by
question shape instead (§10):

- GROUP BY over typed columns → SQL.
- Resolving who an entity is, or joining facts that separate documents
  assert → structural retrieval.
- Auditable provenance → graph, "categorical rather than marginal".

The safety result: all 6 confident falsehoods in 180 attempts were
text-to-SQL conflating different people who share a surname. GraphRAG
made none.

## Claims

- If the facts a question needs are never co-located in one passage, no
  passage ranking can return them. Measured here: the hardest subject's
  surname appears in 0 of 5,210 risk-factor sections, and 1 of 151
  subsidiary names appears in its own parent's risk-factor section (§1,
  Fig. 1). "The ceiling is a property of the corpus, not of the
  retriever."
- "Belongs to company X" is not something an embedding encodes, so
  similarity search cannot filter by entity at scale (§1, §7.1).
- Splitting identification (LLM-written) from expansion (system-written)
  makes the fan-out LIMIT failure "structurally impossible". In that
  failure, one entity's hundreds of child rows use up the row budget and
  the model then says the other entities have none (§4.3, "the design's
  central claim").
- Resolving identity to a stable identifier before any text is read
  prevents surname conflation "structurally rather than
  probabilistically" (§1, §7.4, §10).
- Capability and safety can move in opposite directions. Describing the
  baseline's schema more fully turned its honest refusals into confident
  falsehoods (§7.2).
- "We claim no advantage beyond this corpus, this model and this question
  set" (abstract, §10).

## Methods

- **Corpus (§3, Tables 1–2).** Three containers. Item 1A risk-factor
  prose (mean 116,779 chars) is the only text embedded: 1,400-char chunks
  with 200 overlap, though the encoder's window is 256 word-pieces. EX-21
  subsidiary lists give 212,124 rows. Insider-ownership filings give
  150,917 rows and carry each insider's own CIK, "the container that
  makes identity resolvable". Ingestion takes about 252 min, 82% of it
  fetch and embedding (Fig. 3). Infrastructure costs about $165/month
  (Table 8).
- **Graph schema (§3.3, App. B.3).** Five labels (Filing, Subsidiary,
  Person, Company, AuditFirm) and seven edge types. Person and Company
  nodes are keyed by CIK, taken from the source filings. The builder's
  own entity-resolution layer, `:RESOLVES_TO` (subsidiary → filing
  company), is done **by name matching** because EX-21 carries no CIK. It
  has 246 edges over 200,869 subsidiary nodes, a coverage of 0.12%. The
  paper calls it "thin" and "our weakest layer" (§3.3, §8).
- **Arms (§4, Fig. 4).**
  - **Text-to-SQL:** full static schema in the prompt; 2 LLM calls.
  - **Vector RAG:** top-8 chunks packed to 9,000 chars; 1 call; no
    repair.
  - **GraphRAG:** stage-1 Cypher (LIMIT ≤ 25, one row per entity, must
    return `companyCik`). A deterministic `EXPAND_CQL` then fetches up to
    12 subsidiary names, every risk-factor accession, up to 6 insiders
    and any reverse `:RESOLVES_TO` link. Finally ±450-char regex windows
    (at most 3 per filing) are cut from text fetched by key.
  - **Shared by both query arms (§4.4):** LIMIT raised to 2,000, then
    balanced to ≤ 6 rows per entity and ≤ 48 rows in total; one repair on
    an exception or zero rows. GraphRAG also repairs when stage 1 returns
    no CIK column.
- **Questions (§5.1, App. A).**
  - T1: single-document semantic. Expected winner vector RAG or
    GraphRAG.
  - T2: structured aggregation. Expected winner text-to-SQL.
  - T3: multi-hop (person → companies → subsidiaries + cyber risks).
    Expected winner GraphRAG.
  - T4: cross-document entity resolution ("is subsidiary X also a filer,
    and which parent lists it"). Expected winner GraphRAG.
  - T3 subjects were chosen so that the surname appears in 0 risk-factor
    sections and is shared by ≥ 2 distinct filer CIKs. One subject with a
    unique surname was kept as a control (§5.2).
- **Scoring (§5.3).** A deterministic function of the answer text, with
  "no LLM judge" (§2, §5.3, Fig. 4, §10). A pass needs entity recall =
  1.0, ≥ 1 required keyword, no forbidden entity, and ≥ 1 correct
  accession where ground-truth citations exist. The forbidden entities
  are "the specific wrong companies that a name-based rather than
  identifier-based resolution would return". A falsehood is a non-pass,
  non-refusal answer that names a forbidden entity or cites an invalid
  accession. Refusals are detected by a phrase regex.
- **Repeats (§5.4).** Three independent attempts per question and arm,
  all scored, with no best-of-three. A question counts as "solved" only
  if all three attempts pass.

## Results

- **Per category (Table 4), Q solved of 5 / A passed of 15.**

  | | Text-to-SQL | Vector RAG | GraphRAG |
  |---|---|---|---|
  | T1 single-doc | 1 / 7 | 1 / 3 | 5 / 15 |
  | T2 aggregation | 5 / 15 | 0 / 0 | 2 / 6 |
  | T3 multi-hop | 0 / 0 | 0 / 0 | 4 / 14 |
  | T4 entity resolution | 4 / 14 | 2 / 6 | 5 / 15 |

- **Outcome mix (Table 3).**
  - **Text-to-SQL:** 36 pass, 6 falsehood, 10 uncited, 8 refused.
  - **Vector RAG:** 9 pass, 0 falsehood, 12 uncited, 39 refused.
  - **GraphRAG:** 50 pass, 0 falsehood, 0 uncited, 1 refused (the
    remaining 9 are "other fail", our arithmetic).
  - GraphRAG was never uncited because "the traversal returns accession
    numbers before any text is read" (§6.2).
- **Cost (Table 3, §6.3).**
  - Total tokens: 144,068 (SQL), 118,185 (vector), 520,929 (graph).
  - Tokens per passing attempt: 4,001, 13,131 and 10,418.
  - LLM calls: 125, 60 and 139.
  - Mean latency: 10.0 s, 1.3 s and 4.6 s. The worst single text-to-SQL
    attempt took 274.5 s, from three-table joins that did not narrow
    first. The 45 s statement timeout was disabled for the benchmark.
  - Repairs used (Table 5): GraphRAG 19/60 (T2 9/15, T4 9/15),
    text-to-SQL 5/60.
- **T1, vector RAG lost its own category (§7.1).** Asked about one
  company's supply-chain risks, it got top-8 chunks from five *other*
  companies, all genuinely about supply chains. Its 12 non-passing
  attempts named the right company and risks but cited nothing. The
  question passed on one month of filings and failed when the corpus
  grew. The paper limits its claim: chunks larger than the encoder
  window and a fixed k = 8 mean it "cannot fully separate 'embeddings
  cannot filter by entity' from 'this retriever configuration cannot'".
  A CIK metadata filter "would very likely fix T1", and the paper counts
  that filter as structural retrieval "arriving by another route".
- **T2, GraphRAG lost aggregation (§7.3).** For the most common
  jurisdiction it grouped by company instead of by jurisdiction. It named
  the right jurisdiction with one company's count (2,415 instead of the
  corpus-wide 62,504) and attached 190 accession numbers to a question
  that needs none. "Right entity, wrong aggregate." It spent 12.2× SQL's
  tokens (§6.3; §7.3 says 24×).
- **T3, the six falsehoods (§7.4, Table 6).**
  - All six came from text-to-SQL, on four of five multi-hop questions
    (T3-1 to T3-4).
  - Every one is the same error: the generated SQL matched on name. On
    the featured question (T3-2) it credited the subject with companies
    that belong to two *other* filers who share the surname. On another
    (T3-3) it listed ten companies.
  - "The SQL was not malformed and the model was fluent and confident."
  - GraphRAG passed 14/15 on T3 because "the other [namesakes] never
    entered its result set". Its single non-pass is an "other failure"
    on T3-5.
  - Four of five T3 questions mixed falsehood and non-falsehood
    attempts, so a single draw per question "is close to a coin toss"
    over whether the failure is seen at all (§7.4).
- **Capability vs safety (§7.2, §9.2).**
  - During calibration the authors found that both stores keep a
    normalized name column (lowercased, corporate suffixes stripped) and
    that neither schema description said so.
  - Adding one sentence to every arm's schema prose "moved three of the
    four categories".
  - With that sentence added, text-to-SQL "stopped refusing multi-hop
    questions and started answering them". Its falsehoods "rose
    accordingly" to the 6 reported. The count before the change is not
    given.
  - An earlier, mirror-image asymmetry (a name convention documented
    only to the graph arm) had already been fixed.
- **T4 (§6.1).** GraphRAG 15/15 and text-to-SQL 14/15, with the graph
  "narrow[ly]" ahead even though `:RESOLVES_TO` covers 0.12%. A
  ground-truth entry that accepted one parent, where three filers list
  the subsidiary, was corrected by re-scoring the stored answers (§9.2).
- **Cross-model probe (§7.5, Table 7).** One question, one attempt per
  model, GraphRAG pipeline unchanged. The benchmarked model passes.
  Claude Haiku 4.5 fails because its stage-1 Cypher returned only one of
  three companies. Amazon Nova 2 Lite refuses. The paper reads this only
  as "a single-model benchmark bounds what can be claimed".

## Critique / open questions

- **The paper credits identifier-keyed identity for the falsehood
  result, but its evidence does not separate that from graph shape or
  query behaviour.**
  - What it says (§7.4, §10): GraphRAG made no falsehoods "not because it
    is a better writer of queries … but because identity is resolved on
    an identifier before any text is read".
  - Both stores hold the same identifier. The SQL `reporting_owner` table
    has `owner_cik` and the same surname-first name string as the graph's
    `:Person {cik, name}` (App. B.1, B.3). The SQL arm *could* have keyed
    on CIK and did not.
  - Stage 1 of GraphRAG is LLM-written, and the graph prompt's own
    example matches a surname substring (`toLower(p.name) CONTAINS
    'polk'`). The SQL prompt's example does the same (`ILIKE '%polk%'`).
    Nothing in the shown pipeline *forces* person-level disambiguation.
    The deterministic expansion runs per **company** CIK, and the repair
    trigger checks only for a company-CIK column.
  - The T3 stage-1 queries are not shown.
  - Our inference: what the evidence supports is "an identify-first
    protocol whose output is identifiers, plus this model's choice of
    predicate". It does not show "graph storage beats tables". The test
    that would separate them is missing: text-to-SQL with the same
    identify-then-expand contract.
  - The candidates summary reads the failure analysis as "identity
    resolution, not graph shape, decided it". The paper does name
    identity, but it presents that as a property of the graph design and
    never contrasts the two.
- **Write-time identity here is mostly inherited, not built.** The CIKs
  that separate namesakes come from the source filings. The one identity
  link the builder had to make itself (`:RESOLVES_TO`, by name match)
  covers 0.12%. §8 says corpora without an authoritative identifier
  "would require the entity-resolution step this paper largely assumes"
  and that "nothing here should be read as generalizing to such
  corpora". For [[concepts/write-time-structure-commitment]] this is
  evidence for *using* an identifier at query time once one exists. It
  is not evidence about resolving identity at write time (our reading).
- **Schema design is fixed up front by hand and never compared with an
  induced schema.** The graph is projected deterministically from typed
  source fields, with no LLM extraction (§2). It says nothing about
  schema induction.
- **Evaluation is weak; size claims accordingly.**
  - 20 questions (5 per category), 3 attempts each, one corpus, one
    model, single author.
  - The questions were written by the graph's author. §8 calls this "the
    most serious threat" and says category results are "directional, not
    conclusive".
  - The only result the author would defend as strong is T3.
- **Scoring is not LLM-as-judge.** The abstract's phrase "scored
  programmatically by an LLM as judge" contradicts §2, §5.3, Fig. 4 and
  §10, which all say there is no LLM judge. The body is consistent:
  scoring is a deterministic regex and entity-list function.
  Deterministic scoring with forbidden-entity lists is reproducible, but
  it "reward[s] only the answers we anticipated" (§2).
- **The paper's own text contradicts it in several places (our
  reading).** These look like leftovers from earlier runs, which matters
  because the paper says one schema sentence moved three categories.
  - Table 4's caption, Fig. 7's caption and §3.3 say GraphRAG *lost* T4.
    Table 4 and §6.1 give it 15/15 against 14/15.
  - §2 says text-to-SQL "beats our graph implementation in a second"
    category. No category in Table 4 shows that.
  - §8 says two categories were pre-registered as graph losses "and it
    did lose both". §5.1 pre-registers only T2, and GraphRAG won T1
    15/15.
  - §8 gives T3 as 15/15 against 0/15. Table 4 and §7.4 give 14/15.
  - Repairs: Table 5 gives 19/60 against 5/60 (and the abstract says
    19 vs 5). §8 gives 34/60 against 7. Captions say GraphRAG needed a
    repair on "every" T4 attempt, but Table 5 shows 9/15.
  - T2 token multiple: 12.2× (§6.3, §10) against 24× (§7.3).
  - Fig. 5's caption has 45 vector refusals and 16 SQL uncited. Table 3
    has 39 and 10.
  - Cells with inconsistent labels: 9 (§5.4) against 10 (Table 6
    caption).
  - App. B.1's "verbatim" SQL schema prompt describes the data as
    "PostgreSQL 16 … xbrlrss-2022-01 (Jan 2022)". The study used
    PostgreSQL 17 and 2025–26 feeds (§3.1, §9.1).
- **Fairness asymmetries, both disclosed.** The zero-row repair trigger
  favours the graph: an over-broad SQL join never trips it (§5.5, §8).
  Implementation effort went mostly to the graph (§7.5). In the other
  direction, the SQL prompt's surname-substring example plausibly
  *invites* the T3 error (our inference).
- **Against the candidates summary.**
  - Correct: 16/10/3, the GraphRAG loss on aggregation, all six
    falsehoods being text-to-SQL surname conflation, and "nothing beyond
    this corpus".
  - Wrong: "No code found". The PDF cites the author's dataset repository
    [36], though not the harness code.
  - Overstated: "identity resolution, not graph shape" (see the first
    bullet).
  - Missing: vector RAG lost T1, the category it was expected to win, and
    GraphRAG cost about 3.6× text-to-SQL's tokens (our arithmetic,
    520,929 / 144,068).

## Trust signals

- **Credibility:** 2 — a single author with no stated affiliation,
  unreviewed, harness code not linked (dataset repository only).
  - For:
    - All 180 attempts are shown unaggregated (Table 6).
    - Scoring is deterministic, with a forbidden-entity list aimed at the
      failure under study.
    - Two arms are expected losers by design, and the threats are
      stated plainly (§8).
    - Harness defects found and fixed are listed openly (§9.2).
    - Answers are stored and were re-scored without re-running.
  - Against:
    - n = 20, one model, one corpus, questions written by the graph's
      author.
    - At least eight internal numeric or claim contradictions between
      captions, prose and tables.
    - The appendix prompt describes a different data slice and database
      version.
    - Not 1: authorship is real and the method is fully specified, with
      prompts and the expansion query reproduced.

## Follow-up

- **Relevance:** 3 — the only three-way graph / typed-table / vector
  comparison found. It is useful prior art for
  [[concepts/write-time-structure-commitment]] and
  [[concepts/citation-anchoring]] (per-edge accession provenance: never
  uncited in 60 attempts), but n = 20 and the stores are projected from
  source-keyed data, so it moves no concept. Not 4: identity is
  inherited from source identifiers rather than resolved by the builder,
  and it is not an agent building its own knowledge store.
- **Takeaways for a knowledge store an agent writes (our inference).**
  - Store provenance on the relation, not the document. This is what
    made every GraphRAG claim citable.
  - Keep "which entities" (identifier-returning) separate from "expand
    them" (deterministic) so that a LIMIT cannot silently starve
    entities.
  - Treat a name-only match as a known source of confident falsehoods.
- **Cheap checks a future reader can run.**
  - Give text-to-SQL the same identify-then-expand contract (stage 1 must
    return `owner_cik`) and re-run T3. This separates protocol from graph
    shape.
  - Add a CIK metadata filter to the vector arm on T1, the paper's own
    prediction (§10).
- **Candidates** (cited, not yet in the graph):
  - Gutiérrez et al. 2024, "HippoRAG: Neurobiologically Inspired
    Long-Term Memory for Large Language Models" (NeurIPS 2024).
  - Edge et al. 2024, "From Local to Global: A Graph RAG Approach to
    Query-Focused Summarization" (arXiv 2404.16130).
  - Wu et al. 2020, "Scalable Zero-shot Entity Linking with Dense Entity
    Retrieval" (EMNLP 2020).
