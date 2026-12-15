---
kind: paper
title: "A Deconfounded Memory Mechanism for Machine Learning Engineer Agent Systems"
authors: ["Yinhan He", "Wendy Zheng", "Zaiyi Zheng", "Lifeng Wang", "Renjie Song", "Daqi Pei", "Zexin Zhuang", "Jin Zhu", "Ziliu Li", "Liang Wu", "Santanu Kolay", "Vivek Bitla", "Zhen Chen", "Sandeep Pandey", "Luke Simon", "Cassie Dong", "Jundong Li"]
institutions: ["University of Virginia", "Meta", "Nokia"]
year: 2026
venue: "arXiv 2612.14007 (cs.LG), v1 2026-12-08, preprint (36 pages with appendix; the repository name suggests an ICLR 2027 submission)"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.14007"
code_url: "https://github.com/YinhanHe123/ICLR2027-Deconfounded-Memory-Mechanism"    # 404 when fetched on 2026-12-15. The abstract says the code "is available"; the reproducibility statement says "we will release".
citations: null
source: "raw/papers/he2026deconfounded.pdf"
added: "2026-12-15"
relevance: 4
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/verified-memory-writes]]"
  - "[[concepts/selective-memory-retrieval]]"
  - "[[concepts/evidence-gated-completion]]"
tags: ["agent-memory", "false-negative-hypothesis", "failure-attribution", "counterfactual-probe", "ml-engineering-agent", "aide", "mle-bench-lite", "fault-injection", "cached-outcome-table", "re-examination", "exploration-slot", "oracle-ablation", "probe-cost", "unreported-tests", "small-n", "deepseek-v4-pro", "gpt-oss", "qwen3.5"]
---

# A Deconfounded Memory Mechanism for Machine Learning Engineer Agent Systems

## TL;DR

When an experiment fails, the idea may be bad, or the code, the compute
budget or the metric may be at fault. DEC-MEM is a memory that tries to
tell these apart. It reads the log, runs cheap extra checks ("probes"),
stores the failure with its likely cause, and reserves half of each
retrieval for ideas that are still uncertain.

The test is mostly a simulation: agents pick from 12 fixed ideas per task,
results come from a precomputed table, and 30% of episodes get an injected
bug. There, DEC-MEM goes back to more wrongly failed ideas than other
memories do. **Three things limit what that shows.**

- The performance gain over the best baseline is within noise on every
  model tested. Only the gain over *no memory* is clear.
- The probes, which are the paper's main idea, show no benefit over reading
  the log alone. The reserved retrieval slot does the work.
- The probes cost about 12.7 extra episode-equivalents per 30-episode
  stream, and the main table does not charge them.

## Claims

- Existing ML-engineering agents promote or demote an idea on the episode's
  final outcome. So a valid idea can be dropped after one unlucky failure
  ("false-negative lock-in").
- DEC-MEM "identifies false-negative hypotheses more effectively than
  state-of-the-art baselines and improves cumulative R&D performance"
  (abstract).
- It has the best scores "across almost all baselines and LLM backbones"
  with episodes matched and with compute matched (Section 5.2).
- It improves AIDE on all four open-ended MLE-bench Lite tasks (Fig. 3).
- Discarding an idea only after ν failures blamed on the idea itself bounds
  the chance of losing a valid one at ε^ν (Theorem 1). This assumes the
  misattribution rate ε is bounded below 1.

## Methods

- **Four causes.** HYP (the idea is bad), HNS (harness: the code or setup is
  wrong), CPT (too little compute), MSN (the metric hides the effect).
- **Attribution.** Eight log detectors, such as out-of-memory or non-finite
  loss, update a hand-set prior (0.40 / 0.30 / 0.20 / 0.10). Probes then run
  while their expected value exceeds their price. The likelihoods are
  hand-set too. No model call is involved in attribution, writing or
  retrieval.
- **Probes and prices**, where a standard episode costs 1.0:
  - HNS, 0.25: rerun with "a verified correct implementation of the
    hypothesis".
  - CPT: rerun with more compute. Episodes cost 0.25, 0.5, 1.0 or 2.0.
  - MSN, 0.05: rescore the saved outputs on the other metric.
- **Write.** An HNS failure leaves the idea's confidence unchanged and adds a
  procedural note. CPT and MSN failures count only against a copy of the
  claim limited to that budget or metric. Only HYP lowers confidence.
- **Retrieve.** Half the budget goes to relevant, high-confidence ideas. The
  other half goes to uncertain, little-tested ones.
- **Controlled benchmark.** Eight classification datasets, 12 candidate ideas
  each, four training allocations, two metrics: 384 table cells from 768
  scikit-learn fits. Agents choose an idea, an allocation and a metric, and
  the environment looks up the result and adds noise. Each stream has 30
  episodes, so three or four per task.
- **Baselines.** Ten memories rebuilt as "mechanism-level reproductions" in
  the same loop, including none, Reflexion, Mem0, ReasoningBank, and the
  memories of AIDE, AIRA and MLEvolve.
- **Metrics.**
  - *FNLR* (lock-in rate, lower is better): of the valid ideas that failed
    for a non-idea reason, the share never proposed again on that task.
  - *FNF1*: macro F1 over the four causes.
  - *CPG*: the sum of all positive episode effects against the fixed base
    pipeline.

## Results

**How "false negative" is established.** There is ground truth, and it is
not the method's own probe. It comes from the outcome table:

- An idea is valid on a task if its best macro-F1 change over the four
  allocations exceeds 0.002.
- A failed episode is HNS if a bug was injected. Otherwise it is CPT if the
  idea is valid, MSN if the second metric improved, and HYP if neither.
- The agents and DEC-MEM do not see these labels.

In the open-ended test there is no such ground truth, and no lock-in number
is reported.

**How many were recovered.** The paper gives no count, only rates. "Recovered"
means *proposed again*, not confirmed. Share proposed again (1 − FNLR, ours):

| 30 episodes, 10 seeds | DeepSeek-v4-pro | GPT-OSS-120B | Qwen3.5 397B |
|---|---|---|---|
| DEC-MEM | 61% | 80% | 79% |
| No memory | 56% | 63% | 60% |
| Reflexion | 55% | 48% | 45% |
| AIDE memory | 11% | 8% | 9% |
| Mem0, ExpeL, A-MEM | 0% | 0% | 0% |

A rough count from Table 13 (ours): 236 stream–task pairs over 40 DEC-MEM
streams held at least one such idea, with a mean lock-in of 0.30. That makes
at least 6 at-risk ideas and at least 4 retried per stream.

**Performance (CPG, mean ± SD over 10 seeds).** The paper reports no test.
The intervals are ours: unpaired 95%, from the printed SDs. Seeds were
matched, so a paired test could be tighter.

| | DEC-MEM | Best baseline | Difference | Against no memory |
|---|---|---|---|---|
| DeepSeek, equal episodes | 0.396 ± 0.230 | AIDE 0.389 ± 0.160 | +0.01 ± 0.19 | +0.20 ± 0.18 |
| GPT-OSS, equal episodes | 0.509 ± 0.283 | Reflexion 0.451 ± 0.258 | +0.06 ± 0.25 | +0.37 ± 0.21 |
| Qwen, equal episodes | 0.487 ± 0.160 | Mem0 0.418 ± 0.244 | +0.07 ± 0.20 | +0.32 ± 0.13 |
| DeepSeek, "same compute" | 0.815 ± 0.484 | **Mem0 0.821 ± 0.154** | −0.01 ± 0.35 | +0.52 ± 0.35 |
| GPT-OSS, "same compute" | 0.756 ± 0.354 | Reflexion 0.649 ± 0.330 | +0.11 ± 0.32 | +0.64 ± 0.26 |

**Ablations (Table 16, DeepSeek, 10 seeds).**

| Variant | Lock-in | CPG | Cause F1 | Probe cost |
|---|---|---|---|---|
| Full DEC-MEM | 0.392 | 0.396 | 0.375 | 12.68 |
| Log only, no probes | 0.441 | **0.408** | 0.290 | 0 |
| Harness probe only | 0.335 | 0.321 | 0.333 | 4.35 |
| True cause supplied | 0.232 | 0.520 | 0.712 | 0 |
| No cause-specific writing | 0.520 | 0.335 | 0.391 | 9.88 |
| No reserved retrieval slot | **0.790** | **0.131** | 0.395 | 16.63 |

**Is probe compute counted?**

- *Equal episodes (Table 1): no.* Probe cost is measured separately, at 12.68
  ± 4.08 units on DeepSeek. That is 42% on top if an average episode costs
  one unit (ours).
- *"Same compute budget" (Table 2): not stated.* The paper limits "experiment
  time for each stream and each of its episodes". It does not say whether
  probes draw on that limit, how long it was, or how many episodes each arm
  completed. The three ML-agent memories and Qwen are missing from this table.
- *Open-ended runs (Fig. 3): "the same time budget"*, with the same gap.

**How common are confounded failures?** The benchmark cannot say, because it
sets the rate.

- Of 782 failed episodes, 589 (75%) were labelled confounded: 369 injected
  bugs, 219 compute, 1 metric. 160 were bad ideas and 33 were noise.
- Without the injected bugs, 220 of 380 labelled failures (58%) were
  confounded. That follows from a menu in which 48 of 96 idea–task pairs are
  valid by a best-of-four rule (ours).

**Attribution quality (Tables 14 and 15).**

| True cause | Episodes | Recall | Precision |
|---|---|---|---|
| Bad idea | 160 | 0.425 | 0.531 |
| Injected bug | 369 | 0.935 | 0.745 |
| Compute | 219 | 0.416 | 0.728 |
| Metric | 1 | 0 | 0 |

**Open-ended AIDE (Fig. 3, GPT-OSS-120B, 5 seeds per task).** Medal score
from 0 to 3, read off the chart: Leaf 1.4 → 1.8, Nomad 2.6 → 3.0, Jigsaw 0.8 →
1.0, Spooky 1.6 → 1.8. One run moving one level is worth 0.2, so the whole
gain is six level-steps over 20 runs per arm (ours). No spread is given.

## Critique / open questions

- **The probes are not shown to help.** Reading the log alone gives CPG 0.408
  against 0.396, and lock-in 0.441 against 0.392 (difference 0.05 ± 0.15,
  ours), at no probe cost. Figure 4 leaves this arm out. Its "LE" bar is the
  opposite ablation, probes without the log.
- **The reserved slot is the part that works.** Removing it costs 0.40 ± 0.15
  in lock-in and 0.27 ± 0.18 in CPG. Without it, the system does worse than
  no memory on both means (0.790 against 0.436, 0.131 against 0.201). So a
  careful write with ordinary retrieval did not fix lock-in here.
- **The harness probe assumes the answer.** It swaps in a verified correct
  implementation. The benchmark has one because every idea was implemented
  correctly beforehand. A real loop does not, and writing one would probably
  cost more than a quarter of an episode (our inference). The paper does not say how the probe worked in the
  open-ended runs.
- **Most of the baselines' lock-in is built in.**
  - The agent prompt says not to choose "something the memory shows is
    already settled".
  - The rebuilt Reflexion writes that a failed idea "should be avoided". For
    ReasoningBank the authors say the source "does not establish our
    particular avoidance wording".
  - With 12 ideas and three or four visits per task, never repeating one is
    also sensible. No memory repeats ideas because it cannot tell it has
    tried them, and it has the second-lowest lock-in in all three models of
    Table 1.
- **Baseline cause F1 of about 0.10 looks like a floor** (our inference).
  Always answering "bad idea" scores 0.085 on Table 14's mix. Those memories
  have no attribution step, so this comparison is not informative.
- **More than half of bad ideas were excused.** 92 of 160 truly bad ideas
  (57.5%) were blamed on something else. In the other direction, 57 of 589
  confounded failures (9.7%) were blamed on the idea, or 55 of 220 (25%)
  without injected bugs. The loss is set this way on purpose: wrongly demoting
  costs 1.0, wrongly keeping 0.3.
- **The ground truth is thin.** Valid means above 0.002 on the best of four
  allocations, from one seed and one split. Adding random noise to the
  features counts as valid on three of four tabular tasks. A quarter of the
  valid pairs are below 0.005 (ours). "Compute" is also assigned to any valid
  idea that failed, even if it works at a *smaller* allocation.
- **CPG rewards repeating a known winner** (our reading of its definition).
  Every positive rerun adds its full effect again. Jigsaw and SMS spam supply
  85% of the pooled CPG (ours), and class weighting is the largest effect on
  both (+0.30 and +0.43). It is not the quality of the final solution.
- **The case study does not show what the text says.** The text says plain
  AIDE never revisits the failed first idea, `char_ngrams`. Table 19 lists it
  again at nodes 22 and 37, and node 37 ties that run's best score. With
  DEC-MEM, `char_ngrams` was retried at nodes 15, 25 and 37 for 0.79–0.81, and
  lowered the best solution from 0.919 to 0.869 at node 46. The winning branch
  is class weighting, started from the same root. One stream per arm is shown
  and the results of the other seven are not given.
- **"Stable" under probe prices is too strong.** With harness probes at double
  price, lock-in is 0.447 and CPG 0.338. No memory has 0.436 and AIDE's memory
  0.389.
- **Bookkeeping does not add up.**
  - Table 12 lists the main comparison under `gpt-oss:20b`, while Table 1 says
    GPT-OSS-120B.
  - Its rows sum to 780 streams, not 870. The 90 missing are the size of one
    backbone.
  - Table 13 pools four backbones. Table 14 says three, but its 1,200
    episodes need four. Table 1 shows three.
  - Figure 5a is described as DeepSeek, but its values at the default setting
    (0.21, 0.49) are Qwen's.
  - The main text says the tasks come from MLE-bench Lite families. Table 5
    marks one of eight as an MLE-bench Lite task.
- **Against the digest entry (item 15).**
  - Summary: above the text. The method and the author count are right. The
    entry repeats the abstract's "better cumulative performance than
    baselines", which holds against no memory only. Against the best baseline
    the gap is within noise, and Mem0 is ahead in one of five comparisons. It
    also leaves out that the evidence is a lookup table with injected bugs.
  - Why: at the text. The gap it names in `verified-memory-writes` was real.
    "No effect sizes" is true of the abstract. One addition: `/iterate` does
    more than log. It picks the next idea from the last run's diagnosis, which
    already has a free-text cause.

## Trust signals

- **Credibility:** 2. A preprint whose code link is dead, with a clear problem
  and unusually full appendix tables, but whose main claims those tables do
  not support.
  - For:
    - Real ground truth, kept away from the method.
    - Ten seeds, SDs, an oracle arm, a confusion matrix, all prompts.
    - It publishes the ablation that undercuts its own probes.
  - Against:
    - No significance test, and no comment on overlapping spreads.
    - Probe cost uncharged in one comparison and undisclosed in the other.
    - Case-study text contradicted by its own table.
    - Model names and stream counts that disagree between tables.

## Follow-up

- **Relevance:** 4. It is the first source we found in the graph that measures
  wrongly discarded hypotheses in a research loop. It adds the missing side to
  [[concepts/verified-memory-writes]] and a read-side result to
  [[concepts/selective-memory-retrieval]]. Not 5: simulated, and the headline
  mechanism shows no gain.
- **For `/iterate`, `/implement` and `/propose`** (our inference, reported and
  not applied):
  - The weak spot is reading, not writing. `/implement` already records
    `delta_from_prior … attributed to <cause>`. But `/iterate` by default seeds
    from the latest experiment, and `/propose` reads the five most recent, so an
    older failure is not brought back.
  - The pivot step may reopen a candidate an earlier cycle *passed over*. It
    does not mention one that was *tried and failed for a non-idea reason*.
    That is the natural place for a reserved slot.
  - A cheap form: when `intended_effect_confirmed` is `no`, name the cause as
    idea, code, budget, metric or unresolved, and cite the check behind it.
    Let the pivot step reopen anything not marked "idea".
  - Do not add automatic probes on this evidence.
  - A cause label also works as an excuse (57.5% here). Any reopening needs a
    cap, such as one retry per idea.
- **Checks to run if the code appears.**
  - Paired tests on the matched seeds.
  - Table 2 with probe time charged and episodes per arm listed.
  - A log-only version with the reserved slot, on all backbones.
  - The other seven case-study streams per arm.
- **Candidates** (cited, not yet in the graph):
  - Kon et al. 2026, "EXP-Bench: Can AI conduct AI research experiments?"
    (ICLR 2026), cited for implementation errors hiding behind failed runs.
  - Chen et al. 2026, "MARS: Modular agent with reflective search for
    automated AI research" (ICML 2026).
