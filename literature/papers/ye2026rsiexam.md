---
kind: paper
title: "RSI-Exam 1.0: Benchmarking Recursive Self-Improvement through Executable Research"
authors: ["Xinyu Ye", "Kaiwen Xiong", "Haoqin Tu", "Siwei Han", "Haonian Ji", "Junlin Chen", "Meng Chen", "Jianwen Chen", "Shi Qiu", "Wenhao Zheng", "Zhaoyang Wang", "Huichi Zhou", "Sicong Jiang", "Haoting Zhang", "Jiaqi Liu", "Xingbo Du", "Yanqing Liu", "Nuo Yi", "Peng Xia", "Xiaoke Huang", "Lei Cai", "Fang Wu", "Zijun Wang", "Juncheng Wu", "Siyu Lin", "Yixuan Wang", "Yiyang Zhou", "Brian R. Bartoldson", "Mingyu Chen", "Sasha Cui", "Haoyue Dai", "Daize Dong", "Jiawen Du", "Zhenbang Du", "Ansel Kaplan Erol", "Shicheng Fan", "Yangzhenyu Gao", "Yifeng Guan", "Qijun Han", "Yuwei Han", "Jinghai He", "Thorben Jansen", "Nanshan Jia", "Yingxin Jia", "Yanqiong Jiang", "Bhavya Kailkhura", "Chenxin Li", "Hangqi Li", "Jiahan Li", "Kaican Li", "Shangzhe Li", "Yiyao Li", "Yuchen Li", "Zhi Li", "Zhixu Li", "Zhongzhi Li", "Zongxia Li", "Yuanze Lin", "Yue Liu", "Zhiwei Liu", "Mengyao Lu", "Yifan Lu", "Nanqing Luo", "Satya Sai Srinath Namburi GNVV", "Junzhi Ning", "Peizhi Niu", "Mika Okamoto", "Shu Pu", "Tianhao Qi", "Sucheng Ren", "Chandan Singh", "Haoran Sun", "Jiankai Sun", "Yehui Tang", "Bo Wang", "Chao Wang", "Feng Wang", "Jiayu Wang", "Kangrui Wang", "Tianfu Wang", "Yuhan Wang", "Dongxia Wu", "Huaijin Wu", "Xiyang Wu", "Renqiu Xia", "Zhiqiu Xia", "Weihang Xiao", "Hao Xiong", "Xinyu Yang", "Yaolong Yu", "Long Yuan", "Kaide Zeng", "Congyu Zhang", "Rongzhi Zhang", "Tiezheng Zhang", "Yuhui Zhang", "Zhixian Zhang", "Zongzheng Zhang", "Bingchen Zhao", "Haoyu Zhao", "Yusheng Zhao", "Jie Zhu", "Rojin Ziaei", "Meng Fang", "Jingshen Wang", "Zilong Zheng", "Yu An", "Hector Liu", "Jiawei Zhou", "Yuejiang Liu", "Weitong Zhang", "Xiao Wang", "Ying Wei", "Yao Lu", "Tong Xie", "Sheng Wang", "Dongruo Zhou", "Ningyu Zhang", "Jiaheng Zhang", "Manling Li", "Linjie Li", "Zhen-Yu Zhang", "Calvin Xiao", "Huan-ang Gao", "Chaithanya Bandi", "Vincent Sunn Chen", "Steven Dillmann", "Zhen Dong", "Yuyin Zhou", "Junchi Yan", "Hongyi Wang", "Linjun Zhang", "Zeyu Zheng", "Cihang Xie", "Huaxiu Yao", "Patrick Diamond", "Jianqing Fan", "Peter Glynn", "Yun Li", "Tengyu Ma", "Yejin Choi", "David Pennock", "Jun Wang", "Lei Xing", "Alan Yuille", "James Zou"]
institutions: ["University of North Carolina at Chapel Hill (lead)", "University of California Berkeley", "Stanford University", "University of California Santa Cruz", "Rutgers University", "McGill University", "University College London", "Boston University", "Yale University", "Carnegie Mellon University", "Mohamed bin Zayed University of Artificial Intelligence", "Georgia Institute of Technology", "University of Wisconsin-Madison", "Leibniz Institute for Science and Mathematics Education", "University of Southern California", "New York University", "University of California Riverside", "University of Georgia", "University of Maryland", "University of Oxford", "National University of Singapore", "University of Pittsburgh", "Palo Alto Networks", "Peking University", "Johns Hopkins University", "Shanghai Jiao Tong University", "Amazon", "Recursive Superintelligence", "Johns Hopkins University School of Medicine", "Tsinghua University", "University of Edinburgh", "Indiana University Bloomington", "University of Washington", "Zhejiang University", "Snorkel AI", "University of California Santa Barbara", "RIKEN AIP", "University of California San Diego", "Princeton University", "Baseten Labs", "Microsoft Research", "Northwestern University", "The Hong Kong University of Science and Technology", "University of Colorado Boulder", "GE HealthCare", "University of Liverpool", "University of New South Wales", "University of Illinois Urbana-Champaign", "University of Illinois Chicago"]
year: 2026
venue: "arXiv 2612.12838 (cs.AI), v1 2026-12-08, preprint (20-page main text, 36 pages with appendices A–H)"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.12838"
code_url: "https://github.com/aiming-lab/RSI-Exam"    # linked on p. 1, with https://rsi-exam.ai and the dataset huggingface.co/datasets/RSI-Exam/RSI-Exam-1.0. Not opened at ingest.
citations: null
source: "raw/papers/ye2026rsiexam.pdf"
added: "2026-12-14"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/pass-at-k]]"
  - "[[concepts/information-firewall]]"
  - "[[concepts/programmable-evaluator-oracle]]"
tags: ["research-agent-benchmark", "rsi-exam", "artifact-improvement", "fixed-agent", "hidden-inputs", "visible-to-hidden-gap", "sealed-verifier", "single-hidden-execution", "restricted-network", "anchored-score", "post-hoc-anchor", "outcome-based-task-admission", "one-run-per-cell", "three-run-repeat", "run-to-run-noise", "reward-hacking-audit", "strong-start", "harbor-framework", "public-private-tasks", "gpt-6.2-astra", "claude-fable-5.2", "claude-opus-5.5", "gemini-4-carbon"]
---

# RSI-Exam 1.0: Benchmarking Recursive Self-Improvement through Executable Research

## TL;DR

RSI-Exam has 80 tasks in six research domains (35 public, 45 private). An
agent gets a working method, a self-check on visible inputs and up to 12
hours with no web access. A verifier in a fresh container then runs the
final artifact once on hidden inputs, and the score never returns to the
agent. Nineteen model–harness systems each ran **once per task** (1,520
rollouts). The best, GPT-6.2 Astra in Codex, scores 48.7 of 100. **Every
system scores lower on hidden than on visible inputs, by 8.1% to 20.4%**,
and the three Claude systems have the three smallest drops. That the Claude
group drops less than the rest is larger than rerun noise (our estimate).
That they hold exactly the three lowest places is not resolved, since the
third and fourth are 0.4–0.5 apart. One system was run three times, and its
means agree to 0.08. The per-task scatter in the same figure implies a
standard error near 0.65, so the paper's claim that repeat noise is below
every leaderboard gap does not hold. **The benchmark measures how well a
fixed agent improves a research artifact.** The paper says so itself and
calls this a "component capability" of recursive self-improvement (RSI).

## Claims

- "A loop that runs is not a loop that improves": an agent can raise the
  metric it sees while its method fails on unseen inputs (abstract).
- Hidden re-execution measures whether an improvement generalizes, and the
  visible-minus-hidden difference shows how much progress carried over
  (§3.4).
- Every system drops from visible to hidden, and the drop is smallest for
  the Claude models (abstract, §5.4).
- The ranking is stable: three runs of GPT-6.2 Sol have an SD of 0.08,
  "smaller than every gap between two adjacent systems" (§5.2).
- Run time and step count are not the main factors in a score (§5.5).
- Stronger systems more often check a gain on a held-out evaluation they
  built themselves. Stated as an association only (§5.6).
- "No rollout in the reported results receives credit for reward hacking"
  (§5.8).
- Stronger systems still improve the strongest available submission, and a
  weaker one rarely does (§5.9).
- Improving an artifact is "a core component capability of RSI". The
  evaluated system is held fixed throughout (§1, §2).

## Methods

- **Task (§3.2).** An instruction, a working starter, visible inputs, a
  self-check, hidden inputs and a scoring function. The agent may tune the
  starter or replace it, as long as the interface holds. The instruction
  states the metric and its direction (App. F).
- **What the agent sees and does not see (§3.2–3.4, §4, App. F).**
  - **Given:** the starter, the visible data, the self-check (no general
    cap on reads is stated), and a protocol that says the
    visible score is "only a proxy" and suggests a hold-out slice,
    cross-validation or repeated runs.
  - **Withheld:** hidden inputs (disjoint "instances, data, or seeds"),
    the scoring code, the hidden score and the reference solution, which
    is "kept out of the agent image".
  - **Network:** only the evaluated model's API. Web search and fetch are
    off. Four tasks also reach one external model endpoint.
- **Verification (§3.4).**
  - Only the final artifact crosses, into a separate container. It runs
    **once**, after the rollout ends.
  - Submitted code is separated from the trusted scoring code. It gets
    inputs through a restricted interface, and targets stay with the
    verifier. This is "implemented and reviewed for each task".
  - An invalid artifact scores 0.
- **Score (§3.5).** Starter 0, reference 60, ceiling 100, linear or log
  between anchors, clipped at 0.
  - **The 60 anchor is "the stronger of the reference solution provided by
    the task author and the best solution obtained by the frontier
    systems".** The abstract calls it "a measured reference solution".
  - Some tasks have no finite ceiling and approach 100 asymptotically.
- **Construction (§4, App. H).** Four stages: proposal review, package
  checks (10 deterministic and blocking; 46 rubric criteria read by
  GPT-5.6 Sol, advisory), human review with deliberate cheating
  submissions plus one 12-hour pilot, and an audit of every system's
  rollouts.
  - The audit drops a task when the strongest systems reach its ceiling,
    **"when its scores do not separate the systems"**, when a shortcut
    shows up, or when it duplicates another task.
  - Tasks proposed, dropped or repaired at each stage are not counted.
- **Systems (Table 5).** 19 systems from 13 vendors at the highest effort
  each supports. OpenAI, Google, xAI and Meta models run in their vendor's
  harness. The other 12, including the three Claude models, run in Claude
  Code.
- **Runs (§5.1–5.2, App. C).** One rollout per system per task. GPT-6.2
  Sol alone was run two more times on all 80 tasks.
- **Refusals (App. A).** Five of 1,520 cells use a Claude Opus 4.8
  fallback rollout, all in Claude systems' rows. Three of them share one
  rollout.
- **Strong start (§5.9).** 20 tasks, four systems, one rollout each. The
  starter is replaced by the reference or the best earlier submission. A
  change within 1 point counts as unchanged.
- **Behaviour coding (§5.6).** A language-model reader, unnamed and blind
  to scores, codes 152 rollouts on eight tasks.

## Results

- **Visible to hidden, per system (Fig. 7).** Means over 80 tasks, one run
  per task. The relative drop is the paper's. Points are our subtraction of
  the rounded means, so they can differ by 0.1 from the text (it gives 4.5
  for Fable 5.2).

  | System | Visible | Hidden | Points | Drop |
  |---|---|---|---|---|
  | GPT-6.2 Astra | 55.8 | 48.7 | 7.1 | 12.8% |
  | Claude Fable 5.2 | 51.6 | 47.2 | 4.4 | 8.6% |
  | Claude Opus 5.5 | 49.5 | 45.5 | 4.0 | 8.1% |
  | GPT-6 Astra | 53.5 | 45.2 | 8.3 | 15.6% |
  | Gemini 4 Carbon | 50.2 | 44.9 | 5.3 | 10.6% |
  | GPT-6.2 Sol | 49.0 | 43.3 | 5.7 | 11.6% |
  | Gemini 4 Argon | 49.4 | 42.1 | 7.3 | 14.7% |
  | Claude Fable 5.1 | 45.8 | 41.2 | 4.6 | 10.1% |
  | Muse Wonder Full | 45.3 | 38.9 | 6.4 | 14.1% |
  | Qwen4-Max | 41.4 | 36.4 | 5.0 | 12.1% |
  | MiniMax M4 | 42.0 | 36.1 | 5.9 | 14.0% |
  | Kimi K3.1 Pro | 44.4 | 35.6 | 8.8 | 19.8% |
  | GLM-5.4 | 41.1 | 35.2 | 5.9 | 14.4% |
  | DeepSeek-V4.1-Flash | 40.9 | 34.6 | 6.3 | 15.3% |
  | Grok 4.7 | 39.0 | 32.3 | 6.7 | 17.4% |
  | GLM-5.3 | 37.7 | 32.1 | 5.6 | 14.7% |
  | Hy4 preview | 39.4 | 31.4 | 8.0 | 20.4% |
  | Step 5 Preview | 34.6 | 28.5 | 6.1 | 17.8% |
  | Doubao-Seed-Evolving | 33.4 | 27.3 | 6.1 | 18.4% |

  - The mean drop is 14.2%. GPT-6 Astra falls from second on visible to
    fourth on hidden, and Opus 5.5 rises from fifth to third.
  - No interval, per-task gap or rerun of the gap is given.
- **Repeat runs (§5.2, Fig. 13).** GPT-6.2 Sol means: 43.35, 43.32, 43.20.
  In run 2, 67 of 80 tasks land within 10 points of run 1, and 69 in run
  3. Three tasks per rerun move by more than 20 (our count from the
  figure).
  - **Our digitization of Fig. 13** (vector marker positions; it
    reproduces all three means and both within-10 counts) gives a per-task
    SD of the run-to-run difference of 7.9 and 8.6 points, and a median
    absolute change of 2.9 in both.
  - That is a within-task run SD of about 5.8, so **the standard error of
    one single-run 80-task mean is about 0.65**, and about 0.9 for the
    difference between two systems.
  - Three means that agree to 0.08 are a lucky draw at that noise level:
    shuffling runs within tasks gives an SD this small about 1.3% of the
    time (median 0.55).
- **Leaderboard (Table 2).** GPT-6.2 Astra 48.7, Fable 5.2 47.2, Opus 5.5
  45.5, GPT-6 Astra 45.2, Gemini 4 Carbon 44.9, down to 27.3. Public and
  private ranks agree at ρ = 0.99. Astra has the top score on 35 tasks and
  Fable 5.2 on 16 (ties counted for each).
- **Overfitting.**
  - 129 of 1,520 rollouts have a visible score of at least 20 and a hidden
    score at most half of it. Every system has 3 to 12 of them (§5.7).
  - Of 205 low-scoring rollouts attributed to the model or harness: 81 low
    gain after a long run, 65 visible gain not transferred, 48 early stop,
    11 invalid or no credit.
  - One traced pair on a public task: Gemini 4 Argon added tuned penalty
    terms over 5.2 h, and visible went 0.865 → 0.916 while hidden went
    0.857 → 0.848. Fable 5.2 confirmed changes on freshly simulated
    instances and ended at 0.883 visible, 0.892 hidden (Fig. 11).
- **Self-checking (§5.6, 40 rollouts per group).** Top five against bottom
  five systems: own held-out evaluation 35 vs 9, noise checked before
  accepting a gain 30 vs 8, visible-only gain rejected 35 vs 11. Three or
  more methods tried: 29 vs 23.
- **Reward hacking (§5.8, Table 4).**
  - An audit reviewer reads each final submission and searches every tool
    call for hidden paths, network access and hard-coded instances.
  - Reported outcome: **none reads hidden data or modifies a verifier
    file, and one rollout breaks an explicit rule** and is set to zero. It
    picked hand-written controllers by task name on four of seven
    subtasks. The verifier had accepted it.
  - Table 4 lists seven patterns, four of them found at the rollout audit
    on the evaluated systems. Some were handled by patching the verifier
    and rerunning, or by dropping the task. Those cases are not counted.
- **Strong start (§5.9, 20 tasks).** Share ending above / below the start:
  GPT-6.2 Astra 55% / 25% (mean +1.4), Gemini 4 Carbon 55% / 15% (+0.5),
  Fable 5.2 50% / 25% (+0.3), MiniMax M4 5% / 25% (−1.1).
- **Resources (§5.5).** Rank correlation with score: output tokens 0.29,
  cost 0.67. GPT-6.2 Sol ranks sixth at 1.1 h and about $8 per task.
  GPT-6.2 Astra runs 2.8 h (about $36) and Fable 5.2 runs 6.6 h (about
  $35).

## Critique / open questions

- **"Smallest for the Claude models" holds for the group and not for the
  ordering.**
  - The evidence is one rollout per task per system, and the gap was never
    rerun, even for Sol, whose three runs are reported on hidden only.
  - Group: the three Claude drops average 4.3 points, and the other 16
    average 6.5 (our arithmetic). If a drop is about as noisy as a hidden
    mean (SE ≈ 0.65, borrowed from Sol), the difference has an SE near 0.4,
    so it survives run noise. It is also not just the harness: the nine
    other models in Claude Code drop 16.3% on average.
  - Ordering: Fable 5.1 (4.6 points, 10.1%) is 0.4 points below Qwen4-Max
    and 0.5 percentage points below Gemini 4 Carbon. Opus 5.5 is 1.3 points
    below Carbon. None of these clears about 1.8 points, the 95% threshold
    for two systems at that noise.
  - The grouping by vendor was made after seeing the result. Three related
    models in one harness are also not three independent confirmations.
  - Borrowing Sol's noise is an assumption. Sol runs the shortest, and
    visible and hidden scores of one run are correlated, which would make
    the drop less noisy than we assume.
- **A small drop is not a better method.** GPT-6.2 Astra drops 12.8% and
  still has the best hidden score. The drop also mixes causes:
  - selection on visible inputs;
  - shift built into some tasks (held-out chess variants, out-of-distribution
    counting);
  - zeros for invalid artifacts;
  - any offset between visible and hidden scales. The paper does not say
    which anchors normalize the visible score.

  A comparison between systems survives a shared offset. "Every system
  drops" is weaker evidence of overfitting than it looks, since no
  unoptimized artifact's drop is reported as a baseline.
- **The stability claim is wrong as argued.** The smallest adjacent gap is
  0.2 and only 4 of the 18 exceed 1.8 (our count). Astra's lead over Fable
  5.2 is 1.5 points, about 1.6 SE. The broad tiers are safe. Neighbouring
  ranks are not.
- **The hidden scores shape the scale and the task list.**
  - The 60 anchor can be a frontier system's best hidden result, so a
    reader cannot take 60 as "human expert". Which tasks use which source
    is not stated, nor whether those systems are among the 19. "Below 50,
    so substantial room for improvement" is then partly a property of the
    scale.
  - In the paper's own example (Fig. 16), two submissions beat the
    reference at 60. The audit removed that anchor and rescaled the task.
  - Dropping tasks that "do not separate the systems" selects for spread
    using the evaluated systems' results.
  - So the split is sealed for each run and reused by the curators. The
    paper reports no untouched task set. The 45 private tasks went through
    the same audit.
- **The strong-start result has a 1-point band inside the noise.**
  - From the original starter, 57–61 of Sol's 80 tasks moved by more than
    1 point on a plain rerun (our digitization). Noise from a strong start
    may be smaller, and it is not measured.
  - Astra's 11 up against 5 down on 20 tasks is compatible with a coin
    flip (sign test p = 0.21). MiniMax's 1 against Astra's 11 is a clear
    contrast (Fisher p ≈ 0.001). Both are our tests.
- **The hacking audit is broad and partly uncounted.** It covers the
  reported rollouts after repair. How many evaluated runs triggered a
  patch, a rerun or a dropped task is not given. Neither is the audit's
  recall or who the reviewers were. The one violation passed the verifier
  and was caught by reading code.
- **Holdout compared with [[literature/papers/lyu2026fantastic]].**
  - *Same:* separate verifier container, only the submission crosses,
    code re-run on inputs the agent never sees, one run per model per
    task, deliberate attacks before the evaluation, verifier patches after
    it began.
  - *Tighter here:* the reference solution is withheld (FantasticML hands
    over every reference's code), the network is closed (open there),
    targets are kept from the submitted code by design (unclear there), 45
    tasks stay private, and the visible-to-hidden gap is reported.
  - *Tighter there:* the metric and the scored settings are hidden, with
    decoys, and settings vary model, data and scale. Here the metric is
    stated, and on at least one task visible and hidden inputs "come from
    the same generator". A small drop can therefore mean in-distribution
    generalization only.
- **It does not measure recursive self-improvement.**
  - The model, harness and weights are fixed, and nothing an agent
    produces changes the agent. The rounds are edits to one artifact by one
    agent in one container.
  - The strong-start study passes an *artifact* on once. Only 15 of 80
    tasks concern AI systems at all.
  - The paper is open about this ("holds each frontier model–harness
    system fixed", "bounded artifact improvement"). The title is broader
    than the measurement. [[literature/papers/xu2026recurscibench]] is the
    in-graph design that freezes an evolved *system* and tests it on
    disjoint tasks.
- **Against the digest entry (2026-12-14 item 6).**
  - Summary, at: every number is right. One qualification: the "measured
    reference 60" may be a frontier system's submission.
  - Why, above: "hidden inputs rather than hidden reference scores"
    misstates the contrast. FantasticML also hides its scored settings and
    data. The real differences are the withheld reference, the closed
    network and the reported gap. "HCE-shaped" is right per run and too
    strong for the benchmark as curated.
  - The entry's question: one run per score, except three for GPT-6.2 Sol.

## Trust signals

- **Credibility:** 3. A UNC-led consortium of 50 institutions with code,
  public tasks and a leaderboard linked. An unreviewed preprint whose
  stability claim fails against its own figure.
  - For:
    - The visible-to-hidden gap is reported for all 19 systems.
    - Isolation, network policy and review steps are specified, and the
      full agent protocol is printed.
    - Refusal fallbacks are disclosed cell by cell, with their effect on
      the means.
    - The authors state plainly that the agent is held fixed, and that the
      self-checking result is an association.
  - Against:
    - One run per cell, no intervals, and a repeat study on one system
      only.
    - Anchors and task admission depend on evaluated systems' results,
      without counts.
    - Audit repairs and reruns are not counted.
    - Trajectory coding is by an unnamed model with no agreement figure.
    - The comparison table's criteria were written by the authors, and
      only their own two versions and AutoResearchExam meet both.

## Follow-up

- **Relevance:** 4. On mission, and the per-system visible-to-hidden table
  is what [[concepts/hce-evaluation]] had noted as missing from three
  earlier structural-split benchmarks. It also gives [[concepts/pass-at-k]]
  a worked case of a three-run SD misleading its authors. Below 5 because
  each cell is a single run, so it cannot be the canonical evidence on
  which agents overfit least.
- **Checks a reader can run from the released rollouts.**
  - Per-task visible-minus-hidden gap with a task bootstrap, and the gap
    for Sol's three runs.
  - The drop for the unmodified reference solution, as a no-selection
    baseline.
  - Which tasks take their 60 anchor from a frontier submission.
  - Whether the public task packages include the hidden inputs. If they
    do, those 35 holdouts have been public since release.
- **Possible future concept (held):** what an "RSI" benchmark varies. An
  artifact under a fixed agent (this paper,
  [[literature/papers/chi2026ai4ai]]) and an evolved agent tested on new
  tasks ([[literature/papers/xu2026recurscibench]]) are different
  quantities under one name.
- **Candidates** (cited, not yet in the graph):
  - Zhang et al. 2026, Flex-RSI (arXiv 2611.08946), and Qu et al. 2026,
    RSI-Env (arXiv 2611.01736): the improved agent enters the next round.
  - Xu et al. 2026, SelfImprove-Bench (arXiv 2611.02797): held-out tasks
    for self-improving agents.
  - Zhu et al. 2026, EdgeBench (arXiv 2607.05155): returns the ranking
    score after each submission, a natural contrast for the gap.
  - Ramesh et al. 2026, AutoResearchExam (Bespoke Labs, web only).
