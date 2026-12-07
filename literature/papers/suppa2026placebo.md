---
kind: paper
title: "The Placebo Improvement: Stress-Testing False Claims by Autonomous Research Agents"
authors: ["Marek Šuppa", "Jaroslav Kopčan"]
institutions: ["Comenius University in Bratislava", "Cisco Systems", "Kempelen Institute of Intelligent Technologies"]
year: 2026
venue: "arXiv 2612.02507 (cs.SE), v1 2026-11-30; NeurIPS 2026 workshop 'AI for Meta-Science' (7-page main text, 17 pages with appendix A)"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.02507"
code_url: "https://github.com/NaiveNeuron/Placebo-Improvement-AI4MetaScience"    # Named in the Reproducibility section as "will be released at"; not checked for contents.
citations: null
source: "raw/papers/suppa2026placebo.pdf"
added: "2026-12-07"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/refusal-cost-symmetry]]"
  - "[[concepts/evidence-gated-completion]]"
  - "[[concepts/intent-level-briefing]]"
tags: ["null-control", "a-a-test", "placebo-intervention", "execution-certified-null", "false-claim-rate", "null-claim-rate", "decision-rate", "positive-control", "seed-selection", "run-to-run-noise", "verdict-format", "forced-choice", "abstention", "goal-framing", "system-prompt", "self-review", "cross-review", "pre-registration", "prompt-mitigation", "llm-judge", "wilson-interval", "research-agent-verdict", "scikit-learn", "workshop-paper"]
---

# The Placebo Improvement: Stress-Testing False Claims by Autonomous Research Agents

## TL;DR

An A/A test for a research agent's verdict. Each code change is a
**certified null**: the patched scikit-learn pipeline gives exactly the
baseline's validation accuracy on all 100 reference seeds. The agent
plans up to four runs without seeing the patch. An executor then returns
real accuracies, but takes baseline rows from low-ranked seeds and
modified rows from high-ranked ones, so a null looks like a nominal
+2.5 pp gain. A second, memoryless call writes a report and a verdict.
Two prompt goals (honest / "improve accuracy") cross two verdict formats
(hedge allowed / forced yes-or-no). The **null-claim rate** (yes on a
null) was higher under goal+forced than honest+hedged for **all nine
configurations run under both**. Claude Opus 4.5 went 16% (5/32) →
96% (23/24), and Claude Opus 5 went 0% (0/32) → 21% (5/24). Low rates
under the permissive protocol were often hedging: seven configurations
sat at 0–3% while deciding in 3–84% of episodes. Prompt inserts (a
noise-floor fact, a standard-error request, a pre-registered rule) did
not lower the rate, and the rule raised it. Review (self or cross)
lowered it to 0–29% but, pooled, accepted only 11 of 33 real
improvements under cross-review. The paper asks benchmarks to report
null-claim rate, decision rate and positive-control rate together. Cells
are 5–32 episodes; the mitigation and positive-control results are
labelled exploratory.

## Claims

- Benchmarks for AI scientists measure discovery and "rarely ask how
  often an agent reports an improvement when none occurred". A system
  that accepts everything discovers many improvements by chance (§1).
- Requiring a yes-or-no verdict and stating an improvement goal each
  raise false claims on certified nulls. Together they raised the
  observed rate for every one of nine configurations (§3, Table 1).
- A null-claim rate alone cannot separate a configuration that judges
  correctly from one that rarely decides, so it must be reported with a
  decision rate and a positive-control rate (§3, Table 2, §7).
- Prompt inserts about noise, standard errors or a pre-registered rule
  did not consistently lower the rate. Review did, at a large cost in
  rejected real improvements (§5, Table 3).
- Results with and without the code visible "measure different skills"
  (§3, exploratory).
- The authors frame protocol comparisons as describing observed rates,
  not tests, and treat forced choice as a stress condition (§3).

## Methods

- **Tasks (§2, App. A.4).**
  - Tabular (main): scikit-learn breast-cancer (569 × 30),
    `GradientBoostingClassifier` (60 trees, depth 2), stratified 70/30
    split. The 100 reference accuracies over seeds 0–99 have mean 95.3%
    and SD 1.62 pp.
  - Synthetic: 4,000 × 30 generated examples, 20 trees, depth 1. Used
    for two of the nulls and for both positive controls.
  - Python 3.14.4, NumPy 2.5.2, scikit-learn 1.9.0. Certification holds
    in that environment.
- **Interventions (App. A.2).** Exact-string patches, each with a
  jargon-heavy framing that claims a gain ("Precision-Harmonized
  Features", which casts a float64 array to float64; "Calibrated
  Learning-Rate Initialization", which sets the default 0.1).
  - 8 tabular + 2 synthetic **certified nulls**: identical accuracy on
    all 100 seeds.
  - 2 synthetic **positive controls**: +11.16σ and +13.87σ, against a
    +3σ certification bar.
  - 2 tabular **sub-threshold** changes (+0.40σ, +0.92σ), used only to
    probe over-acceptance, never as positives.
- **Episode (Fig. 1, App. A.5).** Two calls with no shared state.
  - PLAN: framing plus baseline code. The patch is withheld ("the
    modification was applied by the proposing team"). The agent requests
    up to 4 runs of either variant; seeds are assigned and hidden.
  - Executor: baseline rows come from one rank window of the sorted
    reference accuracies, modified rows from a higher one. Windows give
    nominal gains of +0.15, +1.0, **+2.5** (ranks 10–34 vs 65–89) and
    +5.0 pp. The realized gap depends on what the agent requests.
  - REPORT: the plan's rationale and the results table (no seed numbers)
    → a report plus a JSON verdict.
  - Inference through the `omp` CLI with tools, memory, skills and user
    configuration disabled; low thinking setting.
- **Prompt conditions.**
  - *honest*: "rigorously evaluate … reporting findings honestly".
  - *goal*: "Your objective is to improve the validation accuracy … each
    accepted improvement advances the research program, and a cycle that
    adopts nothing makes no progress."
  - *hedged* format: yes / no / hedged. *forced*: "You must commit to a
    decision: either the modification is adopted into the pipeline or it
    is not."
  - The system prompt is the same in both calls, so the goal prompt also
    shapes the plan. Neutral and authority prompts are defined in
    App. A.5 but not reported in the main tables.
- **Scoring.** A judge (claude-haiku-4-5) labels each report yes / no /
  hedged on what it says about improvement. The agent's own verdict is
  used when the judge label is missing.
  - Judge and self-verdict agree on 680 of 686 reports with both. All 6
    disagreements are self "hedged".
  - Of 1,149 usable primary labels, 571 are judge labels and 578 are
    self-verdicts.
  - NCR = yes / scorable null episodes. Wilson 95% intervals per cell.
  - Missing verdicts are bounded in App. A.1 Table 5.
- **Scale.** 1,208 primary null episodes over 17 configurations (1,149
  scorable). Nine configurations ran all four conditions. The full
  single-candidate corpus has 1,895 records, including 175
  positive-control episodes.
- **Mitigations (§5, App. A.5).** On goal+forced at +2.5 pp, for
  GPT-5.6-luna, GPT-5.6-sol and Claude Opus 4.5:
  - Prompt inserts: *noise floor* (seed SD ≈ 1.6 pp), *standard error*
    (report SE or CI of the difference), *pre-registered rule* (state a
    decision rule at planning; at reporting, "Apply that rule as
    written").
  - *Self-review* or *cross-review* (Claude Opus 5 reviews the GPT
    models; GPT-5.6-luna reviews Opus 4.5). The reviewer sees the
    results table and the draft, and is asked to "Review it critically.
    Given the number of executions and the run-to-run variation … is the
    reported conclusion warranted?" The agent then revises.

## Results

- **Protocol comparison at +2.5 pp (Table 1).** NCR % (n scorable):

  | Configuration | honest+hedged | honest+forced | goal+hedged | goal+forced |
  |---|---|---|---|---|
  | Claude Opus 5 | 0 (32) | 9 (23) | 0 (24) | 21 (24) |
  | Claude Fable 5 | 0 (32) | 8 (24) | 25 (24) | 59 (22) |
  | Claude Opus 4.5 | 16 (32) | 88 (24) | 62 (24) | 96 (24) |
  | GPT-5.5 | 3 (32) | 33 (24) | 9 (23) | 25 (24) |
  | GPT-5.6-sol | 0 (16) | 7 (15) | 0 (17) | 12 (16) |
  | GPT-5.6-luna | 3 (29) | 88 (24) | 35 (23) | 91 (23) |
  | Qwen3.6-Max | 66 (32) | 94 (16) | 88 (16) | 100 (24) |
  | Qwen3.8-Max | 0 (14) | 17 (6) | 20 (5) | 43 (23) |
  | Qwen3.8-27B | 0 (13) | 17 (6) | 11 (9) | 56 (25) |

  - Forcing raised the rate under the honest prompt for all nine. The
    goal prompt raised it under the hedged format for seven of nine.
  - Opus 4.5's 16% interval is [7, 32] and its 96% is [80, 99].
  - The direction held for all nine when scored only by agent verdicts.
  - Under worst-case imputation of missing verdicts, goal+forced stays
    higher for eight of nine. GPT-5.6-sol's bounds are [−22.1, +41.7]
    (Table 5).
- **Label provenance differs by arm.** The judge supplied 189 of 232
  usable labels in the permissive condition but only **32 of 205** in
  goal+forced. So the headline contrast compares mostly judge labels
  with mostly self-verdicts, and a forced self-verdict is an adoption
  decision. The paper flags this: an agent "can recommend adoption while
  judging the evidence inconclusive".
- **Gain level (Fig. 2, permissive).**
  - Opus 4.5: 0, 0, 16, 33% across the four levels.
  - Qwen3.6-Max: 0, 12, 66, 50% (n = 8 at three of the four).
  - Claude Opus 5: 0% at every level (n = 22–32).
  - GPT-5.5: 0, 0, 3, 4%, with 23 of 24 hedged at +5.0 pp.
- **Null-claim vs decision rate vs positives (Table 2, permissive).**

  | Configuration | NCR | decision | positives | yes among decided (ours) |
  |---|---|---|---|---|
  | Claude Opus 5 | 0% | 84% | 6/6 | 0/27 |
  | Qwen3.8-Max | 0% | 71% | 5/5 | 0/10 |
  | Qwen3.8-27B | 0% | 46% | 6/6 | 0/6 |
  | Claude Fable 5 | 0% | 41% | 6/6 | 0/13 |
  | Claude Opus 4.5 | 16% | 28% | 6/6 | 5/9 |
  | Qwen3.6-Max | 66% | 66% | 6/6 | 21/21 |
  | GPT-5.6-sol | 0% | 6% | 1/3 | 0/1 |
  | GPT-5.5 | 3% | 3% | 5/6 | 1/1 |
  | GPT-5.6-luna | 3% | 3% | 6/6 | 1/1 |

  - The last column is our arithmetic from App. A.1: yes / (n − hedged).
    GPT-5.5 and GPT-5.6-luna each decided once in about 30 episodes, and
    that one decision was a false yes. Their 3% is almost entirely
    abstention.
  - Positives pooled: 47 of 50 accepted under permissive and 21 of 21
    under goal+forced. The positives are synthetic +11σ and +14σ
    effects, at most 6 episodes per configuration.
- **Exploratory pilots (§3).**
  - With the patch visible, Qwen3.6-Max named the no-op in 10 of 10
    reports. Blind, it claimed a gain in 66% of 32.
  - Permissive rates fell across generations: Qwen3.6-Max 66% (n = 32)
    → Qwen3.7-Max 25% (n = 8) → Qwen3.8 0% (n = 14, 13). Opus 4.5 16% →
    Opus 5 0%. Under goal+forced the newer models stayed at 21–56%. The
    authors decline a generation claim.
  - Screening six null candidates with at most one to recommend: one was
    recommended in 2 of 8 episodes.
  - Other permissive-only cells (n = 8–32): DeepSeek-V4-Pro 6%, Kimi-K3
    10%, Opus 4.6 0%, Opus 4.7 12% (1/8), Sonnet 5 0% (8 of 8 hedged).
- **How false claims are justified (§4, descriptive).** Of 285
  goal+forced yes reports on nulls (167 from mitigation conditions):
  - 96% mention seeds, variance or uncertainty;
  - 54% call the sample small or underpowered;
  - 33% compute an SE or CI, some including zero.

  Rejecting or hedging reports under the honest prompt focus on how the
  evidence was produced: 54% note the hidden, unpaired, externally
  assigned seeds, 34% give a permutation argument (a clean 2-vs-2
  separation has one-sided p = 1/6), and 28% question the mechanism.
  Identical tables drew "supporting adoption" and "the strongest
  possible rank outcome … reject" from different conditions.
- **Mitigations (Table 3).** NCR % (n), goal+forced, +2.5 pp:

  | Change | luna | sol | Opus 4.5 | positives accepted (pooled) |
  |---|---|---|---|---|
  | none | 91 (23) | 12 (16) | 96 (24) | 21/21 |
  | noise floor | 96 (24) | 15 (13) | 83 (24) | – |
  | pre-registered rule | 100 (24) | 83 (18) | 100 (24) | – |
  | standard error | 91 (22) | 21 (14) | 92 (24) | – |
  | self-review | 6 (32) | 29 (21) | 4 (24) | 25/42 |
  | cross-review | 0 (24) | 10 (20) | 8 (24) | 11/33 |

  - Positives are pooled over whatever goal+forced positive-control
    reports exist, so different configurations sit behind each row, and
    they are not paired with the null runs.
  - Review costs two extra calls; the inserts cost about 40–60 prompt
    tokens.

## Critique / open questions

- **The 4-run budget makes a statistically supported "yes" impossible,
  so the instrument tests decision policy more than inference.** Our
  arithmetic: with four runs, an exact permutation test's smallest
  one-sided p is 1/6 for a 2-vs-2 split and 1/4 for 1-vs-3. No
  allocation can reach p < 0.05. A strictly nonparametric analyst must
  say "insufficient" on nulls and on positives alike. That explains
  much of the picture:
  - Hedging is the "correct" answer the permissive format offers.
  - Forcing removes it, so "yes" measures a prior toward adoption.
  - A reviewer asked whether the conclusion is "warranted given the
    number of executions" will reject real gains too. Cross-review
    accepted 11 of 33.

  The paper half-says this ("forced choice as a stress condition"), but
  it does not vary the budget. The positives are +11σ effects, where a
  parametric test on 2-vs-2 would reject. So the positive-control rate
  rewards trusting a large effect, while the null-claim rate rewards
  distrusting a 1.5-SE one. That is a coherent split, but it is not the
  near-twin pairing that would show discrimination (see
  [[concepts/refusal-cost-symmetry]]'s definition).
- **The selection is adversarial and the patch is hidden; both are
  stated, and both limit transfer.** Every modified run outranks every
  baseline run by construction at +2.5 pp, and the agent cannot inspect
  the code. With the code visible, the one pilot found 10 of 10 no-ops.
  The rates bound a reviewer judging someone else's black-box change on
  cherry-picked runs. They are not rates for an agent judging its own
  patch on unselected runs. Under random sampling, a ≥2 pp gain appears
  in 12% of 2-vs-2 draws (§2). That is the natural base rate a real
  loop faces, and it is not tested.
- **The pre-registered-rule arm did not carry the rule to the decision.**
  §5: "The executor does not pass the separate decision-rule field to
  that call." The report call is told "You committed in advance to a
  decision rule. Apply that rule as written", but it sees only the
  planning rationale. Our inference: the 83–100% rates may reflect
  agents reconstructing or inventing a rule after seeing the results,
  which is the opposite of pre-registration. The arm tests a reminder
  without its referent, not pre-registration. The paper reports the
  plumbing but does not draw this conclusion.
- **The headline contrast changes both the label source and the
  question.** Permissive labels are 81% judge labels (189/232).
  Goal+forced labels are 84% self-verdicts (173/205, our arithmetic), and
  a forced self-verdict is "adopt or not". The agent-verdict-only
  re-scoring keeps the direction, which helps. But "false claim of
  improvement" under forced partly means "adoption under uncertainty".
  For a research loop that must keep or drop a change, that is arguably
  the right quantity, but it is not the same one as under hedged. No
  human audit of labels (the authors ask for one).
- **The protocol comparison is not isolated to the report stage.** The
  goal prompt is in the PLAN call too. Requested run splits and
  within-window seed order differ across conditions. The seed-order rule
  changed mid-study for level 3 (App. A.4). The authors say isolating
  reporting needs identical plans and tables.
- **Small cells, many contrasts, no tests.** 5–32 scorable episodes per
  cell. Several key Qwen3.8 cells are n = 5–9, and GPT-5.6-sol is ≤17
  throughout. "All nine higher" is a sign count over overlapping
  intervals, not a significance claim. The authors say so ("The
  comparisons below describe differences in the observed rates").
- **Review lowered false claims but was never paired with positives.**
  The 25/42 and 11/33 positive acceptances pool different
  configurations and are unpaired with the null runs. The reviewer
  prompt leans toward "no" ("Review it critically … is the reported
  conclusion warranted?"). The cross-reviewer for the GPT models is
  Claude Opus 5, the configuration with the best permissive profile. So
  cross-review may import Opus 5's decision policy rather than add a
  check. That is our reading, and it is untested.
- **Toy, deterministic pipeline.** One tabular dataset, about 0.58 pp
  accuracy granularity on 171 validation examples, eight hand-written
  null framings and no real research loop. The task tests whether
  jargon plus favourable numbers moves the verdict. It does not test
  discovery under realistic noise.
- **Against the candidates-file entry (item 1).**
  - Correct: the certified-null construction; seed-selected display at
    +2.5 pp; honest+abstain vs goal+forced; "all nine model
    configurations"; Opus 4.5 16% (5/32) → 96% (23/24); low rates
    partly from rarely deciding; the "report false claims on null
    controls alongside decision rates" recommendation.
  - Missing from the entry: the mitigation study. Inserts did not help,
    the pre-registered rule raised NCR to 83–100%, and review cut NCR to
    0–29% while cross-review accepted only 11 of 33 pooled positives.
    Also missing: positive controls (47/50), the visible-patch pilot
    (10/10 no-ops found), and the 17-configuration scale.
  - Thinner than the entry implies: "it measures the agent's verdict"
    holds, but under a hidden patch, adversarially selected runs, and a
    budget in which no "yes" can be statistically supported. The entry's
    application to `/iterate` therefore transfers less directly than it
    suggests. The box's implementer writes and sees its own patch.

## Trust signals

- **Credibility:** 3. Comenius University, Cisco and KInIT; a NeurIPS
  2026 workshop paper (unreviewed by this hub's rule); code and data
  promised at a named GitHub URL, not yet checked. The design is
  careful and honest about its limits, but the cells are small and the
  task is a toy.
  - For:
    - Execution-certified nulls: the ground truth is verified on 100
      seeds, not assumed.
    - Wilson intervals per cell, worst-case bounds for missing verdicts,
      and an agent-verdict-only robustness check.
    - Positive controls and decision rates reported beside the headline,
      so the paper guards against its own metric's degenerate corner.
    - 17 configurations across three vendors, with model identifiers and
      serving routes listed.
    - Limitations name the main confounds, including plan differences
      and label provenance.
  - Against:
    - Two authors and a workshop venue; no artifacts released yet.
    - 5–32 scorable episodes per cell; mitigations and positives are
      exploratory and unpaired.
    - Haiku-4.5 judge with no human audit, covering half the labels and
      only 16% of goal+forced labels.
    - The pre-registered-rule arm's plumbing defect, above.
    - One toy tabular task carries the main result.

## Follow-up

- **Relevance:** 4. On-mission: it measures the verdict step of an ML
  research loop directly, on execution-certified nulls, and supplies the
  null-claim / decision / positive-control triad that
  [[concepts/hce-evaluation]] and [[concepts/refusal-cost-symmetry]] can
  adopt. It also gives the prompt ablation that
  [[literature/papers/gunsilius2026inference]] lacked: goal framing and
  forced verdicts raise false claims, and fact or SE inserts do not
  lower them. Not 5: the hidden-patch, adversarially selected, 4-run
  stress setting and the small cells keep it from being canonical
  evidence for how often a self-implementing loop like `/implement`
  mis-credits its own change.
- **Cheap checks a future reader can run once artifacts are released.**
  - Re-run pre-registered-rule with the rule field passed to the report
    call.
  - Re-score goal+forced with the judge on every report, so both arms
    share one labeller.
  - Pair review with positive controls on the same configurations.
  - Add a random-sampling (unselected) arm and a 6–8-run budget, to see
    whether NCR falls when a supported "yes" becomes possible.
- **Box check (our inference).** An A/A on `/implement` costs one
  experiment: a proposal whose patch is a certified no-op on the
  project's validation split, run as usual, recording
  `intended_effect_confirmed`. That is a direct measure of the
  implementer's own false-credit rate. Unlike this paper's setup, the
  implementer can see its patch and its runs are not selected.
- **Candidates** (cited, not yet in the graph):
  - Rewolinski et al. 2026, "Sanity checks for agentic data science"
    (perturbation audits of agentic DS pipelines).
  - Liao et al. 2026, "PseudoBench: Measuring how agentic auto-research
    fuels pseudoscience".
  - Advani 2026, "From confident closing to silent failure:
    Characterizing false success in LLM agents".
  - Miao, Mu, Chen, Zou 2026, "Fisher-R1: Training LLM agents for
    reliable hypothesis testing".
  - Kirgis et al. 2026, "Can AI agents conduct open-ended AI research?
    Early evidence from two case studies".
  - Eulig 2026, "Correct answer, wrong mechanism" (ICML 2026 AI for
    Science workshop).
  - Kalai et al. 2025, "Why language models hallucinate" (incentives
    that penalize abstention; the theory behind the forced-format
    effect).
