---
kind: paper
title: "Auditing the Winner: An Upper Bound on What Critic Disagreement Adds Beyond the Selector on SWE-Agent Trajectories"
authors: ["Joseph Morante"]
institutions: ["Algoverse AI Research"]    # author block; second contact address is susqu.edu (Susquehanna University), not listed as an affiliation
year: 2026
venue: "arXiv 2612.22849 (cs.SE), v1 2026-12-14, working draft v0.9.25 dated 2026-12-08, preprint, 37 pages"
peer_reviewed: false    # App. C records "symposium reviews" (v0.9.24) and "six peer reviews (symposium and workshop)" (v0.9.25); no venue is named
url: "https://arxiv.org/abs/2612.22849"
code_url: null    # App. H says code, pre-registration, every scored row and critic score are "in the repository"; no link is given
citations: null
source: "raw/papers/morante2026auditing.pdf"
added: "2026-12-22"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/evidence-gated-completion]]"
  - "[[concepts/programmable-evaluator-oracle]]"
  - "[[concepts/pass-at-k]]"
  - "[[concepts/hce-evaluation]]"
tags: ["silent-failure", "false-completion", "best-of-n", "selector", "reward-model", "critic-panel", "disagreement", "escalation-trigger", "llm-judge", "calibration", "correlated-errors", "selection-conditional-evaluation", "swe-bench-verified", "swe-bench-multilingual", "pre-registration", "null-result", "upper-bound", "instrument-failures", "clustered-bootstrap", "effective-sample-size", "structural-baseline", "replication", "mini-swe-agent"]
---

# Auditing the Winner: An Upper Bound on What Critic Disagreement Adds Beyond the Selector on SWE-Agent Trajectories

## TL;DR

An agent (gpt-5-mini) makes four attempts per SWE task, a 4B reward model
commits the top-scored one, and the official harness grades it. Of the
committed attempts the agent declared done, **35% (12/34) on SWE-bench
Verified and 45% (35/77) on Multilingual fail the tests** (p.6, p.14). The
proposed safeguard, the spread of four other reward models' scores on the
committed attempt, ranks those failures at **0.508 and 0.565 AUROC** and,
added to the selector's own score, changes out-of-fold AUROC by **−0.076
and −0.022**, every interval spanning zero (Table 5, p.18). The design was
pre-registered; the result is reported as an upper bound (pooled +0.12),
not as proof of no effect.

What does carry signal is a single strong LLM judge reading the patch
(0.78–0.83, p.15). Adding its score to the selector helps (+0.17 pooled,
post hoc); adding panel disagreement to the judge hurts. Individual
judgments carry information; their spread does not.

## Claims

- Silent failures are common among committed, agent-declared-complete
  trajectories (§4.1).
- Off-the-shelf critic disagreement adds no detectable information beyond
  the selector's own score, across input lengths 4k–16k, eight reward
  models from 1B to 32B, LLM judges, windowing and two selectors (§4.3,
  Fig. 4).
- Selection did not detectably concentrate failure: the committed attempt
  fails no more often than one passed over (§4.1, §6).
- The critics are stable and content-driven; the failure lies in the
  disagreement statistic, which averages away what each critic carries
  (§5).
- Neither the critics nor a linter's structural features separate passes
  from failures on this population; "the signal may not be cheaply
  available to anything" (§4.9, p.19).
- Contribution offered as reusable: evaluate an auditor on the committed
  population, against the selector's own score, with executed gold,
  clustering on the repository (p.2, p.26).

## Methods

- **Agent and pools.** mini-swe-agent 2.4.6 driving gpt-5-mini, 40-step
  limit, n = 4 candidates per instance, $0.02 per trajectory (p.4). Pilot:
  50 instances sampled, 41 generated (disk stall), 164 candidates, 138
  submitted, 34 usable committed rows, 22 resolved, 12 failed (p.6, Fig. 2).
- **Selector and panel.** Selector Skywork-Reward-V2-Qwen3-4B. Audit panel
  checkpoint-disjoint: GRM-gemma2-2B, GRM-Llama3.2-3B,
  Skywork-Reward-V2-Llama-3.2-1B, Skywork-Reward-V2-Qwen3-1.7B (p.10).
  u = sample SD of the four rank-normalized scores, norms fit on training
  repositories only (p.3).
- **Endpoint.** ΔAUROC = M(c+u) − M(c), leave-one-repository-out logistic,
  repository-clustered bootstrap (4,000 resamples). The registered 70/30
  split never held ten test positives and was replaced by LORO, declared as
  a deviation (p.3, p.24). Three post-hoc estimators sit beside it,
  including an unfitted unit-weight sum (p.17).
- **Registration.** Population, positive class, metrics, predictions and a
  stopping rule committed before any gold existed (commit f84910c, 23 Sep
  2026); later analyses added as dated amendments, 46 commits on the file
  (p.3–4). Non-registered analyses are labelled (pooling, review budgets,
  single-judge checks, taxonomy, static analysis; p.24).
- **Replication.** SWE-bench Multilingual: 114 instances, 41 repositories
  in nine languages, 456 trajectories, 77 analysed rows over 37
  repositories (30 empty patches, 7 ungradable), floor of 20 positives
  pre-registered (p.14).
- **Amendments tried on the pilot** (Table 7, p.34): submission window,
  patch in view, a code-trained critic (AceCodeRM-7B and 32B), the
  proposal's named 8B critic as selector, true 16k context, three gpt-5
  family LLM judges, execution-aware input, pruned overlapping windows
  (u_max).
- **Controls.** Unselected-candidate arm (one passed-over candidate graded
  per instance, 31 and 71 pairs; p.6); gpt-5 as a stronger selector over
  620 re-scored candidates for $13 (p.16); a capable-agent axis with
  DeepSeek-V4.1-Flash (App. G); test–retest of critic scores (§5);
  label-contamination check (§4.10); 12–18 static-analysis features (§4.9).
- **Cost.** Pilot generation $3.65; replication $18.30 + ≈$8 (App. A,
  p.31). Laptop, Colima VM, free Kaggle T4s, Modal.

## Results

- **Silent-failure rate.** 35.3% [21.5, 52.1] on Verified, 45.5% on
  Multilingual (p.6, p.14). On HumanEval+ the same pipeline gave 8% (p.6).
  Failure is harness-defined; 84 of 111 analysed rows are guarded by
  exactly one FAIL_TO_PASS test (p.10).
- **What the failures are (Table 2, p.11).** Of 47: 29 made no progress and
  broke nothing; 8 broke something without fixing the bug; 5 fixed the bug
  and broke something else; 4 partial; 1 patch did not apply. No class is
  detected by u; the only class with ten positives gives 0.534
  [0.367, 0.697] (p.10).
- **The registered endpoint (Table 5, p.18).**

  | Estimator | Verified | Multilingual | Pooled (post hoc) |
  |---|---|---|---|
  | LORO logistic (registered) | −0.076 [−0.16, +0.08] | −0.022 [−0.13, +0.08] | −0.030 [−0.10, +0.04] |
  | 5 clustered folds | −0.189 [−0.28, +0.07] | −0.018 [−0.08, +0.05] | −0.014 [−0.09, +0.07] |
  | Unit weights, no fitting | −0.030 [−0.17, +0.25] | +0.048 [−0.07, +0.18] | +0.013 [−0.07, +0.12] |

  Raw selector AUROC(−c): 0.621 Verified, 0.560 Multilingual (Table 5).
  The +0.12 bound exceeds the +0.05 the project had declared actionable
  (p.1).
- **Disagreement alone.** AUROC(u) 0.508 Verified, 0.565 [0.43, 0.71]
  Multilingual (p.10, Table 4). Five other functions of the same panel
  scores reach at most 0.601 (Table 10, p.35).
- **The one positive that did not travel.** Pruned overlapping windows,
  u_max = 0.686 on the pilot, clearing all three registered bars (p.13);
  free permutation p = 0.04, within-repository p = 0.21. On Multilingual
  0.541 [0.40, 0.68], within-repository p = 0.53 (p.14).
- **A ruler beats the critics, on one benchmark.** Lines added 0.665 and
  step count 0.657 on the pilot, above every 4k reward model (Fig. 7,
  p.20). On Multilingual lines added falls to 0.508 [0.35, 0.65] (p.14).
  Static-analysis features: net lines added 0.705 [0.51, 0.94] on Verified,
  0.536 on Multilingual; a LORO logistic over all features 0.644
  [0.49, 0.78] on Multilingual and 0.436 [0.19, 0.60] on Verified (p.18).
- **Single critics vs their spread (§4.6, p.15).**

  | Signal | Verified | Multilingual |
  |---|---|---|
  | gpt-5 judge, patch in view | 0.720 | 0.662 [0.54, 0.78] |
  | gpt-5-mini judge | 0.752 | 0.604 |
  | gpt-5 trio disagreement | 0.528 | 0.514 |
  | Best single RM at 16k | 0.712 (1B) | 0.577 |
  | gpt-6-luna / gpt-6-sol, best | 0.826 [0.77, 1.00] | 0.776 [0.68, 0.87] |
  | gpt-6 pair disagreement | 0.41 | 0.41 |

  A five-judge panel's disagreement gives 0.44 on 35 positives (p.15).
- **Judges rank better than they know.** Stated resolve probabilities
  average 0.66–0.84 against actual rates of 0.55–0.65; ECE 0.16–0.34;
  several Brier scores at or worse than always answering 50% (p.15).
- **Post hoc, a strong judge helps and disagreement hurts (Table 9, p.35).**
  gpt-6-sol added to the selector: +0.14 [−0.02, +0.28] Verified, +0.18
  [+0.10, +0.28] Multilingual, +0.17 [+0.10, +0.25] pooled. Panel u added
  to that judge: −0.07 [−0.15, +0.01] pooled with fixed weights, −0.06
  [−0.10, −0.02] with the logistic.
- **Selection did not concentrate failure (Fig. 3, p.6, p.9).** Committed
  vs passed-over failure rate 0.29 vs 0.32 (Verified), 0.42 vs 0.47
  (Multilingual); differences −3 [−21, 0] and −4 [−11, +3] points. The
  selector's score ranks failures at 0.81 [0.74, 1.00] among rejected
  candidates and 0.61 among committed ones on Verified (paired gap +0.20
  [+0.03, +0.57], post hoc, nine repositories); on Multilingual it has no
  signal in either arm (0.43, 0.51).
- **Stronger selector (gpt-5, §4.7, p.16–17).** Pool AUROC 0.712 and 0.706;
  committed attempts fail less than random (0.258 vs 0.323; 0.421 vs
  0.505). The "selection consumes the selector's signal" bar fails (gap
  0.035 on Multilingual, committed above pool on Verified). AUROC(u) 0.591
  [0.47, 0.70]; endpoint +0.012, −0.024, −0.018 [−0.11, +0.07].
- **Mechanism (§5, p.20–22).** Test–retest r = 0.98–0.99 on reformatted
  windows; adjacent windows correlate 0.20–0.56. A two-way decomposition
  puts 29–44% of variance in a shared trajectory level and 56–71% in
  critic-by-trajectory residual, which is what u measures. All 35
  four-member panels from seven RMs have pairwise error correlation 0.71–0.89
  (Verified) and 0.74–0.84 (Multilingual), at the floor any label-sharing
  critics would show; within that range error correlation does not predict
  panel AUROC (partial r −0.11, +0.08). A unit-weight sum of the four
  standardized scores ranks failures at 0.57 and 0.59 against 0.50 and
  0.57 for their spread (p.22).
- **At a review budget (Table 8, p.34).** Flagging the top 20% by u catches
  3 of 12 failures on Verified (7 reviewed) and 8 of 35 on Multilingual (15
  reviewed); the selector's own score catches 4 and 10.
- **Seven instrument failures (Table 1, p.5).** Each would have produced a
  publishable-looking number: a sandbox flag that made every trajectory
  fail; an LLM-judge selector with three distinct scores over 640
  candidates, so best-of-16 was first-draw in 39 of 40; image pulls failing
  41/41; a power function giving ≈0.40 under the null; truncated repository
  names corrupting the held-out split; rank normalization leaking test rows;
  and a selector-axis population keyed to the wrong selector, giving
  +0.375 [+0.21, +0.52] against a correct +0.012. Adopted rule: a rate of
  exactly 0% or 100%, or a statistic that cannot move, is an instrument,
  not a result (p.4).
- **Label contamination (§4.10, p.19).** 6.2% of passes touch none of the
  reference patch's files; on reading, 1 in 64 (1.6%) is unclear. Dropping
  or relabelling them moves no endpoint cell positive.
- **Capable agent (App. G, p.36).** DeepSeek-V4.1-Flash fails 0.200 of
  attempts against 0.579 for gpt-5-mini at 100 steps, but no critic cleared
  the registered selector bar of 0.65 (gpt-5 0.552; RMs 0.419–0.523), so
  that cell is descriptive only: AUROC(u) 0.544 and 0.502.

## Critique / open questions

- **"Beyond the selector" is close to "beyond nothing" on half the data.**
  The 4B selector has no signal on Multilingual (0.43 and 0.51 by arm) and
  0.621 on Verified. The paper says so (p.23); the abstract does not. The
  stronger gpt-5 selector does rank failures (0.71), and the null holds
  there too, but only under its own registered bars (p.17).
- **The abstract's "critics' judgments carry information" holds for LLM
  judges reading the patch, not for the reward models that made up the
  panel.** Every RM that looked useful on Verified fell to chance on
  Multilingual (best 0.577, named 8B 0.465, code-trained 0.356; p.14). So
  the paper tests disagreement among weak critics and finds what Kohli's
  correlated-errors result predicts; it does not test disagreement among
  strong judges at scale (the gpt-6 pair is post hoc, n = 47).
- **"Adding disagreement to that judge lowers it" is firm under one
  estimator.** Fixed weights give −0.07 [−0.15, +0.01]; only the logistic
  excludes zero (Table 9). The +0.17 gain itself is post hoc, its Verified
  interval includes zero, and the judge saw the patch.
- **The title's winner's-curse framing outruns the data.** Selection did
  not concentrate failure with either selector. What was observed is the
  selector knowing less about its picks (0.81 → 0.61) on one benchmark,
  post hoc, nine repositories. The abstract does not imply concentration,
  but a reader of the title would expect it.
- **Small and weak.** 47 positives in total; single-AUROC intervals ±0.25
  and ±0.14 (p.23); about 25 uncorrected analyses on the 12 pilot
  positives, with the replication treated as the correction. The agent is
  gpt-5-mini at 40 steps; a 15.9% step-limit hit rate and 17.7% empty
  patches shape the population (p.6). The author estimates equivalence
  would need about five times the failures (p.26).
- **Failure type limits the claim.** Two thirds of failures are quiet
  no-ops, and most labels rest on one test. Failures tests cannot see
  (unauthorized actions, ignoring instructions) were out of scope;
  disagreement may do better there (p.23).
- **Off-the-shelf critics only.** Trained trajectory verifiers and
  failure-prediction monitors (refs [39], [45], [51]) are explicitly not
  tested (p.16).
- **Strength of the record.** Dated pre-registration, results that
  overturned the author's own positive (u_max) reported in full, four
  estimators shown where they disagree in sign, and a claim history in
  which every revision narrowed the claim (App. C). The author warns
  readers to discount for having chosen the analyses (p.32).
- **Beside [[literature/papers/pandit2026premortem]].** Both find single
  LLM judges modestly informative (there 0.60–0.73 AUROC on plans; here
  0.66–0.83 on patches) and both find execution is what catches broken
  work (there build-and-test flags 4 of 5; here the harness is the gold
  and nothing model-based reaches it). Both find stated confidence a poor
  guide: Pandit's proposer confidence is at chance; here judges rank well
  but are overconfident by 0.16–0.34 ECE. Pandit screens before running;
  this audits after selection, so together they bracket the loop.
- **Beside [[literature/papers/kohli2026nine]].** Kohli measures few
  effective votes in judge panels; this paper measures panel error
  correlation 0.71–0.89 on a selected population and shows the spread
  statistic carries less than a plain sum of the same scores.

## Trust signals

- **Credibility:** 3. On the rubric's external signals alone this is a 2:
  single author (Algoverse AI Research), unreviewed arXiv working
  draft, no repository link. Raised one for a commit-dated pre-registration
  with declared deviations, an out-of-sample replication on 37 repositories
  that the author let overturn his own positives, seven disclosed
  instrument failures, and claims stated as bounds rather than as
  equivalence.

## Follow-up

- **Relevance:** 4. Material new evidence for
  [[concepts/evidence-gated-completion]] and
  [[concepts/programmable-evaluator-oracle]]: on a best-of-n harness, a
  third to a half of committed "done" attempts fail, critic-panel
  disagreement does not flag them, and the paper supplies a reusable
  selection-conditional test for any proposed auditor. Coding agents, not
  research agents, so held from 5.
- **For this box (our inference).**
  - Do not use spread across judges or reward models as an escalation
    trigger for "done" claims. If a model check is used, use one strong
    judge reading the artifact, as a ranking for review, and recalibrate
    before reading its probability.
  - Run the tests. Nothing model-based here approached the harness.
  - Any proposed auditor of a selected output should be validated on the
    selected population, against the selector's own score, with a dumb
    structural baseline (diff size, step count) and a second benchmark
    before it is trusted.
  - Treat a 0% or 100% rate, or a statistic that cannot move, as an
    instrument fault first.
  - Count repositories, not instances: at ICC 0.033–0.053 SWE-bench
    Verified's 500 instances are an effective 64–95 (p.23).
- **What would change this note:** the same protocol with a trained
  trajectory verifier as selector or auditor; a capable agent whose
  selector clears the 0.65 bar; enough failures (about 5× here) to
  establish equivalence; the repository link.
- **Candidates** (cited, not in the graph): Advani 2026 (false success in
  LLM agents, arXiv 2606.09863); Rahman et al. 2026 (Scout, hidden-failure
  locator, arXiv 2609.17930); Shum et al. 2025 (SWE-RM, arXiv 2512.21919);
  Wang et al. 2026 (fail-fast prefix monitor, arXiv 2608.03222); Afrin and
  Shihab 2026 (evaluator ensembles under reward hacking, arXiv 2608.08002);
  Hossain et al. 2026 (error dependence in judge consensus, arXiv
  2609.22512); Shu 2026 (arXiv 2608.06940, 2609.26145).
