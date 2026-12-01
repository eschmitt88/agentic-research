---
kind: paper
title: "REE: A Scientific Research Entrance Exam for AI Agents"
authors: ["Zeqi Zhou", "Minghao Liu", "Jiarui Liu", "Qingcheng Zeng", "Rui Yang", "Tianyu Liu", "Zetao Yang", "Wenqiang Zu", "Enduo Zhao", "Heng-Jui Chang", "Lun-Hsin Kuo", "Meng-Fu Chen", "Haokai Zhao", "Weijia Zhang", "Jen-Tse Huang", "Stephen Huang", "Eli Cheung", "Zhijing Jin", "Mona Diab", "Weihao Xuan"]
institutions: ["TokenWave AI (Palo Alto)", "The University of Tokyo", "Carnegie Mellon University", "Northwestern University", "Weill Cornell Medicine", "Yale University", "Nanyang Technological University", "Monolith Management", "Stanford University", "California Institute of Technology", "Harvard University", "University of New South Wales", "Johns Hopkins University", "University of Toronto"]
year: 2026
venue: "arXiv 2611.34646 (cs.AI), v1 2026-11-25, preprint (13-page main text, 22 pages with appendices A–I)"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.34646"
code_url: "https://huggingface.co/datasets/Tokenwave-AI/REE"    # problems, dev data, held-out instances, graders, starter and expert solutions; agent trajectories and logs are not stated as released
citations: null
source: "raw/papers/zhou2026ree.pdf"
added: "2026-12-01"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/budget-as-ceiling]]"
  - "[[concepts/hybrid-model-backends]]"
  - "[[concepts/information-firewall]]"
tags: ["benchmark", "iterative-improvement", "science-agents", "expert-reference", "reference-provenance", "held-out-test", "checkpoint-evaluation", "self-chosen-stop", "agent-side-holdout", "single-run", "llm-judge-method-tracing", "harness-model-pairing", "claude-code", "opus-5.5"]
---

# REE: A Scientific Research Entrance Exam for AI Agents

## TL;DR

100 programmatically scored research problems in five areas and 23
domains, each posed as "improve this working starter program in up to
12 hours". The agent works offline in a 4-CPU, 16 GB container with
development data and a checker that scores it on that data. The final
solution, and the versions current at 1, 2, 4 and 8 hours, are scored
once afterwards in a separate container on held-out instances the agent
never sees. Scores are mapped to 0 (starter) – 100 (metric's upper
bound). Each task also has an "expert solution": an established
human-designed method, re-run by the authors on the same held-out
instances within 12 hours and at least the agent's compute. Four agents,
one run per task: Opus 5.5, GLM-5.3 and Grok 4.7 in Claude Code, GPT-6.1
Sol in Codex.

Five results matter for this graph:

1. **The headline numbers are exact and survive the obvious
   deflations.** Win rate over the expert solution 86% (Opus 5.5) and
   81% (GPT-6.1 Sol); mean margin +15.2 [12.0, 18.3] and +13.8
   [10.3, 17.3] (Table 3). On the 60 tasks whose expert solution was
   built for the problem (competition entry or published method), 83%
   and 82%, +12.2 and +12.3 (§5.2). The expert solution scores 0 (at or
   below the starter) on 10 tasks (Fig. 8). Opus wins all 10 because it
   beats the starter everywhere, so on the other 90 it wins 76/90 = 84%
   (our arithmetic). Every area has win rate ≥ 75% for Opus and ≥ 67%
   for GPT (Table 5).
2. **"Comparable conditions" is compute and time parity for running a
   fixed method, not human effort parity.** The expert side is an
   established method run once in REE's box. The agent side is 12 hours
   of iteration against a dev checker, with LLM inference outside the
   compute budget (median 21.6M total tokens per Opus run, Table 6).
   40 of the 100 references were not built for the problem (benchmark
   reference methods, released tools, or a "standard method of the
   field"). This is not RE-Bench's live experts. "Beat the expert
   solution" means beat a re-run established method under a 4-CPU,
   12-hour cap. It does not mean beat a researcher.
3. **The early-win claim holds for Opus only.** Mean margins at
   1/2/4 h: −3.0/+5.4/+8.6 (Opus) and −0.5/+3.4/+8.3 (GPT). At 2 h,
   Opus's lower bound is +0.3 and GPT's is −1.9. Both clear zero at
   4 h, with 87% of the final mean score reached (§5.3.2). These are on
   the subset evaluated at every checkpoint, whose size is not reported.
4. **Self-chosen stops leave time unused that would sometimes have
   paid.** Opus ends 74% of runs with ≥ 2 h left (median 8.3 h). GPT
   ends most in the 12th hour (median 11.7 h). Run length barely tracks
   score (Spearman 0.05 Opus, 0.31 GPT). Of runs still going at 8 h,
   the score rose afterwards in 60% (Opus) and 76% (GPT), by > 5 points
   in 12% and 21% (Fig. 7c). Grok 4.7 averages 2.6 h. In non-interactive
   Claude Code a text-only turn ends the task, and Grok often announces
   its next step without calling a tool (App. C).
5. **The agent's own split decided selection, and one case shows the
   cost.** The final version beat every earlier checkpoint in 81% (Opus)
   and 82% (GPT) of runs. On multiword-expression identification, GPT
   checked on data it had fitted. Dev F1 0.996, against the starter's
   0.278 on the same data. Held-out F1 0.288, below the starter's 0.319.
   Opus kept an unfitted check (dev ≈ 0.81) and reached 0.512 held out
   (§5.3.4). This is one authors' case, not a tabulated rate.

## Claims

- REE extends iterative-improvement evaluation from ML to 23 scientific
  domains with expert-reviewed, open-ended problems.
- It is the only benchmark in its comparison (Table 1/7) with all three
  of: an expert reference under comparable conditions, held-out test
  instances, and evaluation over time.
- Opus 5.5 and GPT-6.1 Sol outperform the expert solutions on most
  problems and in every area. They do so within about two hours, and
  mostly by tailoring (51%) or combining (45%) established methods.
- REE separates current agents (GLM-5.3 +4.2, Grok 4.7 +0.9) and has
  headroom (best mean 39.6 of 100; best single task 81.7).

## Methods

- **Problem selection.** Open-ended (a program scored over many
  instances), automatically evaluable on unseen instances, and with an
  established human solution that runs within the task budget. The
  field's own metric is kept (e.g. for gene trees, the count of
  branchings that differ from a curated tree). Domain experts helped pose and reviewed
  every problem. No count of reviewers, and no inter-reviewer process,
  is reported.
- **Task.** Problem statement, a working starter on a "short, simple
  method", development data and a dev checker. 12 h wall clock, 4 CPUs,
  16 GB, no network beyond the model API. The agent decides when to
  stop. Every saved version is timestamped with tokens spent.
- **Evaluation.** A separate container (4 CPUs, 8 GB), one grader,
  held-out instances that on some tasks come from unseen subjects or
  sites. Failures, timeouts and invalid output get the task's failure
  value. Versions current at 1, 2, 4, 8 h are also scored; the agent
  sees none of these.
- **Scale.** B = 100·(v − v_start)/(v_ub − v_start), clipped to
  [0, 100]. The upper bound is definitional for 89 tasks (e.g. F1 = 1),
  computed for 7 (e.g. inter-annotator ceiling 0.957), and estimated from
  SOTA for 4. One computed bound comes from dev instances (App. H).
- **Expert solution (App. A).** Organized-evaluation entry 24; method
  published for the problem 36; reference method shipped with the
  benchmark/dataset/toolkit 20; released tool with evidence of standing
  9; standard method of the field 11. It is run offline on the held-out
  instances within 12 h, "with at least the compute that the agent's
  code runs on". The paper does not say whether its hyperparameters were
  re-tuned on REE's dev data.
- **Agents.** Highest reasoning effort, maximum context. One run per
  agent per task. Bootstrap CIs resample tasks only (stated as a
  limitation, §6).
- **Method tracing (App. D).** One LLM judge, GPT-6 Astra with web
  search, reads all four runs and the expert solution. It classifies the
  best method of the two leaders per task as tailored / combined /
  transferred / novel, and rates combinations as obvious or not. No
  human check or agreement is reported. The judge is the same vendor as
  one contestant.

## Results

- **Main table (Table 3).**

  | Agent (harness) | B̄ [95% CI] | M̄ [95% CI] | W % | W5 % |
  |---|---|---|---|---|
  | Opus 5.5 (Claude Code) | 39.6 [36.0, 43.2] | +15.2 [12.0, 18.3] | 86 | 72 |
  | GPT-6.1 Sol (Codex) | 38.2 [34.2, 42.3] | +13.8 [10.3, 17.3] | 81 | 69 |
  | GLM-5.3 (Claude Code) | 28.6 [25.0, 32.3] | +4.2 [0.8, 7.5] | 67 | 56 |
  | Grok 4.7 (Claude Code) | 25.3 [21.9, 28.6] | +0.9 [−3.1, 4.7] | 61 | 44 |
  | Expert solution | 24.4 [20.7, 28.4] | – | – | – |

  Medians (Fig. 8): expert 22.9 (quartiles 6, 37; 10 tasks at 0), Opus
  40.0 (0 at 0), GPT 34.8 (2 at 0), GLM 25.1 and Grok 23.2 (8 at 0 each).
- **By area (Table 5, margin and win %).** Opus: Earth +20.1 (100),
  Physical +18.2 (96), Life +15.6 (79), Language +12.2 (83), Math &
  Computing +11.8 (75). GPT: +15.4 (92), +16.0 (88), +15.6 (84),
  +12.1 (67), +10.4 (80). Weakest by problem type is combinatorial
  optimization (Opus 64%, GPT 71%; GLM 21%, Grok 14%) and ranking &
  embedding (67% each). These are where mature expert methods exist,
  e.g. the confluence prover portfolio, which both leaders lost to.
- **Reference-provenance split (our arithmetic from §5.2).** On the 40
  tasks whose reference was not built for the problem, Opus wins ≈ 36/40
  at ≈ +19.7 and GPT ≈ 32/40 at ≈ +16.1. On the 60 built for the
  problem, the paper reports +12.2 and +12.3. The margin is larger
  against generic references, but the built-for-problem subset still
  clears zero.
- **Over time (Fig. 4b, §5.3.2).** As in TL;DR 3. GLM is at +0.5 by 4 h.
  Final margins on the checkpoint subset are +14.0 and +13.5, against
  +15.2 and +13.8 on all tasks, so the subset differs. Its n is not given.
- **Run use (§5.3.2, Fig. 7).** Mean run length 7.3 / 8.6 / 7.9 h (Opus
  / GPT / GLM); 30 / 30 / 26% end within 6 h. Grok's mean is 2.6 h, and
  91% of its runs end within 6 h. Versions saved, median 7 (Opus) and
  27 (GPT). An earlier checkpoint beat the final by > 5 points in 6%
  (Opus) and 3% (GPT) of runs.
- **Tokens (Table 6).** Median output 148k (Opus), 768k (GPT), 268k
  (GLM), 101k (Grok). Total 21.6M / 106.2M / 85.9M / 15.0M. Score vs
  output-token Spearman 0.20–0.31. Similar scores at about a fivefold
  token gap. Each model is counted by its own tokenizer.
- **Methods (§5.3.3, judge-rated).** Tailored standard method 51%,
  combination 45% (96% of them "non-obvious"), one cross-field transfer
  (Opus's matched filter for a hidden Schwefel shift), 3 unclassified,
  none rated novel. Data-driven observations made hours in carried some
  of the largest gains. GPT's inferred increment lattice at 5.4 h took
  the structural-breaks run from 35.8 to 54.6. Opus's per-recording
  normalization in seizure detection took dev 0.14 to 0.53.
- **Validation cases (§5.3.4).**
  - GPT on structural breaks set aside instances and scored them once
    after freezing: 0.83 and 0.80 against a dev estimate of 0.81, final
    56.0, the best run on the task.
  - On confluence proofs, both leaders saturated the dev set (8 of 9
    systems certified). Opus then generated about 800 instances of its
    own and certified 62/100 held out (57.3). GPT certified 38 and timed
    out on 4 (25.8). Both were below the expert portfolio.
  - Multiword expressions: as in TL;DR 5.

## Critique / open questions

- **Against the digest entry: at.** Every number in the Summary traces
  to Table 3 and §5.3. The per-area spread the Why asked for holds
  (≥ 67% win in every area for both leaders). The two qualifications:
  - "Both within the first two hours on average": true of the point
    estimates. GPT's 2-hour interval includes zero (lower bound −1.9).
  - "Expert solution under comparable conditions": parity is of
    compute, time and test instances for running a fixed method. No
    human iterates on the expert side, 40% of references are generic,
    and the agent's LLM inference is outside the compute cap.
- **The Why's firewall question, answered.** Agents see dev data and a
  dev checker only. Held-out instances live in a separate container and
  return no score during the run. The checkpoint scores are computed
  post hoc. This is the [[concepts/hce-evaluation]] split built into
  the benchmark, as in [[literature/papers/mang2026frontiercs]] and
  [[literature/papers/zhong2026automating]]. Two gaps remain:
  - "Offline" blocks retrieval, not recall. Many tasks come from public
    competitions and datasets, and no recall or contamination probe is
    run. Opus "adds its own lexical knowledge" on the MWE task.
  - The held-out instances are now public on Hugging Face, so later
    models can train on them. The time clause of
    [[concepts/information-firewall]] applies to anyone citing REE
    numbers for models released after 2026-11-25.
- **Why REE wins and NatureBench mostly does not.**
  [[literature/papers/wang2026naturebench]]'s best agent beat the
  *quoted* published SOTA on 17.8% of tasks. REE's leaders beat a
  *re-run* reference on 81–86%. The re-run is the fairer comparison,
  as the paper argues. It also puts the reference under REE's 4-CPU,
  no-GPU, 12-hour cap, which a method designed for more compute may not
  fit, while the agent tailors to the cap. The expert median of 22.9
  and its 10 zero-score tasks suggest the cap bites. How many references
  were cut down to fit is not reported.
- **One run per cell.** The CIs cover task spread, not run-to-run
  variance. Opus vs GPT (39.6 vs 38.2, overlapping CIs) is not a
  ranking. [[literature/papers/qin2026autoresearch]] saw repeats of one
  agent differ by about 7 points on a similar scale.
- **Model × harness, not model.** Three agents share Claude Code. Grok's
  numbers are a harness artifact by the paper's own account (App. C). The
  GPT-vs-Opus comparison crosses harnesses.
- **The method-tracing results are one unvalidated LLM judge.** The
  judge is from the same vendor as a contestant. "96% non-obvious" and
  "44% beyond tailoring" need a human sample before anyone cites them.
- **Upper bound is room on a scale, not headroom.** For 89 tasks it is
  the metric's definitional best, which the paper concedes may be
  unreachable. "Less than halfway" does not measure remaining
  attainable progress.
- **Selection rate is measured only at checkpoints.** "Final ≥ every
  checkpoint" compares five points, not every saved version (App. H).
  The dev-to-held-out gap per run is in the logs and not reported. The
  2026-10-27 FrontierCS section of [[concepts/hce-evaluation]] asks for
  exactly this.

## Trust signals

- **Credibility:** 3.
  - For:
    - The full benchmark is released: problems, dev and held-out data,
      graders, starter and expert solutions.
    - A structural split (separate container, no held-out feedback).
    - Exact per-agent CIs and medians, with per-area, per-type and
      per-modality breakdowns (Table 5).
    - Limitations stated plainly (single run, harness, upper bound, LLM
      judge).
    - Co-authors from CMU, Stanford, Toronto and others.
  - Against:
    - Not peer reviewed. Led by a small company (TokenWave AI).
    - One run per agent per task.
    - Agent trajectories and logs not stated as released, so the case
      studies cannot be checked.
    - Method claims rest on one same-vendor LLM judge.
    - The checkpoint subset's n is unreported.
    - No contamination probe.
  - Not 4: single runs and no released trajectories. Not 2: the
    artifacts are released and the reporting is careful.

## Follow-up

- **Relevance:** 4.
  - It is the broadest iterative-improvement benchmark in the graph
    (23 domains, beyond ML). It runs the hub's own model in the hub's
    own harness at 12-hour horizons.
  - It is material new evidence for three concepts:
    - [[concepts/hce-evaluation]]: how a human reference is obtained
      decides what "beats the expert" means, and what the agent's own
      split does to selection.
    - [[concepts/budget-as-ceiling]]: measured self-chosen stops
      against a ceiling.
    - [[concepts/hybrid-model-backends]]: the harness's turn-end rule
      is part of the backend, and the leaders tied at a fivefold token
      gap.
  - Not 5: benchmark results with no architectural intervention, one
    run per cell.
- **Checks a future reader can run cheaply.**
  - From the HF release, list each task's reference kind and expert
    score. Count references at 0 by kind, to see whether the generic
    ones drive the clipped floor.
  - If trajectories appear, tabulate the dev-to-held-out gap per run.
    Check whether runs that fitted and checked on the same data (as in
    the MWE case) are common.
  - Score a handful of tasks with a held-out recall probe (ask the
    model, offline, for the dataset's test labels or best method) before
    citing REE for post-release models.
- **Candidates** (cited, not yet in the graph):
  - Wijk et al. 2025, RE-Bench (ICML). Live experts under the same VMs.
    It is the human-effort-parity design REE contrasts itself with.
  - RSI-Exam Team 2026 (github.com/aiming-lab/RSI-Exam). 88 tasks,
    12 h, start-to-bound scale. The closest design to REE.
  - Li et al. 2026, Long-Horizon-Terminal-Bench 2.0 (arXiv 2610.14146).
    Its verifier runs every 30 min.
  - Imajuku et al. 2025, ALE-Bench (NeurIPS D&B), and Zhang et al.
    2025, MLRC-Bench (NeurIPS D&B).
  - Meng et al. 2026, RSIBench-Data (arXiv 2607.25886).
