---
kind: paper
title: "From Papers to Property Tables: A Priority-Based LLM Workflow for Materials Data Extraction"
authors: ["Koushik Rameshbabu", "Jing Luo", "Ali Shargh", "Khalid A. El-Awady", "Jaafar A. El-Awady"]
institutions: ["Johns Hopkins University (Applied Mathematics and Statistics)", "Johns Hopkins University (Mechanical Engineering)"]
year: 2026
venue: "arXiv 2604.07584 (cs.AI), v1 2026-04-08, only version as of 2026-12-05; preprint, 27 pages; Army Research Laboratory cooperative agreement W911NF-23-2-0062"
peer_reviewed: false
url: "https://arxiv.org/abs/2604.07584"
code_url: "https://arxiv.org/src/2604.07584v1/anc"    # arXiv ancillary files, not code: Final_Prompt.md, Ground_truth_Table.xlsx, Gemini_Tables.xlsx, Gemini_Evidence.xlsx, Comparison.xlsx, Spall_Strength_Database_AliShargh.xlsx, Supplementary_File.pdf and two more. We opened the prompt, ground truth, evidence log and comparison sheet.
citations: null
source: "raw/papers/rameshbabu2026from.pdf"
added: "2026-12-05"
relevance: 3
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/write-time-structure-commitment]]"
  - "[[concepts/typed-claim-partition]]"
  - "[[concepts/citation-anchoring]]"
tags: ["information-extraction", "materials-science", "fixed-schema", "designed-schema", "source-tier-provenance", "per-field-provenance", "evidence-log", "figure-extraction", "derived-values", "cross-model-agreement", "chat-ui", "gemini-3-pro", "claude-opus-4-5", "single-run", "test-set-tuning", "parametric-defaults"]
---

# From Papers to Property Tables: A Priority-Based LLM Workflow for Materials Data Extraction

## TL;DR

One long prompt (released as `Final_Prompt.md`) tells Gemini 3 Pro, run
through its **chat interface**, to read a whole PDF on spall strength of
metals and emit two tables. Table 1 has one row per shock experiment
("shot") and 37 fixed columns. Table 2 is an evidence log. Each value
should come from the highest available source tier: **T1** text or table,
**T2** derived with eleven shock-physics formulas given in the prompt,
**T3** read off a figure. On 30 papers (1996–2024), against a hand-built
ground truth, accuracy is 94.93% (T1), 92.04% (T2) and 83.49% (T3), with
94.69% "overall weighted" over 11,967 data points. Claude Opus 4.5, run on
the same prompt and papers, agrees with Gemini on 89.26% / 85.54% /
47.75% of fields by tier.

Four things matter for this hub, and three come from the released
artifacts rather than the paper:

1. **Provenance is recorded per column per paper, not per value.** The
   prompt's Table 2 has one row for each Table 1 column ("List EVERY
   column from Table 1"), and the released evidence log has 1,102 rows,
   about 30 × 37. So a column gets one tier label for all the shots in a
   paper. The paper says "each entry tagged with its extraction priority"
   (§2.1). That is true only at column grain.
2. **The tiers absorb a fourth, untyped source: defaults and the model's
   own knowledge.** The prompt orders the model to fill initial
   temperature with room temperature, and density and melting point with
   "standard" values, when the paper is silent. In the evidence log,
   assumed room temperature is labelled `DIRECT (P1)` in at least 18 of
   30 papers. Standard melting points from model knowledge are labelled
   P1 (paper 25), P2 (paper 30) or carry no tier (papers 12, 19, 21, 23,
   26). In paper 22, "standard literature" shear sound speeds are labelled
   `CALCULATED (P2)` and feed the moduli. The paper's Discussion says the
   prompt makes extraction rely on "explicitly provided instructions
   rather than on the model's potentially outdated … parametric
   knowledge" (§4.1). The prompt it released does the opposite for these
   fields.
3. **The chat runs were not hands-off.** The paper says every document
   was processed "in a single pass without requiring manual intervention"
   (§3.1). The evidence log records a **user-supplied** density
   (paper 9: "User provided standard value of 7.8", tagged P1) and
   user-supplied longitudinal sound speeds (paper 22, tagged P1), from
   which P2 moduli were then computed.
4. **The headline numbers do not reconcile, and the prompt was tuned on
   the evaluation papers.** Details under Results and Critique.

## Claims

- A prompt-only workflow, with no fine-tuning, reconstructs complete
  shot-level experimental records spread across text, tables, equations
  and figures.
- A fixed source priority (direct → calculated → figure) "reduces output
  variability by preventing the LLM from switching extraction strategies
  between executions" (§2.1) and gives "deterministic extraction behavior
  across repeated runs" (§4.1). Neither is measured.
- Accuracy by tier: 94.93% / 92.04% / 83.49%, overall weighted 94.69%
  (abstract, §3.1). The Conclusion says "over 92% weighted accuracy".
- "A marked absence of hallucinations" (§3.1). Not quantified.
- The prompt transfers across models: 88.76% weighted closeness between
  Gemini 3 Pro and Claude Opus 4.5 (§3.5).
- The Gemini API matched or beat the chat UI, with "100% accuracy" on 5
  of the 30 papers (§4.2).

## Methods

- **Schema.** 37 fields (Table 1 of the paper): material and processing
  (metal, sample ID, synthesis, treatment), elastic and thermal constants
  (B, G, E, ν, T_m, sound speeds, density), geometry (sample and flyer
  sizes), shot conditions (impact velocity, peak stress, strain rate,
  pulse duration, gas-gun diameter), outcomes (HEL stresses, spall
  strength, pullback velocity), and bibliographic fields (title, DOI) plus
  a model-written "Verification" status. The ground-truth sheet has 36
  scored columns (no Verification).
- **Prompt (Table 2 of the paper; Supplementary S1).** Ten rule groups,
  A–J: symbol disambiguation, uncertainty notation, priority, record
  identification, figure "centroid logic", unit conversion, physics
  formulas, output spec, evidence log, execution checklist. It includes
  plausibility ranges (τ_HEL/σ_HEL ≈ 0.2–0.35, c_s/c_L ≈ 0.5–0.6), a
  "mandatory backtracking" rule (if inputs for a T2 formula exist, derive
  the value), and "never invent values; missing = '-'". It also states the
  default-fill rules quoted in TL;DR point 2.
- **Tier conflict rule (§2.1).** T1 is authoritative. T2 fills blanks or
  checks T1. If T1 and T2 differ beyond a user tolerance, the entry is
  flagged for manual review with both recorded. How often this fired is
  not reported.
- **Post-consolidation validation (§2.1, Fig. 1).** Unit normalization,
  plausibility and consistency checks, anomalies to a manual-review queue.
  As far as the paper and prompt show, this is the in-prompt checklist
  (Rule J / Section K) run by the same model, not a separate program (our
  reading). The number of flagged entries is not reported.
- **Ground truth (§2.2, §3.1).** "Manually curated values extracted from
  the same document, cross-verified with existing databases where
  available, and complemented by manually digitized values for
  graph-derived quantities." **Who curated it, how many people, whether
  they were blind to the model's output, and any agreement figure are not
  stated.** The released sheet is titled `Rephrased_Ground_truth`: 411
  shot rows × 36 fields, 2,838 blank cells (19.2%), 11,958 non-blank
  (our count). It contains values that are not in the papers (e.g. iron
  melting point 1811 K), consistent with "cross-verified with existing
  databases". A co-author's file `Spall_Strength_Database_AliShargh.xlsx`
  is released alongside; we take it to be that existing database (our
  inference from the name).
- **Scoring (§2.2).** Categorical fields: exact match after whitespace and
  case normalization. Numbers: relative error < 0.5% in canonical units.
  A blank counts as correct if the value is genuinely absent. Per-tier
  accuracy is pooled correct/total over all papers (Eq. 5).
- **Runs.** One chat-UI run per paper with Gemini 3 Pro; one with Claude
  Opus 4.5 for the closeness test; one Gemini API call per paper for 5
  papers, default sampling settings. No repeats, no variance.

## Results

- **Per-tier accuracy (§3.2–3.4, Fig. 4).**

  | Tier | Correct / total (paper's text) | Accuracy | Claude–Gemini closeness |
  |---|---|---|---|
  | T1 text/table | ~9,336 / 9,835 | 94.93% | 89.26% |
  | T2 derived | ~1,765 / 1,918 | 92.04% | 85.54% |
  | T3 figure | not given | 83.49% | 47.75% |
  | Overall | — / 11,967 | 94.69% | 88.76% |

- **Per-article (Fig. 3).** 27 of 30 papers above 90%. The three below are
  attributed to heavy figure reliance and to papers with more than about
  500 data points, where the model "must backtrack across too many
  distributed values".
- **Error types named.** Omissions under non-standard formatting;
  rounding (594 vs 590 m/s; 0.67%, which the paper calls "within the
  accepted tolerance", though its tolerance is 0.5%); a VISAR trace read
  as 48 m/s when the shot table says 54 m/s, giving σ_HEL ≈ 0.41 vs 0.45
  GPa; an axis multiplier misread (10⁵ for 10⁶); a plotted point assigned
  to the wrong shot because markers overlapped.
- **Cross-model divergence (§3.5).** Explained by one model omitting a
  value, by source ambiguity (upper vs lower HEL, both defensible), and by
  figure readings (0.45 vs 0.55 GPa for the same point). Claude's output
  was never scored against the ground truth.
- **Released comparison sheet.** `Comparison.xlsx` holds one row per
  paper per field (1,080 cells), Gemini against ground truth. 932 match as
  strings after case normalization (86.3%) and 191 of those are
  blank–blank. Many of the 148 mismatches are paraphrases ("Annealed" vs
  "Annealing", "As-received" vs "As-received Condition") or roundings
  above 0.5% (1.2 vs 1.21 GPa). Under the stated exact-match rule these
  are errors. The paper does not describe this sheet, so we do not know
  whether it is the scored sample (our observation).

## Critique / open questions

- **Against the candidates entry (item 11).**
  - *"Code: not stated."* Wrong. The prompt, ground truth, Gemini tables,
    evidence logs and a comparison sheet are released as arXiv ancillary
    files. There is no code, because the pipeline is a chat prompt.
  - *"Values tagged by source tier for traceability."* Tags are per
    column per paper, written by the extractor itself, and absorb
    defaults, model-known constants and user-supplied values (TL;DR).
  - The three accuracy figures and 11,967 / 30 match the abstract.
- **The numbers do not reconcile (our arithmetic).**
  - 9,835 + 1,918 leaves 214 T3 points out of 11,967. The paper says T3
    averages 20 per article, which is about 600. With 214, no integer
    count gives 83.49% (178 → 83.18%, 179 → 83.64%).
  - **94.69% overall is impossible under Eq. 4 with these counts.** T1
    and T2 alone pool to 94.46%, and adding lower-accuracy T3 points can
    only lower it. Pooling all three gives about 94.25%. 94.69% may be a
    mean of per-article accuracies, which the paper does not say.
  - Closeness: 89.26 / 85.54 / 47.75 pooled with the same counts gives
    87.9%, not 88.76%.
  - 11,967 is within 9 of the ground truth's 11,958 non-blank cells. If
    that is the evaluated set, correct blanks were not counted, contrary
    to §2.2 (our inference; the paper is silent).
- **The test set is the tuning set.** Errors "could be systematically
  identified through post-analysis and sanity checks applied during
  prompt refinement", and accuracy "improved iteratively as the
  instructions were refined" (§3.4, §4.1). No held-out paper is
  mentioned. The 5-paper API "100%" is on papers from the same 30.
- **Per-cell counts inflate the effective sample.** The prompt says sound
  speeds and moduli are material properties: "extract ONE common value
  for the material, not per-shot values". With about 13.7 shots per paper,
  one right or wrong constant counts about 14 times. Bibliographic fields
  (title, DOI) are also repeated per shot. Errors are clustered by paper
  and column, so 11,967 is far more than the number of independent
  extraction decisions (our inference).
- **Tier accuracy is confounded with field type.** Different fields land
  in different tiers. T2 is mostly moduli and HEL stresses, T3 mostly
  pullback velocity, spall strength and strain rate. Nothing compares the
  same field obtained from different tiers, and there is no ablation
  without the priority rule (e.g. figure-first or no ordering). So the
  paper shows that the self-reported tier **predicts** accuracy, not that
  the priority order **improves** it.
- **Ground truth and extractor share defaults.** The ground truth carries
  room temperatures and database constants, and the prompt tells the
  model to supply the same kinds of values. A default that matches the
  curator's default scores as a correct T1 extraction.
- **What does generalize (our inference).** Three things, at different
  strengths:
  - *Weak:* accuracy falls in the order text/table > derived > figure.
    It is plausible beyond materials science, but here it is one domain,
    one scored model, a tuned prompt, unequal tier sizes and confounded
    fields.
  - *Stronger:* **cross-model agreement ranked the tiers in the same
    order as ground-truth accuracy**, and its spread was larger
    (89 → 48 vs 95 → 83). Agreement needs no ground truth, so an agent can
    compute it per provenance type on a new corpus. Since a disagreement
    means at least one model is wrong, Claude's T3 accuracy is at most
    about 64% (1 − 0.5225 + 0.1651; our bound). That makes figure reading
    the least reproducible tier by a wide margin.
  - *Design rule:* provenance type is useful only if it is assigned at the
    grain of the value, by a check rather than the extractor's own
    account, and with a separate type for "default / model knowledge /
    user supplied". This paper's evidence log misses all three, and the
    ancillary files are what reveal it.
- Single runs throughout, chat-UI hidden system prompts acknowledged as a
  confound (§4.2), no cost or token counts.

## Trust signals

- **Credibility:** 2 — Johns Hopkins mechanical engineering group, ARL
  funded, arXiv preprint with no venue. Releasing the prompt, ground
  truth and model outputs is a real plus, and it is what allowed the
  checks above. But the headline overall accuracy cannot be derived from
  the paper's own counts, the Conclusion gives a different figure, the
  prompt was refined on the evaluation papers, and the artifacts
  contradict two method claims (no manual intervention; no reliance on
  parametric knowledge).
  - Not 3: those inconsistencies sit in the headline and the method
    claims, not in side results.
  - Not 1: authorship is clear and the artifacts make it checkable.

## Follow-up

- **Relevance:** 3 — useful prior art for agents extracting tables from
  technical documents. It is a worked designed-schema + per-field
  provenance pipeline with accuracy by provenance type, and its artifacts
  show where self-assigned provenance breaks. It qualifies
  [[concepts/write-time-structure-commitment]],
  [[concepts/typed-claim-partition]] and
  [[concepts/citation-anchoring]] without shifting them. Not 4: not a
  research agent, one domain, and the evaluation cannot carry a design
  rule on its own.
- **Cheap checks** with the released files:
  - Recompute per-tier accuracy from `Gemini_Tables.xlsx` against the
    ground truth with tiers taken from the evidence log, and re-split T1
    into "located in source" vs "default / standard / user".
  - Count how many T1 cells are initial temperature filled by default.
- **Candidates** (cited, not yet in the graph):
  - Polak and Morgan 2024, "Extracting accurate materials data from
    research papers with conversational language models and prompt
    engineering" (ChatExtract, Nature Communications 15:1569).
  - Khalighinejad et al. 2025, "MatViX: Multimodal information extraction
    from visually rich articles" (NAACL 2025). The figure-extraction
    benchmark this paper cites as the open problem.
  - Li et al. 2025, "Dual-LLM adversarial framework for information
    extraction from research literature" (bioRxiv). Two-model
    cross-checking, the extension §4.2 proposes.
