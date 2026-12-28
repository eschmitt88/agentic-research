---
kind: paper
title: "Measure First: The Noise Floor of an Autonomous Research Loop Dominates Its Accept Rule"
authors: ["Brian Jalaian", "Venkat R. Dasari"]
institutions: ["University of West Florida", "DEVCOM Army Research Laboratory"]
year: 2026
venue: "arXiv 2612.36359 (cs.LG), v1 2026-12-22, preprint, 25 pages (10 main text, appendices A–G)"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.36359"
code_url: null    # Reproducibility statement: CSVs, scripts and survey evidence "are available from the authors"; no link
citations: null
source: "raw/papers/jalaian2026measure.pdf"
added: "2026-12-28"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/budget-as-ceiling]]"
  - "[[concepts/pass-at-k]]"
  - "[[concepts/hce-evaluation]]"
tags: ["accept-rule", "noise-floor", "replicate-variance", "best-of-one", "welch-test", "permutation-test", "adastop", "ladder", "margin-rule", "e-process", "sigma-calibration", "sequence-of-decisions", "incumbent-inflation", "winners-curse", "source-code-survey", "autoresearch", "gpu-nondeterminism", "batching", "wall-clock-budget", "keep-if-better", "extended-version"]
---

# Measure First: The Noise Floor of an Autonomous Research Loop Dominates Its Accept Rule

Extended version of [[literature/papers/jalaian2026your]] (arXiv
2612.15967), on the same 480 runs. That note covers the pipeline, the
per-condition noise floor, the single-decision replay and the σ̂
calibration. This one records what was added, changed or dropped.

## TL;DR

Five things are new. (1) A survey of 26 systems: **16 of 18 deployed loops
keep a change after one run**, and none enforces a noise estimate in code.
(2) Six more accept rules, including the margin rules the short version
left out: "beat the incumbent by more than 1σ" accepts 5.6% of neutral
candidates with σ known and **10.7% with σ from three runs**. (3) A
100-decision chain: five-run Welch still accepts something false in **53% of
all-null loops** and reports a 0.64σ gain from nothing. (4) Frozen weights
scored 3,627 times on seven GPU models: two cards that each repeat exactly
disagree by 20 questions. (5) Karpathy's autoresearch, unchanged, re-run:
its floor is tiny on one steady card (SD 0.00016 bpb), but **sharing the
node moved the score by 0.0037 bpb**, 3.7 times the gain its instructions
call worth weighing.

The abstract leaves out that in the chain replay best-of-one ends with more
*true* gain than Welch in both streams that contain real gains, at a fifth
of the runs, if it keeps its winning run as the incumbent. Our
simulation traces much of that lead to resampling a 30-run pool.

## What is new against the short version

- **Survey (§4, App. E).** 18 deployed loops, 3 benchmarks, 5 proposed
  rules, with file and line references.
- **Rules (§5).** Added: two Ladder margins and a parameter-free one,
  Bonferroni peeking, AdaStop in two forms. Tested separately: permutation
  and bootstrap-t tests, a t-test martingale, a betting e-process.
- **Unequal variances (§5).** Adam against Muon pools, centred for a true
  null.
- **Chains (§5, Table 14).** 100 decisions against a moving incumbent. The
  short version named this gap and left it open.
- **Hardware (§6, App. G).** 39 model × task × GPU cells.
- **Second student (App. B).** 480 more runs with Gemma-2 2B.
- **Second pipeline (App. C).** autoresearch on A40s and an H100 node.

**Changed.** The effect the pipeline was built to find was a signed pooled
bound (ρ ≤ 0.13). It is now an unsigned ratio, ρ = 0.20, and carries a
sample-size recommendation (see Critique). The first calibration budget
with no inflated condition is now ten runs, was nine.

**Dropped.** The controls that located the noise in the quantizer
(re-quantizing one model, calibration shuffle off), and the audit of the
authors' own earlier max-of-five headline. Cite the short version for both.

## Results

- **How loops decide (Tables 10–11, p.21–22).** The two exceptions among the
  18 are AI-Scientist v1 (three runs, an LLM reads the means) and Curie (a
  control rerun once, two logs compared by an LLM). None applies a
  multiplicity correction. Three state a noise-aware rule and do not
  enforce it (p.4): a bootstrap gate the instruction file never invokes, a
  `noiseFloor` value nothing compares with a metric, and an advisory
  confidence score. Darwin Gödel Machine uses a constant (incumbent − 0.1).
- **Rules (Table 2, p.5; pre-quantization pools, 5 incumbent runs).**

  | Rule | False accept, σ known | σ̂ from 3 runs | Power 0.5σ | Power 1σ |
  |---|---|---|---|---|
  | Margin of 1σ (Ladder), 5 runs | 0.056 | 0.107 | 0.206 | 0.486 |
  | Margin of 2σ, 5 runs | 0.001 | 0.029 | 0.008 | 0.055 |
  | Parameter-free Ladder | 0.251 | 0.251 | 0.570 | 0.831 |
  | AdaStop, published form | 0.021 | 0.020 | 0.151 | 0.429 |
  | AdaStop, one-sided | 0.043 | 0.043 | 0.238 | 0.567 |
  | Welch, k = 5 (as before) | 0.046 | 0.045 | 0.180 | 0.422 |

  AdaStop spends about 16 runs per decision against Welch's 10. The best
  valid e-process tried reaches 0.099 at 0.5σ, with a constant tuned to that
  effect (p.6).
- **Permutation test of means (Table 3, p.8).** At 8 against 5 runs: 0.035
  false accept, worst condition 0.048, power 0.223 (Welch 0.053, 0.068,
  0.216). With unequal variances it is level with Welch (p.7).
- **Welch is approximate (p.6).** Unequal-variance null: mean 0.047, worst
  0.073, seven of 16 pairs above α after correction. The cause is the
  pools' shape, not the variance ratio.
- **Runs needed (Table 5, p.10).** Power at 1σ is 0.42 with 5 runs per arm,
  0.70 with 10, 0.99 with 30. At 0.5σ, 30 runs give 0.62.
- **100 decisions (Table 14, p.24; gains in σ).** Mixed: 10% of proposals
  gain 0.5σ and 10% lose it. Harmful: 10% gain, 40% lose.

  | Rule | Null: any accept / reported | Mixed: true / reported | Harmful: true / reported | Runs |
  |---|---|---|---|---|
  | Best-of-1, keep its run | 1.00 / 2.17 | 0.60 / 2.75 | +0.35 / +2.49 | 105 |
  | Best-of-1, re-measure | 1.00 / 0.18 | 1.76 / 1.94 | −2.10 / −1.91 | 300 |
  | Welch, keep its runs | 0.53 / 0.64 | 0.17 / 0.85 | +0.19 / +0.83 | 505 |
  | Welch, re-measure | 0.53 / 0.27 | 0.30 / 0.61 | +0.31 / +0.61 | 510 |
  | Welch at α/100 | 0.02 / 0.04 | 0.01 / 0.05 | +0.01 / +0.05 | 505 |

- **GPU (p.8–9, Tables 15–16).** 13 of 39 cells return one identical count
  every time, all on the two Blackwell cards. The rest wander by up to 30
  questions. Gemma-2-2B on HellaSwag gives 7271 on a B200 and 7291 on an
  RTX PRO 6000, both with zero spread (0.199 points). Setting
  `max_num_seqs=1` made four of four drifting arms bit-exact, at 1.9–3.1×
  the wall-clock, and one landed outside its earlier batched range.
- **Seeding (p.3).** With the search sampler seeded, pre-quantization
  variance fell to 0.61 of the unseeded one (interval 0.32–1.36).
- **autoresearch (App. C, p.17).**
  - One A40, 30 runs, fixed seed: SD 0.00016 bpb. Keep-if-lower accepts a
    null edit half the time, but 0.001 bpb is 6 SDs.
  - Three A40s: card 3 landed 0.0020 below card 1 on unchanged code.
  - H100 node: 888–901 steps in five minutes with the other cards busy,
    948–950 alone. Step count and score correlate at r = −0.999.
- **Gemma-2 (App. B, p.16).** Median SD 0.22 points before quantization
  (Llama 0.12) and 0.52 after (0.55).

## Critique / open questions

- **"We read the source code of 26 systems" (abstract) is 19.** For seven, no
  code was inspected and the rule comes from the paper's method section
  (App. E, p.18). Two of those, AlphaEvolve and Wu & Hsieh, are among the
  18 loops and the 16. The prevalence claim survives without them.
- **One run is not always a fault (our point).** The count does not separate
  noisy evaluators from deterministic ones. For a program search scored by
  an exact verifier, one run is enough. The table also mixes keep gates
  with tree-search selection and LLM judgments.
- **ρ = 0.20 is what zero effect produces.** It is an average of absolute
  differences, and the paper says the same estimator averages 0.21 with no
  true difference (p.3). So "about 290 runs per arm" (p.10) sizes a study
  for noise. Gemma's 0.20 is read as evidence that the ratio "does not
  move" (p.16). Two nulls would match too.
- **The chain result cuts against the title's advice, then partly
  dissolves.** The text reports that best-of-one ends with more true gain
  than Welch; the abstract does not. We simulated the same streams:
  - Welch matches (0.17 and 0.32 mixed, 0.18 and 0.30 harmful).
  - Best-of-one matches when each loop resamples a fixed 30-value pool
    (0.60 and 0.36). With fresh Gaussian draws it falls to 0.40 and 0.08,
    below Welch in the harmful stream. A 30-run pool caps how lucky an
    incumbent can get, so later real gains still pass.
  - Best-of-one with re-measurement stays far ahead in the mixed stream
    (1.71) and far behind in the harmful one (−2.45).
  So the best rule depends on how often proposals do harm, which nobody
  measured. The authors say the streams are assumptions.
- **"At least ten runs" rests on the rule the paper advises against.** Ten is
  where a plug-in σ̂ stops inflating the corrected e-process. Welch and
  permutation tests need no calibration. For them the floor only sizes k,
  and a ten-run SD is still off by over 25% in 29% of cases (p.5).
- **"Dominates" is not tested.** No experiment compares measuring the floor
  with changing the rule on a final artifact. All chains are replays.
- **The autoresearch floor points the other way from the title.** On one
  steady card a single run resolves the gains the loop is told to look for.
  What breaks it is a wall-clock budget on a shared machine, which replicate
  runs in the same conditions would not show. This appendix may be the most
  useful part, and the abstract omits it. The H100 contrast is one node,
  with 10 shared runs followed by 20 alone.
- **Hardware breadth is one model.** Only Llama-3.2-1B ran on all seven cards;
  the unbatched fix covers four arms on two cards (the paper says both).
- **Not independent evidence.** The Llama numbers are the short version's
  runs. Count the two papers once.
- **Against the digest entry (item 1).** Its numbers are right. "Source was
  read" holds for 16 of the 18.

## Trust signals

- **Credibility:** 3. Same two authors and institutions as the short version,
  unreviewed, data "available from the authors" with no link. For: per-system
  evidence at pinned commits, full per-condition tables, a second student and
  a second pipeline, unfavourable rows printed, and a replay that our
  simulation reproduces. Against: no artifact to check, and no second reader
  mentioned for the survey.

## Follow-up

- **Relevance:** 4. It answers two questions the hub had open from the short
  version: what a margin rule costs, and what happens over a chain. Not 5:
  same runs, replays only, and it refines sections that exist.
- **For this box (our inference).**
  - `/iterate`'s band (beat the best by more than the larger seed SD) is the
    1σ margin with a plug-in σ̂. At five seeds it behaves like Welch. In our
    chain simulation with three seeds it accepts at least once in 72% of
    null chains and reports 1.0σ from nothing. Re-measuring the accepted
    state cuts that to 0.47σ and raises true gain (0.19σ to 0.36σ, mixed).
  - Report a chain's gain from fresh runs of the final state, never from the
    runs that won.
  - A wall-clock training budget on this shared GPU makes neighbours part of
    the metric. Fix steps, or log step counts and compare only runs that
    match.
  - Score a candidate and its incumbent on the same card and batch setting.
- **What would change this note:** a live loop run under two accept rules to a
  sealed final score; measured rates of helpful and harmful proposals; the
  release of the runs.
- **Compare:** [[literature/papers/bacon2026evidencetree]] (certified
  promotion cost 3.4 points in a live search),
  [[literature/papers/shawn2026pace]] (paired gate; a fixed test did as
  well), [[literature/papers/jain2026agentic]] (the surveyed 2σ gate with ten
  baseline runs), [[literature/papers/ning2026implementation]] (implementation noise
  about twice seed noise, which no rerun of fixed code shows).
- **Candidates** (cited, not in the graph): Sengupta 2026 (SEA, arXiv
  2607.00871, the only surveyed multiplicity correction); Zhao et al. 2026
  (transformer modifications with a noise floor, arXiv 2605.20798).
