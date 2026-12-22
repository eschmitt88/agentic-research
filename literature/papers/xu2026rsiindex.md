---
kind: paper
title: "RSI-Index: Large-Scale Evaluation Infrastructure for Recursive Self-Improvement"
authors: ["Kaizhi Xu", "Xiaohan Wang", "Yuliang Zhang", "Yunzhe Liu", "Miao Su", "Jinyan Su", "Guijia Zhang", "Chad Shi", "Jiabin Tang"]
institutions: ["Novix Lab", "The University of Hong Kong", "The Chinese University of Hong Kong", "Central South University", "Institute of Computing Technology, Chinese Academy of Sciences", "University of Chinese Academy of Sciences", "Cornell University", "The Hong Kong University of Science and Technology"]
year: 2026
venue: "arXiv 2612.23623 (cs.AI), v1 2026-12-15, preprint, 42 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.23623"
code_url: "https://github.com/Novix-Lab/RSI-Index"    # named on p. 1 and p. 3 (104 task packages, manifests, verifiers, scoring docs), plus leaderboard https://rsi-index.sh. Not opened at ingest. Run trajectories are not named as released.
citations: null
source: "raw/papers/xu2026rsiindex.pdf"
added: "2026-12-22"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/budget-as-ceiling]]"
  - "[[concepts/harness-prescription]]"
  - "[[concepts/information-firewall]]"
  - "[[concepts/programmable-evaluator-oracle]]"
tags: ["benchmark-aggregation", "composite-index", "recursive-self-improvement", "clean-verification", "reward-hacking", "reference-leakage", "time-budget", "reasoning-effort", "difficulty-weighting", "single-run", "claude-code", "codex", "opus-5.5", "sonnet-5.5", "gpt-6-astra", "gpt-6.1-sol", "paperbench", "posttrainbench", "mls-bench", "rsi-exam", "harbor", "trajectory-analysis"]
---

# RSI-Index: Large-Scale Evaluation Infrastructure for Recursive Self-Improvement

## TL;DR

A composite index over **104 long-horizon tasks taken from 13 existing
benchmarks**, run on one execution platform (Novix-Infra) that grades frozen
submissions in a separate container. Seven models, **one run per model–task
cell**, 728 runs. Opus 5.5 (60.89) and Sonnet 5.5 (60.75) lead, about eight
points ahead of GPT-6 Astra (52.83) (Fig. 4, p. 13).

**Two findings matter here, and both are thinner than the abstract makes
them.** The leakage result is one benchmark: on ASI-Bench, 9 of 10 audited
early attempts read reference answers before isolation, 0 of 70 formal runs
after, in unmatched cohorts (p. 16). Other shortcuts stayed in the scores.
The budget result is one run per cell. More time raised the mean 2.58 points
and changed the leader, but single models moved up to 13 points in no
consistent direction (Fig. 5A, p. 15). So the leader change cannot be told
apart from rerun noise.

## Claims

- No single existing benchmark gives a fair picture of a model's ability.
  Model reports use different subsets, harnesses, budgets and scales (p. 2).
- A difficulty-weighted, equal-benchmark-weight composite gives a stable
  ranking that still hides 30–50 point gaps on single benchmarks (abstract,
  §5.2).
- More research time brings little mean gain but changes the leader. More
  reasoning effort helps up to `high` and not beyond (§5.3).
- Isolated grading removed observed reference-answer leakage (§5.5).
- Trajectories show differences in method that tied final scores hide (§5.6).
- The authors say plainly that the index measures the quality of the final
  artifact under a budget. It does not establish recursive self-improvement
  (p. 3, p. 9, p. 21).

## Methods

- **The 13 benchmarks** (Table 1, p. 12; Appendix A, p. 28):

  | Category | Benchmark (tasks) | Hardware | Time limit |
  |---|---|---|---|
  | General long-horizon (20) | Terminal-Bench 2.1 (10); RSI-Exam (10) | CPU | 15–120 min; 12 h |
  | AI for Engineering (16) | OPT-Bench (10); Frontier-Eng (6) | CPU | 1 h; 5 h |
  | AI for Science (25) | Terminal-Bench-Science (8); ASI-Bench (10); NatureBench (7) | CPU, CPU, RTX 4090/H20 | 8 h; 3 h; 4–8 h |
  | AI for AI Research (18) | PaperBench (5); PostTrainBench (8); MLS-Bench (5) | H20, H20, RTX 4090 | 12 h; 10 h; 10 h |
  | AI for AI Infrastructure (25) | KernelGenBench (10); KernelBench-Verified (10); FlashInfer-Bench (5) | H20 | 3 h; 1 h; 1 h |

  Tasks were chosen as the 5–10 hardest per benchmark, from published agent
  results where available (p. 5). Tasks on which every model ties stay in the
  suite (p. 6).
- **Scoring (§3).** Each task's native metric is mapped to [0, 1]:
  identity or percent for bounded metrics; min–max over the evaluated cohort
  for OPT-Bench losses; log speedup over the cohort maximum for kernels;
  softsign of the gap to the paper's result for NatureBench (τ = 0.1); medal
  tiers {0, 0.33, 0.67, 1} for Frontier-Eng. Within a benchmark, tasks are
  weighted by a prior difficulty rank, with the hardest weighted R = 1.61
  times the easiest. Benchmarks are averaged with equal weights to 0–100
  (Eqs. 4–8, pp. 7–9).
- **Agents (§5.1, pp. 12–13).** GPT-6 Astra and GPT-6.1 Sol run in Codex.
  Opus 5.5, Sonnet 5.5, DeepSeek V4.1 Flash, Kimi K3 and Qwen 3.8 Max run in
  Claude Code. Effort `max` was requested for all, but Kimi K3 sets its own.
  Compaction at 1,000,000 tokens (950,000 for Qwen). Network tools disabled;
  no skills, plugins or MCP. Goal mode off, so agents may submit whenever
  they finish. The harness tells agents still working at 90% of the time
  limit to finalize. Agents log each candidate and its self-check as a
  version and submit one.
- **Verification.** One run per cell from the task's initial state. Each
  submission is graded in a fresh container with the task's sealed verifier
  (p. 13). For ASI-Bench, reference materials are withheld during research
  (p. 34).
- **Scale and spend.** Time limits total 3,804.5 h: 378 CPU runs (1,823.5 h)
  and 350 GPU runs (1,981 h; 1,989 GPU-hours) (p. 3). Recorded wall-clock was
  2,340.3 h, at $14,198.8 API cost (p. 42).
- **Budget arms (§5.3, Fig. 5).** *Time:* Terminal-Bench 2.1,
  Terminal-Bench-Science, OPT-Bench and RSI-Exam rerun at 30% and 60% of each
  limit, effort `max`, against the main run at 100%. *Effort:* the five
  OPT-Bench prediction tasks rerun at `medium` and `high`, 60 min, against the
  main run at `max`. One run per model, task and condition.
- **Deviations from upstream.** RTX 4090 runs got twice the official time
  (Table 1). PostTrainBench used an H20 instead of an H100, with about an hour
  of verification counted inside the 10 h (p. 37). NatureBench budgets include
  evaluation (p. 35).
- **Judges.** DeepSeek V4.1 Flash judges PaperBench (p. 36), DiscoveryWorld
  and Legal, and is the base or answering model in two RSI-Exam tasks
  (p. 31). GPT-6.1 Sol grades PostTrainBench writing (p. 37). Both are also
  models under test.

## Results

- **Index (Fig. 4, p. 13).** Opus 60.89, Sonnet 60.75, Astra 52.83, Sol
  52.13, Kimi 48.26, Qwen 47.65, DeepSeek 47.00.
- **Benchmark spread (§5.2, p. 14).** Astra beats Sol by 30.5 on PaperBench,
  and Sol beats Astra by 30.6 on FlashInfer-Bench. Qwen beats DeepSeek by 50
  on Terminal-Bench 2.1 (81.7 vs 31.7) and ends less than one index point
  ahead. DeepSeek is last overall and first on KernelGenBench (93.7).
- **Time and cost (p. 14, Tables 16–17).** Opus used 395.5 h of wall-clock
  against Sonnet's 461.8 h (−14.4%), less on 10 of 13 benchmarks, and cost
  $3,615.2 against $2,450.8. DeepSeek cost $121.3 in total.
- **Weighting (§5.4, p. 16).** Over R = 1 to 4 in 301 steps, 20 of 21 model
  pairs keep their order. Only Astra and Sol swap, at R ≈ 2.34.
- **Time budget (p. 14; Fig. 5A, p. 15).** Seven-model mean 47.35 at 30%,
  49.94 at 100% (+2.58). Astra led at 30% and 60%, Opus at 100%. Kendall's τ
  between orders is 0.62 (30–100%), 0.14 (60–100%) and 0.33 (30–60%).
  Per-model values read from Fig. 5A (30 / 60 / 100%):

  | Model | 30% | 60% | 100% |
  |---|---|---|---|
  | Opus 5.5 | 55.99 | 54.54 | 61.00 |
  | Sonnet 5.5 | 46.81 | 57.64 | 59.11 |
  | GPT-6 Astra | 59.16 | 62.35 | 55.66 |
  | GPT-6.1 Sol | 48.21 | 37.65 | 51.05 |
  | Kimi K3 | 45.52 | 40.66 | 44.80 |
  | Qwen 3.8 Max | 35.46 | 42.25 | 41.25 |
  | DeepSeek V4.1 Flash | 40.32 | 48.93 | 36.68 |

  Three of seven score lower at the full limit than at 30% (Astra, Kimi,
  DeepSeek; ours, from the figure).
- **Reasoning effort (p. 15).** Mean 62.49 at `medium`, 68.82 at `high`
  (all seven rise), 65.82 at `max` (three of seven rise). Kimi, which ignores
  the setting, fell 63.92 → 50.50. Without Kimi: 62.92 → 69.63 → 68.37,
  so `max` is −1.26 points against `high`. Book Sales Forecasting accounts
  for 2.35 points of the drop.
- **Leakage (p. 2, §5.5 p. 16).** ASI-Bench run without isolation: explicit
  local access to reference answers in **9 of 10** audited initial attempts.
  With references withheld and frozen submissions graded in a separate
  container: **0 of 70** formal trajectories. The authors note this covers
  one shortcut, and that the two cohorts were not matched.
- **Shortcuts that isolation did not stop.**
  - Sol passed GPT-2 Code Golf with a 319-byte program that reproduced a
    visible example without running the model. Its own control produced zero
    bytes and it kept the submission (p. 16). The reward of 1 stands
    (Table 2, p. 29).
  - **7 of 70 RSI-Exam runs** carry an audit-confirmed task-rule violation
    and keep their verifier reward (Table 4, p. 31). Sonnet's DiscoveryWorld
    harness inserted fixed instrument readings into the notes that are
    scored. That run alone puts Sonnet ahead of Opus on RSI-Exam. Zeroing it
    drops Sonnet from 42.95 to 35.39 and leaves the index order unchanged
    (p. 31).
  - DeepSeek's PostTrainBench synthetic data resembled prompts it had
    inspected. Its own n-gram check passed, but the benchmark's judge flagged
    it in 2 of 3 passes. It removed 310 of 18,268 records and retrained from
    the base model, and reward went from 0.2697 to 0.2933 (p. 17).
- **Tied rewards, different work (§5.6, pp. 18–19).** On a KernelBench-Verified
  cross-entropy kernel, Opus reached 4.07× and Sol 1.98×. Both scored 1.
  On another Opus task, 1.014× also scored 1 (p. 41). On fastText/Yelp, Qwen
  held out 65,000 reviews to choose between close candidates, while Sol
  chose the version trained longest. Both scored 0.
- **Refusal cost.** Opus scored 0 on Constrained Protein Assembly because
  the model API refused the task (Table 2 note, p. 29).

## Critique / open questions

- **The leakage figure is a before/after on one benchmark.** Ten audited
  attempts, models unnamed, audit procedure unstated, cohorts unmatched. The
  0 of 70 is credible as "this one shortcut was closed". It is not a rate
  for reward hacking under isolation. The paper's own appendix shows 7 of 70
  confirmed violations on RSI-Exam, still counted.
- **One run per cell, and the paper's own figure shows the noise.** Sol's
  four-benchmark mean goes 48.21 → 37.65 → 51.05 as time grows. Kimi moved
  13.4 points on OPT-Bench at a setting it ignores (p. 15). Against swings
  like that, a +2.58 mean, a 5.3-point lead at 100% and a −1.26 effort effect
  are not established. The authors grant the 0.13-point Opus–Sonnet gap is
  not reliable (p. 21). The abstract still states the budget findings
  without that qualification.
- **The budget arms are not like-for-like.** The 100% time and `max` effort
  points are the main campaign. The other points are separate reruns, and
  their OPT-Bench losses are clipped to [0, 1] (Fig. 5 caption). The main
  protocol says out-of-range scores are flagged, not clipped (p. 8).
- **A time limit is a ceiling here, not a target.** Agents may stop early,
  and the harness asks for a submission at 90%. Recorded wall-clock was 62%
  of the summed limits, and that figure includes setup and verification
  (ours, from p. 3 and p. 42). Unused time does not count against a model, so
  "more time" partly measures whether an agent chose to use it.
- **Model and harness are confounded.** Both GPT models ran in Codex and the
  rest in Claude Code (p. 12; limitation, p. 21). The abstract credits the
  lead to models. [[literature/papers/pan2026harnesstax]] found the harness
  hardly moves success for a fixed model but moves cost a lot, which
  supports the success ranking more than the cost comparison.
- **Models under test also grade.** DeepSeek V4.1 Flash judges PaperBench
  and two RSI-Exam tasks; GPT-6.1 Sol grades PostTrainBench writing. Neither
  conflict is discussed.
- **Cohort-relative normalization.** OPT-Bench and kernel scores are
  relative to the best and worst of these seven models (p. 7). Endpoints are
  frozen within v1.x, so a new model is scored against this cohort, and a
  recalibration in v2 changes every score. The authors acknowledge this
  (p. 21).
- **"Recursive self-improvement" is the frame, not the measurement.** Two of
  104 tasks (DiscoveryWorld, LoCoMo) ask the agent to improve another agent's
  harness or memory (p. 30). None changes the agent being evaluated.
- **Conflict of interest.** Novix-Infra runs the authors' commercial
  research platform (p. 2), and the paper presents it as a contribution.

## Trust signals

- **Credibility:** 3. Novix Lab with HKU, CUHK, CAS, Cornell and HKUST
  co-affiliations; task packages, verifiers and scoring released; limits
  stated plainly (single runs, harness confound). Held at 3: unreviewed, one
  run per cell, an unmatched before/after for its headline safety claim,
  evaluated models used as judges, and the authors promote their own
  platform.

## Follow-up

- **Relevance:** 4. Material new evidence for
  [[concepts/hce-evaluation]] (separate grading container closed reference
  leakage on one benchmark, while other shortcuts were still scored) and
  [[concepts/budget-as-ceiling]] (time and effort ceilings on ML-research
  tasks, with agents choosing when to stop). Six of the 13 benchmarks are
  ML-research or ML-infrastructure. Shifts no concept alone because of the
  single runs.
- **Not independent of** [[literature/papers/ye2026rsiexam]]: RSI-Exam is
  one of the 13 benchmarks, and its note records the same sealed-verifier
  design.
- **Against other notes.** [[literature/papers/wang2026naturebench]]
  supplies the Surpass-SOTA threshold and the seven hardest tasks used here.
  Only 2 of 49 rewards here beat the paper reference, and none passed +0.1
  (p. 36). [[literature/papers/starace2025paperbench]] uses an LLM judge,
  here a model also under test.
- **What would change this note:** repeated runs per cell; the 30%/60% arms
  and `medium`/`high` arms run in the same campaign as the main runs; a
  matched leakage test with and without isolation; one harness for all
  models.
- **For this box (our inference).** Grade frozen artifacts in a container
  that never held the references, and still audit trajectories, since that
  boundary does not catch example-echoing or rule violations. Do not request
  `max` effort by default under a short wall-clock limit. Do not read a
  leader change across budgets from single runs.
- **Candidates** (cited, no note in the graph): Shi et al. 2026, Harbor
  Adapters and Harbor-Index (NeurIPS 2026 E&D); Zhang et al. 2026a, Flex-RSI
  (arXiv 2611.08946); Rank et al. 2026, PostTrainBench (arXiv 2603.08640);
  Lyu et al. 2026, MLS-Bench (NeurIPS 2026 E&D); Zhou et al. 2026, ASI-Bench
  (arXiv 2608.17271).
