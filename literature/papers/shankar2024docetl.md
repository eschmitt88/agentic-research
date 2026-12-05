---
kind: paper
title: "DocETL: Agentic Query Rewriting and Evaluation for Complex Document Processing"
authors: ["Shreya Shankar", "Tristan Chambers", "Tarak Shah", "Aditya G. Parameswaran", "Eugene Wu"]
institutions: ["UC Berkeley EECS", "Berkeley Institute for Data Science (BIDS), Police Records Access Project", "Columbia University"]
year: 2024
venue: "Proceedings of the VLDB Endowment (PVLDB) 2025, DOI 10.14778/3746405.3746426. The ingested PDF is arXiv 2410.12189v3 (cs.DB, 2025-04-01), 22 pages, and names no venue; the PVLDB record comes from Semantic Scholar's DOI and DBLP ids (journals/pvldb/ShankarCSPW25)"
peer_reviewed: true    # by the PVLDB DOI and DBLP key, not by the PDF, which carries no venue mark
url: "https://arxiv.org/abs/2410.12189"
code_url: "https://github.com/ucbepic/docetl"    # named in the PDF (footnote 2; docs at docetl.org); not checked
citations: 137    # Semantic Scholar, 2026-12-05
source: "raw/papers/shankar2024docetl.pdf"
added: "2026-12-05"
relevance: 4
credibility: 4
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/write-time-structure-commitment]]"
  - "[[concepts/programmable-evaluator-oracle]]"
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/verified-memory-writes]]"
tags: ["document-processing", "declarative-llm-pipelines", "query-rewriting", "agentic-optimizer", "llm-as-judge", "self-synthesized-validator", "plan-selection", "entity-resolution", "resolve-operator", "blocking", "gleaning", "map-reduce", "long-documents", "cuad", "biodex", "lotus", "palimpzest", "single-run"]
---

# DocETL: Agentic Query Rewriting and Evaluation for Complex Document Processing

## TL;DR

DocETL is a declarative system (YAML pipelines) of LLM operators over JSON
document collections: map, parallel map, reduce, filter, equijoin, and two
new ones, **resolve** (LLM entity resolution over a key) and **gather**
(adds neighbouring-chunk context to a chunk). An optimizer rewrites a
user's pipeline into a longer one for accuracy, not cost. A **generation
agent** applies 13 "rewrite directives" (abstract decomposition templates
such as split → gather → map → reduce, chaining or isolating projections,
gleaning, inserting resolve before a reduce) and writes the new prompts and
parameters. A **validation agent** writes its own task-specific validation
prompt from the operation's prompt and sample outputs, decides whether an
operation is already good enough, and picks among candidate plans by rating
each on a sample and then running pairwise comparisons among the top 6. No
labels are used anywhere in optimization. Four tasks are evaluated against
external ground truth, all with gpt-4o-mini as the pipeline model and,
except Biodex, as the optimizer model too.

Five results matter for this graph:

1. **The only check of the plan-selecting judge against ground truth is
   Kendall's τ = 0.642.** On 50 CUAD contracts, GPT-4o generated 10
   instantiations each of three directives (30 plans). The GPT-4o-mini
   validator's ranking of those plans correlated τ = 0.642 with their
   actual F1 ranking (Sec. 5.6). Six of the 30 (all chain plans, 6 of 10)
   omitted the document placeholder, so the pipeline LLM saw no text. The
   paper does not say which plan the judge put first or what it scored.
2. **Resolve is an explicit operator, inserted automatically before a
   reduce, and its merges are never scored.** It runs a pairwise
   comparison prompt (which may include the source text, not only the
   name) and a resolution prompt that writes a canonical value, replacing
   the key in place (Secs. 2.2.3, 3.2.2). Its only measured effect is on
   the Black Vault task, where it consolidated LLM-extracted *event types*
   from 233 (text; the table says 164) to 83. That is consolidation of an
   induced category vocabulary, not entity identity. On police records,
   where identity matters, the production team's resolver is a
   domain-specific clustering plus human annotation, and DocETL's
   synthesized resolve was never compared with it.
3. **The headline range, 21–80%, combines relative gains on different
   metrics against different baselines.** The low end is legal F1 against
   LOTUS (0.477 vs 0.393, +21.4%). The high end is Biodex RP@25 against
   the authors' own reimplementation of LOTUS (0.371 vs 0.206, +80%).
   Against LOTUS's *reported* numbers the Biodex gains are +17% (RP@5) and
   +21% (RP@10), and LOTUS reported no RP@25.
4. **Accuracy is ground-truthed four different ways, and one task has no
   gold set.** CUAD uses expert span labels with a lenient match (Jaccard >
   0.15). Game reviews use user ratings and timestamps. Biodex uses
   dataset labels the authors found to be noisy. Black Vault has no gold
   locations: "recall" is a count of distinct locations, and precision
   checks only that a location string is in the source and geocodes. The
   police case has no ground truth; a GPT-4o-mini judge scored three
   binary criteria, checked against one author on 100, 100 and 50
   outputs.
5. **Optimization is cheap in dollars against data but not against the
   pipeline.** Optimizer runs cost $0.50–$6.60 on the benchmark tasks and
   about $100 for the police sample (200+ variants, ~20 min) against a $1.35
   pipeline. The optimized legal pipeline costs $1.46 vs $0.08 unoptimized
   (18×).

## Claims

- Existing declarative LLM-data systems (LOTUS, Palimpzest, Aryn) execute
  user operations as written and optimize cost; for complex documents
  accuracy is the bottleneck, and the operation itself must be rewritten
  (Sec. 1).
- Rewrite directives, interpreted by an LLM agent, give a compact scaffold
  over an infinite plan space; "rules" would be too rigid (Sec. 3).
- A validation agent that writes task-specific criteria can evaluate plans
  "without the user having to provide or manually validate examples"
  (Sec. 1).
- Opportunistic top-down search, which decomposes only operations the
  validator finds inadequate, makes the search tractable (Sec. 4.1).
- DocETL finds plans 21–80% more accurate than baselines on four tasks
  (abstract, Sec. 5).
- DocETL is the only such system that handles documents beyond the context
  window and treats entity resolution as a first-class operator (Sec. 7).
- Shared-model bias between generator and validator is acknowledged; the
  authors argue LLMs verify better than they generate when prompted on
  specific criteria (Sec. 6).

## Methods

- **Data model.** A dataset is a JSON array of documents (key-value,
  possibly nested). Each operation has a type, a Jinja2 prompt and an
  output schema. Users may attach Python validation expressions; a failed
  validation triggers a retry with the failure as context (Sec. 2.1).
- **Resolve (Sec. 2.2.3).** A `comparison_prompt` asks whether two
  records' values refer to the same entity. The example includes each
  officer's `record_txt`, so the comparison can see source context. A
  `resolution_prompt` takes the matched group and writes a canonical
  value. Values are "replaced in-place"; the document count is unchanged,
  and the output schema may instead add a new key. Comparison is
  pairwise, made tractable by blocking:
  - embedding blocking (text-embedding-3-small cosine above a
    threshold);
  - code blocking (Python expressions, common patterns in Rust).

  The embedding threshold is set empirically. Sample hundreds of likely
  pairs, run the comparison prompt on them, and pick the threshold that
  keeps 95% recall of the pairs *the comparison prompt* calls duplicates
  (Sec. 4.2.1). A transitivity shortcut was added after release
  (Sec. 5.7).
- **Directive 9, duplicate key resolution.** Reduce_K ⇒ (Resolve_k1 ∥ …
  ∥ Resolve_km) → Reduce_K, for keys "derived from LLM-powered
  operations". The optimizer synthesizes resolve without the user asking
  (Secs. 2.2.3, 3.2.2).
- **Other directives (13 in all).** Document chunking: split → gather →
  map → reduce, plus sub-directives for metadata extraction, header
  lineage, chunk summaries, chunk filtering and unnest. Multi-level
  reduce. Projection synthesis: chaining, isolating, pre-aggregation and
  pre-joining. **Gleaning**: a separate validator LLM checks each output
  and a refinement map retries with its feedback, up to k rounds. The
  authors did not build selection pushdown because agents "are overly
  biased by prompt wording and tend to be overly inclusive" when judging
  relevance (Sec. 3.3).
- **Optimizer (Sec. 4.1, Algs. 1–3).** It walks the pipeline left to
  right. For each operation, or suffix that matches a directive:
  1. Execute it on a sample.
  2. Have the validation agent synthesize a validator prompt and judge
     the outputs. If they are satisfactory, stop ("no change").
  3. Otherwise apply every applicable directive; new operations are
     optimized recursively.
  4. Select among candidates: rate each plan per sampled document (Alg. 3
     says 1–4; Sec. 4.2.2 says 1–5), average, keep the top k = 6, run
     pairwise comparisons, and keep the most wins.

  "100+" candidates per operation are mentioned. Samples are
  size-weighted and grown by the inverse of upstream selectivity.
  Physical parameters (chunk size, gather window, fold batch size) come
  from heuristic grids, not the LLM. The validator criteria are described
  as binary tests on accuracy, precision (no hallucination) and recall
  (App. B.2.1 shows two generated criteria).
- **Models.** Default agent model GPT-4o; in the experiments gpt-4o-mini
  runs the pipelines and the optimizer, except Biodex (optimizer gpt-4o)
  and the Sec. 5.6 study (GPT-4o generator, GPT-4o-mini judge). One run
  per configuration; no variance is reported. Experiments ran on an M1
  MacBook.
- **Evaluation tasks.**
  - CUAD: the first 50 of 510 contracts, 41 clause types; correct if type
    matches and Jaccard > 0.15 to the gold span.
  - Steam reviews: 10 games × 300 reviews; pick 10 positive and 10
    negative in time order.
  - Black Vault: 733 declassified paranormal case files of ~700 words;
    distinct locations per event type.
  - Biodex: 250 papers, 24,300 MedDRA labels, rank-precision@k.
  - Police misconduct case study: 227 documents, mean 12,500 tokens, 2%
    over 128k.

## Results

- **Legal, CUAD (Table 2; P / R / F1 / mean span chars / hallucination).**

  | System | P | R | F1 | chars | hall. |
  |---|---|---|---|---|---|
  | DocETL optimized | 0.401 | 0.719 | 0.477 | 162.60 | 0.000 |
  | DocETL unoptimized | 0.341 | 0.430 | 0.379 | 49.35 | 0.072 |
  | LOTUS | 0.402 | 0.471 | 0.393 | 46.30 | 0.073 |
  | Aryn | 0.450 | 0.370 | 0.352 | 49.56 | 0.069 |
  | Palimpzest | 0.059 | 0.013 | 0.022 | 35.10 | 0.000 |
  | spaCy | 0.224 | 0.219 | 0.190 | 212.73 | 0.000 |

  The optimizer chose 21 isolated maps of 1–3 clause types each, plus a
  reduce. Recall rose 67% over unoptimized. Precision is no higher than
  LOTUS and below Aryn. "Hallucination" here means a clause *type*
  outside the 41, not invented text. Cost $1.46 and 180 s vs $0.08 and
  23 s, plus $1.58 to optimize.
- **Game reviews (Table 4).** Hallucinated review IDs 0.465 → 0.312
  (−32.9% relative). Sentiment accuracy 0.664 → 0.650, slightly down.
  Kendall's τ for time order 0.470 → 0.631. The baseline middle-truncates
  its input, so the comparison is a full-input optimized plan against a
  truncated single call. Cost $1.48 vs $0.12, plus $6.60 to optimize.
- **Black Vault (Table 5).** Unoptimized: 233 event types in the text, 164
  in the table, mostly singletons, so no location metrics. With resolve
  only: 83 event types, 298 locations at precision 0.994. Optimized
  (resolve plus folded reduce at batch size 41): 435 locations at 1.000.
  spaCy: 435 at 0.681, but it runs on "the resolved results from
  DocETL's optimized pipeline". Hallucination 0.01. Cost $1.16 vs $1.34
  plus $0.50 to optimize.
- **Biodex (Table 6, RP@5 / @10 / @25).** DocETL 0.281 / 0.313 / 0.371.
  LOTUS reimplemented 0.213 / 0.207 / 0.206. LOTUS reported 0.241 / 0.258
  / n.a. Substring baseline 0.106 / 0.158 / 0.262. The arms rank
  differently: DocETL asks an LLM to order its labels, while the LOTUS
  reimplementation orders by cosine. The authors credit DocETL's recall to
  a synthesized blocking rule (all label words appear in the article)
  plus an embedding threshold of 0.5253. Cost $3.65 plus $2.37 to
  optimize, vs $0.47.
- **Police (Table 7, fraction passing; GPT-4o-mini judge).**

  | Criterion | Baseline | S | T | O (chosen) |
  |---|---|---|---|---|
  | Officer name is specific | 0.84 | 0.93 | 0.89 | 0.87 |
  | Summary has date and location | 0.67 | 0.10 | 0.91 | 0.92 |
  | Each instance described extensively | 0.42 | 0.78 | 0.76 | 0.80 |

  "1.34× more accurate" is the mean of the three rows (0.863 vs 0.643,
  our arithmetic). The baseline already contains a DocETL-synthesized
  resolve. Judge–human agreement 96%, 97% and 92%, against one author.
  The chosen plan is not best on the name criterion.
- **Directive-quality study (Sec. 5.6, Fig. 5).** Of the 30 generated
  plans, 47% beat the unoptimized baseline on precision, 67% on recall and
  40% on F1. Against the Sec. 5.1 optimized plan, 30% beat it on
  precision and 10% on F1, and none on recall. Validator ranking vs F1
  ranking: τ = 0.642.

## Critique / open questions

- **Against the candidates entry.**
  - *"25–80% more accurate."* That is the v2 abstract. The ingested v3
    PDF says 21–80%, and v1 said "1.34 to 4.6× higher quality". The range
    shifted across versions on the same four tasks.
  - The 80% end is relative to the authors' reimplementation of a
    baseline. Against that baseline's published figures the gains are
    17–21%.
  - The entry's "more accurate plans" is the paper's own phrasing; the
    measured gains are on heterogeneous metrics (F1, RP@25, Kendall's τ,
    a location count).
- **The validator is a self-written judge with no stated operating
  point.** It writes its own criteria from the user's prompt and a few
  outputs, decides when to stop, and selects the winner from 100+
  candidates on a small sample. τ = 0.642 is a level correlation over a
  pool in which a fifth of plans received no document at all. Telling
  those apart is easy, so the τ overstates discrimination among
  working plans (our inference). The decisions that matter, "no change
  needed" and "top-1 of 6", are never scored against gold. No arm
  replaces the validator with random selection or a fixed rubric.
  Selection over many candidates on a small sample is also subject to
  the winner's curse ([[literature/papers/hu2026winners]]); the paper
  does not address it.
- **Generator and judge share a model family in the main runs**
  (gpt-4o-mini for both, except Biodex). The authors acknowledge the risk
  and offer no measurement.
- **The legal metric may reward longer spans (our inference).** Jaccard >
  0.15 accepts an extracted span up to about 6.7× the gold span's length
  if it contains it. The optimized plan's spans average 3.3× the
  baseline's length (162.6 vs 49.35 characters), and its gain is entirely
  in recall. The authors say other thresholds gave "similar" comparisons
  but report none.
- **Resolve's quality is unmeasured.** No gold clusters, no false-merge
  count and no ablation on a task where identity, not category
  vocabulary, matters. Blocking recall is calibrated against the
  comparison prompt's own verdicts, so a systematic comparison error is
  invisible to the calibration. The default is in-place replacement, so
  unless the user adds a new key, the pre-merge value is gone from the
  record (our reading of Sec. 2.2.3). Comparison is pairwise yes/no, the
  shape [[literature/papers/wang2024match]] found weaker than selecting
  among candidates.
- **Black Vault precision does not check assignment.** It verifies that
  a location occurs in the source and geocodes, not that it belongs to
  that event type (our reading of Sec. 5.3). "Recall" has no denominator.
- **Single runs throughout**, an optimizer the authors call
  nondeterministic (Fig. 5 caption), small n (50 contracts, 10 games),
  and the authors' own reimplementations as baselines.

## Trust signals

- **Credibility:** 4 — UC Berkeley EPIC (Parameswaran) and Columbia
  (Eugene Wu), a strong data-systems group. Published in PVLDB, code
  open-source and widely adopted (1.7k stars as of March 2025 per the
  paper), 137 citations on Semantic Scholar.
  - Not 5: single runs, n = 50 and n = 10 on two tasks, a self-reimplemented
    baseline behind the headline 80%, a police case with no ground truth,
    and no test of the validator's decisions.
  - Not 3: peer-reviewed at a top data venue, released code with real
    users, and reports its unfavourable numbers (precision vs Aryn,
    sentiment flat, broken generated plans).

## Follow-up

- **Relevance:** 4 — material evidence for two existing concepts. It is
  the canonical design that makes entity resolution a declarative,
  auto-inserted operator before aggregation
  ([[concepts/write-time-structure-commitment]]). It is also an early,
  widely used optimizer whose only search signal is a self-written LLM
  validator, with one quantitative check against gold
  ([[concepts/programmable-evaluator-oracle]]). Not 5: a document-ETL
  system, not a research agent, and neither the resolver nor the
  validator's decisions are scored.
- **Checks a future reader can run cheaply.**
  - Re-run Sec. 5.6 with the six no-input plans removed and report τ and
    the F1 regret of the validator's top-1 vs the best plan.
  - Score resolve on a gold-clustered entity-resolution set (e.g. one of
    wang2024match's eight) in pairwise mode vs a select-one-of-candidates
    prompt.
  - Report CUAD at Jaccard 0.3 and 0.5.
- **Candidates** (cited, not yet in the graph):
  - Patel et al. 2024, "Semantic Operators" (LOTUS, arXiv 2407.11418).
  - Liu et al. 2024, "A Declarative System for Optimizing AI Workloads"
    (Palimpzest, arXiv 2405.14696).
  - Lin et al. 2024, "Towards Accurate and Efficient Document Analytics
    with LLMs" (ZenDB, arXiv 2405.04674); already named in the
    kg-construction-gaps candidates file.
  - Parameswaran et al. 2024, "Revisiting Prompt Engineering via
    Declarative Crowdsourcing" (CIDR 2024).
