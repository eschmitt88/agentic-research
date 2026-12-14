---
kind: paper
title: "Your Research Loop Is Measuring Noise: Accept Rules for Autonomous Experimentation"
authors: ["Brian Jalaian", "Venkat R. Dasari"]
institutions: ["University of West Florida", "DEVCOM Army Research Laboratory"]
year: 2026
venue: "arXiv 2612.15967 (cs.LG), v1 2026-12-10; accepted at the AI for Science workshop, NeurIPS 2026 (8-page main text, 14 pages with appendices A–B)"
peer_reviewed: false    # workshop acceptance only
url: "https://arxiv.org/abs/2612.15967"
code_url: null    # App. B says "the plan and results are released with the analysis"; the PDF gives no URL
citations: null
source: "raw/papers/jalaian2026your.pdf"
added: "2026-12-14"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/budget-as-ceiling]]"
  - "[[concepts/pass-at-k]]"
  - "[[concepts/hce-evaluation]]"
tags: ["accept-rule", "noise-floor", "replicate-variance", "best-of-one", "optional-stopping", "peeking", "welch-test", "e-process", "anytime-valid", "sigma-calibration", "gptq", "quantization-noise", "knowledge-distillation", "proxy-metric", "winners-curse", "autoresearch", "keep-if-better"]
---

# Your Research Loop Is Measuring Noise: Accept Rules for Autonomous Experimentation

## TL;DR

The authors re-execute their own published distillation-and-quantization
pipeline 30 times in each of 16 conditions (8 benchmarks × Adam/Muon, 480
runs) to measure the noise a keep-if-better loop compares against. They
then replay accept rules by resampling those runs. Replicate SD is
0.09–0.32 accuracy points before 4-bit GPTQ and 0.21–0.89 after, and the
extra noise comes from the quantizer, not from training. **A rule that
compares one candidate run with a five-run incumbent mean accepts 45.8% of
candidates that are exactly neutral.** Testing after every run accepts
11.4% at a nominal 5%. A fixed five-run Welch test holds 4.6% but has
power 0.18 at a 0.5σ effect and 0.42 at 1σ. The valid e-process has 0.019
and 0.108. The replay's false-accept rates are mostly statistics, not a
property of the pipeline. The σ values are a property of the pipeline, and
the authors say not to transplant them.

## Claims

- Whether a single-run accept rule is sound depends on ρ, the typical true
  effect over the SD of re-executing the same code (§1).
- Quantization, not training, sets this pipeline's noise floor. Budgeting
  replicates from the trained model's noise under-spends by about 15×
  (§4, §7).
- The optimizer effect the pipeline was built to find is not detected, so
  ρ ≤ 0.13 for the pooled effect (§4).
- Validation loss, which the search minimises, cannot carry an accept
  decision, because its relation to accuracy changes sign by task (§4.1).
- Best-of-one has no error control. A plug-in e-process is not
  anytime-valid. The valid one "is expensive", and a loop that knows its
  horizon "should gate with a fixed-sample test" (§5).
- The authors' earlier preprint made the same error. Its headline compares
  the maximum of five replicates with one baseline run (§6).

## Methods

- **Pipeline (§3, App. A).** A Llama 3.3-70B teacher, a Llama 3.2-3B
  student under LoRA, a 16-trial Optuna TPE search scored on validation
  loss, GPTQ W4A16 through llmcompressor 0.7.1, then lm-eval on one of 8
  benchmarks. About 600 synthetic instructions per task.
- **Replication.** n = 30 per condition, 480 runs, 960 evaluations, 7,680
  trials, B200 GPUs, one pinned harness. The search, the GPU kernels and
  the quantizer's calibration order vary. The data split, data order and
  Trainer seed are fixed, and one frozen synthetic dataset is shared, so σ
  excludes data-synthesis noise.
- **Source controls (App. B).** Hypothesis, test and implications were
  fixed before each run, though not publicly registered. They cover
  re-quantizing the same models (192 jobs), shuffle off (48 + 120), fixed
  hyperparameters (40 runs) and a seeded sampler (40 runs).
- **Accept-rule replay (§5).**
  - Pools are the **pre-quantization** runs, with effects in units of each
    pool's own σ.
  - The incumbent is 5 runs. The candidate may use up to 8, from the same
    pool (null) or a pool shifted by Δσ. Draws are with replacement.
  - 60,000 replays per cell, α = 0.05, **oracle σ** for rules that need one.
  - Rules: one run against the incumbent mean; Welch at k = 5; one-sided
    Welch after every run from the second (give up at p > 0.40); a Robbins
    normal-mixture e-process with a plug-in incumbent mean; the same
    mixture on the information clock tm/(m + t).
- **σ calibration (§5.1).** The e-process is replayed with σ̂ from 3–10 and
  20 runs, with 200,000 null replays per condition.

## Results

- **Noise floor (Tables 4–5).** Median SD is 0.12 points before and 0.55
  after quantization. The ratio is 1.5–9.7× (median 3.8×), above 1 in all
  16 conditions. A fixed 0.5-point gain is 1.6–5.8σ before, and 0.56σ
  (ARC-e/adam) to 2.4σ (HS/adam) after. Nine of 16 post-quantization SDs
  exceed 0.5.
- **Source.** Re-quantizing one trained model gives 1.13× the variance of a
  full re-execution (F interval 0.87–1.48). With the shuffle off, weights
  are byte-identical in 16 of 16 models, yet the variance between models is
  1.07× the shuffled one (0.75–1.55). A fixed calibration order makes
  each artifact reproducible without making the comparison less noisy.
- **Effect hunted.** Muon minus Adam in quantization loss is 0.00 ± 0.07
  points pooled. The smallest per-task p is 0.06, uncorrected.
- **Null pairs (§4).** Over 13,920 ordered pairs of identical runs, an
  apparent gain of ≥ 0.5 points appears 1.8% of the time before
  quantization and 21.6% after. The 95th percentile of the spurious gain
  after quantization is 1.31 points.
- **Accept rules (Table 2; candidate runs only, pre-quantization pools).**

  | Rule | False accept | Power 0.5σ | Power 1σ | Runs under null |
  |---|---|---|---|---|
  | One run vs 5-run incumbent mean | 0.458 | 0.672 | 0.833 | 1.0 |
  | Fixed Welch, k = 5 | 0.046 | 0.180 | 0.422 | 5.0 |
  | Welch after every run | 0.114 | 0.319 | 0.594 | 3.2 |
  | E-process, plug-in mean | 0.038 | 0.181 | 0.487 | 7.9 |
  | E-process, information clock | 0.002 | 0.019 | 0.108 | 8.0 |

  - On the post-quantization pools: 48.7%, 4.5%, 11.4% and 0.2% (plug-in
    not given).
  - The plug-in e-process reaches 14.9% at 32 runs and 28.0% at 128.
  - The best one-sided mixture tried has power 0.058 at 0.5σ.
- **σ must be calibrated (§5.1).** For the valid e-process, σ̂ from three
  runs inflates false accepts in 11 of 16 conditions, and from five in 3.
  Reusing the incumbent's own five inflates 5 (worst 9.2%). The smallest
  budget with no detectable inflation is 9 runs (8 after quantization).
  First-five-run SDs land at 0.48–1.52× the 30-run value. Theory gives
  0.35–1.67×.
- **Proxy (§4.1, Table 1).** Validation loss vs accuracy is r = +0.08
  pooled. By task it runs from −0.64 (MMLU, the right sign) to +0.62
  (HellaSwag, the wrong one). After Holm, two tasks are significantly wrong
  and one right. The lowest-loss replicate has median accuracy rank 19.5 of
  30.
- **Own preprint (§6, Table 3).** The headline holds on 8 of 8 tasks by
  maximum (+0.97) and 3 of 8 by mean (−0.70, or +0.24 without MMLU's
  collapsed replicates). The maximum column was added after a reviewer
  asked for multi-seed results and confidence intervals.

## Critique / open questions

- **What transfers is the symmetry, not the 45.8%.** Two exchangeable runs
  each win with probability (1 − P(tie))/2 whatever σ is. So about half is
  the answer for any one-vs-one comparison of neutral candidates, and the
  pipeline moves it only through ties and skew. The authors say "close to
  the one half symmetry gives". The measured contribution is σ, ρ and the
  calibration cost.
- **No σ, ρ or point threshold here carries over.** One pipeline, a 3B
  student, one quantizer, one frozen dataset, and fine-tuning that moves
  accuracy by at most 0.35 points. §8 says the Figure 1 numbers "should not
  be transplanted". ρ ≤ 0.13 is one proposal that turned out null, not a
  distribution of agent-proposed effects. autoresearch's σ was not
  measured.
- **The race omits the rules loops actually use instead of best-of-one.**
  No margin rule is replayed: not "beat by more than one seed SD", and not
  the Ladder, which is cited. One-run-vs-one-run is not in Table 2 either.
- **It scores single decisions, not chains.** Replays are independent, with
  a fixed incumbent. In a real loop the incumbent is the luckiest so far,
  so a later neutral candidate is accepted less often and a real gain is
  missed more often (our inference). §8 names the dependence and leaves it
  open. No arm asks whether a stricter rule ends with a better artifact.
  [[literature/papers/bacon2026evidencetree]] did ask, and certification
  lost 3.4 points.
- **The e-process comparison is at one corner.** The incumbent is frozen at
  5 runs, which caps the evidence, and the horizon is 8. "Nearly powerless"
  describes that corner. The authors say so ("this mixture at this horizon
  and incumbent size").
- **Welch is valid, not powerful.** At 0.5σ it misses 82% of real gains.
  Its 4.6% is an average over conditions, and per-condition rates are not
  reported.
- **The proxy result is range-restricted (our reading).** The correlations
  are within a condition, over replicates whose accuracy SD is about 0.1
  points. They show loss cannot rank near-identical runs. They do not show
  it would miss a large change.
- **Against the digest entry (item 1).**
  - Summary: every number is correct. It omits that the replay uses
    pre-quantization runs, oracle σ and a five-run incumbent.
  - Why: somewhat above the text. Table 2's best-of-one is one run against
    a five-run mean, not `/iterate`'s one against one, and `/iterate` uses
    the comparison for its stop counter, not as a keep gate. The std band,
    the alternative `/iterate` already has, is not among those priced.

## Trust signals

- **Credibility:** 3. University of West Florida and the US Army Research
  Laboratory; workshop acceptance only; a release is mentioned with no URL.
  - For:
    - 30 full replicates per condition, with per-condition means, SDs and
      bootstrap intervals tabulated.
    - Controls with thresholds set in advance, and both failed predictions
      reported.
    - The Welch row matches a Gaussian simulation (we get 0.047 / 0.169 /
      0.403 against 0.046 / 0.180 / 0.422).
    - The authors audit their own earlier headline and show it fails on
      means.
  - Against:
    - One pipeline, and it is theirs.
    - The plan was fixed in advance by the authors' account only.
    - No artifact link to check the 480 runs.

## Follow-up

- **Relevance:** 4. Direct new evidence on the accept step of
  autoresearch-style loops, for an active question in
  [[concepts/budget-as-ceiling]]. Not 5: the hub already has the
  false-promotion price from a live search
  ([[literature/papers/bacon2026evidencetree]]), the accepted-step noise
  share ([[literature/papers/fang2026where]]) and runs-per-method
  ([[literature/papers/zeng2026resolution]]). This adds measured
  re-execution noise on an LLM pipeline and the cost of calibrating σ.
- **Cheap check if the runs are released:** replay `/iterate`'s rule (beat
  the best by more than the larger seed SD, at N = 2, 3, 5) on the 16
  pools, and a chain with a moving incumbent.
- **Candidates** (cited, not yet in the graph):
  - Mathieu et al. 2024, AdaStop (TMLR), a group-sequential accept test.
  - Blum and Hardt 2015, the Ladder (ICML), the original margin rule.
  - Sargsyan 2025, online FDR over AI-generated discoveries (arXiv
    2511.06701).
  - Miller 2024, error bars for LLM evals (arXiv 2411.00640).
