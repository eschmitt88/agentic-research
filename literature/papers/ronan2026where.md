---
kind: paper
title: "Where Greedy Evaluation Noise Comes From: Request Order, Compile Cache, Device, and Server State in vLLM on Blackwell GPUs"
authors: ["Stephen J. Ronan"]
institutions: ["RonanLabs (Blackhawk, CA)"]
year: 2026
venue: "arXiv 2612.01085 (cs.AI), v1 2026-12-01 (12 pages; the PDF is dated November 2026). Single-author independent lab; experiments designed, run and drafted with AI-agent assistance, per the paper's disclosure"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.01085"
code_url: "https://github.com/RonanLabsAI/preregistrations"    # studies/r1-cross-device-floors: Study B protocol, amendments #10 and #11, runner scripts, frozen hashes; outcome record "will be added". Study A score records, serve/run scripts and lab notebook in RonanLabsAI/mom-lab (results/step1/, results/protocol/); stored generations on request only. Not opened at ingest.
citations: null
source: "raw/papers/ronan2026where.pdf"
added: "2026-12-08"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/pass-at-k]]"
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/budget-as-ceiling]]"
tags: ["greedy-decoding", "temperature-zero", "inference-nondeterminism", "noise-floor", "graded-flip-rate", "vllm", "batch-invariance", "compile-cache", "autotuning", "request-order", "dynamic-batching", "serving-concurrency", "cross-device", "blackwell", "rtx-5080", "preemption", "output-budget-truncation", "scorer-nondeterminism", "ifeval", "lm-evaluation-harness", "pre-registration", "qwen3"]
---

# Where Greedy Evaluation Noise Comes From: Request Order, Compile Cache, Device, and Server State in vLLM on Blackwell GPUs

## TL;DR

Temperature-zero evaluation in vLLM is repeatable only with respect to
what is held fixed. In a pre-registered decomposition (Qwen3-4B-Instruct-2507,
2,244 items, vLLM's **offline engine** with fixed scheduler caps, budget
4,096), a warm restart in the same request order flipped 0–0.013% of graded
answers on a GB300, an RTX PRO 6000 Max-Q and a GB10, and **2.73% on a
desktop RTX 5080** (descriptive, WSL2, native build). Changing the request
order (3.7–4.6%), the device (3.8–5.0%; registered pair excess +3.89
[2.90, 4.97]) or starting from an empty compile cache (up to 4.7%) each
flipped about as much. The RTX 5080's restart floor is load-dependent: under
the smaller output caps of the closest prior work, the same card's warm
restarts flipped **0**, and the 4,096 budget raised preemption from 251 to
1,837–2,202 per run. Batch-invariant mode made the RTX PRO 6000, GB10 and RTX
5080 (one shared sm12x kernel table) byte-identical within and across
devices; the GB300 still depended on cache state (registered H1b failed). A
descriptive screen on Qwen3-1.7B through vLLM's HTTP server at concurrency 96
found fresh servers disagreeing on 4.7–6.1% of graded answers, and 0% at
concurrency 1 or in the offline engine: dynamic batching, not process state,
explains the exploratory Study A's low rerun identity. Item churn is large,
score movement is not: warm-restart accuracy spanned 70.5–71.3 across all
four GPUs.

## Claims

- Greedy decoding through a batched server is not repeatable by
  construction; one flipped low-order bit changes the rest of the answer
  (§1).
- A floor measured on one device, in one request order, from one cache
  state understates the noise a reader meets when rerunning elsewhere
  (§4.1–4.2, pre-registered H1a for the device term).
- Batch invariance holds only where the engine runs the same kernels on
  each device: a property of build and model shapes, not of the flag (§4.3,
  H1b failed for every GB300 pair).
- Through an HTTP server at production concurrency, arrival timing decides
  which requests share a forward pass, which sets a floor of a few percent
  between fresh servers (§4.4, descriptive).
- Set size decides whether a given rerun spread matters; output budgets and
  scorer state add their own silent terms (§3).
- Checks recommended (§5): count `finish_reason=length` before reading
  scores; measure the floor from ≥ 3 fresh servers and ≥ 2 request orders,
  from the cache state readers will have; report the paired flip rate with
  an interval beside any accuracy change; score fixed outputs twice in
  different orders; measure cross-device rates when more than one GPU is
  used; verify batch invariance per device.

## Methods

- **Study A (exploratory protocol validation, §3).** Qwen3-1.7B,
  non-thinking, vLLM OpenAI-compatible HTTP server (nightly image; attention
  backend and server argv not logged, prefix caching at its default, on).
  GB300 (DGX Station) for the protocol; RTX PRO 6000 Max-Q and DGX Spark GB10
  boards for cross-chip runs, one run per machine. Dev splits: GSM8K 659,
  MATH-500 250, MMLU-Pro 6,016, IFEval 270, LiveCodeBench 65. Temperature 0,
  request seed 0, client concurrency 64 (tight budgets) or 96 (4K and
  batch-invariant runs). The same-process rerun had a presence-penalty pass
  between its two greedy passes.
- **Study B (pre-registered, §4).** Protocol at RonanLabsAI/preregistrations
  PR #9 (merge 2692e6c), dated amendments #10 and #11 before the outputs they
  affect.
  - Qwen3-4B-Instruct-2507, bf16 weights and KV cache, greedy, 2,244 items
    (Study A's dev sets for four benchmarks plus a stratified 1,000-item
    MMLU-Pro subsample), budget 4,096.
  - One pinned vLLM build (nightly 3f1bcfd8), offline engine, fixed
    scheduler caps on every device: 32 sequences, 8,192 batched tokens, 2,048
    KV blocks, prefix caching off, chunked prefill on, CUDA graphs on,
    FlashAttention forced, TF32 off. The registered scheduler-match check
    passed (374,226 prompt tokens in every confirmatory run).
  - Per device and mode (default, batch-invariant): five fresh container
    restarts (two cold, three warm compile/autotune cache), one same-process
    run of two passes, two seeded shuffled orders (warm). Sixteen runs per
    device.
  - H1a (confirmatory): GB300 vs RTX PRO 6000 cross-device flip rate minus
    the mean of the two warm-warm floors, item cluster bootstrap (2,000
    resamples, benchmark-equal weights). H1b: batch-invariant outputs
    byte-identical across all six device pairs and across restarts.
    Everything else descriptive.
  - GB10 (default and batch-invariant on two different boards) and a desktop
    **RTX 5080 (16 GB, WSL2, native build of the same commit)** are
    descriptive; RTX 5080 pairs are device-plus-build pairs, reported beside
    H1b, not inside it.
- **Serving-path screen (§4.4, descriptive).** Qwen3-1.7B on the GB300
  through the HTTP server, concurrency 96, budget 4,096, batch invariance
  off, Study B's build and items, FlashAttention forced, three fresh servers
  per arm, one factor changed per arm.
- **Metric.** Graded flip: an item whose correct/incorrect verdict differs
  between two runs; benchmark-equal mean over item-aligned run pairs. Byte
  identity of texts reported alongside.

## Results

- **Study A: same-process rerun (Table 2; one pair, confounded).** Byte
  identity 32.0% (MMLU-Pro), 26.8% (MATH-500), 46.4% (GSM8K), 35.6%
  (IFEval), 73.8% (LiveCodeBench); verdict agreement 91.7% and 91.2% on the
  first two. Graded flips 6.8–8.8%. Paired SE √d/n about 0.4 points at
  n = 6,016 and 1.9 at n = 250; McNemar p 0.52–1.00 (churn, no direction).
  Diverged outputs were longer (median 153 vs 400 tokens on MMLU-Pro).
- **Study A: output budgets (Table 1).** Per-item budgets truncated 25.2% of
  MMLU-Pro (512 tokens), 22.0% of MATH-500 and 20.0% of LiveCodeBench
  (1,024). On MATH-500 the 55 truncated items rose 3.6 → 38.2 at 4,096 while
  the 195 finished items fell 85.1 → 81.0, so the +4.4 headline mixes budget
  with rerun noise. Still truncated at 4K: 153/6,016 and 12/250.
- **Study A: IFEval scorer (§3.4).** Two batch-invariant runs with identical
  generations scored 69.6 and 69.3. lm-evaluation-harness's vendored IFEval
  checkers drop falsy kwargs and refill them from Python's global `random`
  (about 25 call sites), so a fixed response's verdict depends on how many
  draws preceded it in the process. Filed as issue #4602.
- **Study B: per-device floors (Table 3, default kernels; pairs in
  parentheses).**

  | Changed between runs | GB300 | RTX PRO 6000 | GB10 | RTX 5080 |
  |---|---|---|---|---|
  | Nothing (same process, 2 passes) | 0.00 (1) | 0.00 (1) | 4.74 (1) | 0.00 (1) |
  | Fresh process, warm cache | 0.01 (3) | 0.00 (3) | 0.00 (3) | **2.73 (3)** |
  | Fresh process, both cold | 3.19 (1) | 0.00 (1) | 4.74 (1) | 4.63 (1) |
  | Cold vs warm cache | 1.60 (6) | 3.68 (6) | 2.37 (6) | 3.59 (6) |
  | Request order shuffled (warm) | 3.66 (6) | 3.92 (6) | 4.55 (6) | 4.29 (6) |

  - Under batch invariance every cell is 0.00 except the GB300's cold vs
    warm (3.46).
  - Clopper–Pearson 95% upper bounds for the zero-ish warm floors: 0.09%,
    0.04%, 0.04%.
  - Runs in one order fell into a few byte-identical output states (two on
    three devices, three on the RTX 5080), tracked by the scheduler's
    preemption count (RTX 5080: 1,837, 1,924, 2,202). On the RTX 5080 one
    warm restart matched a cold start rather than the other two warm
    restarts. So its three warm pairs are 0, x, x with x ≈ 4.1% (our
    arithmetic: the two matching runs are byte-identical, so both pairs
    with the odd run are equal, and 3 × 2.73 / 2 = 4.10). The 2.73 is how
    often a restart changed state times what a state change costs, not a
    per-restart magnitude.
  - 70–75% of texts differ under each change.
- **Study B: across devices (Table 4, warm restarts, same order).**
  GB300 vs RTX PRO 6000 3.89%, excess +3.89 [2.90, 4.97]: H1a supported.
  Descriptive pairs 3.84–4.97% (RTX 5080 pairs, excess 2.48–3.61). Accuracy
  differed by 0.3 (71.0 vs 71.3); warm-restart accuracy spanned 70.5–71.3
  across all four GPUs. Of 114 items differing between one GB300 and one RTX
  PRO 6000 run, 46 and 57 also flip under one reordering on either device.
- **Study B: batch invariance (§4.3).** H1b failed. RTX PRO 6000, GB10 and
  RTX 5080 byte-identical on all 2,244 texts within and across devices. The
  GB300's cold-vs-warm pairs differed on 1,643 texts (3.46% graded) and its
  texts differed from the others on 1,697–1,709. Mechanism offered: vLLM's
  tuned-tile table for sm12x covers Qwen3-4B's shapes, the sm10x (GB300)
  table does not, so the GB300 runs default tiles through the compiled path
  where startup autotuning can differ (vLLM issue #58899).
- **Study B: matched to Rane's caps (§4.3).** GSM8K 768, MATH-500 4,096,
  others 1,024: three warm restarts flipped **0** on each of GB300, RTX PRO
  6000 and RTX 5080 (bound 0.04%), against Rane's 1.38% on an RTX 5070 Ti
  (same GB203 chip as the 5080). Preemption 251 per run vs 1,837–2,202 under
  the main caps. Cross-device under those caps: RTX 5080 vs GB300 4.4%, vs
  RTX PRO 6000 4.9% (one pair each).
- **Serving-path screen (Table 5, Qwen3-1.7B, GB300).**

  | Arm | Floor (%) | vs ref. (%) | Excess (pts) | Acc. |
  |---|---|---|---|---|
  | Reference (HTTP, conc. 96, no prefix cache) | 4.7–6.1 | – | – | 56.8 |
  | Reference replicate | 5.4–6.0 | 5.4 | −0.2 [−0.5, 0.0] | 56.4 |
  | Prefix caching on | 4.8–5.3 | 5.7 | +0.4 [0.1, 0.7] | 56.9 |
  | Offline engine, fixed caps | 0.00 | 5.8 | – | 55.9 |
  | HTTP, concurrency 1 | 0.00 | 6.6 | – | 56.6 |
  | Budget 768 | 4.4–5.6 | 7.9 | +2.5 [1.8, 3.4] | 53.4 |
  | FP8 KV cache | 7.8–7.9 | 10.9 | +4.2 [3.2, 5.4] | 55.6 |

  Fresh HTTP servers at concurrency 96 differ on about 62% of texts. The
  offline and concurrency-1 arms are stable points inside the HTTP spread,
  so their "excess" is not meaningful. Study A's flip rates were 4–6× Rane's
  because Rane measured the offline engine.

## Critique / open questions

- **The RTX 5080 number is one configuration, not a card property.**
  Qwen3-4B-Instruct-2507, bf16, vLLM nightly 3f1bcfd8 built natively under
  WSL2, offline engine with 32-sequence / 8,192-token / 2,048-block caps,
  budget 4,096, default kernels, warm compile cache, same request order,
  three restarts. Under smaller caps the same card's floor was 0. The paper
  itself says it "depends on the load, not only on the GPU". It is
  descriptive, outside the registered tests, and the build differs from the
  containerized devices.
- **Flip rate is not score noise.** 2.7–4.6% of items churn, but accuracy
  across four GPUs spanned 0.8 points at n = 2,244. The paired SE from d
  discordant items is √d/n: at f = 2.73% and n = 2,244 about 0.35 points;
  at f = 4.5%, 0.45; at n = 250 and f = 4.5%, about 1.3 (our arithmetic,
  unweighted). A margin on a mean needs that scale, not the flip rate.
- **The warm-restart floor is the one a lab measures and the one readers
  never meet.** Order, cold compile, device and, through a server,
  concurrency each flip 4–6%, and the paper's §5 rule is to measure the
  floor the way readers rerun. A k-run spread from warm restarts of the
  offline engine in one order can read 0 on three of four devices and say
  nothing about the other terms.
- **Small, one family, one engine.** Two Qwen3 models (1.7B, 4B), greedy
  only, vLLM at two commits, Blackwell only, dev splits. Cold-start floors
  rest on one cold-cold pair per device and mode. Intervals are
  item-sampling error conditional on the runs, not run-to-run variance of
  the floors. No published comparison is shown reversed.
- **Study A is confounded and the paper says so.** Its 32% byte identity
  ran through the HTTP server at concurrency 96, prefix caching on, with a
  presence-penalty pass between the two greedy runs. The screen later
  places most of it in dynamic batching. "Same-process rerun" is the
  label, not the mechanism.
- **Batch invariance changed the score point** (MATH-500 74.4 vs 71.6 and
  73.2 in Study A), so turning it on mid-comparison is itself a change of
  configuration.
- **Agent relevance is indirect.** Single-turn benchmark generation, not
  multi-turn agent rollouts, where one flipped token compounds across turns
  and tool calls. The direction (more churn) is plausible for agents; the
  rates do not transfer.
- **Against the candidates-file entry (item 10).**
  - Correct: arXiv 2612.01085, 2026-12-01, one author, "preregistered
    decomposition" (Study B). 32% byte identity and 91.7% verdict
    agreement; 0–0.013% warm-restart flips; 2.7% on the RTX 5080; 3.8–5.0%
    across GPUs; order and cold-cache flips of similar size; batch
    invariance making three GPUs byte-identical. No wrong number or ID; the
    summary tracks the abstract.
  - Slips: "datacenter Blackwell parts" mislabels them. The three are a
    GB300 DGX Station, an RTX PRO 6000 Max-Q workstation card and DGX Spark
    GB10 boards. "Same-process greedy reruns reproduced 32%" omits that it
    was the exploratory, confounded Study A through an HTTP server at
    concurrency 96, which the paper's own screen attributes to dynamic
    batching.
  - Missing: the RTX 5080's restart floor was 0 under Rane's smaller caps
    (load-dependent via preemption); RTX 5080 results are descriptive, WSL2,
    a native build; the GB300 failed batch invariance (H1b failed); the HTTP
    concurrency-96 floor of 4.7–6.1% is the largest source; accuracy moved
    0.3–0.8 points while items churned 4%; Qwen3-1.7B/4B only.
  - The Why is above the text. "Any local-model eval here carries a ~2.7%
    flip floor on a warm restart unless batch-invariant mode is on" turns
    one descriptive cell into a box constant. It holds for that model,
    engine, caps and budget. Under lighter load it was 0, and the floors a
    rerun actually meets (order, cold cache, concurrency) are 4–6%. No
    downstream project here serves a model through vLLM yet (the one local
    LLM run found, arc-agi-2's sandbox probe, used transformers), and none
    of these numbers transfer to another engine. Batch invariance fixed the 5080
    because its kernel table covers Qwen3-4B's shapes, which must be checked
    per model. `pass-at-k` is the right home (it already holds
    bounite2026attributing's "deterministic rerun = A/A of zero" and
    "serving instance is state"). The `/iterate` link is weaker than
    stated: its noise band is the std over `--seeds N` training runs, where
    vLLM inference noise does not enter. It applies only where the metric
    is generated or graded by a vLLM-served model. There the risk is the
    reverse of the Why: seeds at temperature 0 redraw nothing in a warm
    offline engine, so the band reads 0 and the margin is set by a term the
    rerun never sampled. And a flip rate is in the wrong unit for a margin
    on a mean.
  - Verdict: summary at the full text (abstract-faithful, one mislabel, one
    confounded figure stated plainly); the Why is above it.

## Trust signals

- **Credibility:** 3. Single-author independent lab (RonanLabs), arXiv
  preprint, not peer-reviewed, with an AI-assistance disclosure. Weighs up:
  public pre-registration with a merge commit and dated amendments, public
  runner scripts and frozen hashes, an upstream bug filed with a minimal
  reproduction, and unusually careful scoping (status of every comparison
  named, refuted H1b reported). Weighs down: Study B's outcome record not yet
  posted, stored generations on request only, two small Qwen models, the
  consumer-card results descriptive and built differently. At the upper edge
  of 2 on institution alone; released protocol and code lift it.
  - For:
    - Pre-registered H1a/H1b with a passed scheduler-match check; H1b's
      failure reported with a mechanism tied to an upstream issue.
    - Matched-to-Rane arm reconciles its own 2.73% with prior work rather
      than contradicting it.
    - Serving-path screen re-runs the confounded study one factor at a time
      and explains it.
    - Zero-flip bounds given (Clopper–Pearson), byte identity reported
      beside graded flips.
  - Against:
    - Single cold-cold pair per device; floors' own run-to-run variance not
      estimated.
    - RTX 5080 under WSL2 with a native build; GB10 modes on different
      boards.
    - No downstream reversal shown; scope is single-turn benchmarks.

## Follow-up

- **Relevance:** 4. The mechanism behind several temperature-0 A/A results
  already in [[concepts/pass-at-k]] (bounite2026attributing's zero rerun and
  instance effect, fang2026where's temperature-0 service flips,
  wang2026harness's local-model collection drift). It is the second source,
  with bounite2026attributing (one instance compiled, one loaded from cache:
  116 of 397 verdicts), that compile-cache state is an evaluation variable.
  It also bears on [[concepts/hce-evaluation]] (a scorer with process state)
  and [[concepts/budget-as-ceiling]] (output budgets truncate and set the
  noise floor's load). Not 5: single-turn benchmarks on two small models,
  one engine.
- **Box check (our inference).** The box's GPU is an RTX 5080 (16 GB, sm12x,
  native Linux, not WSL2). If a downstream eval serves a local model through
  vLLM: run its A/A as ≥ 3 fresh starts plus ≥ 2 shuffled orders, including
  a cold-cache start, at the eval's real budget and concurrency; report the
  paired flip rate and the score-unit SE beside any delta; log the vLLM
  commit, scheduler caps, batch-invariant flag and preemption count with
  each run. Batch-invariant mode is the cheapest fix to try on this card,
  verified for the model's shapes by one cold vs warm byte comparison.
- **Cheap checks.**
  - Re-run the 5080 restart floor on native Linux at this box's typical
    load (would show whether WSL2 or the build mattered).
  - Measure the same decomposition for a multi-turn agent rollout, where
    one flip compounds.
  - Check whether the evaluator used downstream (lm-evaluation-harness
    IFEval) is seeded per item.
- **Concept candidate waiting for a second source.** *Configuration-scoped
  noise floor*: a rerun floor is a property of a configuration (engine,
  path, concurrency, order, cache state, device, load), not of the model,
  and an A/A must vary each factor a reader's rerun will vary.
  bounite2026attributing overlaps on the serving-instance and compile-cache
  factor but not on the decomposition, so for now it stays a section under
  [[concepts/pass-at-k]].
- **Candidates** (cited, not yet in the graph):
  - Rane 2026, "Exact on Paper: Which LLM Serving Shortcuts Flip Graded
    Answers, Measured Against the Noise of Reordering the Same Requests"
    (arXiv 2611.29663). Pre-registered, same model, one RTX 5070 Ti (same
    GB203 chip as this box's card).
  - Blagojevich and Sunderland 2026, "The Noise Floor of a Quantization
    Comparison" (arXiv 2611.15671).
  - Patodiya 2026, "Same Request, Different Answer: Quantization Amplifies
    Cache-Induced Divergence in LLM Serving" (arXiv 2609.04748; 9–28% of
    agentic episodes diverged with prefix caching on).
  - Pape et al. 2026, "The Silent Hyperparameter" (arXiv 2605.19537;
    engine alone moves greedy scores up to 16.6 points).
  - Cooper et al. 2026, cross-GPU nondeterminism mitigation (arXiv
    2609.25624).
