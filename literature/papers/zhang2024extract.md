---
kind: paper
title: "Extract, Define, Canonicalize: An LLM-based Framework for Knowledge Graph Construction"
authors: ["Bowen Zhang", "Harold Soh"]
institutions: ["National University of Singapore (Dept. of Computer Science)", "NUS Smart Systems Institute"]
year: 2024
venue: "EMNLP 2024 (main), pp. 9820–9836, doi 10.18653/v1/2024.emnlp-main.548; read from arXiv 2404.03868 v2 (2024-10-02, 17 pages with appendices A–G)"
peer_reviewed: true    # ACL Anthology lists it in the EMNLP 2024 main proceedings
url: "https://arxiv.org/abs/2404.03868"
code_url: "https://github.com/clear-nus/edc"    # MIT; checked 2026-12-05: code, target schemas, gold references, eval script; no model outputs or human labels
citations: 352    # OpenAlex cited_by_count, 2026-12-05
source: "raw/papers/zhang2024extract.pdf"
added: "2026-12-05"
relevance: 3
credibility: 4
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/write-time-structure-commitment]]"
tags: ["knowledge-graph-construction", "open-information-extraction", "relation-canonicalization", "schema-induction", "schema-design", "target-alignment", "self-canonicalization", "schema-retrieval", "no-entity-resolution", "human-eval", "webnlg", "rebel", "wiki-nre"]
---

# Extract, Define, Canonicalize: An LLM-based Framework for Knowledge Graph Construction

## TL;DR

EDC builds a KG in three LLM phases: open triple extraction with no
schema in the prompt, then a natural-language definition for each
extracted relation, then canonicalization of each relation against a
schema. It runs in two modes. In **Target Alignment** a schema is
given: each relation's definition is embedded, the top-5 nearest schema
relations are offered as a multiple choice with "none of the above",
and triples with no match are **dropped**. In **Self Canonicalization**
there is no schema: it starts empty, and a relation with no match is
**added** to it. The two modes run on the same three datasets with the
same GPT-3.5 extractor. **They are scored on different metrics, so the
paper never says which mode produces the better graph.** Only relations
are canonicalized. Entities stay as extracted strings.

Four things matter for this hub:

1. **Designed vs induced is a one-flag toggle, but the paper never
   compares the two modes.** The released `run.py` swaps
   `--target_schema_path` for `--enrich_schema`, and nothing else
   changes. Target Alignment gets token-matched P/R/F1 against gold
   triples (Tables 3–5). Self Canonicalization gets human precision
   from two annotators, a relation count and an embedding redundancy
   score (Table 2). Recall is never measured for it. The authors say
   token scoring is "unsuitable" for the induced mode because its
   relation names differ from the gold names (Sec. 4.1.1).
2. **The "designed" schema comes from the test set.** It is the set
   of relation types that occur in the gold triples of the evaluated
   sample: 159 for WebNLG, 200 for REBEL and 45 for Wiki-NRE
   (Sec. 4.1). So it is an oracle-sized designed schema, not an
   ontology written ahead of time (our reading).
3. **The induced schema is larger than the designed one on all three
   datasets.** It has 200 relations against 159 (WebNLG), 225 against
   200 (REBEL) and 106 against 45 (Wiki-NRE). Canonicalization cut the
   open graph's relation inventory by 48–66% (529 / 667 / 204 → 200 /
   225 / 106). It cost 1.1–3.6 points of human-judged precision
   (Table 2; our arithmetic).
4. **When the schema is designed, showing it to the extractor beats
   applying it only afterwards.** Refinement (EDC+R) reruns extraction
   with schema relations that a trained retriever pulls into the
   prompt. With GPT-3.5, Partial F1 rose 0.746 → 0.794 (WebNLG),
   0.506 → 0.559 (REBEL) and 0.647 → 0.693 (Wiki-NRE). Removing the
   retrieved schema relations, and keeping only the previous round's
   hints, left 0.752 / 0.517 / 0.653 (Table 1). So about 4 of the ~5
   points come from the schema reaching the extractor.

## Claims

- Prompt-based KG construction fails on large schemas because the
  schema must fit in the prompt. Post-hoc canonicalization removes that
  limit (Secs. 1–2).
- EDC matches or beats the specialized trained models (REGEN on
  WebNLG, GenIE on REBEL and Wiki-NRE) with no parameter tuning
  (Sec. 4.2.1).
- Refinement with the trained Schema Retriever "consistently and
  significantly" improves EDC (Sec. 4.2.1, Table 1).
- Without a schema, EDC builds a KG that is more concise and less
  redundant than CESI's clustering, which over-generalizes, at little
  cost in precision (Sec. 4.2.2).
- Low F1 on REBEL and Wiki-NRE partly reflects incomplete
  distant-supervision references. EDC extracts about one more triple per
  sentence than the reference (Table 8, App. C.4).

## Methods

- **Phase 1, open IE.** 6-shot prompt, with examples taken from the
  target dataset. The extractor is GPT-4, GPT-3.5-turbo or Mistral-7B.
  Every other prompted module is GPT-3.5-turbo.
- **Phase 2, definition.** GPT-3.5 writes a one-sentence definition
  for each extracted relation, in the context of the source text.
- **Phase 3, canonicalization.** E5-Mistral-7B embeds each definition.
  The top-5 nearest schema relations, with their definitions, become an
  MCQ with "none of the above". The LLM's choice either rewrites the
  relation or rejects it: rejected triples are excluded under Target
  Alignment and added to the schema under Self Canonicalization. Under
  Self Canonicalization the schema grows one triple at a time from
  empty, so the result depends on processing order. The paper neither
  discusses nor tests this (our inference).
- **Refinement (EDC+R).** A second extraction pass whose prompt lists
  candidate entities (from the previous round plus a separate
  entity-extraction prompt) and candidate relations with their
  definitions (from the previous round plus the retriever's top-10). The
  retriever is E5-Mistral-7B fine-tuned with InfoNCE on 37,500 TEKGEN
  text–relation pairs. Recall@10 is 0.823 / 0.663 / 0.818 on the three
  test sets (App. A.3). Refinement is run only under Target Alignment.
  The authors note that under Self Canonicalization "the
  self-constructed canonicalized schema becomes the target schema".
- **Data.** The WebNLG+2020 test set (1,165 text–triple pairs). Random
  samples of 1,000 pairs each from the REBEL test split (105,516) and the
  Wiki-NRE test split (29,619). Only relations are treated as schema
  components.
- **Scoring.** Target Alignment uses the WebNLG script: token-level
  P/R/F1 under the Exact, Partial and Strict criteria. Self
  Canonicalization uses two student annotators, who judge whether each
  canonicalized triple is still correct for the text (agreement "0.94",
  statistic unnamed). **The number of triples judged is not stated.**
  It also reports the relation count, and a redundancy score: the mean
  cosine similarity of each relation to its nearest neighbour.
- **Extras (appendices).** A 50-item fictional-entity set annotated with
  the Wiki-NRE schema, built to check for contamination (App. D).
  CoNLL04 and SciERC against ChatIE and CodeKGC (App. E). Coreference,
  chunking and entity-dedup add-ons (App. F). Merging extraction and
  definition into one call (App. G).
- One run per cell, with no seeds or variance. Cost was about $0.009 per
  example with GPT-3.5 for every module.

## Results

- **Target Alignment, Partial F1 (Tables 3–5).**

  | | WebNLG | REBEL | Wiki-NRE |
  |---|---|---|---|
  | Baseline (REGEN / GenIE / GenIE) | 0.767 | 0.385 | 0.484 |
  | EDC, GPT-3.5 | 0.746 | 0.506 | 0.647 |
  | EDC, GPT-4 | 0.783 | 0.546 | 0.683 |
  | EDC+R, GPT-3.5 | 0.794 | 0.559 | 0.693 |
  | EDC+R, GPT-4 | 0.820 | 0.601 | 0.713 |

  On WebNLG, plain EDC with GPT-3.5 is *below* REGEN (0.746 vs 0.767), so
  "superior or on par" needs GPT-4 or refinement there. The large margins
  on REBEL and Wiki-NRE are partly GenIE's weakness on literals such as
  dates and numbers, as the authors say.
- **Schema-retriever ablation, GPT-3.5, Partial F1 (Table 1).** EDC →
  EDC+R without the retriever → EDC+R: 0.746 → 0.752 → 0.794 (WebNLG),
  0.506 → 0.517 → 0.559 (REBEL), 0.647 → 0.653 → 0.693 (Wiki-NRE).
  Dropping the previous round's hints instead (Table 7) leaves 0.748 /
  0.534 / 0.634.
- **Self Canonicalization, GPT-3.5 (Table 2).**

  | | Precision (human) | No. relations | Redundancy |
  |---|---|---|---|
  | WebNLG: open KG / CESI / EDC | 0.982 / 0.724 / 0.956 | 529 / 280 / 200 | 0.927 / 0.893 / 0.833 |
  | REBEL: open KG / CESI / EDC | 0.903 / 0.504 / 0.867 | 667 / 307 / 225 | 0.895 / 0.854 / 0.831 |
  | Wiki-NRE: open KG / CESI / EDC | 0.909 / 0.753 / 0.898 | 204 / 114 / 106 | 0.881 / 0.849 / 0.833 |

  The designed target schemas have 159 / 200 / 45 relations.
- **Schema in the prompt, small schemas (App. E, Table 10, GPT-3.5,
  Partial F1).** On CoNLL04 (4 relations), EDC 0.543 against CodeKGC
  0.545, which has the full schema in the prompt. On SciERC (7), 0.395
  against 0.392. EDC+R reaches 0.585 and 0.451. On Wiki-NRE (45), EDC
  0.647 against CodeKGC 0.612. So post-hoc alignment roughly ties
  full-schema prompting on tiny schemas, and putting the relevant
  schema relations in the prompt beats both.
- **Identity add-ons (App. F, one number each).** On Re-DocRED,
  LingMess coreference plus sentence chunking before EDC raised strict
  micro F1 from 0.132 to 0.234. Direct prompting scored 0.060. The paper
  does not separate the effect of coreference from the effect of
  chunking. On REBEL, post-hoc entity dedup with CESI moved Partial F1
  from 0.516 to 0.520.
- **Contamination check (App. D, 50 fictional items).** EDC 0.751 and
  EDC+R 0.767 against GenIE 0.530, Partial F1.

## Critique / open questions

- **Against the claim in [[literature/papers/bian2025llmempowered]]'s
  note.** It is accurate in substance. Same pipeline, same three
  datasets, GPT-3.5 doing open IE in both modes, different scoring, no
  side-by-side table: all confirmed. One correction: the two annotators
  judge **precision only**. The relation count and the redundancy score
  are automatic, and redundancy is an embedding statistic. Also, Target
  Alignment was run with three extractors, while Self Canonicalization
  was run with GPT-3.5 only.
- **What a matched comparison would need (our inference).** The
  bian2025llmempowered note proposes rescoring the self-canonicalized
  output against gold. It is cheap to *run*, because the repo ships both
  commands, the target schemas, the references and the scorer. But no
  outputs are released, GPT-3.5-turbo would have to be replaced, and the
  token scorer penalizes induced relation names by design. A fair test
  needs either a relation mapping from the induced schema to the gold
  schema (which is itself an alignment step), or a human or LLM judge
  applied to both modes. Both options are more work than "rescore".
- **The induced mode is not free of the designed vocabulary.** The
  open-IE few-shot examples come from each dataset and use its relation
  names (WebNLG: `location`, `populationDensity`, `powerType`,
  `architect`, …; checked in `few_shot_examples/webnlg/`). The
  self-canonicalization command uses the same files. So even the induced
  mode is primed toward the gold schema (our observation). This is the
  same pattern as the small designed core inside TRACE-KG and
  AutoSchemaKG.
- **Schema timing is the cleaner result.** With the designed schema
  held fixed, refinement shows that putting the relevant schema
  relations in the extraction prompt is worth about 4 F1 over aligning
  only afterwards. This is confounded by refinement also being a second
  pass, but the retriever-removal arm controls for that. Target
  Alignment also discards every triple whose relation has no match. That
  is the same failure as relations dropped under schema-guided
  extraction in [[literature/papers/garimella2026context]], here placed
  after extraction. The cost in dropped correct triples is never
  measured.
- **"Canonicalize" means the schema, not identity.** Entity
  de-duplication is listed as future work (Sec. 6). The README says
  only relations are canonicalized. The one entity-dedup probe added
  0.004 F1.
- **Internal inconsistencies (our checks).**
  - Wiki-NRE EDC+R GPT-3.5 Exact F1 is 0.657 in Tables 1, 6 and 7, but
    0.687 in Tables 5 and 10.
  - Plain EDC on Wiki-NRE is 0.644 / 0.634 / 0.637 in Tables 6 and 7,
    but 0.647 / 0.638 / 0.640 in Tables 1 and 5.
  - The REBEL Partial baselines in Apps. F and G (0.516) match no
    GPT-3.5 Partial cell (EDC 0.506, EDC+R 0.559).
  - The captions of Tables 4 and 5 name REGEN, but the rows are GenIE.
- **Human evaluation is thin.** Two students judged an unstated number
  of triples. The agreement statistic is unnamed. The protocol measures
  precision "compared to the OIE triplets", with no recall, so
  over-merging that drops information would not show up.

## Trust signals

- **Credibility:** 4. EMNLP 2024 main, from Harold Soh's group at NUS.
  The code is released under MIT with schemas, references and the
  scorer. It has 352 citations (OpenAlex) and is widely reused as the
  "canonicalize" baseline. Not 5: single runs, a human evaluation of
  unstated size, the table inconsistencies above, no released outputs,
  and GPT-3.5-era components.

## Follow-up

- **Relevance:** 3. It closes the hub's most-cited lead for the
  designed-vs-induced question, and the answer is negative: EDC runs both
  modes on the same data with the same extractor but never scores them
  comparably. It adds one useful result on schema timing: with a
  designed schema, giving it to the extractor beats aligning afterwards
  by about 4 F1. It also gives induced and designed schema sizes side
  by side. Not 4: it does not move
  [[concepts/write-time-structure-commitment]]'s open question, and it
  does no entity resolution.
- **The matched experiment, specified (our inference).** Run
  `run.py` twice per dataset, once with `--target_schema_path` and once
  with `--enrich_schema`, with the same extractor and the same few-shot
  files, plus a third arm with relation-neutral few-shot examples. Score
  all arms with one judge (human or LLM) for precision, and for recall
  against the gold triples with relation names ignored or mapped. Report
  the triples Target Alignment dropped as an explicit loss.
- **Candidates** (cited, not ingested): CESI (Vashishth et al. 2018),
  the clustering canonicalizer; Putri et al. 2019, aligning open
  relations to a target schema with WordNet; and Wadhwa et al. 2023, on
  incomplete references penalizing LLM extractors.
