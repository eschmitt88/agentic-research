---
kind: paper
title: "Context Matters: Evaluating LLM-Generated Knowledge Graph Schemas"
authors: ["Ritvik Garimella", "Riju Marwah", "Atishay Jain", "Khusham Bansal", "Amit Sheth"]
institutions: ["University of Tübingen", "IIT Kanpur", "Thapar Institute of Engineering & Technology", "University of South Carolina (AI Institute)"]    # from the repository page, not a PDF author block; Garimella's affiliation is not given there
year: 2026
venue: "AAAI Fall Symposium 2026, AI Trustworthiness and Risk Assessment for Challenged Contexts (ATRACC); postprint on USC Scholar Commons (aii_fac_pub #641)"
peer_reviewed: unknown    # symposium paper; review process not stated on the abstract page, and the PDF was not read
url: "https://scholarcommons.sc.edu/aii_fac_pub/641/"
code_url: null            # none named on the abstract page; the candidates entry also found none
citations: null
source: "raw/web/scholarcommons-sc-edu-context-matters-llm-kg-schemas.md"
added: "2026-12-05"
relevance: 3
credibility: 2
status: skimmed
related_experiments: []
related_concepts:
  - "[[concepts/write-time-structure-commitment]]"
tags: ["knowledge-graph-construction", "schema-generation", "schema-guided-extraction", "schema-free-extraction", "context-tiers", "biored", "medhop", "biomedical", "abstract-only"]
---

# Context Matters: Evaluating LLM-Generated Knowledge Graph Schemas

## TL;DR

**Only the abstract was read.** The full-text PDF sits behind a Cloudflare
challenge, and a title search found no arXiv or author copy. Everything
below comes from roughly 200 words of abstract.

The paper has an LLM write a domain KG schema from four tiers of context:
zero context (L1), domain scope (L2), task requirements (L3) and data
distribution (L4). It scores the schemas intrinsically on BioRED and
extrinsically on a 50-record MedHop QA ablation. The headline for this hub is
the last result. Under the same 1-hop retrieval, a **schema-free** KG closes
an "86-point gap" between the best schema-guided condition (14% QA) and an
unstructured-retrieval ceiling. The authors trace this to relations that
schema-guided extraction discarded. Our arithmetic: 14 + 86 puts the ceiling
at about 100%, i.e. about 50/50. The abstract does not give the schema-free
KG's own score. So on this setup the schema-guided pipeline is the bottleneck
at every context tier, whatever context the schema was written from.

## Claims

- LLMs can generate domain KG schemas good enough to seed KG engineering
  pipelines at low cost.
- On BioRED, schemas from the automated tiers match "an established KG
  construction baseline" at 79.9% EC (edge conformance, our expansion of
  the abbreviation).
- Task requirements (L3) are the context tier that improves downstream
  utility, and they are the "minimum viable context threshold" for
  neurosymbolic use.
- Data-distribution context (L4) reaches complete entity-type coverage but
  does not raise QA accuracy further.
- The gap between schema-guided KGs and unstructured retrieval comes from
  relations discarded during schema-guided extraction, not from retrieval:
  a schema-free KG under the same 1-hop retrieval closes it.

## Methods

What the abstract states:

- **Schema generation.** An LLM writes a schema under four context tiers:
  L1 zero context, L2 domain scope, L3 task requirements, L4 data
  distribution. The model(s) used are not named.
- **Intrinsic evaluation.** BioRED: 600 PubMed abstracts with multi-type
  entities and relations. The metric is "EC", compared with an established
  KG construction baseline that is not named in the abstract.
- **Extrinsic evaluation.** A controlled ablation on 50 MedHop records. A KG
  is extracted under each schema and queried by 1-hop retrieval. QA accuracy
  is compared with an unstructured-retrieval ceiling and with a schema-free
  KG under the same 1-hop retrieval.

Not stated in the abstract: the extractor and QA models, whether MedHop is
scored as multiple choice (the original release gives a candidate list per
query), how the "ceiling" condition is built (e.g. whether the supporting
documents are supplied), how many runs there were, and how the discarded
relations were counted.

## Results

From the abstract, with our derivations marked:

- **Intrinsic (BioRED).** EC is 47.5% at L1 and a stable 78–80% from L2 on.
  The best automated tier is 79.9%, which the abstract says "matches" the
  baseline. The baseline's own number is not given.
- **Extrinsic (MedHop, n = 50).**

  | Condition | QA accuracy | Source |
  |---|---|---|
  | L1 zero context | not given | — |
  | L2 domain scope | 8% (≈4/50) | our derivation: 14 − 6 |
  | L3 task requirements | 14% (≈7/50) | abstract |
  | L4 data distribution | no further gain, so presumably ≤14% | abstract, wording only |
  | Unstructured retrieval "ceiling" | ≈100% (≈50/50) | our derivation: 14 + 86 |
  | Schema-free KG, same 1-hop retrieval | "closes" the gap; number not given | abstract |

- **The L3 gain is three questions.** 7/50 against 4/50 gives Fisher's exact
  p ≈ 0.52 (our computation). The 95% Clopper–Pearson interval on 7/50 is
  5.8–26.7%. So the abstract's main extrinsic claim, that task requirements
  are what improves utility, cannot be separated from noise at this n
  (our inference).

## Critique / open questions

- **What the 86-point gap can and cannot support (our inference).**
  - *Can:* on this setup, every schema-guided KG scored near the floor
    (≤14%), while an unstructured setup scored about 100% and a schema-free
    KG under the same retriever reached at or near that level. Holding
    retrieval fixed and changing only whether extraction was
    schema-constrained points at the schema commitment as the loss. That is
    the direct comparison the concept needed.
  - *Cannot:* (a) "Closes" may mean fully or mostly. The schema-free score
    is not given. (b) A ceiling of about 100% on MedHop, a multi-hop
    drug–drug interaction set, suggests the unstructured arm is close to an
    oracle (e.g. gold support documents in context). If so, the gap
    measures distance to an oracle, not to a realistic retriever. This is
    unverified. (c) n = 50, with no variance reported in the abstract.
    (d) 14% may sit near chance if scoring is multiple choice. MedHop
    queries carry a candidate list, about 9 candidates on average in
    Welbl et al. 2018 (from memory, unverified). Then the schema-guided
    arms would be indistinguishable from guessing.
- **The paper's conclusion sits awkwardly with its own extrinsic data.** The
  abstract calls LLM schemas "viable, low-cost seeds". The extrinsic result
  says schema-guided extraction under any of the four schemas loses almost
  all QA utility that a schema-free graph keeps. "Viable" rests on the
  intrinsic EC match, not on QA.
- **Intrinsic quality does not predict utility, on the abstract's own
  numbers.** EC saturates at L2 (78–80%) while QA still moves at L3. L4
  reaches full entity-type coverage with no QA gain. Schema conformance and
  coverage were both poor proxies for downstream usefulness here.
- **Not a designed-vs-induced test.** The schema-guided vs schema-free
  contrast is "schema or no schema" under one extractor. The abstract gives
  no QA arm with the established baseline's designed schema. Its comparison
  with that baseline is intrinsic (EC) only. So the hub's open question,
  designed vs induced under one extractor, stays open on this evidence. What
  it adds is that a schema-constrained extractor of this kind drops the
  relations the questions need.
- **Against the candidates entry (item 6).** The entry is accurate to the
  abstract. Two qualifications:
  - It omits that the best schema-guided arm is 14%, so the "86-point gap"
    is mostly the schema arms sitting near the floor against a ~100%
    ceiling.
  - Its reason line calls this the cost of "a fixed schema". The schemas
    here are LLM-generated, at four context tiers. The cost measured is
    that of schema-guided extraction, not of a hand-designed schema.

## Trust signals

- **Credibility:** 2 — **abstract only; the body, tables and author block
  were not read.**
  - For: Amit Sheth (USC AI Institute) is an established KG and
    neurosymbolic researcher. The venue is a named AAAI Fall Symposium.
  - Against: symposium track with a review process not established here; no
    code or artifacts named; QA on 50 records, so the headline context-tier
    gain is three questions; key definitions (EC, the ceiling condition,
    the baseline) unknown.
  - Not 3: nothing beyond the abstract could be checked, and the extrinsic
    n is too small to carry the abstract's main claim.
  - Not 1: authorship and venue are verifiable.

## Follow-up

- **Relevance:** 3 — it is direct, if thin, evidence on the schema side of
  [[concepts/write-time-structure-commitment]]: with retrieval held fixed,
  schema-guided extraction discarded the relations the QA needed, and a
  schema-free graph did not. Not 4 on abstract-only evidence with n = 50.
  It could become 4 if the full text confirms the schema-free score and
  shows the ceiling is a realistic retriever rather than an oracle.
- **Get the full text.** Try the PDF from a browser session (not a bypass),
  the ATRACC proceedings, or the authors directly. Then fill in: the
  schema-free KG score, the ceiling construction, the EC definition, the
  baseline name, L1 and L4 QA numbers, the models used, and whether MedHop
  is multiple choice.
- **Cheap check a future reader can run.** Re-run a 50-record MedHop slice
  with one extractor in three modes: no schema, an LLM-generated schema, and
  a designed schema (e.g. BioRED's own relation inventory). Hold the 1-hop
  retriever fixed. That is the designed-vs-induced-vs-none arm this paper's
  abstract does not report.
