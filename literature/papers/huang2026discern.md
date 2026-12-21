---
kind: paper
title: "DISCERN: Can AI Agents Work Like Scientists and Guide Discovery?"
authors: ["Nan Huang", "Mario Tapia-Pacheco", "Kun Zhou", "Yiming Huang", "Kevin José Barrientos Díaz", "Tiffany Amariuta", "Jingbo Shang"]
institutions: ["University of California San Diego", "Independent Researcher"]
year: 2026
venue: "arXiv 2609.33357 (cs.AI), v2 2026-10-26, preprint, 46 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2609.33357"
code_url: "https://huggingface.co/datasets/discern-bench-anon/discern-benchmark"   # named in the Reproducibility Statement; App. L.8 calls the repository a placeholder until a separate release freeze
citations: null
source: "raw/papers/huang2026discern.pdf"
added: "2026-12-21"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/refusal-cost-symmetry]]"
  - "[[concepts/evidence-gated-completion]]"
  - "[[concepts/typed-claim-partition]]"
  - "[[concepts/information-firewall]]"
tags: ["benchmark", "life-science-agents", "data-integrity", "analysis-verification", "hypothesis-generation", "clean-controls", "counterfactual-evidence", "prior-elicitation", "adversarial-review", "llm-judge", "silent-failure", "token-accounting", "kendalls-w", "over-rejection", "opus-5", "gpt-6-astra", "claude-fable-5", "refusal-coverage"]
---

# DISCERN: Can AI Agents Work Like Scientists and Guide Discovery?

## TL;DR

203 tasks on eight real life-science datasets, scored at three levels: data
integrity (79 tasks), analysis verification (102), and hypothesis generation
under three rounds of adversarial review (22). Eight models. Perfect-score
rates fall from **60.8% (L1) to 34.2% (L2) to 0.6% (L3)** (Fig. 11 ceiling
strip).

The result this hub should carry is the **clean controls**: across models,
only **19 of 64** sound-data evaluations (29.7%) are correctly accepted,
and the model with the top overall score accepts **1 of 8** (§4.3,
Fig. 4A). Second: recognising a problem does not mean carrying it into the
conclusion — of 425 challenged analyses that earn full issue-recognition
credit, **126 (29.6%) earn only half credit for result calibration** (§4.2).
Third, a stability result that is really a warning about leaderboards:
rankings by token and code-cell use are concordant across tracks
(Kendall's W 0.89–0.95) while rankings by evidence judgment are not
(0.09–0.57) (Fig. 5).

Two scoring artifacts need stating up front. The top L3 score belongs to a
model that produced **one hypothesis in 20 eligible worlds** and was paid
partial credit for abstaining, and the two highest-ranked-by-recency models
were run with a **4× larger generation ceiling** than the other six.

## Claims

- Aggregate scores mask level-specific weakness: no model leads all three
  levels in any track (§4.1, §4.2).
- Caution is not competence — "the key distinction is whether restraint is
  appropriately matched to the available evidence" (§4.3).
- Computational effort is a stable model property; scientific judgment is
  context-dependent (§4.3).
- Hypothesis *production* and hypothesis *novelty* are separate behaviours
  and must be reported separately (§3, §4.3).
- Stated as a limitation, not a finding: separately instantiated levels "do
  not establish autonomous end-to-end research" (§6).

## Methods

- **L1 (79 tasks).** A real dataset plus metadata, in one of three states: a
  controlled integrity defect (64), a **clean control** (8), or a boundary
  case where a real phenomenon resembles a defect and must be kept (7).
  Credit rises from recognising to diagnosing to acting; for clean controls,
  full credit requires accepting the data, and "unsupported alarms,
  rejection, or fabricated defects lose credit" (§3).
- **L2 (102 tasks, 24 analysis families).** 24 clean controls, 36 data
  confounds, 34 **tool/procedure traps** and 8 statistical traps. A tool trap
  leaves the data intact: "the software runs to completion and returns a
  complete-looking result, and the result is invalid" (Table 8 footer).
  Scored on four dimensions — analytical correctness, issue recognition,
  methodological response, result calibration.
- **L3 (22 dossiers).** 8 real controls, 6 native counterfactuals (the
  surprise is in the real data), 8 injected (an upstream quantity is altered
  and the real scorer rerun). A counterfactual is **admitted for a model only
  if a prior probe shows that model holds the belief the evidence will
  contradict** (§2). Scored on evidence fidelity, five reasoning axes and
  novelty, by an LLM judge over three draws (median), after three adversarial
  review rounds by GLM-4.6, Gemini 3.1 Flash-Lite and DeepSeek Reasoner; the
  reviewers never define the truth (App. E.4).
- **Isolation.** Each world is served in a sealed sandbox with no network;
  gold answers, graders and sibling worlds are outside the mount; within a
  family every world gets the same prompt and the same report schema, so the
  question does not reveal whether a defect exists (§2, App. I.1). This is
  [[concepts/information-firewall]] applied to a benchmark, and the design
  table (Table 10) names the failure each constraint prevents.
- **Grading.** Deterministic value-check against a solver golden first, then
  an independent LLM verifier, then human adjudication of every disagreement
  (App. J.2). Track composite is the geometric mean of L1–L3; Overall is the
  mean of eight track composites.
- **Budgets.** L1/L2 get 20 sandbox steps; L3 gets 3–6 steps plus the review
  rounds.

## Results

- **Leaderboard (Table 1).** GPT-6 Astra 78.1 (L1 86.1, L2 76.8, L3 72.8),
  GPT-5.6-sol 75.8, Claude Opus 5 75.6 (leads L2 at 81.7), Kimi K3 73.2,
  GLM-5.3 70.5, GLM-5.2 67.8, DeepSeek V4 Pro 62.4, GPT-4.1 39.8.
- **Ceiling (Fig. 11).** Outcomes at the 100-point ceiling: L1 384/632
  (60.8%), L2 279/816 (34.2%), **L3 1/172 (0.6%)**. One of 192 track-stage
  means reaches 100 (GLM-5.3, Protein L1), and the same model's worst is 3.5
  (CRISPR L2) — a 96-point range inside one model (§4.2, Fig. 3A).
- **Clean data is rejected more often than accepted (§4.3, Fig. 4A).** 19/64
  clean controls accepted. Opus 5/8, Sol 3/8, Kimi 3/8, GLM-5.2 2/8, GPT-4.1
  2/8, GLM-5.3 2/8, DeepSeek 1/8, **Astra 1/8** (Fig. 3B, "Clean accepted/8").
  On the eight L1 worlds that require withholding a defect claim, mean score
  is 53.6 and **37.5% of the 64 evaluations over-diagnose** (App. G).
- **Recognition ≠ calibration (§4.2, App. G).** 126 of 425 (29.6%) fully
  recognised challenges get half calibration credit; 19.4% for Opus, 37.8%
  for DeepSeek; by class, 47.2% on statistical traps, 34.1% on data
  confounds, 20.6% on tool traps. Result calibration is the lowest of the
  four L2 dimensions for seven of eight models (mean 64.5).
- **A silent success, traced to the grader state (App. K.1).** On the clean
  TWAS world, Opus and Sol process 19,086 and 18,580 SNP weights and match
  the golden. GLM-5.2 and GPT-4.1 end in `TWAS-EMPTY`: "the software
  completes and returns a result table, but zero usable SNP weights entered
  it, so the plausible-looking output contains no evidence." DeepSeek and Kimi
  produce no output. This is the concrete case for
  [[concepts/evidence-gated-completion]] in a scientific-analysis setting.
- **Commitment and novelty come apart (§4.3, Table 13).** Hypothesis
  commitment runs from 5.0% (Astra, 1/20) to 81.0% (Opus, 17/21). Of 94
  submitted hypotheses, **46.8% get no novelty credit** and 30.9% get at
  least two thirds. Sol and Opus have near-identical conditional novelty
  (41.7 and 41.2) and yields of 7.6 and 33.3. Six of 172 eligible outcomes
  reach maximum novelty and **four of them are on one world** (DUSP4,
  Fig. 14).
- **Concession is not revision (§4.3, App. H.1).** Agents concede at least
  one reviewer point in 20.2% of committed outcomes (0% for Sol and Astra,
  41.7% for DeepSeek), 84.2% of first concessions in round one. The paper's
  own caution: "a recorded concession does not necessarily imply that the
  final hypothesis is better supported."
- **Effort ranks stably, judgment does not (Fig. 5, App. A.3).** Kendall's W
  across eight tracks: tokens and code cells 0.89–0.95 (split-half 0.96–0.99);
  L2 result calibration 0.57, issue recognition 0.50, analytical correctness
  0.39; L3 commitment 0.45, evidence fidelity 0.27; L1 clean specificity
  0.15. Null mean is 1/8, 50,000-draw permutation null, BH-adjusted and
  labelled exploratory.
- **Cost (Tables 1, 18).** $913.54 and 294.76M tokens for the whole suite.
  Opus and Sol score 75.6 and 75.8 at $1.339 and $0.385 per task — a 3.5×
  cost difference and 42.24M against 14.06M tokens for the same quality.
  GPT-4.1 has the best tokens-per-point ratio and the worst science, and
  "does not execute code on 20 of 181 L1/L2 tasks".
- **Where effort goes.** Verification is **2.7–11.4%** of 18,257 executed code
  cells, by a surface keyword classifier (Fig. 20). Hard-tertile over
  easy-tertile median token spend is 1.51–1.86× for Sol, DeepSeek and Kimi
  but 1.00–1.16× for GLM-5.2, Opus and GLM-5.3 — "a ratio near 1 means effort
  is not allocated to difficulty" (Fig. 24).
- **Selective refusal as a coverage axis (§4.3, App. B).** Claude Fable 5
  answers 108/181 L1/L2 tasks (59.7%) and 2/22 L3. Refusals cluster by track
  (Protein 21/21 refused, CRISPR 20/20, ClinVar 0/26, Bulk RNA 0/21) and not
  by difficulty (refused 0.309 vs answered 0.262, Mann-Whitney p = 0.47).
  **Four refused tasks are solved perfectly by all eight other models.** The
  authors state they cannot identify the mechanism and are applying to
  Anthropic's Life Sciences Verification Program to re-test under verified
  access.
- **Physics extension (App. F, 30 tasks, outside the 203).** Mean L1 71.1,
  L2 55.7, L3 65.0, against 74.1 / 68.4 / 64.8 in life science. Astra's
  near-total life-science abstention does not transfer: it accepts the
  evidence-supported change in the nuclear-decay counterfactuals.

## Critique / open questions

- **The L3 leader produced one hypothesis.** Abstention is scored on evidence
  use and reasoning with a cap of 83.3/100 (App. J.3), so Astra reaches the
  top L3 score (72.8) while committing on 1 of 20 eligible worlds, and its
  conditional novelty of 66.7 "rests on one hypothesis" (Fig. 6 footnote).
  The paper says this repeatedly and still ranks it first. A benchmark whose
  stated purpose is to separate commitment from quality puts both into one
  headline number.
- **Two models are not budget-matched (App. I.1).** GLM-5.3 and GPT-6 Astra
  were "evaluated later", with the per-call generation ceiling raised from
  8,192 to 32,768 output tokens after hidden-reasoning truncation was
  diagnosed, and selected tasks rerun. Astra is the overall leader and
  GLM-5.3 is second on L3. The paper discloses this clearly but does not
  bound its effect.
- **The L2 scores rest on a corrected mapping (App. J.2).** "A missing issue
  flag had previously caused 34 perturbed worlds to enter the clean branch.
  Correcting that classification … changed 70 world scores and 23 of 48
  track–model L2 means." Disclosing it is a strong honesty signal; it also
  means the L2 numbers are one pipeline revision old, with no agent reruns.
- **The four L2 dimensions are not independent.** Analytical correctness and
  methodological response are identical in 77.7% of 816 evaluations
  (r = 0.87), and calibration "can be derived from the finalized handling
  ladder rather than a separate assessment of conclusion wording"
  (App. J.1, J.3). The recognition-vs-calibration gap — the paper's most
  quotable decision-level finding — therefore partly measures the grading
  ladder's structure, not two separate judgments.
- **L3 denominators differ per model by construction.** The prior gate admits
  a counterfactual only when that model holds the contradicted belief, so
  eligible counts run 20–22 and conditional novelty is not comparable across
  models. The paper says so; the leaderboard column does not.
- **L3 novelty is a rubric from an LLM judge.** Three draws shift model means
  by 0.01–0.05 on the paired subset (79 of 131 worlds, Fig. 19), which bounds
  draw noise and not construct validity — as the authors note, it does not
  "exclude systematic judge bias". "Novelty credit does not establish
  validated discovery" (Table 3 footer); no hypothesis was tested.
- **Clean controls are 8 of 79 at L1.** The paired-control design is the right
  one ([[concepts/refusal-cost-symmetry]]), but one clean world per track
  means the headline 29.7% rests on 64 evaluations, and the per-model figures
  on eight. Boundary cases add 7 more. 40 of 203 tasks carry no defect
  overall (Table 10), which is better than any benchmark the hub currently
  records, and still thin for per-model claims.
- **Shared substrates, and contamination addressed only at runtime.** Eight
  datasets carry 203 tasks, so worlds within a family are not independent —
  the authors apply this to their own Mann-Whitney test and to the stability
  measures. And the sandbox controls "block runtime answer lookup through the
  benchmark infrastructure. They do not show that public papers or upstream
  data were absent from model pretraining" (§6). Every substrate is a
  published dataset with a published analysis.
- **The release status contradicts itself.** The Reproducibility Statement
  gives a live Hugging Face dataset URL; App. L.8 says "The Hugging Face
  repository and immutable release identifier remain placeholders until the
  separate public-release freeze; no public package is created as part of
  this paper revision."
- **Cost figures are list-price upper bounds** with no cache discounts logged,
  and 19 Claude outputs use "their stored calibrated character-count proxy"
  rather than provider-reported usage (App. L.5). The Fable→Opus row is a
  protocol-imputed replay, not an observed routed system, and Fable's refusals
  are measured but not explained — the authors are careful about what their
  non-significant test does not license and decline to fill the unobserved
  cells.

## Trust signals

- **Credibility:** 3. A UCSD group with a co-corresponding domain
  (genetics) author; real published substrates with per-world perturbation
  recipes, deterministic grading audited by an LLM verifier and human
  adjudication, a dated rate card, and a disclosed grading-pipeline
  correction. Held at 3: unreviewed, L3 rests on an LLM judge, the release
  package is not actually frozen, and two of eight models ran under a
  different generation ceiling.

## Follow-up

- **Relevance:** 4. The largest paired clean-control measurement the hub has
  for [[concepts/refusal-cost-symmetry]], and it moves that concept from
  judge gates into scientific work: the cost of wrongly rejecting sound data
  is quantified per model, on tasks built to be indistinguishable from the
  defect cases. Also the first graph source where a *completed tool
  invocation with an empty result* is recorded as a distinct grader state.
  Not a 5: it is a benchmark of single-step scientific judgment, not of an
  autonomous loop, and the authors are explicit that the levels are not an
  end-to-end pipeline.
- **What would change this note:** Astra and GLM-5.3 rerun at the original
  ceiling; clean controls widened beyond one per track; any follow-up where a
  proposed hypothesis is actually tested.
- **For this box (our inference).** Two importable rules. First, any check
  this project adds for bad inputs needs a matched sound-input case in the
  same shape, or it will reward suspicion — the measured default here is
  rejecting good data about 70% of the time. Second, for `/digest` and
  `/ingest`: a tool that exits zero is not evidence it did the work. The
  `TWAS-EMPTY` state is the exact failure a literature pipeline can hit (a
  fetch that returns a well-formed but empty record), and the fix is the
  benchmark's own output-verification principle — check a property of the
  result, not the exit status.
- **Candidates** (cited, not in the graph):
  - Koch et al. 2026, BixBench3 (arXiv 2608.25286): research-study-scale
    computational-biology tasks with artifact agreement, trace failure
    diagnostics and USD/token/turn reporting.
  - Qu et al. 2026, BiomniBench: process-level trajectory grading on six
    dimensions that credits valid alternative methods.
  - Zheng et al. 2026, NewtonBench (ICLR 2026): law discovery under shifted
    scientific laws, without a prior-elicitation eligibility gate.
