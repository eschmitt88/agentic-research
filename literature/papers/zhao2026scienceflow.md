---
kind: paper
title: "ScienceFlow: A Long-horizon Agent for ML Research, Scientific Discovery and Beyond"
authors: ["Mingming Zhao", "Jiqian Dong", "Kangping Xu", "Zadid Hasan", "Chengrui Fan", "Shan Jiang", "Shuai Mao", "Yating Ling", "Linyi Zou", "Tailin Zhou", "Yun Hin Chan", "Wenkai Zhang", "Zhanhong Zhou", "Guowei Huang", "Hongliang Li", "Wenjing Cun", "Zhitang Chen", "Mingxuan Yuan", "Yanhui Geng"]
institutions: ["Noah's Ark Lab, Huawei"]
year: 2026
venue: "arXiv 2608.14354 (cs.AI), v2 2026-08-23, technical report, 46 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2608.14354"
code_url: "https://huawei-noah.github.io/noah-research/ScienceFlow/website/"   # the site links github.com/science-learner/ScienceFlow; brilliantov2026how ran `scienceflow.cli` as an open-source baseline
citations: null
source: "raw/papers/zhao2026scienceflow.pdf"
added: "2026-12-21"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/evolutionary-expansion]]"
  - "[[concepts/structured-world-model]]"
  - "[[concepts/lossless-context-offload]]"
  - "[[concepts/context-eviction-policy]]"
  - "[[concepts/file-as-bus]]"
  - "[[concepts/budget-as-ceiling]]"
  - "[[concepts/pass-at-k]]"
  - "[[concepts/harness-prescription]]"
tags: ["mle-bench", "long-horizon", "checkpoint-archive", "re-anchoring", "estra", "resource-admission", "memory-folding", "scimodelingbench", "spoc4-kttsp", "circle-packing", "leaderboard-comparability", "own-benchmark-evaluated", "deepseek-v4-flash", "huawei", "independently-rerun"]
---

# ScienceFlow: A Long-horizon Agent for ML Research, Scientific Discovery and Beyond

## TL;DR

A 24-hour ML-research harness built on **recoverable executable workspace
snapshots**: at each segment boundary the worker picks an anchor (live state
or an archived checkpoint) and a direction (extend or redirect), and a
separate controller admits, timeboxes or kills the GPU jobs. It claims
**70.22 ± 1.18%** Any-Medal on the full 75-task MLE-bench, 4.92 points above
the best reported baseline (Abstract, Table 1).

Three things qualify that number. The run uses **up to 2 GPUs**, where the
paper's own related-work section describes MLE-bench as a single-GPU
protocol (§3.1.1 against §4.2); the authors' own single-GPU re-estimate is
**63.56 ± 0.44%**, below two of the baselines it is compared with (§3.1.4).
Baseline rows keep their original protocols, including 12-hour budgets
(Table A3 footnotes 4 and 6). And the one independent rerun,
[[literature/papers/brilliantov2026how]], put ScienceFlow **last of four
harnesses** and 22 percentile points behind a single plain coding-agent
session on GLM 5.2.

## Claims

- Prior autoresearch agents "lack mechanisms for continuity, recovery from
  dead ends, and value-driven compute allocation" (Abstract).
- The contribution is not memory, checkpointing or scheduling individually,
  but making "a recoverable executable research state … the common object of
  persistence, trajectory adaptation … and evidence-aware execution control"
  (§4.2, "Closest mechanisms and distinction").
- Scientific route selection stays with the worker; the controller owns
  "resource admission and termination authority" (§2.4, §4.2).
- The same long-horizon abstractions transfer across ML engineering,
  scientific modeling and mathematical optimization (§1, §3).

## Methods

- **Research state (§2.3.1).** `s_v = (W_v, m_v, e_v, ℓ_v)`: a full workspace
  snapshot (code, checkpoints, cached features, submissions), a persistent
  memory, the validation evidence, and a resource record. A task-specific
  result signal fires a **stage gate** that evaluates the result and
  checkpoints the state into an archive.
- **ESTRA (§2.3.3).** A segment ends on a text-only turn or when context
  nears capacity. The worker then returns one structured decision: anchor ∈
  {current, any archived state} × direction ∈ {extend, redirect}. Tool use is
  disabled during that deliberation (App. A.2).
- **Memory (§2.3.4).** `Add` appends a result card; `Fold` compresses old
  cards to an addressable summary with an index; `Unfold` retrieves the
  originals by identifier; `Assemble` builds the next segment's prompt. The
  full ledger stays in the archive. This is
  [[concepts/lossless-context-offload]] implemented literally — App. D.2
  shows the ledger at 73,964 characters folded to a 4,661-character view
  (93.7%) with `available_expand_id: L_S01_S112`.
- **Execution control (§2.4).** `Admit(b; R_t, B_t)` ∈ {run now, observe then
  run, pending, replan} from a preflight plus, when the preflight is
  unsure, an **isolated admission LLM**. `Review(y_{0:t}, g_t; B_t)` ∈
  {continue, timebox, stop and replan} at observation boundaries, using an
  estimated time-to-next-useful-evidence. The worker may file an advisory;
  the controller keeps the authority.
- **MLE-bench setup (§3.1.1).** DeepSeek-V4-Flash-Preview, 24 h, **at most 2
  GPUs**, 16–32 CPU cores, 256 GB RAM, three runs, mean ± SEM. Baseline
  statistics "retained in the form reported by their original sources".
- **Other settings.** Three auditable optimization problems at 12 h (§3.2.1);
  SpOC4-KTTSP, with a separate ten-day campaign on the hard track (§3.2.2);
  SciModelingBench, 12 design/ranking tasks, 2 h, same backbone and query
  quota for all five systems, one run per pair (§3.3.1).

## Results

- **MLE-bench headline (Table 1).** 80.30 ± 1.52 Lite, **74.56 ± 0.88**
  Medium, 44.44 ± 2.22 High, 70.22 ± 1.18 overall. Medals on 54, 53 and 51 of
  75 tasks. The gain is concentrated on Medium (+10.52 over the best reported
  row); Lite ties and High is 2.26 behind.
- **Mechanism ablation (§3.1.3, Fig. 5).** MLE-bench Lite, 22 tasks, 3 seeds,
  24 h: full 80.30 ± 2.62, without ESTRA 66.67 ± 2.62, without execution
  control 69.70 ± 5.25. Those percentages are 17.67, 14.67 and 15.33 of 22
  tasks, so the gaps are **3.0 and 2.3 tasks**, with per-seed spread near one
  task (our arithmetic from the reported means and SDs). Named task effects:
  Jigsaw median first-medal 2.12 h → 5.17 h without ESTRA; APTOS 5.18 h →
  8.05 h without execution control; Leaf Classification 3/3 seeds succeed and
  both ablations fail 3/3.
- **How often re-anchoring actually moves (Table 2, 54 of 75 tasks).** 561
  ESTRA decisions: **469 continue, 92 switch**. Of the post-ESTRA points that
  completed, "comparable improvements" are **19/70 (27.1%)**. Checkpoint
  reuse 436/437; snapshot object dedup 79.9%; storage 2204.6 → 189.2 GiB
  (91.4%). Resource control: mean device utilization **27.5%** over 20,075
  samples, 42.7% of buckets above 10% use, 202 guard terminations, 157
  low-value early stops.
- **Resource sensitivity (§3.1.4) is where the headline weakens.** Capping at
  one GPU leaves medals on 48, 48 and 47 tasks: **63.56 ± 0.44%**. Below
  MLEvolve's 65.30 (at a 12 h budget) and Iris's 64.90 in the same table.
  Storing full snapshots instead of deltas gives **59.11 ± 0.44%**. Both are
  derived from recorded per-task configurations and footprints, not rerun —
  the paper says the storage figure comes from "applying these observed
  violations to the three evaluation seeds", over the 33 tasks with footprint
  measurements.
- **State-matched replay (§3.1.3, Fig. 4).** Seven historical ESTRA decisions
  on one task, four alternatives each, 3 seeds, matched **4-hour** budgets (84
  branches). The historical action is best including ties at **5 of 7**
  points; median regret zero, mean 1.725 × 10⁻³ AUROC, worst 11.572 × 10⁻³.
  At P04 the historical choice lost in all three replays, and its real payoff
  arrived after 5.26 h — outside the replay window.
- **Optimization (Table 3, audited in App. C.2).** Circle packing
  2.6359830849 against ThetaEvolve's 2.6359830774, which the authors
  themselves call "a numerical near tie" (≈7.5 × 10⁻⁹). Ratio minimization
  matches MLEvolve to 12 decimals. Uncertainty inequality 0.343293122432,
  **2.5% below the strongest published Hermite-based bound** — the one clear
  improvement, and it comes from the openPangu backbone, not the headline
  one. KTTSP: 3rd on hard (393.229, winner 337.646, 4th place 436.015), 10th
  and 8th on easy and medium.
- **SciModelingBench (Tables 5–6).** Group-balanced 54.41 against Pi 51.39,
  Claude Code 51.37, Codex 50.39, OpenCode 44.21; mean rank 1.55 vs 2.79.
  Top-two on 11 of 12 tasks. In the Phosphorus case study it evaluates 66
  distinct conditions against 24–38 for the baselines, under the same eight
  submissions (Table 7).
- **Backbone cost (Fig. 6, one task, 3 runs, "descriptive rather than
  statistically conclusive").** GLM-5.1 best at 0.9947 AUROC for $5.81;
  DeepSeek-V4-Flash 0.9882 for $0.096, ≈60× cheaper.

## The independent rerun disagrees

[[literature/papers/brilliantov2026how]] ran ScienceFlow as released (plus a
bug fix) on 30 MLE-bench tasks, one A100 80 GB, 24 h, against a single
long coding-agent session ("Malena"), same model in both.

| Model | ScienceFlow any-medal (self-select / oracle) | Malena − ScienceFlow, percentile | …medal points |
|---|---|---|---|
| GLM 5.2 | 24.4% [18.9, 30.0] / 40.0% | **+22.16 [+18.43, +26.11]** | **+38.1 [+31.1, +45.0]** |
| DeepSeek V4 Flash | 34.4% [28.9, 40.0] / 40.0% | +8.54 [+2.85, +13.58] | +10.0 [+1.1, +17.8] |

On GLM 5.2 that is the largest margin in any of that paper's 13 harness
pairings (19 task wins, 0 ties, 11 losses), and ScienceFlow is last of the
four harnesses tested. Reading it fairly:

- **The settings differ.** `fixed30` is mostly Medium and High (5 Lite, 21
  Medium, 4 High), one GPU, and neither model is DeepSeek-V4-Flash-Preview.
  Lower absolute numbers are expected; the *ranking against three other
  harnesses at a matched budget* is the part this paper cannot answer.
- **The rerun also probed this paper's two mechanisms and found nothing.**
  Worker count on GLM 5.2, full 30 tasks: 1 worker 43.9% [36.7, 50.0] against
  the canonical 2 workers 40.0% [33.3, 46.7], percentile 60.4 vs 60.7 — the
  one-worker point estimate is nominally higher (their Table 18). Replacing
  the LLM admission mode with the static rule-based policy on 10 tasks gave
  28.3% [10.0, 50.0] against 20.0% [0.0, 40.0], percentile 66.6 vs 52.2
  (their Table 19) — directionally for the LLM controller, but on intervals
  that span 40 points.
- **They had to fix ScienceFlow's LLM client** before launching: it always
  sent a `tools`/`tool_choice` field, and their GLM 5.2 deployment rejects an
  explicit empty `tools: []` (their App. D.3). So part of the GLM gap is a
  harness that had not been run on that backend.

## Critique / open questions

- **The hardware is off-protocol and the paper says so elsewhere.** §4.2
  describes MLE-bench as requiring solutions "within a fixed 24-hour budget on
  a single GPU"; §3.1.1 runs with at most two. Under the authors' own
  single-GPU accounting the lead becomes a deficit against MLEvolve and Iris.
  The headline and the body do not agree on what was measured against what.
- **The comparison set is not budget-matched.** Table A3 footnote 4 marks
  several leaderboard rows as 12 h or 36 h; footnote 6 marks MLEvolve
  Gemini-3.1-Pro, the strongest baseline, as 12 h. Footnote 2 counts missing
  runs as failures for two systems. ScienceFlow alone evaluates
  `tensorflow-speech-recognition-challenge` with a corrected setup (footnote
  5) while "baseline aggregates are retained as reported". Each adjustment
  favours the new system. This is the pattern
  [[concepts/pass-at-k]] already records for this leaderboard.
- **The ablation is three tasks wide.** Removing ESTRA costs 3.0 of 22 tasks
  and removing execution control 2.3, at 3 seeds, with no interval or test
  reported for the difference. The ± is SEM in Table 1 and sample SD in
  Fig. 5, which makes the two sets of numbers hard to read together. Neither
  ablation arm is described: what the "without ESTRA" worker does at a
  segment boundary instead is not stated.
- **Telemetry undercuts the mechanism's weight.** The worker chose to switch
  anchors in 92 of 561 ESTRA decisions, and only 27.1% of completed
  post-ESTRA points improved on a comparable basis. For a system whose
  distinction is value-driven compute allocation, mean device utilization is
  27.5%. The paper presents these as descriptive and does not reconcile them
  with the ablation's size.
- **The counterfactual replay cannot see the effect it is testing.** The
  argued benefit of re-anchoring is recovery from dead ends over a 24-hour
  horizon; the replay gives each alternative four hours, and the authors
  record that the one clear regret at P04 reflects "delayed payoff" beyond
  that window. One task, seven decision points, three seeds.
- **SciModelingBench appears to be built by an author of this paper (our
  inference).** The benchmark repository is `github.com/xukp20/sci-modeling-bench`
  (Table A8, App. E) and the author list includes Kangping Xu. The paper
  presents SciModelingBench as a third-party suite ("SciModelingBench, 2026")
  and its own result on it as the best group-balanced score. The suite's
  construction is careful and well documented, and the thresholds were fixed
  before any agent ran (App. E, "Protocol and metric audit") — but this is an
  own-benchmark evaluation and is not declared as one.
- **The SciModelingBench margins are one run wide.** 54.41 against 51.39, one
  run per system–task pair, 12 tasks. ScienceFlow also splits the quota
  between two workers while every baseline is a single CLI session, so the
  broader candidate coverage (66 vs 24–38) may be the two workers rather than
  the architecture.
- **The optimization wins are small or tied.** Two of three are ties at the
  reported precision by the authors' own reading. The uncertainty-inequality
  improvement is real and independently re-verified against AlphaEvolve's
  public Hermite verifier, and it is the paper's strongest standalone result.
  KTTSP is a public leaderboard with undisclosed competitor budgets, and
  ScienceFlow's hard-track entry used ten days and three backbones.
- **Several statistics are best-of-run and mixed into the same tables.**
  Per-task Any-Medal in App. B.1 is best-of-3, not Table 1's per-run mean, and
  Fig. 1b's 4-hour point is "a descriptive best-observed cutoff reconstructed
  from available task logs", not three 4-hour runs. Both are flagged by the
  authors; Fig. 1b still reads as a capability profile. Telemetry covers only
  the 54 of 75 tasks with complete records (App. B.2) while performance uses
  all 75.

## Trust signals

- **Credibility:** 3. Huawei Noah's Ark Lab; code reachable (an outside group
  ran `scienceflow.cli`), full per-task tables, an exact-decimal feasibility
  audit of every optimization artifact, and several caveats stated plainly by
  the authors. Held at 3 and not higher: unreviewed technical report, a
  headline resting on cross-protocol comparisons and off-protocol hardware, a
  benchmark co-built by an author, and one independent rerun that ranks it
  last.

## Follow-up

- **Relevance:** 4. Material evidence for
  [[concepts/structured-world-model]] (a snapshot-plus-memory state with an
  explicit anchor decision) and [[concepts/lossless-context-offload]] (the
  first fold/unfold implementation in the graph with measured sizes), and it
  closes the one candidate left open by
  [[literature/papers/brilliantov2026how]]'s follow-up list. Not a 5: nothing
  here is the canonical evidence for a load-bearing concept, and its headline
  does not survive its own single-GPU accounting.
- **What would change this note:** a single-GPU, budget-matched rerun on all
  75 tasks; an ESTRA ablation at more than 3 seeds with intervals; a
  SciModelingBench result from a group unconnected to the suite.
- **For this box (our inference).** The importable parts are the two cheap
  ones, and they are independent of the medal claim: an archive of
  **delta** workspace snapshots (91.4% smaller, and the full-snapshot
  variant breaks a 32 GiB quota on 9 medal-producing tasks), and a persistent
  result-card ledger whose folded summaries keep an `expand_id` back to the
  raw cards. The expensive parts — a second LLM for job admission, two
  parallel workers — are exactly what the independent rerun found no effect
  for.
- **Candidates** (cited here, not in the graph):
  - Chen et al. 2026c, MAGE (arXiv 2606.06090): execution-state tree with
    revision from a restored boundary — the closest prior mechanism.
  - Xin et al. 2026, EurekAgent (arXiv 2606.13662): environment engineering
    (permissions, artifacts, budgets) over prescribed workflows; bears on
    [[concepts/harness-prescription]].
