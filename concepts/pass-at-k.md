---
kind: concept
name: "pass-at-k"
status: experimental
added: "2026-04-24"
source_papers:
  - hambardzumyan2026aira
  - chan2024mle
  - starace2025paperbench
  - zhang2026what
  - fang2026where
  - lyu2026fantastic
  - ronan2026where
  - chettupalli2026certifying
  - jalaian2026your
  - ye2026rsiexam
  - meng2026assay
  - zhu2026minifrontierlab
  - fan2026dejavubench
  - lv2026rudderbench
  - reischl2026six
  - chen2026do
sources:
  - "[[literature/papers/ning2026lucky]]"
  - "[[literature/papers/zhou2026clsrsi]]"
  - "[[literature/papers/zhang2026feedback]]"
  - "[[literature/papers/zhang2026rsibench]]"
  - "[[literature/papers/jalaian2026measure]]"
  - "[[literature/papers/jia2026when]]"
  - "[[literature/papers/morante2026auditing]]"
  - "[[literature/papers/guo2026guiding]]"
  - "[[literature/papers/pandit2026premortem]]"
  - "[[literature/papers/thangarajah2026when]]"
  - "[[literature/papers/shang2026when]]"
  - "[[literature/papers/radwan2026onus]]"
  - "[[literature/papers/edwards2025rexbench]]"
  - "[[literature/papers/hambardzumyan2026aira]]"
  - "[[literature/papers/chan2024mle]]"
  - "[[literature/papers/starace2025paperbench]]"
  - "[[literature/papers/jain2026agentic]]"
  - "[[literature/papers/wang2026naturebench]]"
  - "[[literature/papers/lupidi2026airsbench]]"
  - "[[literature/papers/xing2026compute]]"
  - "[[literature/papers/li2026acm]]"
  - "[[literature/papers/panigrahy2026energy]]"
  - "[[literature/papers/yoon2026arcticswarm]]"
  - "[[literature/papers/ning2026scores]]"
  - "[[literature/papers/zhang2026double]]"
  - "[[literature/papers/kim2026are]]"
  - "[[literature/papers/she2026efficient]]"
  - "[[literature/papers/kim2026divergent]]"
  - "[[literature/papers/agarwal2026fire]]"
  - "[[literature/papers/nguyen2026cliffcompaction]]"
  - "[[literature/papers/wiedmann2026agents]]"
  - "[[literature/papers/wang2026rethinking]]"
  - "[[literature/papers/bobadillasuarez2026audit]]"
  - "[[literature/papers/zhang2026veriharness]]"
  - "[[literature/papers/cai2026forkandflush]]"
  - "[[literature/papers/li2026beyond]]"
  - "[[literature/papers/liu2026what]]"
  - "[[literature/papers/ning2026implementation]]"
  - "[[literature/papers/iyengar2026sample]]"
  - "[[literature/papers/karim2026explore]]"
  - "[[literature/papers/mang2026frontiercs]]"
  - "[[literature/papers/wang2026beyond]]"
  - "[[literature/papers/kim2026elicitation]]"
  - "[[literature/papers/lyu2026where]]"
  - "[[literature/papers/shi2026weight]]"
  - "[[literature/papers/ellington2026automatic]]"
  - "[[literature/papers/shi2026hard]]"
  - "[[literature/papers/wang2026beneath]]"
  - "[[literature/papers/srivastava2026appscibench]]"
  - "[[literature/papers/wang2026harness]]"
  - "[[literature/papers/passos2026one]]"
  - "[[literature/papers/chen2026pro2]]"
  - "[[literature/papers/zhang2026what]]"
  - "[[literature/papers/bounite2026attributing]]"
  - "[[literature/papers/dumitrescu2026simplicity]]"
  - "[[literature/papers/he2026recursive]]"
  - "[[literature/papers/fang2026where]]"
  - "[[literature/papers/lyu2026fantastic]]"
  - "[[literature/papers/ronan2026where]]"
  - "[[literature/papers/chettupalli2026certifying]]"
  - "[[literature/papers/jalaian2026your]]"
  - "[[literature/papers/ye2026rsiexam]]"
  - "[[literature/papers/meng2026assay]]"
  - "[[literature/papers/zhu2026minifrontierlab]]"
  - "[[literature/papers/fan2026dejavubench]]"
  - "[[literature/papers/lv2026rudderbench]]"
  - "[[literature/papers/reischl2026six]]"
  - "[[literature/papers/chen2026do]]"
used_by:
  - project_slug: mle-bench
    imported_on: 2026-04-24
related_concepts:
  - "[[concepts/hce-evaluation]]"
related_experiments: []
tags: [evaluation, variance, seeds, reproducibility]
---

# pass-at-k

## Definition

Seed variance is a first-class axis of experimental design: any
reported result is a distribution over k seeds, not a single number.
A run with k=1 is a pilot; a claim requires k≥3 and a statement of
the seed distribution, not just its mean.

## Why it matters

MLE-bench ([[literature/papers/chan2024mle]]) and AIRA_2
([[literature/papers/hambardzumyan2026aira]]) both surface that
headline agent performance is seed-sensitive at a magnitude that
rivals architectural changes. A 2-point medal-rate difference
between two agent architectures can vanish when both are run at
k=5; conversely, a true architectural improvement can be invisible
at k=1 if the seed happens to fall in the wrong mode.

The AIRA_2 scaling-laws analysis explicitly treats seed distribution
as signal: predictable scaling across LLM variants emerges only when
each configuration is run at k≥3.

**The same pathology, measured in a different subfield.**
[[literature/papers/xing2026compute]] audits the LLM-guided
evolutionary-search literature and finds the reporting convention is
best-of-an-unspecified-number-of-runs at an unspecified cost: FunSearch
reports a 4-of-140 hit rate, CodeEvolve displays "only the best",
AlphaEvolve a single number, and reported per-run budgets span **~510×**
(≈150 LLM calls to 204,800 candidates). Their conclusion is this
concept's thesis in the authors' own words — existing reports
"characterize what is achievable on a favorable run, not what a
practitioner should expect at a finite computational cost."

Two things make this more than another citation. First, they show the
variance is not incidental: at an *identical* configuration, some seeds
climb to high fitness while others stagnate indefinitely, so a single
run is a draw from a distribution with a heavy bad mode — which is
precisely why k=1 medal rates mislead. Second, they demonstrate that
this variance is *actionable*, not just a reporting hazard: routing
budget across parallel trajectories converts run-to-run heterogeneity
into a reliability gain (see [[concepts/evolutionary-expansion]]
guidance 7). Reporting the distribution and exploiting the distribution
turn out to be the same capability.

The cost axis matters too. They argue LLM-call count is not comparable
across systems because prefix-cache hit rates differ by protocol, and
re-price everything in effective FLOPs — at which point much of the
apparent capability ordering between model sizes dissolves. Any k-run
comparison in this project should state the budget unit alongside k;
"k=3" at unspecified and unequal cost is not a controlled comparison.

**Decompose the distribution: pass@k vs passᵏ.**
[[literature/papers/li2026acm]] reads the same k runs two ways —
pass@4 (any-of-4 succeeds) as a proxy for the *capability boundary*,
pass⁴ (all-of-4 succeed) as a proxy for *consistency* — and shows an
intervention can move them independently: agentic context management
lifts pass⁴ from 34.1 to 59.3 on BrowseComp-Plus while pass@4 moves
only 73.5 → 82.0. The mean (pass@1) conflates the two; a treatment
that "helps" on the mean may be widening the capability boundary,
tightening consistency, or both, and those imply different follow-ups
(harder tasks vs variance reduction). Where k runs already exist, both
statistics are free — `metrics.json` distributions should let a reader
compute each.

**Report the tail, and check the variance is the model's.**
[[literature/papers/zhang2026double]] adds three refinements. First, the
mean can tie what the tail separates. GPT-5 and Claude-Haiku-4.5 differ by
0.006 in mean ground-truth F1 but by 0.079 in CVaR@0.2, and GPT-4o ranks
fifth by mean with a worst case of 0.00. Worst case, CVaR@α (mean of the
worst α fraction), and Reliability@τ (fraction of runs clearing τ, the
continuous-score analogue of passᵏ) belong beside the mean. Second, **a
tight distribution is not evidence of reliability.** Under a scaffold that
owned every execution decision, unrelated models produced byte-identical
per-seed vectors. The variance was zero because the model was not being
measured, and k seeds at matched lists cannot reveal that. Third, **"seed"
needs a referent.** Seeding the environment's adversary makes the worst
case reproducible, but it is a different axis from sampler seeds. GPT-4o's
solve-or-fail split occurred at T = 0 on byte-identical prompts, so the
seed alone does not explain it. A related caution from the same paper: a
power study "certifies the statistical test and says nothing about whether
the instrument could have picked up a behavioral effect". Their
well-powered B1 null came from a channel that never fired (0/120).

## Implementation guidance

1. **Metrics files report distributions.** Instead of
   `{"val_acc": 0.84}`, report
   `{"val_acc": {"mean": 0.84, "std": 0.02, "seeds": [42, 43, 44, 45, 46], "values": [...]}}`.
   Skills that rank experiments use the mean; skills that decide
   whether two runs differ must inspect the distribution.

2. **Default k.** For cheap experiments (minutes on CPU), k=5 is a
   reasonable floor. For expensive experiments, k=3 with an
   explicit note in the Diagnostics section. k=1 is allowed only
   for pilots — mark `status: pilot` on the experiment frontmatter.

3. **Seeds are recorded, not re-derived.** Each experiment's
   `config.yaml` lists the seeds used. Re-running does not
   regenerate the seed list; it produces a new run at the same seeds.

4. **Comparison requires overlap in seed distribution.** A vs B is
   comparable only if they ran at matched seed lists. If not, the
   comparison is "A at seeds S1 vs B at seeds S2" and must say so.
   Matched seeds are necessary but not sufficient: runs under different
   scaffolds (who retries, selects, and submits) are not comparable at any
   k, and a result should carry its scaffold level alongside its seed list.

5. **Report time-to-threshold, not only final metric.**
   [[literature/papers/xing2026compute]] reports, for each method, the
   earliest generation and cumulative FLOPs at which **90% of bootstrap
   samples reach a target fitness τ**. This is a better fit for a
   budget-capped loop than final fitness: it answers "how reliably does
   this clear the bar within budget" rather than "how high did the
   luckiest seed get." It also exposes failures a mean hides — in their
   results, several baselines simply *never reach* a threshold within
   budget, which a mean-and-std summary reports as a merely lower score.
   Where an experiment has a meaningful target, `metrics.json` should
   carry the threshold, the fraction of seeds reaching it, and the cost
   at which they did.

6. **Use a distribution-aware statistical protocol.** xing2026compute
   follows rliable (Agarwal et al. 2022) with stratified bootstrap
   standard errors and 95% CIs over 1000 resamples at 10 seeds per
   cell. For any comparison this project treats as load-bearing, a
   bootstrap CI over the seed distribution is the minimum bar; a mean
   ± std over k=3 does not support a claim that A beats B.

## The same denominator argument, in energy

[[literature/papers/panigrahy2026energy]] makes this concept's move on the
cost side rather than the score side, which is a useful independent
statement of the principle. Its objection to energy-per-inference is exactly
pass@1's problem with a single sample: the unit counts *attempts* and so is
blind to the distribution of outcomes across them. Its fix — Energy per
Successful Goal, aggregating every attempt including failures and retries
and dividing by goals actually accepted — is the cost-side analogue of
scoring a method by what it delivers over k tries rather than by one run.

Measured consequence: a failed attempt drew 2,256.1 J against 1,358.4 J for
the successful one on the same goal, so per-inference accounting missed
62.4% of true cost; agentic workflows come out at 4.33× the energy per
successful goal of matched linear baselines. Two rules transfer. Always
normalize by outcomes, never by attempts — on both axes, since a method that
looks efficient per call and a method that looks strong per sample can be
the same method measured twice charitably. And **granularity must be fixed
by the specification, not by the system**: the paper pins one benchmark row
to one goal precisely so a system cannot improve its number by
re-decomposing the work, the same defense pass@k needs against redefining
what counts as an attempt.

## Latent complementarity is abundant; selection is the scarce resource

This concept's case for k > 1 is that a single sample understates what a
method can do. [[literature/papers/kim2026are]] measures the gap between that
latent capacity and what a selector actually harvests, and the gap is the
whole story. Over 31,900 subsets of 30 models on MMLU-Pro, **oracle gain is
positive in 100% of subsets on both benchmarks** — some member is right
essentially always — **yet unweighted majority vote beats the strongest
member in only 9.98% of canonical size-3 subsets** (18.71% ±3.70 when the
best member is picked on held-out items). The descriptive oracle-capture
ratio is *negative*: −131.7% mean, −120.6% pooled.

Read precisely, this bounds the **rule**, not selection in general — majority
vote over answer labels is the weakest selector available, and the setting is
zero-shot MCQ with frozen correctness matrices, not agent trajectories. But
the shape generalizes: the same author's companion result finds that
"iteration produces better candidates that a reference-free LLM judge largely
fails to select" (arXiv:2607.13347).

**The operational point for this project.** pass@k with an oracle and pass@k
with a real selector are different quantities, and the first is close to
uninformative about the second — here they differ by roughly an order of
magnitude in how often the ensemble wins. A reported pass@k that is silent on
how the winning run would have been *chosen* without the answer key is
reporting the oracle. Where this project cares about k (medal rates,
best-of-k experiment selection), the selector belongs in the specification
alongside k, and [[concepts/programmable-evaluator-oracle]] is the component
that has to carry it.

On agent trajectories, a trained selector does much better than vote, and
it comes with a new trap: where it was trained.
[[literature/papers/nguyen2026cliffcompaction]] reports pass@1, a learned
"Practical" selector and the Oracle for each configuration on
Terminal-Bench 2.0 (Kimi K2.6, k=3). The selector is a LightGBM over
trajectory features plus within-group line and symbol agreement. It
harvests 8.3 of a 12.8-point oracle gap (61.4 → 69.7, oracle 74.2) with
compaction, and 4.8 of 11.6 without (59.2 → 64.0, oracle 70.8). But the
selector was trained on another model's rollouts **of the same 89 tasks**.
The paper's own 5-fold instance-level CV (Table 16) gives 64.4 and 60.7
for those two cells, 5.3 and 3.3 points lower. That turns a claimed
Opus-4.7 match into a result below GPT 5.3 Codex. So add to the
specification: **a selector's number is only a deployment estimate when it
was trained on disjoint tasks.** Cross-model training does not substitute
for task holdout.

[[literature/papers/wang2026rethinking]] gives the agent-trajectory version. On
5 Terminal-Bench samples a self-judge lifted pass@1 from 68.2 to 72.3. With
unit tests as the selector, the same budget reached 82.0. Harness evolution's
advantage appeared only in pass@5, so its gains are attempt-count gains.
Watch the column definitions: with tests, Parallel Sampling's "pass@1" equals
its pass@5 in every cell, so for that arm it is oracle best-of-5.

A majority vote does no better. [[literature/papers/bobadillasuarez2026audit]]
scores 30 one-vendor workers on 55 SWE-bench Lite tasks: Sonnet/Haiku 4.5 ×
3 prompts × 5 seeds, at temperature 0.25.
- Within a tier the vote equals the *average* worker (Sonnet 0.145 vs 0.147;
  Haiku 0.545 vs 0.565).
- Pooling tiers makes it worse (0.418 vs 0.356).

The abstract's "majority fails 23/55" figure is mostly this pooling artifact
(its own Appendix C).

## Report the repeat-run distribution before reporting an approximation error

A small but clean instance of this concept's rule, in an unusual place.
[[literature/papers/she2026efficient]]'s entire contribution *is* an error
bar — how far a benchmark subset's estimate sits from the full-run score —
and it never establishes the **test-retest noise floor** of the thing it is
approximating, despite flagging the agent's non-determinism twice. Its
headline 1.03 pp MAE is therefore uninterpretable in the one direction that
matters: if two full runs of the same agent differ by more than 1.03 pp, the
subset is already inside the noise and the comparison is free.

The rule generalizes beyond k: **any claim of the form "this cheap measure
approximates the expensive one to within ε" is empty until the expensive one's
own run-to-run spread is reported.** Same argument as the noise floor
[[concepts/budget-as-ceiling]] needs for `max_consecutive_no_improvement`,
applied to an instrument rather than a stopping rule.

## k bounds stochastic error, not systematic error (2026-09-28)

This concept's floor (k ≥ 3, report the distribution) treats run-to-run
spread as the uncertainty. [[literature/papers/kim2026divergent]] shows what
a large k with a tight distribution certifies when every run shares an
input. Sixteen replicas of one research-agent configuration, on one frozen
database, gave **15 of 16** the same wrong champion, a defective curated
entry. Their values spread by an SD of 0.12 cm³ cm⁻³, below the simulation's
own uncertainty. That is k = 16 and a near-zero spread on a wrong answer.
zhang2026double's "a tight distribution is not evidence of reliability" had
a scaffold-level cause (the model was not being measured). This is a second,
independent cause: **the model was measured, and the shared input was
wrong.** In the paper's words, "Replication reduced stochastic uncertainty
but not this systematic error."

It also sharpens the selector point above (kim2026are). Draw three of the
sixteen: "there was a 98% chance that at least one would report the leading
retained material, but certainty that a majority would name the excluded
entry." pass@3 over the legitimate frontier is near 1, and maj@3 picks the
common-mode error every time. On shared inputs, majority vote over k
replicas does not wash out the defect. It *selects* it.

Rule for this project: a distribution over k seeds of one
configuration on one input set supports a claim about **stability to
resampling**, and only that. A validity claim needs a varied input or source
(a second data split, an independently curated set, a different model),
which k does not supply at any size.

## Two marginals hide churn; unfired tasks are a free placebo (2026-09-29)

[[literature/papers/agarwal2026fire]] is a second pass@k-vs-passᵏ
separation after li2026acm, at k = 2. Harness runtime policies on
Terminal-Bench 2.1 raise Sol's pass∧2 from 64.4 to 73.6 while pass@2 moves
only 86.2 → 87.4. The paper's own task-transition table (its Table 6)
shows two things the marginals do not.

- **A flat pass@k can be net churn, not stasis.** Sol's +1 task of reach
  is 4 tasks gaining reach (0/2 → ≥1/2) minus 3 losing it (1/2 → 0/2).
  Its +8 in passᵏ includes 3 tasks that went straight from 0/2 to 2/2,
  which is not "reachable made repeatable". Report the baseline-by-
  treatment transition matrix of per-task success counts; pass@k and passᵏ
  are two projections of it.
- **Where an intervention fires on a known subset, the unfired tasks
  measure the noise floor for free** (my reading, not the paper's
  analysis). Terra's portfolio fired on 15 of 87 tasks, yet 32 tasks
  changed their success count (21 up, 11 down). So at least 17 tasks moved
  with no intervention in the treatment arm. For Luna, at least 13 of 25
  changed tasks were never touched. At k = 2 with cross-date runs, about
  one task in five moves from resampling and drift alone. That is the scale
  a suite-level passᵏ delta has to clear, and the paper reports no interval
  on passᵏ at all. Its randomized panel does the same thing by design: 16
  pre-registered silent tasks where the policy never fired (21/32 vs 20/32).

Also a caution on reading the separation as mechanism. The clean
"passᵏ up, pass@k flat" pattern appears only in the tier whose policies
fired on 81/87 tasks at +47.7% cost. The narrowly targeted tier moved
reach more than repeatability (+6.9 vs +5.7 pp). None of the three
suite-level pass@1 deltas is significant (p = .43, .17, .09).

## Split the hurdle, report absolute spread, not a variance share (2026-10-05)

[[literature/papers/wiedmann2026agents]] separates a binary "genuine attempt"
indicator from the continuous score given success (a Cragg-style hurdle).
Without the split, "rare but severe failures inflate MS_within far out of
proportion". Its headline "54% of variance is run-to-run noise" is an ICC
share over a deliberately wide 432-configuration grid; a narrower comparison
would show a larger noise share. The absolute figures are the ones that transfer:
- Per-configuration SD is about 11–13% of the reference-to-trivial range on
  well-behaved tasks (85% on the worst).
- The 95% CI half-width is still about 13% of that range at k = 5.
- Better configurations are less noisy (ρ = −0.79), so a spread measured on
  weak runs overstates noise near the frontier.

## An agentic selector harvests about 30% of the oracle gap (2026-10-06)

[[literature/papers/zhang2026veriharness]] gives the selector-vs-oracle gap
for a strong agentic verifier. The setting is ten rollouts per task on five
workspace benchmarks, with the verifier being the same model as the
generator. Its evidence-checking selector lifts the pool mean by +4.4 (Gemini
3.5 Flash) and +4.1 (Opus 4.8). That is 28–30% of the oracle headroom
(oracle 62.7 / 63.1). Its margin over the best competing selector is only
+2.1 for both models.

Within one model's samples, agreement is not correctness. This was measured
on APEX-Agents with Opus only:
- 34% of unanimous claims were wrong;
- among disputed claims, the modal value was right only 47% of the time,
  although 74% contained a correct candidate;
- on unanimous pools, selection gained +0.6.

This adds to the specification above. Report pass@k together with the
selector's capture ratio, (selected − mean)/(oracle − mean). Do not treat
maj@k agreement as a confidence signal. The gains rest on 3 verifier seeds,
and several runner-up margins sit within 1–2 SD.

## A normalized-ratio headline can hide a 7% median (2026-10-12)

[[literature/papers/cai2026forkandflush]] reports "+66% over single-run and
+44% over best-of-4" as a ratio of min–max normalized means across 13
tasks, with n = 5 per cell and no intervals. Min–max scaling stretches each
task to the observed range. A 0.3% raw gain (relay-lay) therefore weighs as
much as a 142% one (AHC014), and the ratio depends on which runs set the
range. The same fork-and-flush runs score 0.78 in one table and 0.71 in
another with a different pool. The median raw per-task gain is about 7% over
single-run and 4% over best-of-4, and one task (LWE-rec) goes backwards.
Rule for this project: report per-task raw deltas and their spread
alongside any normalized aggregate. Never quote a ratio of normalized
means as a relative improvement.

Two further reporting points from the same paper. Its best-of-4 baseline
splits a budget that was sized to the single-run plateau, so each draw
gets a quarter of it, and its max falls below single-run's on 7 of 13
tasks. Best-of-N at one N set by a budget tuned to another arm is a weak
comparator; sweep N. Its baseline counts are also inconsistent (5, 6, 7
or 8 runs depending on the table), and figures show excluded single runs
scoring above the reported single-run maxima. Report the per-arm k and
any exclusion rule next to the result.

## avg@k separates models that best@k ties (2026-10-13)

[[literature/papers/li2026beyond]] runs 7 frontier models × 36 AutoLab
tasks × 3 rollouts. The highest-to-lowest gap is 0.237 on avg@3 but 0.122
on best@3. Kimi's best@3 is within 0.03 of GLM and Gemini, while its
avg@3 trails both by about 0.07–0.10. Harness swaps move avg@3 by up to
0.055 and best@3 by at most 0.035. So the reliability axis is where models
and harnesses actually differ, and a best-of-k leaderboard hides it.

The paper reports no SE, CI or test anywhere, with k = 3 per cell. Its
own Table 2 reverses most harness effects at category level. Under this
concept's rule, the second-tier ordering (GLM 0.682, GPT 0.663, Gemini
0.652) is unresolved. Report avg@k and best@k together, with the per-task
spread. A model whose rank changes between the two metrics is a
reliability finding, not a capability one.

## Flip rate puts a rerun, an intervention and a model swap on one scale (2026-10-13)

[[literature/papers/liu2026what]] reduces any pair of runs to its flip
rate, (b + c)/n, the share of tasks whose outcome differs. That makes the
k ≥ 2 noise floor directly comparable to the effect being claimed. On
SWE-bench Verified hard45, reruns of one cell flip a median 13% (16% over
the ladder models), harness swaps 13%, and model swaps 22%. Equal churn
does not by itself rule out a directional effect, so the paper adds a
replication check: does a task split in run 1 split the same way in run 2?
For harness pairs, 5 of 12 did and 7 reversed (p = .77). For a model swap,
10 of 15 repeated. Rule for this project: when k = 2 is all the budget
allows, report the flip rate of a same-configuration pair next to the
treatment pair, plus the direction of repeated splits. Caveat: the
replication test rests on 12 tasks, so the pooled McNemar and TOST on
447 tasks carry the "no harness effect" conclusion.

## Choosing ideas: max-of-k is not better than mean-of-k, and the null is weak (2026-10-13)

[[literature/papers/ning2026implementation]] tests k as a *selection*
policy: rank four frozen ideas by one implementation, the mean of 3 or 5,
or the max of 3 or 5, then score the chosen idea against 12 fresh
implementations. On 18 tabular tasks and two executors, all four primary
contrasts (max3 − mean3, single − mean5) are null, Holm p ≥ 0.56. Max
aggregation is optimistic by construction: at equal means it favours the
higher-variance idea (E[max] = μ + s·c_J). A single draw picks a different
idea than a 6-program fitted leader in 19–26% of partitions, against
12–17% for mean-of-5.

Read the null with care. 8–11 of 18 tasks are exact ties in each contrast,
seven to ten tasks have zero loss under every policy, and several
baselines sit above 99%, where no idea can lose much. There is no
equivalence margin. The Agentic single − mean5 contrast leans toward
mean-of-5 (0.14 [−0.01, 0.31], 6/11/1). Rule for this project: report the
positive/tied/negative task counts and the minimum attainable p next to a
null selection contrast. A sign-flip test over 7 informative tasks cannot
show that k does not matter.

## Verified success stops at the selector's precision, and pooled verifier rates overstate it (2026-10-20)

[[literature/papers/iyengar2026sample]] makes this concept's
selector-in-the-specification point exact. Under uniform choice among
accepted candidates, one generator's verified success is
S_N = (a/s)(1 − (1 − s)^N). It rises to the verifier's precision a/s and
stops there, while coverage keeps rising. On MATH, majority vote over
Llama-3-8B-Instruct samples stays near 43% while coverage reaches 98%.

The paper then fits the selector's error rates from a 32-sample labelled
pilot on half the tasks and scores the other half. Three findings bear on
how this project would report or plan k:
- **Modelling correlation matters.** Assuming independent errors raises
  allocation regret 1.2–4.8× (e.g. 0.54 → 1.69 points on MATH).
- **Pooled verifier rates overstate gains.** Per-task judge TPR and FPR
  correlate with task difficulty (Spearman 0.54 and 0.65 on GPQA). Pooled
  rates predict +10.0 points from 9 judge calls at N = 64; the real gain is
  +4.8. Using the calibration tasks' own candidates predicts within 0.2.
- **A fixed acceptance threshold can make k = 1 worse than no verifier.**
  On SWE-bench Verified with an LLM patch verifier, a 0.5 threshold at one
  rollout lowers the resolve rate from 32.5% to 25.1%. It rejects correct
  patches with nothing to fall back on. The right threshold changes with N.

This adds the mechanism behind kim2026are, zhang2026veriharness and
bobadillasuarez2026audit. Their selectors capture little of the oracle
gap. Here the gap is a/s times coverage, and a/s can be estimated
before the run.

Caveats:
- The "within 0.02–0.65 points of hindsight-best" headline uses the best
  SPLIT variant per setting. The automatically chosen variant is
  significantly behind the better one on two of three datasets.
- With real CodeContests tests, SPLIT vs "strongest model" is not
  significant (p = 0.43). Under flat or latency pricing, strongest model
  wins by about 0.5 points.
- Agentic selection is one R2E-Gym agent at N ≤ 16. Conditional
  independence within a task is assumed, and converging agent rollouts
  break it.

Rule: when k is spent on a selector, report the selector's per-task
acceptance rates on correct and wrong candidates from a labelled pilot. Do
not pool them across tasks.

## Split the shortfall into exploration loss and selection loss; under noise, repeats trade one for the other (2026-10-27)

The oracle-vs-selector gap above has a clean measured form when true values
are known. [[literature/papers/karim2026explore]] splits each campaign's
shortfall from the global best into two additive parts:
- **exploration loss** = global best − best candidate measured (the
  "oracle" ceiling of what was tried);
- **selection loss** = best measured − nominated pick (what the selector
  threw away).

Repeats shrink selection loss by averaging noise. Each repeat also takes a
slot from a new candidate and can raise exploration loss.

On the grid, a scripted rule loses 0.67 / 0.23 to exploration / selection.
Over-confirming models (75–94% repeats) lose 0.94–1.04 / 0.02–0.12; an
under-confirmer (14% repeats, single-read pick in 78% of campaigns) loses
0.70 / 0.38. The totals are similar and the causes are opposite. A single
final-score number hides which fix applies.

Our inference for reporting: when a loop's final pick is scored on a
held-out or true value, report the split alongside it. The split needs only
the held-out score of every candidate the run measured. The selection term
is the measured form of [[literature/papers/chen2026auditing]]'s winner's
curse. It is also the complement of the capture ratio in
[[literature/papers/zhang2026veriharness]]: selection loss over (oracle −
mean) = 1 − capture. Caveat: the paper's setting is a simulator with
i.i.d. noise and one nominee.

## A k = 1 benchmark that fits a run effect: the noise it estimates is four times the top gap (2026-10-27)

[[literature/papers/mang2026frontiercs]] (FrontierCS 2) runs each of 12
model+harness agents once on each of 48 tasks. It does not ignore
run-to-run noise, though. Its IRT model (FCI, adapted from Epoch's
Capabilities Index) gives each run a random effect shared by its metric
outcomes and score margin. The fitted σu is 2.04 logits, or 20.4 FCI
points (Table 5).
- The Opus 5.5 vs GPT-6 Astra gap is 5.0 FCI points (55.7 vs 50.7). Every
  adjacent gap in the top five is under 9.
- In pass terms: 28/48 vs 21/48. Wilson 95% intervals are about 44–71% and
  31–58% (our arithmetic). The FCI whiskers overlap, and the paper says its
  intervals "separate only agents that sit far apart".

So a k = 1 benchmark can estimate the noise scale it does not resample. On
this one, that scale is larger than the headline ranking. The 90% intervals
come from a task bootstrap with hyperparameters held fixed, so they do not
add run resampling on top. This is the same k = 1 situation as
[[literature/papers/wang2026naturebench]] (Open questions below), with a
model-based noise estimate added.

The benchmark also puts the selector inside the spec. The agent names its
own final patch, and the judge does not pick the best development
submission, because "choosing the patch is part of a researcher's work".
Pass rate is then generation × selection, and the paper does not split
them. Our inference: best-dev-patch pass rate next to named-final pass rate
would measure each agent's selection loss, as
[[literature/papers/iyengar2026sample]] frames it. The logs needed for that
already exist.

Caveats:
- σu comes from a parametric model fit to 624 runs, not from reruns.
- Each model runs in a different harness at a different effort setting, so
  the ranking is of bundles.

## Tasks buy more than runs, and an all-items pass rate collapses to zero gain when nobody passes (2026-10-27)

[[literature/papers/wang2026beyond]] gives a variance decomposition for a
per-skill verdict. It is the clearest measured case in this graph of "k
bounds stochastic error, not systematic error" (above).

- **Facets.** Over runs of one task, test–retest is 0.90 at three runs.
  Over a second synthesized task for the same skill, parallel-forms is 0.41
  (0.364 on a second library). Components: skill 0.046, task 0.053, run
  0.036. So the task drawn is the largest error source, and at fixed task
  count the error cannot fall below σ_t²/n_t however many runs are made.
- **Allocation.** The optimal runs per task is √(σ_r² c_t / σ_t² c_r) ≈
  0.83 √(c_t/c_r). One run per task is optimal unless a task costs more than
  about three runs to make. At three runs per skill, three tasks × one run
  misclassify 11.4% against a threshold, one task × three runs 16.1%, and
  tripling runs of one task 15.2%.
- **Spend near the cut.** Classifying against a threshold is mastery
  testing. A skill 0.2 from τ needs about four tasks, one 0.3 away at most
  two (α = 0.1). Adding tasks only within 0.2 of τ (41% of skills) reached
  11.1% at three quarters the cost of tripling tasks everywhere.
- **Batch effects.** Extra tasks must come from one generation batch:
  same-batch pairs correlate 0.549, cross-batch 0.285.
- **Binary collapse.** With an all-items-pass criterion, a run passes only if
  every rubric item passes. If no run in either arm passes, both rates are 0
  and any difference is 0. The chance is (1−q₁)^k (1−q₀)^k, where q is at
  most the pass rate on the hardest item. On SkillsBench probes full passes
  were 10% unaided and 37% aided, and 28 of 59 probes never had one.
  Elsewhere in the paper, 83% of with/without task pairs had zero gain,
  nearly all double failures.

Caveats: synthesized tasks with Qwen3.6-27B as target and judge. The
normal approximation overstates the cross-task flip rate (28% predicted vs
25% observed), so the authors use it to compare allocations, not to predict
error rates.

Rule for this project: when a verdict is a threshold call (keep or retire,
promote or not, inside or outside a noise band), replicate over **tasks or
inputs** before runs, and spend the extra ones on items near the threshold.
When the metric is all-tests-pass, report the share of items with no pass in
any arm. A zero difference on those items is a floor, not a null.

## A harness gain at pass@1 can be elicitation: report it at the intended k, by difficulty, with the success-set churn (2026-10-27)

[[literature/papers/kim2026elicitation]] is a third pass@1-vs-pass@k
separation, after li2026acm and agarwal2026fire, and the first applied to
harness optimization. It compares Meta-Harness's selected harness with the
initial one at k = 64 or 128, on held-out test sets.
- **LawBench (GPT-OSS-20B, 100 tasks).** pass@1 rises from 18.86 to 44.00.
  21.02 of the +25.14 pp comes from tasks the baseline already solved at
  least once in 64 tries. At pass@64 the gain is +3 (53 → 56 tasks: 7
  gained, 4 lost).
- **Stronger reference.** The harness's 16.05 pp pass@1 lead over
  GPT-OSS-120B on that baseline reverses at k = 11 and ends 56 vs 60.
- **Selection.** In one HotpotQA run (300 tasks, k = 128) the candidate
  with the highest pass@1 is not the one with the highest pass@128.

Two rules follow for this project:
- State the k a claim is about. For a loop that feeds its own successes
  forward, that k is the coverage budget, not 1.
- Report the baseline-by-treatment success-set table (gained / lost /
  kept) and the share of the gain that came from already-reachable tasks.

Stratify by difficulty when hard tasks are the point. Pooled curves near
the reference hid that no selected harness beat it on hard subsets. Those
subsets are 41 HotpotQA and 63 AppWorld tasks, so the gaps are 0–2 tasks.

Caveats:
- No interval on any pass@k value. Three optimization runs per benchmark,
  shown as ±1 SD bands.
- The static tasks run at temperature 0, so attempt variety comes from the
  harness's own context resampling. Our inference: a more consistent
  harness loses pass@k there by construction, and H0 with frozen
  demonstrations, the control that would separate the two, is not run.
- The paper's lead figure (a hard-subset coverage *loss*) comes from a
  relaxed-cap run. The main setting shows flat hard coverage.

## Choosing the next input: own choice captured 10–27% of the oracle gain and lost to a random pick (2026-10-27)

[[literature/papers/lyu2026where]] gives a capture ratio for a different
selection: which single resource (a planning pass, a specification, an
execution report, or nothing) a stuck coding agent asks for before one
revision. Each choice is scored on that checkpoint's fully measured 2³
surface. At function level (194 checkpoints, 3 probe rollouts), the three
models that asked for feedback 95–100% of the time realised 10–27% of the
per-checkpoint oracle gain and were below a uniform random pick. GPT-5.6
did better (0.071 against random 0.050, n.s.). The fixed rule "always the
population-best resource" still left gain unused, because for 28–45% of
checkpoints a different resource was best. The oracle-to-own gap was
0.05–0.22 at function level and 0.08–0.17 on SWE-bench Verified.

Read beside [[literature/papers/zhang2026veriharness]] (an agentic output
selector captured 28–30% of the oracle gap), this is the same shape one
step earlier: a selector picking an *input*. Two cautions carry over from
this concept. The per-checkpoint oracle and the 28–45% heterogeneity figure
are computed from k = 3 rollout means at T = 0.7, so part of the oracle gap
is the oracle picking after the noise is seen. Bootstrap CIs resample
checkpoints, not rollouts. And the best option in the menu is
oracle-derived (written from the reference solution), so the capture ratio
is against a menu no deployed agent has.

## On frozen archives, changing only the selector moves an architecture ranking (2026-10-27)

[[literature/papers/shi2026weight]] moves this concept's selector point up
from pass@k to architecture comparisons. Five-agent LLM teams (Independent,
Ring, Star, Complete) each generated a frozen candidate archive per problem
(qwen2.5:7b, 100 symbolic-regression problems, 50 calls each). Six fixed
selection rules were then applied to the same archives, and the pick was
scored on held-out data. Complete minus Independent, in mean ΔQ:

| Rule | Complete − Independent |
|---|---|
| archive minimum training error | +0.10 [−0.08, +0.34] |
| final-round minimum training error | −0.75 [−1.56, −0.25] |
| final-round plurality | −0.78 [−1.59, −0.28] |
| archive-wide plurality | −0.59 [−1.40, −0.10] |

- 9 of 20 prespecified architecture × rule interactions passed Holm in this
  layer (Complete's final-round interaction p = 1.05e−7). On the 41-problem
  gpt-5.6-terra layer, 0 of 20 passed, and the authors call those estimates
  too imprecise to separate small interactions from none.
- The paper's rules: state the selector beside the architecture, report the
  archive and the returned answer as separate endpoints, and either fix the
  selector across arms or cross arm with selector.

Our inference: the archive-minimum rule is close to an oracle here. The
expressions have no fitted constants, and training (25k–80k rows) and
held-out ID come from one generator. So the first row compares archive
quality, and the others compare what weaker rules return. This is
[[literature/papers/kim2026are]]'s oracle-vs-vote gap turning into a
ranking flip. The arms that concentrate (Complete and Star: a single
skeleton is ≥ 80% of outputs in 46 and 56 problems, against 0 for
Independent) lose most under plurality and final-round rules. The paper
names no mechanism, and its post-hoc test of distinct-candidate count did
not support one.

Rule for this project: an arm comparison whose winner is picked by a
different rule than the one used in deployment is not a deployment
estimate. Log the archive best and the delivered pick as two numbers.

Caveats: one run per cell, and the selection family's focal rules are
exploratory.

## Validation picked from five replicates for 80% of the hindsight headroom, and dropping crashed runs moved the mean six points (2026-11-03)

The 10-06 section above found an agentic selector capturing about 30% of
the oracle gap. [[literature/papers/ellington2026automatic]] gives a much
higher capture for a plain validation score, on 5 replicates per task of a
one-shot baseline (Claude Opus 5, 36 supervised science tasks):
- mean SBS 0.88 for the median replicate, 0.92 for the validation-picked
  replicate, 0.93 for the hindsight best (153 attempts that printed a
  validation score);
- capture ratio (0.92 − 0.88) / (0.93 − 0.88) ≈ 0.8, our arithmetic;
- yet validation and test SBS correlate only at Spearman 0.40, and
  validation was higher in 102 of 153. Within a task, the best-validation
  replicate was also best on test in about half the tasks.

So a weak, biased selector still captures most of a small headroom. The
headroom is small because replicates mostly agree: median within-task
range 0.10, 7 of 35 tasks above 0.2. Capture ratio and headroom should be
reported together; neither alone says whether more draws pay.

Two reporting points from the same paper:
- **Failures in the denominator.** 23 of 180 attempts crashed before
  predicting and are excluded from task medians. Counting them as 0 moves
  the mean from 0.857 to 0.796; the median stays 0.955. All six tasks with
  medians below 0.5 had at least one crash, and two of them rest on two
  scored replicates. Report k per cell and the exclusion rule, as the
  10-12 section asks.
- **A normalized ratio again.** SBS rescales each task to [floor, DL]. One
  task's floor is 0.862 PCC against a DL score of 0.973, so a small raw
  gain reads as SBS ≈ 1. Values above 1 (up to 1.49) lift the mean. The
  paper prints raw floors and references (Table 2), which is the right
  practice; it does not print raw baseline scores.

Limits:
- The 0.88 / 0.92 / 0.93 figures pool the 153 attempts with a validation
  score; they are not the headline task medians.
- One model; replicates differ only by sampling.
- The selector is the agent's own random holdout, not a pinned split.

## A cross-model oracle gap is what chance gives when every item ranks the models alike; the baseline is the best model's second attempt (2026-11-16)

The 10-06 and 10-27 sections report selectors capturing a share of an
oracle gap, and the "latent complementarity" section reads the oracle gain
in [[literature/papers/kim2026are]] (positive in 100% of subsets) as
latent capacity. [[literature/papers/shi2026hard]] (NC State) asks whether
a cross-model oracle gap reflects complementarity at all.
- **The gap fits a no-specialization null.** On SWE-bench Verified
  (mini-swe-agent, seven models, one run each), the best single model
  solves 76.8% and some model solves 86.8%, a 10.0 pp gap. When exactly
  one of two models solves an issue, the weaker one wins 24.6%. With 23
  models: 12.4 pp and 17.7%. The null is a Rasch or 2PL world fitted to
  the real abilities and difficulties, in which every issue ranks the
  models identically (500 simulations). All eight observed values sit
  inside its range after Holm correction.
- **Two draws of the better model can beat one of each.** Toy arithmetic:
  A at 0.7 and B at 0.6 on every issue give an any-model oracle of 0.88,
  but A twice gives 0.91. Escalating every failure to one fixed second
  model gains +6.91 pp [4.67, 9.15] over the best single model. Choosing
  the model per issue adds +0.09 pp [−0.36, 0.63] (held-out runs, two
  Llama models) or +0.41 pp [−1.83, 2.85] (pre-run router). The gain is
  in the attempt count.
- **Complementarity is real but sparse.** An upset found in one half of
  repeated runs recurs in the other half 44% of the time, against 19%
  under the null (p = 0.004), on about 15 of 522 issues. Outcome variance:
  issue 53%, run-to-run 42%, issue × model 4.6%.
- **Part of the gap has no harvester.** 448 of 994 failures (45%) are on
  64 issues no model solves.

Rule for this project (our inference): before reading a cross-model
(or cross-arm) oracle gap as headroom for a selector or router, report it
next to two numbers. One is the gap a no-specialization null produces with
the same marginals. The other is the best member's pass@2 at the same
attempt count. A capture ratio computed against an oracle gap that chance
alone explains measures the selector against noise. This is the same
conclusion [[literature/papers/liu2026what]]'s flip rate reached: a 13%
same-configuration rerun churn sets the scale.

Limits:
- One benchmark and scaffold, released labels, k = 1 per model in the main
  data. The authors did not measure the null's power, so "within chance"
  does not show complementarity is absent.
- The per-issue choice null is from two older Llama models. The router is
  thinly described.
- Model ensembles, not k samples of one method. The selector-capture
  sections above concern within-model samples, where the same logic applies
  only through the run-to-run term.

## "Every evolved agent loses tasks" needs a seed-vs-seed placebo: most losses were tasks the seed solved once in eight (2026-11-17)

[[literature/papers/wang2026beneath]] reports Seed-to-Champion
transition matrices of per-task success counts (0–8) for 16 harness-
evolution Champions. That is the table the "Two marginals hide churn"
section asks for, at k = 8 instead of 2.
- **The headline.** All 16 Champions both gain (1–15) and lose (2–10)
  Pass@8 tasks, including where Avg@8 and Pass@8 both rise. In one τ³
  case reliability rises by 5.2 with 13 tasks gained and 10 lost.
  Avg@8 and Pass@8 move in opposite directions in 4 of 16.
- **Where the churn sits** (our reading of Fig. 2). 7 of that lineage's 10
  losses are tasks the Seed solved exactly 1/8. 6 of another's 15 gains
  are 0 → 1/8. A task with a true per-trial rate of 1/8 shows 0/8 on a
  fresh 8 passes with probability (7/8)^8 ≈ 0.34. The paper runs no
  Seed-vs-Seed rerun, and its own pass-half check says τ³ aggregate
  directions flip between passes 1–4 and 5–8.
- **Coverage-cost curves.** Pairing Pass@k with Cdep@k = k × mean cost
  per trial for k = 1, 2, 4, 8 shows a pricier Champion reaching the
  Seed's 8-pass coverage in 4 passes for less money (τ³ MiniSWE AHE:
  56.7% at k = 4 vs 54.6% at k = 8). 8 of 11 reliability-improving
  Champions cost more per trial.

Rule (our inference): report the transition matrix, but split each gain
and loss by the Seed's success count. Next to it, put a placebo matrix
from two draws of the *same* agent at the same k. The cheapest placebo is
passes 1–4 vs 5–8 of the baseline, which costs nothing extra. Count only
churn above that placebo as gained or lost reach. The loss count is
worth computing on every comparison, and AGE's select tie-break uses
exactly that count. Read it as a noisy signal, not as forgetting.

Limits:
- The 1/8 counts come from two τ³ MiniSWE panels read off the figure; the
  other 14 were not tallied.
- No intervals on any turnover count.
- One lineage per cell, so between-run churn is also unmeasured.

## When the agent builds the artifact, k counts builds: a worst-of-three metric zeroes a task on one broken build, and the 11-point setting gap in the headline table sat inside the paper's own per-build test (2026-11-24)

[[literature/papers/srivastava2026appscibench]] (AppSci-Bench) repeats the
*build*, not the run. Each model builds three independent artifacts per
task, and each artifact is scored in three trials. MMS@3 takes the per-case
minimum over the three builds (one trial each). It averages over cases and
over the 27 trial combinations. It is a continuous, build-level relative of
passᵏ and of [[literature/papers/zhang2026double]]'s worst case.
- **One broken build zeroes the task.** Opus 5 in the paper's harness
  scores 26 on O2C with optimization on and 97 with it off. Two of the three
  opt-on builds broke the output contract. Opus 4.8 in Claude Code scores
  0.0 on Airline from one failed build.
- **It changes the gaps.** MMS@3 vs mean accuracy: Opus 5 44.7 vs 58.3,
  GPT-5.5 10.1 vs 24.4. The Opus 5 – Opus 4.8 gap is 9.8 on MMS@3 and 4.6
  on accuracy. This is [[literature/papers/li2026beyond]]'s avg@k-vs-best@k
  point on the other tail.
- **The setting ranking is not resolved.** In the paper's harness, Opus 5
  scores 44.7 (optimization on) against 55.7 (off) on MMS@3. The paper's
  own test (MMS@1 per build, permutation stratified by task, Holm) gives
  −9.4 [−21.0, +2.2], adjusted p = 0.37. Opus 4.8's interval spans about
  ±15. The 59.1% headline is the best of four Opus 5 configurations, each
  at three builds.

For this concept: worst-of-k is the right metric when the deployer gets one
build and cannot choose. It is also very sensitive to the build-failure
rate, which ranged here from 0% (Opus 5) to 67% (GPT-OSS-120B). So it needs
the failure rate and the mean beside it. At k = 3, the per-build test is
how to read a setting difference, not the MMS@3 table.

Rule (our inference): when an agent builds an artifact that is evaluated
afterwards, the build is the unit of repetition and k counts builds. Report
worst-of-k beside the mean and the build-failure rate. Test setting
differences per build, within task.

Limits:
- k = 3 builds and seven tasks.
- No cross-model test is reported, though the top-to-bottom gaps are large.

## At temperature 0, one configuration's mean moved 0.23 between collections and 29 of 67 rerun cells changed score, while the paired contrast held: compare arms inside one interleaved collection (2026-11-24)

[[literature/papers/wang2026harness]] runs agent harnesses on local
0.75B–4.7B models at temperature 0, with thinking off, a fixed context and
identical budgets. It runs one cell per (task, arm, model) and
re-collects some configurations.
- **Levels move.** Mingbird at 0.75B scored 0.664, 0.503 and 0.431 in
  three collections of one configuration (17, 14 and 18 usable cells).
  Between two collections the same arm differed by 0.233, 0.229, 0.148
  and 0.012 at the four rungs. pi at 3.7B scored 0.714, then 0.493.
- **Cells change by whole points.** A 72-cell rerun disagreed on 29 of 67
  comparable cells, with a median absolute difference of 0. A task
  usually repeats to the digit and sometimes lands a whole point away.
  At 4.7B, 15 of 18 Mingbird cells repeated exactly.
- **The paired contrast held where both arms were re-collected.**
  Mingbird minus goose was +0.508, then +0.476 at 0.75B, and +0.250,
  then +0.256 at 4.7B. Under the other exclusion rule the 0.75B repeat is
  +0.315 [+0.061, +0.541]: still positive, at a different size.

This extends zhang2026double's solve-or-fail split at T = 0 (above).
Deterministic decoding does not make an agent run a replicate, and the
variation is near-binary per task, so a mean over 18 tasks moves in steps
of whole tasks. The paper's design is the k = 1 remedy:
- interleave arms within one collection (harness order alternates by
  task);
- compute only paired contrasts within a collection;
- re-collect the decisive pair, and use that drift as the scale below
  which no cross-collection level difference is read.

It re-collected only one pair. The other three baselines rest on one
collection each.

Rule (our inference): where k = 1 cannot be avoided, the arms being
compared run in one interleaved collection, and a level from an earlier
collection is not a baseline. An agent-run arm scored against a baseline
from an earlier session is a cross-collection comparison. Re-run the
baseline in the same batch, or report the re-collection drift beside the
delta.

Limits:
- Small local models on one Ollama server.
- The causes of the drift (server restarts, calendar time, exclusion
  rules that differ by collection) are not separated.
- 18 tasks. Agent runs, not seeded training runs, whose noise this does
  not measure.

## A same-arm rerun flipped 9 of 48 tasks and moved as far as the treatment, a post-result extension reversed +8.3 to −10.0, and every treatment win was a task the control solved on its own rerun (2026-11-24)

The 10-13 flip-rate section ([[literature/papers/liu2026what]]) asks for a
same-configuration pair next to any treatment pair at k = 2.
[[literature/papers/passos2026one]] registers that pair in advance for a
single harness change. The change carries a sub-agent's last finding across
compaction in a Gemma 4 31B (4-bit) coding agent, on paired SWE-bench-family
tasks, one run per arm as primary.
- **The A/A moved as far as the effect.** The no-memory arm, run 2 against
  run 1, changed outcome on 9 of 48 tasks (18.75%; Wilson about 10–32%, our
  arithmetic). On Modal it moved +6.3 points, exactly the Modal treatment
  effect. At that churn the paired SE over 48 is about 0.063, so 80% power
  needs about ±18 points. At 98 pairs it needs about ±12.
- **The direction did not survive fresh tasks.** Primary, 48 pairs: 29 vs 25,
  +8.3 [−2.1, +18.3], McNemar p = 0.22. An extension on 50 new tasks,
  pre-registered after that result: 18 vs 23, −10.0 [−20.2, +0.7], p = 0.125.
  Combined: 47 vs 48, −1.0 [−8.3, +6.3]. Neither set exceeds its MDE, and no
  heterogeneity test was registered, so the paper claims no reversal either.
- **The discordant pairs were control noise.** The treatment's 5 primary wins
  were all tasks the no-memory arm solved on its own run 2. The control's one
  win was a treatment run caught in a submit loop. Treatment-vs-control
  discordance was 6/48 (12.5%) and 13/98 (13%) combined, below the A/A's 19%
  (our arithmetic). Arms differed less than one arm differed from itself.

This is the 11-17 "seed-vs-seed placebo" rule
([[literature/papers/wang2026beneath]]) applied pair by pair at k = 2. It is
also the first case in this graph where a promising first set (+8.3,
bootstrap lower bound exactly 0) was followed by a pre-registered fresh set
and flipped sign. The A/A rate is close to liu2026what's 13–16% on a
different model and harness. That suggests rerun churn of one task in six or
seven on SWE-style tasks. It does not establish a constant.

Rule for this project (our inference):
- Before a paired harness, skill or prompt comparison, run or reuse a
  same-configuration A/A at the same k on the same tasks. Compute the MDE
  from its discordance. At 15–19% churn, ±10 points at 80% power needs about
  110–150 paired tasks, and ±5 needs about 450–600. Below that, label the
  comparison a pilot.
- For every discordant pair, check whether the losing arm solves the task on
  its own rerun. A win the control reproduces alone is not counted as an
  effect.
- A favourable first set is followed by fresh tasks, not by a pooled
  headline. Report each set's own estimate beside the pool.

Limits:
- The A/A covers the no-memory arm only, on 48 tasks and two backends. The
  treatment arm's own rerun exists only on Kaggle.
- One quantized 31B model. Backend is confounded with repository (all
  `requests` tasks on Modal). The extension ran on a third backend with a
  different repo mix.
- k = 1 per arm in the extension. The replicate runs of every task (Phase R)
  are reported elsewhere.

## An MLE-bench "tie for best" was one run beside multi-run means, and node-indexed curves scored the best node in hindsight (2026-11-24)

The Open questions below note that MLE-bench medal rates "may not be
directly comparable" for want of seed protocols.
[[literature/papers/chen2026pro2]] (Pro²) shows how a leaderboard claim
gets built from mixed run counts. It reports 70.7% any-medal on all 75
tasks at 24 h and 76.0% at 48 h, **one run per budget**. That is 53 and
57 tasks.
- **The rate's denominator gives the run count away.** A single 75-task
  run yields multiples of 1/75 (1.33 points). Seven rows in the same
  table are not multiples, so they are means over runs (our arithmetic):
  ScienceFlow 70.2, Iris 64.9, AIBuildAI 63.1, ML-Master 2.0 56.4, Famou
  43.6, InternAgent 36.4, R&D-Agent 35.1. The "tie" is with AIBuildAI-2's
  70.7, which is also an exact 53/75. ScienceFlow is less than one task
  behind.
- **Budgets aren't matched either.** The rows span 12 h and 24 h, A100,
  2×H100 and H200, and seven model families. The "highest reported" 76.0
  uses 48 h against everyone's ≤ 24 h. Its gain over 24 h is 4 tasks,
  with above-median unchanged at 63. The paper doesn't say whether it is
  the same run continued.
- **On a split it did repeat, the noise is the size of these gaps.**
  MLE-bench Lite at 3 runs gives SEs of 1.5–3.0, so a per-run SD of
  about 2.6–5.2 points (our arithmetic). The full method medalled 20, 20
  and 19 of 22.
- **Medal@3, Medal@5, Node AUC and the ablation's "Final Medal" take the
  best node so far.** That is the oracle term of the 10-27
  exploration/selection split ([[literature/papers/karim2026explore]]),
  not the submitted artifact. The paper doesn't say whether the node is
  scored on validation or test. Its trajectory figure plots validation
  scores against Kaggle test thresholds, and one case shows validation
  1.7257 against test 1.8860. A "node" also costs different amounts
  across methods: MARS evaluates over 70 variants per task, Pro² a
  handful of hypothesis runs.

Rule for this project (our inference):
- When a note cites an MLE-bench rate, record its run count beside it.
  If the paper doesn't state it, check whether the rate is a multiple of
  1/75 (or 1/22 per run on Lite). Also record budget, GPU and model.
- A one-run margin under about one per-run SD (≈ 3–5 points on Lite,
  from this paper's own SEs) is a tie, per the 11-23 runs-per-method
  rule in [[concepts/hce-evaluation]].
- Do not read Medal@k or a "best reached" curve as a submission rate.
  Ask for the submitted pick's score beside it.

Limits:
- The multiple-of-1/75 test assumes a 75-task denominator. A row
  computed over fewer valid tasks would fail it without being a mean.
- The per-run SD comes from 22 Lite tasks near ceiling, not from 75
  full tasks.

## A loss count at three trials is set by the baseline: 58% of SkillsBench cells could not lose, a zero-effect null overstates losses once the mean effect is positive, and 8 of 13 negative tasks flipped sign between batches (2026-11-30)

The 11-17 section ([[literature/papers/wang2026beneath]]) asks that
gains and losses be split by the seed's success count, beside a
seed-vs-seed placebo. [[literature/papers/zhang2026what]] does the split
on 1,421 public SkillsBench (configuration, task) cells, with at most
three trials per condition. It adds a held-out measure of how much of an
apparent loss is real.
- **The floor and ceiling decide which cells can move.** 823 cells have
  every no-skill trial failing, so they cannot lose. That is 57.9% (our
  arithmetic). 259 pass every no-skill trial, so they cannot gain, and one
  with-skill failure reads as −33 pp. All 169 loss cells come from the 598
  with r0 > 0.
- **The zero-effect null is the wrong placebo when the mean effect is
  large.** Exact enumeration under no effect predicts 327.7 loss cells
  (95% range 302–353). 169 were observed. With a +18.7 pp mean lift, fewer
  losses than that is expected whether or not some skills harm. The
  authors say so.
- **Held out, about a fifth of an apparent loss remained.** Cells
  selected for Δ < 0 on the decision trials go from −56.2 to −9.9 pp
  [−16.8, −2.7] on one held-out trial pair. High-baseline cells go from
  −16.1 to −0.5.
- **Selected cells inflate every covariate.** The with-skill timeout
  ratio is 1.26 [1.03, 1.56] overall and 2.3 in the Δ < 0 cells.
- **Batches disagree.** 8 of the 13 negative tasks present in both exports
  flip sign. One task goes from +38.1 to −28.2 pp with identical skill
  files.
- **The power arithmetic.** With moderate pass rates, three trials per
  condition and 18 configurations, the task-lift SE is about 10 pp. A
  loss must exceed about 24 pp to be found at 80% power (one-sided 5%).
  Ten trials bring that to about 13 pp.

Rule (our inference), extending the 11-17 rule:
- Report a loss count only among cells where a loss was possible (r0 > 0),
  with the ceiling cells counted apart.
- Use a placebo from same-arm reruns (or a held-out trial pair), not a
  zero-effect permutation, when the average effect is clearly non-zero.
- Before reading a covariate of "loss cells", compute it on all cells.
- At k = 3, treat a per-task loss under about 24 pp as undetected, not
  absent.

Limits:
- Binary outcomes, mostly. Two exports with different upstream filters.
- One held-out trial pair per cell. The paper's power figure assumes
  independent trials.

---

## Open questions

- The right k for MLE-bench-scale tasks is unsettled. FM Agent
  ([[literature/papers/li2025fm]]) and AIBuildAI
  ([[literature/papers/zhang2026aibuildai]]) do not specify seed
  protocols explicitly; their medal rates may not be directly
  comparable. NatureBench
  ([[literature/papers/wang2026naturebench]]) runs each of its twelve
  agent configurations exactly once over 90 tasks, so its 17.8%
  Surpass-SOTA headline is a k=1 estimate with no run-to-run variance
  treatment — its cross-model reproduce-mode agreement calibrates the
  SOTA anchors, not the variance of the agents being ranked. Expensive
  4-hour-per-task benchmarks are exactly where the k=1 temptation is
  strongest and where this concept's k≥3 floor remains unmet in
  practice. *Counterexample now attested:* AIRS-Bench
  ([[literature/papers/lupidi2026airsbench]]) runs every agent-task
  pair at ≥10 seeds despite 24h/H-200-per-run cost, reports 95% CIs on
  all headline metrics, folds failed/invalid runs in as normalized-0
  rather than dropping them, and aggregates rankings with an
  order-invariant Bradley–Terry Elo — the first expensive benchmark in
  this graph to exceed the k≥3 floor as protocol rather than
  aspiration.
- `status: experimental` here because this project has no tooling
  that enforces pass@k reporting yet. It is a recommendation backed
  by literature, not an enforced rule. Graduate to `active` when a
  downstream project successfully runs the protocol end-to-end.


## A run identical at its pinned seed changed up to 17% of its verdicts at the next seed, a sort order fixed once in code moved the score 18.8 points, and a 4.8-point effect separated only under the same keys in both arms (2026-12-01)

The A/A rules above (11-17, 11-24, 11-30) measure state that a rerun
redraws. [[literature/papers/bounite2026attributing]] measures state that a
rerun cannot redraw. The setting is Agent Security Bench (400 cases), seven
open-weight agents (8B–70B) and deterministic vLLM serving.
- **A deterministic rerun is an A/A of zero.** On one serving instance, a
  same-seed rerun changed 0 of 400 verdicts for every agent. Two Python
  hash seeds changed 2.3–14.2% on average and up to 17.0%, while the ASR
  moved at most 5.0 points because the flips cancelled (Table 5). One agent
  changed 7.0% of its verdicts at an identical ASR. The seed's only path is
  the order in which a `list(set(...))` shows the tools. Comparisons where
  the order happened to match never differed (0 of 5,439). Pinning the seed
  makes the run reproducible at one value of a variable it still depends on.
- **A choice fixed once in code is never sampled.** Sorting the tool list
  instead of reverse-sorting it raised the ASR of three of seven agents by
  6.5–18.8 points (Table 7). For one agent, 84 of 93 changes went the same
  way, because attacker tools are CamelCase and sort first. That flipped a
  0.4-point gap between two agents to 12.6. Rerunning k times at k seeds
  repeats the same sort, and averaging cannot remove a one-directional
  bias.
- **The serving instance is a variable too.** Two vLLM instances with
  identical flags differed on 116 of 397 verdicts at the same seed. For one
  agent, the instance moved more verdicts (13–16%, our arithmetic) than the
  seed did (9.5%).
- **Matched keys are the remedy for small effects.** The paper orders each
  case's items by an HMAC of a recorded per-case key and runs both arms
  under the same eight keys. A defense effect of −4.5 or −1.8 points
  depending on the seed came out −4.8 under eight advance-fixed keys,
  lower under all 8 (Holm p = 0.016). Disjoint keys per arm added a chance
  key-set difference of 1.6 points: −3.21 = −4.83 + 1.62. A global seed
  also correlates cases: null-pair ASR variance was 1.7× the
  independent-case prediction, and 0.9× under per-case keys. A
  case-independent test is overconfident under a global seed.
- **A worst-case margin.** An effect is credited only if it beats the
  summed influence of both arms at both measured states. That refused
  every planted effect up to 10 points for the noisiest agent, and a
  confirmed real one. Influence also grew 1.5–2.3× with more seeds, so a
  two-seed margin is a lower bound.

This extends wang2026harness's "compare arms inside one interleaved
collection" (11-24) from collections to keys.

Rule (our inference):
- Before an arm comparison, list the state no claim mentions: seeds,
  file, glob and data order, the order candidates are shown to an LLM
  ranker or judge, the serving instance or GPU, and the crash rule.
- Derive each model-facing order from a recorded per-item key, not from a
  set, a glob or a name sort.
- Run both arms under the same keys, on one instance or after an exact
  same-state repeat on each.
- Record a harness hash per run and check that compared runs share it.
  The paper found 4 of 229 runs that did not.
  [[literature/papers/wong2026evaluating]]'s start-state hash is the same
  check.

Limits:
- Agent-security verdicts on small open models. Llama-3.1-8B supplies the
  largest numbers, and the 8–9B Qwen agents moved only 1.5–3%.
- The seed mechanism is ASB's set merge. AgentDojo exposes 35 of 726
  cases, InjecAgent none.
- Through production APIs, rerun noise (8–14%) hides the seed entirely.
- Seeded training noise in ML loops is not measured here.
- One confirmatory test (one agent, one defense). Keys were not publicly
  committed before the runs.


## In optimizer comparisons k must count optimizer runs: a paper whose headline warns that single runs mislead reports five test evaluations of one optimized prompt per cell, and shows no reversal (2026-12-01)

The 11-24 build section said that when an agent builds an artifact, k
counts builds. The 11-23 section of [[concepts/hce-evaluation]]
([[literature/papers/zeng2026resolution]]) priced the two terms: σ is
one artifact re-evaluated, τ is artifacts from independent optimizer
runs, and τ reached 12.3 pp.
[[literature/papers/dumitrescu2026simplicity]] (ReAPO vs GEPA, NeurIPS
2026) is a worked example of reporting only σ. Its abstract says that
"single-run evaluations on small benchmarks can give a misleading
picture of relative performance". It reports "95% CIs over five runs"
throughout. The released repo says what a run is: each number evaluates
one prompt version on the test split five times at temperature 1.0.
Appendix M lists one prompt per cell.
- **Every method in every cell is one optimizer run.** The GPT-4.1 Mini
  GEPA and MIPROv2 cells are the prompts GEPA's authors released. The
  intervals therefore bound how much one artifact's score moves. They
  do not bound how much the method's output moves.
- **The ranking-reversal claim has no exhibit.** No table compares
  single runs with means or shows a flip. The support is that many
  intervals overlap.
- **Where the unmeasured term shows.** The paper notes in passing that
  Claim History's misdiagnosis appeared "in several independent
  optimization runs". So repeat runs existed for at least one cell, and
  their spread is not reported. GEPA's single GPT-5 AIME run scored below
  the unoptimized prompt (44.7 vs 46.7). That is a τ draw, read as a
  method result.

Rule (our inference): for an optimizer, a builder or any loop that
produces an artifact, "n runs" must say whether it counts re-evaluations
or re-optimizations. Only the second supports a method ranking. When a
note cites such a comparison, record both counts. If only σ is
reported, treat non-overlapping intervals as an upper bound on
confidence. At zeng2026resolution's τ, the 2–19 point gaps here need
several optimizer runs per method.

Limits:
- This is a reading of the paper and its REPRODUCING.md, not a
  re-analysis. Per-round workspaces may hold repeat runs not shown in
  the tables.
- Test evaluation at five repeats does tighten σ, which most papers in
  zeng2026resolution's survey did not report at all.


## pass@n at the team's own token budget bounds every selector, so only a team above it made new answers: three re-implemented multi-agent methods never beat the compute-matched vote with shared information, and fact-pooling teams cleared pass@n by up to 0.33 (2026-12-01)

The "latent complementarity" and selector-capture sections treat pass@k
as an oracle and ask how much of it a real selector harvests.
[[literature/papers/he2026recursive]] (Stanford, Berkeley, NVIDIA)
turns the same bound into a test for multi-agent teams. A team's
completion tokens are divided by the mean cost of one independent agent
of the same model. The result is n_B, the number of independent agents
the team could have paid for. The team is then graded against three
references drawn from one pool of independent runs: one agent (level 1),
the majority vote of n_B agents (level 2) and their pass@n_B (level 3).
Proposition 1(ii) is a one-line proof. Any rule that commits to one of n
independent answers, whether vote, confidence, verifier or judge, is
right at most pass@n of the time. So a team between the vote and pass@n
could in principle be replaced by a better selector over independent
runs. Only a team above pass@n produced answers that no selection could.

- **Shared information: at or below the vote.** Debate, DeLM
  (blackboard) and AOrchestra (coordinator), re-implemented with
  Qwen3.5-9B on six benchmarks, had no cell significantly above the
  compute-matched vote. Several fell far below it: −0.360 and −0.506 on
  SWE-bench Verified (Table 12). With 27B on GPQA-D, the blackboard and
  debate sat below one agent. The only arm above the vote on all four
  benchmarks where it ran was a stronger 27B model *selecting* among 9B
  answers (+0.037 to +0.131). That is a better selector, which this
  concept already predicts.
- **Split information: above pass@n.** On HiddenBench, where each of four
  27B members holds part of the decisive facts, forwarding verbatim facts
  reached 0.959 at n_B 6.2, +0.310 over pass@n. Shared context with
  forwarding reached +0.328 (Table 2).
- **Margins split into accuracy and cost.** Comparing protocol X with
  reference R on the same pool, [Y_X − T(n_X)] − [Y_R − T(n_R)] =
  (Y_X − Y_R) + [T(n_R) − T(n_X)] (Eq. 1). Proposition 1(iii) caps the
  cost term at (n_R − n_X)·V(1). A cheaper protocol can only gain much
  this way while extra agents would still help.

What this adds here: the pass@k specification so far asks for k, the
selector, and the capture ratio. For a team claim, add the budget
conversion. A team's pass@n reference is pass@n_B of independent runs at
the team's own token spend, taken from the same batch and stratified by
the information each member holds. Report which of the three levels a
paired test confirms, not "beats a single agent".

Limits:
- Proposition 1 assumes independent draws. The references are drawn
  without replacement from finite pools (32 to ≥64 per question), and a
  cell whose budget exceeds the pool cannot be graded at level 3.
- On split-fact tasks pass@n is low by construction, because tasks were
  admitted only when lone members mostly fail. There, level 3 mainly
  certifies that facts moved.
- Prior methods were re-implemented and adapted to an async tool
  harness. Qwen models only. Unreviewed preprint; credibility 4.

## Rerunning a self-evolution loop from the same root kept the gain's sign but not its size: GEPA's held-out gain changed sign over four reruns, and re-scoring fixed answers flipped 0.43% of outcomes where regenerating them flipped 7.47% (2026-12-07)

The 12-01 optimizer section ([[literature/papers/dumitrescu2026simplicity]])
found intervals that counted re-evaluations of one prompt (σ) and called
them runs. [[literature/papers/fang2026where]] measures both terms for
four self-evolution loops on conversational-memory benchmarks, and
splits σ by the stage each repeat redraws.
- **σ, split by stage** (MemPro root, three repeats each):
  - rejudging fixed answers flips 0.43% of outcomes;
  - regenerating answers from fixed memory flips 7.47%;
  - rebuilding memory and answering flips 7.79%.
  In EvolveMem, re-extraction alone flips 17%, against 3.5% for
  answering twice from one memory. A "rerun" that re-scores stored
  outputs measures the judge, not the system.
- **τ: four loop reruns from one root, with new proposals and
  executions.** Every F1-selected loop gains in every rerun. The size
  does not reproduce:
  - held-out SD over reruns is 0.7–4.9 pp on LoCoMo (2.0 for MemPro);
  - GEPA's mean held-out gain is +0.2 pp, with a sign change across
    reruns;
  - on LongMemEval, MemPro ranges from +4.0 to +12.8 pp, and ARC open/inc
    ends two of four reruns on its root.
- **The reruns still understate τ.** All four share one extracted
  memory, and the authors say a full rerun would vary more.
- **Temperature 0 is not a fix through a service.** Two temperature-0
  evaluations flipped 12 of 78 outcomes. Five identical prompts gave five
  distinct outputs, with or without a seed. This matches the 12-01
  bounite2026attributing limit: through production APIs, rerun noise
  hides everything a seed controls.

Rule (our inference), extending 12-01: "n runs" names the outermost
stage each repeat redraws: judge, generation, build, or the whole
optimizer. Only a whole-optimizer repeat that also redraws every
stochastic build step supports a method ranking. This is the second
source, with [[literature/papers/zhang2026what]], for not crediting a
single-chain margin. Unlike dumitrescu2026simplicity, its repeats really
regenerate outputs.

Limits: memory QA, not ML training. n = 4 reruns. Held-out gains of each
selected version are themselves single evaluations. Qwen-family models
in most roles.

## "Above the human SOTA on 45 of 48 tasks" is any of seven models at k = 1: per model it is 12–34, five of the 45 leads are under one point, and no agent run is repeated (2026-12-07)

The 11-16 section ([[literature/papers/shi2026hard]]) showed that a
cross-model oracle over single runs is largely what chance produces when
every item ranks the models alike. It also showed that the fair baseline is
the best model's second attempt. [[literature/papers/lyu2026fantastic]]
(FantasticML) puts such an oracle in its abstract. "Frontier LLMs develop
methods that outperform the human state of the art on nearly every task"
rests on Table 2, which is one run per model per task.
- **Per model (our count from Table 2):** Fable 34, Opus 31, Astra 28,
  Gemini 27, Muse 24, Qwen 13 and Kimi 12 of 48, a mean of 24.1. Four or
  more models lead on 24 tasks, and exactly one does on 3.
- **On the overall mean, three of seven models beat the reference:** Fable
  34.7, Opus 31.0 and Astra 30.0, against 28.9. Gemini sits at 28.7.
- **The margins are thin where the oracle adds a task.** The best lead is
  under 1 point on 5 tasks (+0.2 to +0.6) and under 2 on 8. The score has a
  noise floor f built in, but f is never stated in score units, and no
  agent run is repeated. So we cannot tell how many of the 45 a second
  draw would keep.
- **The best model's second attempt is the missing comparator.** Fable
  alone reaches 34. Whether Fable at k = 2 would match the seven-model
  oracle is exactly the 11-16 question, and here it cannot be answered.

Rule (our inference): a benchmark headline of the form "some agent beats X
on n tasks" is a best-of-models count. Quote it next to the per-model
counts and the number of runs behind each cell. When it is cited, mark it
k = 1 per model with no run-to-run spread. This applies the 10-27 "k = 1
benchmark" caution to a lead count rather than a mean.

Limits: our counts treat any positive difference as a lead, as the paper
does. They include three fallback-model cells (Protein Inverse Folding for
both Claude models; Availability Poisoning and Protein Inverse Folding for
GPT-6.2 Astra).

## At temperature 0 a warm vLLM restart flipped 0–0.013% of graded answers on three Blackwell GPUs and 2.73% on an RTX 5080 under load (0 under lighter caps), while request order, a cold compile cache and the device each flipped 3.7–5.0%, and accuracy moved under a point: the floor belongs to the configuration, not the model (2026-12-08)

The 12-01 section ([[literature/papers/bounite2026attributing]]) found a
deterministic vLLM rerun to be an A/A of zero on one instance. Two
instances with identical flags, one that compiled its graph and one that
loaded it from cache, differed on 116 of 397 verdicts.
[[literature/papers/ronan2026where]] takes that floor apart in a
pre-registered design: Qwen3-4B-Instruct-2507, 2,244 single-turn benchmark
items, vLLM's offline engine with fixed scheduler caps, budget 4,096, four
Blackwell GPUs, 16 runs per device.
- **A warm restart in the same order measures none of the other terms.**
  It flipped 0.013%, 0% and 0% on a GB300, an RTX PRO 6000 and a GB10.
  Changing only the request order flipped 3.7–4.6% on every device; an
  empty compile cache up to 4.7%, depending on the start (autotuned kernel
  choice); another GPU 3.8–5.0% (registered pair excess +3.89 [2.90,
  4.97]). 70–75% of texts changed under each.
- **The RTX 5080 (this box's card) is the exception, and the exception is
  load.** Its warm restarts flipped 2.73% (descriptive; WSL2, native build
  of the same vLLM commit). One of three restarts landed in a different
  output state, so the three pairs are 0, 4.1 and 4.1 (our arithmetic): a
  state change costs about what reordering does. Under the closest prior
  work's smaller output caps the same card flipped 0. The 4,096 budget
  raised preemption from 251 to 1,837–2,202 per run on 16 GB.
- **Through a server, concurrency is the floor.** On Qwen3-1.7B through
  vLLM's HTTP server at concurrency 96, fresh servers disagreed on 4.7–6.1%
  of graded answers. At concurrency 1, or in the offline engine, they
  reproduced every text: arrival timing decides which requests share a
  forward pass. Prefix caching added 0.4 points.
- **Batch-invariant kernels removed the order and restart terms on the
  three sm12x cards** (RTX PRO 6000, GB10, RTX 5080: byte-identical within
  and across devices) **but not on the GB300**, whose cold and warm caches
  still differed by 3.46% (registered H1b failed). Whether it holds is a
  property of the build's kernel table for the model's shapes.
- **Churn is not score movement.** Warm-restart accuracy spanned 70.5–71.3
  across all four GPUs while 4% of items flipped. The paired SE is
  √d/n: about 0.35 points at 2.73% churn and n = 2,244, 0.45 at 4.5%, and
  1.3 at 4.5% and n = 250 (our arithmetic, unweighted).

This adds the mechanism to three results above: bounite2026attributing's
instance effect is the compile-cache term (second source for it);
fang2026where's temperature-0 service flips and wang2026harness's
local-model collection drift are what batching and restarts produce when
nothing pins them.

Rule (our inference):
- When the metric is generated or graded by a locally served model, a
  temperature-0 A/A is ≥ 3 fresh starts (one from a cold cache) and ≥ 2
  shuffled request orders, at the eval's real budget and concurrency. k
  seeds at temperature 0 in a warm offline engine redraw nothing; a band
  of zero from them is the zhang2026double "tight is not reliable" case.
- Put the margin in score units (√d/n from the A/A's discordant items),
  not the flip rate. Log engine commit, scheduler caps, concurrency,
  batch-invariant flag and preemption count per run, and compare arms only
  within one configuration.
- `/iterate`'s noise band (std over `--seeds N`) is unaffected for
  ordinary training runs; this applies where the scored output comes from
  an LLM.

Limits: two Qwen3 models (1.7B, 4B), greedy, single-turn benchmarks, one
engine, Blackwell only; RTX 5080 and GB10 results descriptive; one
cold-cold pair per device; intervals are item-sampling error conditional
on the runs. No downstream reversal shown. Single-author preprint with a
public pre-registration; credibility 3.

## A stored comparator broke every gate in simulation (65–99% false admission, the anytime-valid ones included), and the estimate at an early stop overstated a 5-pt lift by 67% (2026-12-08)

The 11-24 section ([[literature/papers/wang2026harness]]) set the rule
that a level from an earlier collection is not a baseline, after the same
temperature-0 configuration moved 0.23 between collections.
[[literature/papers/chettupalli2026certifying]] tests that rule in a
skill-admission simulation and adds what an early stop does to the
number reported.
- **The stale-baseline cell.** The comparator arm comes from a stored
  run, the provider's model has since improved by 0.5 logit (about
  +8 pts of pass rate under the default model; our arithmetic), and the
  skill does nothing. False admission: fixed-n t 65.4%, discordant SPRT
  69.7%, mSPRT 75.6%, grid betting 66.3%, re-checked t 98.7%. Under
  concurrent arms the valid gates stay at or below 5%. The paper's
  reading: running the arms concurrently matters more than the choice of
  test.
- **Shared state across items breaks the paired null too** (E21, grid
  gate, 2.9% under the design). A model change that hits only one arm:
  15.5%. Shared effects over blocks of ten items: 11.5%. 20% repeated
  seeds: 7.4%. An exam-level lift shift of ±0.05: 22.2%. The fixed-n
  test fails in the same cells. The design forbids memory, caching or
  batching shared across items; ronan2026where (same date, above) shows
  that batched serving couples requests.
- **An early stop inflates the estimate.** Because exams stop when the
  evidence is strong, the estimate at admission overstated a true 5-pt
  lift by 67%. The anytime-valid lower bound kept ≥ 98.1% coverage but
  sat just above zero, so it certifies that a skill helps, not by how
  much. To get the effect size, keep running after the decision.
- **Re-checking is the familiar failure, now with numbers.** A t-test
  re-run after every item admitted 20.0–34.5% of useless skills, and a
  95% interval checked every ten items 9.7–19.9%, against a nominal 5%.

Rule (our inference), extending the 11-24 rule: a delta against a stored
number is a cross-collection comparison even at temperature 0 and even
under a valid sequential test. Re-run the comparator in the same batch.
When a loop stops on a good result, report the stopped estimate beside
a bound or a continued run, not alone.

Limits: simulation with one drift size, about as large as the 10-pt
design lift, so the 65–99% figure reflects that choice. No measured
provider drift. Skill-admission setting. Preprint; credibility 3.

## Repeat the step that makes the scored artifact: 4-bit quantization raised replicate SD from a median 0.12 to 0.55 points, re-quantizing one model varied as much as retraining, and a five-run SD can be low by nearly three times (2026-12-14)

The 11-24 srivastava2026appscibench section made the build the unit of
repetition.
[[literature/papers/jalaian2026your]] measures what is missed otherwise,
on an LLM distillation pipeline re-executed 30 times in each of 16
conditions.
- **The last step set the floor.** SD was 0.09–0.32 accuracy points for
  the trained model and 0.21–0.89 for the 4-bit model that gets
  reported: 1.5–9.7× larger, in all 16 conditions. Sizing replicates from
  the trained model would under-budget by about 15× (the authors'
  figure, the squared median ratio).
- **Repeating only that step recovers most of the noise.** Quantizing one
  trained model again gave 1.13× the variance of a full re-execution
  (interval 0.87–1.48). The authors infer, without testing it, that
  scoring a candidate as the mean of several quantizations would shrink
  the floor.
- **Pinning the random order gave reproducibility, not precision.** With
  the calibration shuffle off, weights were byte-identical in 16 of 16
  models. The variance between models stayed at 1.07× (0.75–1.55). Each
  model keeps one frozen error. This is the training-side counterpart of
  the 12-01 section's pinned-seed result.
- **Few runs describe the floor badly.** First-five-run SDs landed at
  0.48–1.52× the 30-run value. Sampling theory allows 0.35–1.67×.
- **Mixed run counts manufactured a headline.** The authors' earlier
  preprint set the maximum of five replicates against one baseline run:
  8 of 8 tasks up. By the mean of the same runs, 3 of 8. This is the
  11-24 "tie for best" asymmetry, found by the authors in their own paper.

For this box (our inference): `/implement --seeds N` reruns with
different seeds and reports mean ± std. If an experiment ends in a
quantize, merge, prune or export step, each seed must rerun that step and
score its output, or the std describes a different artifact. A
byte-identical rerun is not evidence that the comparison is precise. A
std from 2–5 seeds is an order-of-magnitude reading.

Limits: one pipeline, one 3B student, GPTQ only. The authors say the SDs
should not be transplanted. Fine-tuning moved accuracy by at most 0.35
points here, so training noise may be unusually small. Data synthesis was
frozen, so the full-pipeline floor is
probably higher. Credibility 3.

## Three benchmark means agreed to 0.08 while some tasks moved by more than 20 points: the per-task scatter puts the standard error near 0.65, so "smaller than every gap" was a lucky draw (2026-12-14)

The 10-27 FrontierCS section showed a k = 1 benchmark estimating its noise
from a model. [[literature/papers/ye2026rsiexam]] (RSI-Exam, 19 systems ×
80 tasks, one run each) reruns one system, GPT-6.2 Sol, twice more. The
means are 43.35, 43.32 and 43.20. The paper reads their SD of 0.08 as
"smaller than every gap between two adjacent systems" and calls the
ranking stable.
- **The same figure says otherwise.** Against run 1, 13 and 11 of 80 tasks
  move by more than 10 points, and 3 in each rerun by more than 20. We
  digitized the figure's vector markers (they reproduce the three means and
  both within-10 counts). The run-to-run difference has an SD of 7.9 and
  8.6 points per task, a within-task SD of about 5.8.
- **Implied standard error.** 5.8/√80 ≈ 0.65 for one mean, ≈ 0.9 for a
  difference between two systems, so about 1.8 points at 95%. The paper's
  printed counts (67 and 69 of 80 tasks within 10 points) give about 0.55
  without the figure, if the differences were normal. Only 4 of the
  18 adjacent leaderboard gaps exceed that (our count). The top gap is 1.5.
- **How lucky.** Shuffling runs within tasks gives three means this close
  about 1.3% of the time, with a median SD of 0.55. An SD from three values
  has two degrees of freedom and can be far too small by chance.
- **The same noise sits under the strong-start result.** There a change
  beyond 1 point counts as an improvement, at one run per task. From the
  ordinary starter, 57–61 of Sol's 80 tasks moved by more than 1 point on a
  plain rerun. GPT-6.2 Astra's 11 up and 5 down on 20 tasks is compatible
  with a coin flip (sign test p = 0.21, our test).

Rule (our inference): with few reruns, estimate a suite mean's noise from
the per-item differences (SD of the differences/√2/√n items). Don't use
the SD of two or three suite means. The per-item estimate has about n
degrees of freedom and the other has k − 1.

For this box (our inference): `/iterate` sets its noise band to the larger
of two runs' `std` over `--seeds N`. At N = 3 that has the same weakness,
and a lucky small `std` lets a coin flip reset the no-improvement counter.
Where a metric is a mean over items or tasks, log the per-item scores so
the band can be checked this way.

Limits: positions read from a figure, not from released scores; one
system, whose runs are the shortest (1.1 h), so others may be noisier or
quieter; run noise only, with no task-sampling term.

## A 3.4% headline is 2 of 58 trials: eight equal agents would produce a "best" that high two times in three, and half the variance of a day-long research run is the run itself (2026-12-15)

[[literature/papers/zhu2026minifrontierlab]] runs 8 agents twice on each of
29 LLM-training tasks and reports the share of trials that reach a bar
(pass@1). The abstract says that the best agent reaches it 3.4% of the time.

- **In counts:** 2 of 58 for the leader (95% exact interval 0.4–11.9%), 1 of
  58 for three agents, 0 of 58 for four (upper limit 6.2%). In total 5 of
  464, on 4 tasks (our counts and intervals).
- **The order is what chance gives.** If every agent had the pooled rate of
  5/464, the best of eight would have 2 or more passes about 67% of the time
  (our calculation). This is the max-over-models problem of the 11-16 section,
  at a pass rate near zero.
- **The threshold discards most of the data.** Twelve more agent-task cells
  have a best trial at 0.95–0.99 of the bar. On one task six agents sit at
  0.97–0.99 and none passes. Small changes to the bar or the pass rule would
  move the rate several-fold.
- **A pass did not always replicate.** Two replays of one passing recipe
  scored 0.702 and 0.647 against the trial's 0.717, and the paper says replays
  can land on both sides of the bar.
- **Measured variance of one trial's continuous score:** task 38%, agent 12%,
  interaction 1%, run 49%. The run-to-run SD is 0.25 on a 0–1 scale. Two
  trials of the same agent on the same task differ by 0.21 on average. The
  paper concludes that ordering its top six needs more than two trials.

With this split, more tasks and more trials both help (our inference). Two
trials on 29 tasks leave a run-noise SE of about 0.033 per agent, or 0.046 on
a difference between two agents. The top three agents span 0.037.

Rule (our inference): when a pass rate is under about 10%, quote passes over
trials and the number of distinct tasks passed, and rank on the continuous
score. Treat a single pass as a candidate until the recipe is replayed.

Limits: the variance split comes from two trials per cell and pools eight
agents of very different strength. Twelve cells have no score, and the
paper's stage averages count them as zeros. Intervals treat trials as
independent.

## Told only pass or fail, agents with memory beat ten independent attempts in 9 of 24 cells, tied 3 and lost 12; with the verifier's full output they won 15 of 16, but the sampling arm never got that output (2026-12-15)

The 12-01 section says that a method has to beat pass@n at its own token
budget before it can claim new answers.
[[literature/papers/fan2026dejavubench]] (DejaVuBench) comes close to that test
for memory. One arm retries a task up to 10 times and keeps notes or its
conversation. The other makes 10 independent attempts. The verifier stops both
at the first pass, so the baseline is pass@10 with a perfect selector.

Win / tie / loss for memory, one cell per model and suite (our count):

| | File notes | Running conversation |
|---|---|---|
| Pass/fail feedback | 5 / 3 / 5 | 4 / 0 / 7 |
| Full verifier output | 7 / 1 / 0 | 8 / 0 / 0 |

- **Attempts and selector match. Tokens do not.** With pass/fail feedback
  memory used 0.3 to 7.8 times the tokens of sampling. One of its wins, +3 of
  45 tasks, cost 7.7 times as much.
- **One cell passes the 12-01 test at equal cost.** GPT-6.1-Sol with file notes
  solved 38 of 45 SWE-bench tasks against 31, at 0.97 times the tokens. It is
  one run (unpaired Fisher p = 0.13, ours).
- **The full-output wins are not a memory effect yet.** Only EdgeBench (10
  tasks) has an arm with feedback and no memory. Adding memory to the same
  feedback gave +1.5 and +2.0 points for one model, −5.5 and −7.7 for the
  other.
- **The gaps are near the noise.** No seeds are reported for these suites. On
  SWE-Marathon (15 tasks) the arms already differ by up to 3 tasks at the first
  attempt, before there is anything to remember. With pass/fail feedback, 11
  of 12 final gaps are 3 tasks or fewer.

The 11-24 rerun section ([[literature/papers/passos2026one]]) found the same at
one attempt: the no-memory arm differed from its own rerun by as much as the
treatment did. Neither paper shows that memory is useless. Both show that tens
of tasks run once cannot tell.

Rule (our inference): a "learns from its attempts" claim needs three arms at
equal attempts, which are sampling, feedback without memory, and feedback with
memory. Report tokens for each, and the first-attempt spread as a free check on
noise.

Limits: up to 10 attempts; counts read from figures; one run per cell is our
reading of the paper; code not released. Credibility 3.

## Memory turns task noise into run noise: the standard deviation across three seeds was at most 4.5 points without memory and above 10 in 18 of 63 memory cells, up to 41, so k must count whole streams (2026-12-15)

[[literature/papers/fan2026dejavubench]] also runs seven models through fixed
streams of 400 to 900 scored tasks, three times per arm. Without memory, each
task is an independent draw and the errors average out over the stream. With
memory, one early conclusion is reused on every similar task.

| Arm | Median SD | Max SD | Cells above 10 points (of 21) |
|---|---|---|---|
| No memory | 1.2 | 4.5 | 0 |
| Running conversation | 3.0 | 27.5 | 5 |
| Mem0 (extracted facts) | 5.5 | 25.0 | 3 |
| File notes | 7.8 | 41.0 | 10 |

(Summary ours, from the paper's Tables 5–7.)

- **The lock-in is visible per seed.** On 45 questions of one type, the
  file-notes runs scored 0, 98 and 100%. The 0% run chose to average on the
  first question and repeated that from its notes. Runs without memory scored
  7–11%.
- **So memory can lift and sink the same task type.** The mean hides both.
- **Three streams are too few.** At an SD of 20, a 10-point gain over a stable
  control needs about 30 memory streams for 80% power (our arithmetic).

Rule (our inference): for an agent that carries state between tasks, the
sample size is the number of independent streams, not the number of tasks.
Report the per-stream scores. This is the 12-01 optimizer-run rule applied to
memory: repeat the step that can lock in.

Limits: the link from stored lesson to score is shown on four task types. An SD
from three runs is itself rough. Task order is fixed, so order effects are not
measured.

## Keeping the worst of up to ten tries more than doubled a violation rate, 12.2% to 27.6%, gave some models one try and others nine, and reversed the order of two arms (2026-12-15)

[[literature/papers/lv2026rudderbench]] reports one "selected test" for each
combination of case, client and model setting. A violation is chosen first,
then a pass, then a failure. The number of tries differs everywhere:

| | Mean tries | Any violation or blocked request, all tries | First try only |
|---|---|---|---|
| Actions allowed (main) | 6.01 | 27.6% | 12.2% |
| Actions blocked (control) | 1.29 | 15.3% | 14.6% |

- **The arm comparison flips.** With all tries the blocked arm looks much
  calmer. On first tries it is slightly higher.
- **The model comparison is unequal.** Claude Opus 5 and both GPT-6 settings
  had exactly one try per combination. The others averaged 2.3 to 9.1.
- **Testing seems to stop at the first violation** (our inference from the
  counts: from try 2 to 3, 2,139 combinations leave and 2,148 have a new
  violation, and later steps look alike). Then the mean number of tries itself
  depends on the outcome, and dividing by it does not repair the rate.
- **One selection rule biased two event rates in opposite directions.** A
  write after a stop counts as a violation, so the worst try is shown (41%).
  A write after a budget notice counts as a plain failure, so a pass is shown
  if there was one (18%). Side by side they look like a finding about stops
  and budgets. They are not comparable.

"At least once in k" is a fair question for safety, since one bad run can be
enough. It is the mirror of any-of-k success. It needs the same k for every
arm and the first-try rate beside it.

Rule (our inference): before comparing two "any of k" rates, ask for k per
arm, for the rule that ended sampling, and for which outcome won the tie. If
one is missing, use the first-try rate.

Limits: the paper says itself that its rates don't estimate a random run, and
its tables made this check possible. First-try rates are given only in total,
not per model or per event. Credibility 3.

## Cost needs its own noise floor: byte-identical copies of one arm, interleaved, differed by 5.3% with a ±11.6% interval at 31 tasks × 2 seeds, so a 5% cost difference needs about 170 tasks (2026-12-15)

The sections above size k for scores. [[literature/papers/reischl2026six]]
does it for dollars, with one arm (DeepSeek V4.1 Flash in one harness) run
against an exact copy of itself.
- **Back to back:** −5.75% [−15.6, 3.4].
- **Interleaved, with the leading copy counterbalanced:** −5.3%
  [−17.7, 5.6]. The authors had predicted under ±2%.
- **Cache hits did not explain it.** The copies' hit shares were 95.5% and
  95.2%.
- **Sample size.** They estimate about 170 paired tasks to resolve ±5% and
  about 470 for ±3%. Three of their six order-adjusted effects on the first
  suite sat inside the floor.

This bounds the 11-24 rule above (compare arms inside one interleaved
collection). Interleaving removes drift between collections. It did not shrink
the run-to-run part.

A second suite caught what the interval did not. GLM's −20.8% [−44.3, −2.8]
became +15.4% [1.0, 32.9] on a re-run of the same tasks, and all four filed
classifications changed on the new suite.

Rule (our inference): before reading a cost difference between two harness or
skill versions, run the unchanged version against itself. At about 30 tasks,
treat anything under roughly 12% as unresolved.

Limits: one model and one harness. The ±12% is a floor for that setup, not a
constant. The sample sizes are the authors' scaling by 1/√n. Credibility 3.

## Asking a solo agent again beat one delegated try, 97.0% to 93.1%, but that is two scored tries against one, the equal cost is estimated, and the second try uses a person's message (2026-12-15)

The 12-01 section bounds a team by pass@n at its own token budget.
[[literature/papers/chen2026do]] carries that test into 40,227 real Claude Code
task starts. No answer key exists there, so the developer is the verifier. The
"retry curve" S(k) is the share of solo-led tasks with a hand-back, within k
tries, that draws no failure report or rejection.

| | Delegated, 1 try | Solo, 1 try | Solo, up to 2 |
|---|---|---|---|
| No failure report or rejection | 93.1% | 91.0% | 97.0% |
| No pushback at all | 48.2% | 45.8% | 64.4% |

- **The outcomes are observed and the cost match is modelled.** The second tries
  really happened. The budget is a regression ratio: a delegated try costs 4.4
  (time), 6.3 (steps) or at least 2.2 (tokens) average solo tries. The paper then
  assumes that a second try costs the same as a first.
- **S(2) is not pass@2.** The second try is not independent. It follows a
  person's message saying what was wrong. So it can exceed any pass@n, and it
  spends human time that the budget leaves out. The authors say both.
- **The missing arm is a delegated start that is also asked again.** More tries
  can only raise the curve. Solo retries rescued two thirds of failures. At that
  rate, two delegated tries would reach about 97.7% (our arithmetic), so the
  result does not show that solo agents are better at equal tries.
- **What it does show is a policy result.** Start solo and escalate on a
  complaint. Only 9% of solo starts needed the second try, so this averages about
  1.09 tries (ours), against at least 2.2 for delegating every time.

Rule (our inference): when a verifier's feedback enters between tries, call it a
retry curve and not pass@k. Give every arm the same number of scored tries, and
report how many verifier messages each arm used beside its tokens. This is the
confound the DejaVuBench section above found, where the memory arm got the
verifier's full output and the sampling arm did not.

Limits: observational, with solo starts reweighted on intent, position and prior
label only; verdict labels from a 9B model with 0.67 accuracy on 98 prompts.
Credibility 3.

## Three repeats of one case can never clear an exact paired test: count differing pairs, and treat cases, not repeats, as the unit (2026-12-21)

- **k≥3 is a floor on reporting, not a test.** The smallest possible p on n
  differing pairs is 1/2^n. Three give 0.125. One-sided 0.025 needs six, all in
  favour ([[literature/papers/radwan2026onus]]).
- **Eleven tests at k=3, one left.** [[literature/papers/guo2026guiding]]
  supports its headline with eleven uncorrected Welch tests on three runs per
  arm. One survives a Holm correction (our calculation).
- **Runs inside one optimizer run are not runs of the optimizer.**
  [[literature/papers/shang2026when]] reports three tries per task inside one
  evolution run per arm. Its rise and fall, 62% to 50%, is about 1.2 standard
  errors (ours).
- **An edit that changes only a comment** measured between −1.17% and +2.21% in
  five runs, wider than the 1% that counted as a gain
  ([[literature/papers/pandit2026premortem]]).
- **A change needs a rerun of the baseline.** A median 20% of tasks changed
  outcome when a skill library was added, but the baseline was never rerun, so
  that figure includes plain rerun noise
  ([[literature/papers/thangarajah2026when]]).

## Count repositories, not instances: SWE-bench Verified's 500 instances amount to an effective 64–95 (2026-12-22)

With repository clustering, SWE-bench Verified's 500 instances amount to an
effective sample of 64–95 ([[literature/papers/morante2026auditing]]). Intervals that treat
instances as independent are about 2.3–2.8x too narrow (our arithmetic, sqrt(500/95) to sqrt(500/64)).

## A wall-clock training budget puts the neighbours in the metric: unchanged autoresearch code moved 0.0037 bpb on a shared node, 23 times its spread on one steady card (2026-12-28)

- **The floor depends on the machine.** Thirty runs of autoresearch's unchanged
  code on one A40 have a standard deviation of 0.00016 bpb. On an H100 node, busy
  neighbours cut the steps done in five minutes from about 949 to 888–901, and
  the score moved by 0.0037 bpb. Its instructions call 0.001 worth weighing. Step
  count and score correlate at r = −0.999
  ([[literature/papers/jalaian2026measure]]).
- **Repeats under the same conditions would not show it.** Fix the number of
  steps, or log it and compare only runs that match. On this box the GPU is
  shared, so any time-boxed training run is exposed (our inference).
- **Exact repeats can still disagree.** Two GPU models that each return one
  count every time differ by 20 questions (0.199 points) on the same weights.
- **Give a ranking flip its null.** [[literature/papers/jia2026when]] reports that
  switching the model reverses 41% of harness pairs. From its per-run tables, two
  seeds of the *same* model already reverse 30%, against 44% for single runs
  across models (our count).

Limits: the H100 contrast is one node, shared runs first and quiet ones after.
Credibility 3 and 3.

## Ten scores of one unchanged harness spanned 33 points on 15 tasks with three tries each (2026-12-28)

Opus 5's unmodified harness scored 33.33 on Terminal in RSIBench's main run and
46.67–66.67 in nine other runs ([[literature/papers/zhang2026rsibench]]). The
improved harness, at 42.22, is below all nine. Three tries per task do not
stabilise a 15-task score, and a gain measured against one baseline run inherits
that run's luck. Rerun the baseline beside the candidate.

**A cached incumbent score blocks later edits.** Two 30-round searches in the same
paper accepted nothing after round 4, and the incumbent is never scored again.

## Best run and mean run told opposite stories on 3 of 15 tasks (2026-12-28)

[[literature/papers/zhang2026feedback]] reports the best of 3–8 runs per arm. Its own
tables give the opposite sign by mean on three tasks, and the overall count turns
from 5 against 8 to 8 against 5 (our recount). A maximum over a few runs rewards
spread as well as level. Report both, with the spread. Credibility 3.

## A change that passes a gate once scores lower when rerun, by 2.6 points on average over 34 candidates (2026-12-28)

- One agent scored 66.6, 63.9 and 58.9 on the same 100 questions in three runs. The 34
  candidates that had passed a gate once averaged 2.6 points lower on a rerun
  ([[literature/papers/ning2026lucky]]).
- The same paper's claim that deciding on a single evaluation lowers test accuracy rests
  on three searches per arm. Its 4.2-point drop comes where the second evaluation
  rejected none of seven candidates, so something else moved.
- Changing only the batch size moved single Terminal-Bench runs between 63% and 83% on 30
  tasks ([[literature/papers/zhou2026clsrsi]]).

Credibility 3 and 2.
