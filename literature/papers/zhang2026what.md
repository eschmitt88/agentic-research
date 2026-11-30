---
kind: paper
title: "What Does Skill Lift Actually Measure? A Source-Code-Level Audit and Noise-Aware Reanalysis of SkillsBench"
authors: ["Haozhe Zhang", "Zhen Long"]
institutions: ["Trine University", "National University of Singapore"]
year: 2026
venue: "arXiv 2611.33943 (cs.AI), v1 2026-11-25, preprint (IEEE two-column format, venue not named; 9 pages, no appendix)"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.33943"
code_url: "https://github.com/rrrrr4788/skillsbench-lift-reanalysis"
citations: null
source: "raw/papers/zhang2026what.pdf"
added: "2026-11-30"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/skill-library-lifecycle]]"
  - "[[concepts/pass-at-k]]"
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/shared-skill-namespace]]"
  - "[[concepts/programmable-evaluator-oracle]]"
tags: ["skillsbench", "skill-lift", "skill-gating", "skill-retirement", "benchmark-audit", "instruction-evaluation-gap", "grader-convention", "placeholder-skills", "openhands", "built-in-skills", "control-contamination", "regression-to-the-mean", "floor-ceiling", "label-permutation", "permuted-label-null", "held-out-trial", "offline-replay", "target-leakage", "fallback-coupling", "best-of-two", "fdr", "statistical-power", "auc-decomposition", "task-grouped-cv", "reanalysis", "no-new-runs"]
---

# What Does Skill Lift Actually Measure? A Source-Code-Level Audit and Noise-Aware Reanalysis of SkillsBench

## TL;DR

The paper reanalyses public SkillsBench logs. It runs no new agents. It
pairs 7,554 trials into 1,421 (configuration, task) cells, each with at
most three trials per condition (skills mounted or not). It audits the
task prompts, graders and skill packages by hand. Then it asks two
things: are the per-task losses real, and does a gate that skips skills
on high-baseline cells actually help? The data and scripts are released.

Five results matter for this graph:

1. **Three of the largest lifts come partly from the grader's rules.** On
   three tasks the skill states a convention that the grader enforces and
   the prompt never mentions: a map projection, cached spreadsheet values,
   and a flood-stage definition. Their mean lift is +74.6 pp against
   +18.7 pp overall. Two were confirmed by running the official grader on
   outputs that differ only in that convention. The three tasks are 63 of
   1,421 cells (4%) but 18% of cumulative lift. Without them the mean
   lift falls from 18.7 to 16.1 pp. The paper does not say how much of
   their lift is disclosure rather than procedure. That needs new runs
   with patched prompts, which it releases but does not run.
2. **A loss is impossible in 58% of cells, by arithmetic on the observed
   baseline.** 823 of 1,421 cells have every no-skill trial failing
   (r0 = 0), so Δ cannot be negative. That is 57.9% (our arithmetic).
   Another 259 have r0 = 1, so they cannot gain, and one failed with-skill
   trial reads as −33 pp. Losses can occur only in the 598 cells with
   r0 > 0, and 28% of those show one. The run count matters only because
   three trials make an all-fail baseline common.
3. **Apparent losses mostly regress, but not all the way.** Hold one trial
   per condition out and select on the rest (1,202 cells, 2,000 splits).
   Cells with a high baseline (r0 ≥ 0.8) go from −16.1 pp on the
   selection trials to −0.5 pp [−4.0, +3.1] held out. Cells selected for
   a loss go from −56.2 pp to **−9.9 pp [−16.8, −2.7]**. That is still
   negative, so some harm is real. It is about 18% of the apparent size
   (our arithmetic), and the paper warns against reading it as the share
   of real harm. No single task's loss reaches significance after FDR
   correction. The smallest two-sided p among the 17 negative tasks is
   0.15. But a three-trial test detects only losses above about 24 pp at
   80% power.
4. **The gate's replay gain is smaller than its own label-shuffled null,
   and it vanishes on held-out trials.** Three gates (r0 < 0.8 cutoff, and
   two random forests) beat "always load" by +2.1 to +2.9 pp when replayed
   on the logged trials. With condition labels shuffled within each cell,
   so that skills have no effect, the same replay gives **+4.5 to +6.5
   pp**. Scored on a held-out trial pair, the three gates give +0.12,
   −0.01 and −0.33 pp. Their 95% upper bounds are all below 1 pp.
5. **Picking whichever condition scored higher loses money out of
   sample.** "Best of two" chooses, per cell, the condition with the
   higher decision-trial score. Its replay gain is +5.24 pp, its shuffled
   gain +9.7, and its held-out result **−1.61 pp [−3.01, −0.16]**. It
   loses because it skips skills on cells that tie on the decision trials
   but gain on the held-out ones. This is the closest arm to a "keep it if
   it scored higher" acceptance rule.

## Claims

- SkillsBench lift mixes three things: procedural help from the skill,
  grading conventions that only the skill discloses, and differences in
  what the "no-skill" condition already contains across harnesses. Only
  the first is what a skill benchmark means to measure.
- The raw count of negative cells cannot show that skills cause harm.
- A gate conditioned on the no-skill score looks effective in offline
  replay because the same noisy measurement is its input, half its
  training target, and its fallback score.
- Any method that acts on observed per-task skill gains should be checked
  on held-out trials and against a label-shuffled null.
- Benchmark maintainers should state every grader rule in the prompt,
  scan skill packages for placeholder files, log the skill directory each
  trial actually saw, and budget for more trials.

## Methods

- **Data.** Two public exports in one frozen snapshot.
  - The first: 2,830 rows, 7 configurations of Claude Code, Codex and
    Gemini CLI. It was pre-filtered upstream to the first three finite,
    non-timeout runs per model, condition and task.
  - The second: 6,590 rows of leaderboard runs, 22 configurations, 19 of
    them OpenHands. It keeps timeouts.
  - Of 9,420 raw rows, 7,554 paired runs are kept (Table I). 1,029 have no
    finite score, 760 lack the other condition, and 77 tasks are missing
    from the audited repo. 83 of 87 tasks have at least one paired cell.
  - 907 cells have three runs in both conditions. 219 have one run in at
    least one condition. 95% of scores are exactly 0 or 1.
- **Lift.** Per cell, Δ = r1 − r0 (with-skill mean minus no-skill mean).
  A task's lift is the mean Δ over its cells, so it is cell-weighted.
- **Source audit.** Prompts, reference solutions, graders and skill
  packages were compared across tasks. Candidate gaps were checked by
  running the official grader on hand-built outputs. Two earlier
  candidates (weighted-gdp-calc, sec-financial-report) were dropped on
  inspection.
- **Task tests.** Within each cell, labels are permuted across trials
  with per-condition counts fixed. 100,000 permutations, two-sided Monte
  Carlo p, Benjamini–Hochberg FDR at 10% over 83 tasks. The same null,
  enumerated exactly, gives the expected number of negative cells under
  zero effect.
- **Gates (§V-A).**
  - Baseline cutoff: load skills only if r0 < 0.8. It is a rough stand-in
    for [[literature/papers/wang2026beyond]]'s level rule, which uses a
    separate probe set and a witness filter.
  - Two random forests on 17 features: r0, an OpenHands flag and 15
    static package descriptors. One predicts Δ (load if Δ̂ > 0.02). The
    other also predicts P(Δ < 0) (risk-averse: load if Δ̂ > 0 and
    P̂ < 0.25). Out-of-fold over 10 folds of cells.
  - A baseline-only forest (r0 and harness only), and "best of two".
- **Three ways to score a gate (§V-B).**
  - Replay: on the logged trials, score r1 if the gate loads and r0 if
    it skips.
  - **Permuted labels.** Within each cell, shuffle condition labels
    across trials. Recompute r0, r1, Δ and loss flags from the shuffled
    trials, refit the forests, replay. Shuffling removes any skill effect,
    so any gain is made by the scoring. 60 permutations for forests,
    2,000 for the rules.
  - **Held-out trial.** Only cells with ≥ 2 trials per condition (1,202).
    Each split holds out one trial per condition for scoring only. r0 and
    the training labels are recomputed from the remaining decision trials
    and the forests refit on them. The gate's load/skip decision is then
    scored on the held-out pair. 60 splits for forests, 2,000 for rules,
    10,000 task-level bootstraps for the intervals.
  - Thresholds and forest settings were fixed in an earlier full-data
    exploration and not retuned. That exploration saw the trials that were
    later held out (§VII). So the held-out test is a retrospective check
    of a fixed policy, not a prospective one.
- **Loss detector AUC.** Reported on all cells and on r0 > 0 cells, with
  folds over cells and folds over tasks, across 8 seeds.

## Results

- **Snapshot.** Mean score 30.06% without skills and 48.75% with, so lift
  18.7 pp. SkillsBench itself reports 16.6 pp on a later final subset.
  Cells: 547 gain, 705 tie, 169 lose.
- **Instruction–evaluation gaps (Table II).**

  | Task | Cells | No / with (%) | Lift (pp) | Evidence |
  |---|---|---|---|---|
  | earthquake-plate-calculation | 24 | 4.9 / 77.1 | +72.2 | Controlled run |
  | protein-expression-analysis | 18 | 9.3 / 85.2 | +75.9 | Controlled run |
  | flood-risk-analysis | 21 | 1.6 / 77.8 | +76.2 | Source review |

  - Earthquake: the grader accepts distances within 0.01 km. Three
    projections of one event gave 3,552.98, 4,152.56 and 3,878.27 km.
    Only the skill's EPSG:4087 passed all eight assertions.
  - Protein: two workbooks with identical formulas in all 143 cells. The
    one without cached values passed 3 of 6 tests, the one with them 6 of
    6. The grader reads with `data_only=True`.
  - The three tasks contain no loss cells.
- **Skills pointing to other algorithms.** On three tasks the skill leads
  away from the reference method. One example: a MIP with 245,436 binary
  variables where the reference uses simulated annealing. Another: a
  Python distance callback extrapolated to 23.6 min against 23 s. None of
  the three has a significant pooled loss. The authors did not check
  trajectories.
- **Placeholder directories.** Four tasks ship job-title directories (53
  files, about 584 KiB). Nine files carry generator placeholders such as
  "TODO: Implement actual functionality". Their lifts range from −6.5 to
  +14.2 pp. The repo's CI checks frontmatter but not this.
- **The 48 built-in skills are OpenHands.** Upstream maintainers extracted
  the first-turn prompts of 190 OpenHands trajectories. 155 of 184
  with-skill trials listed 48 built-in OpenHands skills before the 1–7
  task skills (84%, our arithmetic). Task skills were 2–13% of directory
  entries. **The same 48 appeared in 4 of the 6 no-skill trials**, so that
  harness's control arm is not skill-free. Lift was 20.9 pp on the native
  CLIs and 15.3 pp on OpenHands (three models each, Table III). The
  authors decline to attribute the gap to dilution. These counts come
  from the maintainers' review, not the authors' own extraction.
- **Loss arithmetic (Table IV).**

  | r0 | Cells | Δ < 0 | Δ = 0 | Δ > 0 |
  |---|---|---|---|---|
  | Exactly 0 | 823 | 0 | 458 | 365 |
  | Between | 339 | 103 | 54 | 182 |
  | Exactly 1 | 259 | 66 | 193 | 0 |

  - The second export has a higher baseline (31.7% vs 26.7%), more
    capped cells (20.5% vs 13.6%), lower lift (17.0 vs 22.0 pp) and more
    loss cells (12.8% vs 10.0%).
- **Task tests (Fig. 1).** 26 of 83 tasks have significant lift, all
  positive. None of the 17 negative-lift tasks is close. Across batches, 8
  of the 13 negative tasks present in both flip sign. mars-clouds-clustering
  goes from +38.1 pp (7 cells) to −28.2 pp (13 cells) with identical skill
  files.
- **Expected losses under zero effect.** 327.7 loss cells (95% range
  302–353) and 332.5 gain cells. Observed: 169 and 547. The authors note
  this does not show skills are harmless. A mix of many helpful and a few
  harmful skills also gives fewer than 327.7.
- **Structural features and loss.** The 9 tasks with an audited feature
  lose more often (20.9% vs 10.9%) but have a higher baseline (47.5% vs
  28.2%). In r0 > 0 cells the gap is 32.6% (29/89) vs 27.5% (140/509),
  Mantel–Haenszel OR 1.32, bootstrap difference +5.1 pp [−6.1, +18.5].
  13 of the 17 negative tasks have none of the features.
- **Timeouts.** In the second export, 8.99% of with-skill vs 7.12% of
  no-skill paired trials time out (ratio 1.26 [1.03, 1.56]). Restricted to
  Δ < 0 cells the ratio is 2.3, which the authors give as an example of
  selection bias.
- **Gates (Table V, gain over always-load, pp).**

  | Strategy | Replay | Removal | Permuted | Decision-set replay | Held-out |
  |---|---|---|---|---|---|
  | Baseline cutoff | +2.92 [+1.93, +4.02] | 43% | +4.5 | +3.7 | +0.12 [−0.67, +0.93] |
  | RF, max gain | +2.95 [+1.95, +4.06] | 59% | +6.5 | +4.0 | −0.01 [−0.85, +0.87] |
  | RF, risk averse | +2.12 [+1.03, +3.27] | 85% | +5.7 | +3.7 | −0.33 [−1.26, +0.65] |
  | RF, baseline only | +0.72 [−0.97, +2.35] | 94% | +5.5 | +2.6 | −1.20 [−2.47, +0.09] |
  | Best of two | +5.24 [+3.92, +6.63] | 100% | +9.7 | +5.8 | −1.61 [−3.01, −0.16] |

  - "Removal" is the share of Δ < 0 cells the gate skips. Under shuffled
    labels the risk-averse gate "removes" 94% of loss cells.
  - Decision-set replay to held-out drops 3.6–7.4 pp across the five
    rows (our arithmetic).
- **Mechanism.** r0 is the gate's input, the negative half of the target
  Δ, and the score credited when the gate skips. The paper's example: a
  cell with true pass rate 0.7 in both arms passes all three no-skill
  trials with probability 0.34. The cutoff then skips and books 1.0
  against always-load's expected 0.7. That is about +10 pp from noise.
  The coupling is inside each cell, so cross-validation across cells
  cannot remove it.
- **Loss detection (Table VI).** The risk forest's AUC is 0.878. The
  indicator r0 > 0 alone gives 0.829. Within r0 > 0, the 17-feature forest
  gets 0.646 with folds over cells and **0.524 with folds over tasks**.
  The 15 static descriptors act as a task ID. On label-shuffled data the
  full forest still scores AUC 0.847.

## Critique / open questions

- **Against the digest entry: at.** Every number in the bullet matches
  the body. The body qualifies three of them and strengthens one.
  - "58% of cells could not arithmetically have shown a decrease" is a
    count of observed all-fail baselines (823/1,421). It is not
    arithmetic on run counts. A cell with r0 = 0 cannot lose at any run
    count. Three runs only make such cells common.
  - "No task-level harm survives multiple-testing correction" is a
    low-power null, as the paper says itself (about 24 pp minimum
    detectable loss). The held-out test in §IV-D also shows loss-selected
    cells stay at −9.9 pp [−16.8, −2.7]. So some harm is real on average.
    The abstract leaves this out.
  - "Fewer negatives than noise alone" holds almost by construction. The
    null has zero effect everywhere, while the data's mean lift is
    +18.7 pp.
  - Stronger than the abstract: the held-out upper bounds are below 1 pp
    for the three main gates, not only "not significant". Best of two
    loses significantly.
  - "4–7 pp" under shuffling is 4.5–6.5 for the three headline gates,
    and +9.7 for best of two.
- **The shuffled null is a bias gauge, not a no-effect competitor.**
  Shuffling removes the skill effect, so always-load has no edge and a
  skip costs nothing. A gate's shuffled gain should therefore exceed its
  real replay gain, which forgoes real lift whenever it skips. Reading
  "gate under null > gate on real data" as "the gate is worse than
  useless" would be wrong. The correct reading is that the replay gain
  sits entirely inside what the scoring manufactures. The held-out
  column is the one that measures real gain.
- **The held-out test is single-pair and retrospective.** Each cell's
  held-out score is one trial per condition. Repeated splits reuse the
  same trials, and the intervals cover task sampling under a fixed fitted
  policy, not refitting. Thresholds were chosen with the held-out trials
  visible. That bias favours the gate, so the null result is
  conservative. The authors set no equivalence margin, so the result is
  "under 1 pp", not "zero".
- **It does not test Wang et al.'s rule.** The cutoff reads r0 from the
  same ≤ 3 trials it is then scored on. [[literature/papers/wang2026beyond]]
  reads U from a separate synthesized probe and gates it with a witness
  model. The paper says plainly that it does not rule out a gate trained
  on an independent probe set. What it shows is that a level rule read
  off the scoring trials regresses to the mean.
- **The disclosure share of lift is unmeasured.** The 18% figure is
  descriptive and cell-weighted. Skills also give procedural help on the
  same tasks. Two more high-lift tasks (llm-prefix-cache-replay, 0 →
  97.4%; dapt-intrusion-detection, 7.7 → 78.8%) were not audited.
- **The control arm differs by harness.** OpenHands shows built-in
  skills in 4 of 6 sampled no-skill trials. Every cross-harness lift
  comparison in SkillsBench therefore compares different controls. The
  sample is 190 trajectories reviewed upstream, not a re-extraction.
- **Within-cell exchangeability is assumed.** Correlated failures, such
  as an API or container outage hitting one condition's trials, break the
  permutation tests in either direction (§VII).
- **Consistent with neighbours.** The fallback coupling is the gate-side
  form of [[literature/papers/zhou2026does]]'s finding that a baseline
  taken as the seed's worst stored run inflated skill-optimizer gains.
  The permuted-label replay is [[literature/papers/yao2026explicit]]'s
  no-signal arm applied to a keep/skip rule rather than to a model
  search. The batch sign flips match [[literature/papers/wang2026beneath]]'s
  finding that losses sit on tasks the seed solved once in eight.

## Trust signals

- **Credibility:** 3.
  - For:
    - Full release: normalised run and cell tables with per-row exclusion
      reasons, the audit ledger, prompt patches, grader check scripts,
      placeholder checkers and the pipeline. Output files carry seeds,
      package versions and input hashes. Held-out splits log trial IDs.
    - Controlled grader runs for two audit findings.
    - Three scoring protocols side by side, FDR control, power
      arithmetic, and an AUC decomposition with task-grouped folds.
    - The limits are stated plainly (§VII), including the retrospective
      policy choice.
    - Table arithmetic checks out (lift 18.7, harness means 20.9 and
      15.3, 1,202 = 1,421 − 219; our arithmetic).
  - Against:
    - Two authors, apparently students (university student addresses).
      Not peer reviewed.
    - A reanalysis with no new agent runs, so no causal test of the audit
      findings.
    - Two exports with different upstream filters, a frozen snapshot that
      differs from the published final subset, and 11% of raw rows
      without a score.
    - The OpenHands counts rest on the maintainers' review.
  - Not 4: unknown group, no review, no new runs. Not 2: everything is
    released and reproducible, and the statistics are careful.

## Follow-up

- **Relevance:** 4.
  - It is the first held-out test in this graph of a level-type skill
    retirement gate, and it shows a fallback-coupling leak that the
    graph's earlier gate nulls did not name. It is material new evidence
    for [[concepts/skill-library-lifecycle]], [[concepts/pass-at-k]] and
    [[concepts/hce-evaluation]].
  - Not 5: the graph already holds two gate nulls (yao2026explicit,
    zhou2026does), this one is a reanalysis of one benchmark, and it
    seeds no new concept.
- **For this box.** The hub's `/iterate` counts any strictly positive
  single-run delta as an improvement (09-27 noise-band proposal).
  Best of two is that rule applied per cell, and it lost 1.61 pp held
  out. The winner's score on its own selection trials is also what the
  chain reports as "best". A fresh re-score of the accepted best is the
  cheapest fix this paper points to.
- **Checks a future reader can run cheaply.**
  - Before reading a per-task loss, check the cell's baseline. A cell
    with r0 = 1 at three trials loses 33 pp on one failure.
  - When a gate or keep rule is scored by replay, check whether its
    fallback score is the same measurement it gated on.
  - Report a loss detector's AUC inside the cells where a loss can occur,
    with folds over tasks.
- **Already in the graph:** [[literature/papers/liu2026lost]] (skill
  loading at scale, its ref. [6]) and [[literature/papers/sanko2026when]]
  (oversight directives in skills, ref. [15]).
- **Candidates** (cited, not yet in the graph):
  - Sun et al. 2026, SkillRep (arXiv 2610.32336). Skill retrieval design
    space, same group as wang2026beyond.
  - Ma et al. 2026, SkillNEO (arXiv 2610.20926). Non-elitist evolution of
    skills, a gate that does not keep only the best.
  - Gao et al. 2026, SkillReducer (arXiv 2603.29919). Skill compression.
  - Tan, Huang & Sun 2026, "Skill coverage" (arXiv 2606.20659). A test
    adequacy metric for skills.
  - SkillsBench itself (Li et al., arXiv 2602.12670v4). Cited in
    li2026who and guo2026how, with no note of its own.
