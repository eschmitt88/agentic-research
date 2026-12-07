---
kind: paper
title: "Fantastic ML Discoveries and Where to Find Them: Expert-Verified Evaluation of Agents at the Frontier of ML Research"
authors: ["Bohan Lyu", "Hengyu Fu", "Zhifei Li", "Siqiao Huang", "Jiaru Zhang", "Fang Wu", "Wenduo Cheng", "Wenkun He", "Zichen Wang", "Ji Xie", "Shuaike Shen", "Bingda Tang", "Qixin Xu", "Haozhe Jiang", "Zixuan Wang", "Xingyu Dang", "Jingxu Xie", "Zhining Zhang", "Yucheng Yang", "Haixu Wu", "Kazusato Oko", "Gan Luo", "Ruogu Chen", "Ming Liu", "Jayden Teoh", "Kunjun Li", "Zirui Wang", "Zeyun Deng", "Benhao Huang", "Sumanth Varambally", "Salva Rühling Cachay", "Kun Wang", "Hantao Lou", "Yihan Geng", "Hermann Kumbong", "Yichuan Wang", "Wenhao Chai", "Xingyang Li", "Runhan Huang", "Xiangcheng Zhang", "Yanay Rosen", "Xinyue Ai", "Zeyuan Hu", "Evan Trop", "Fan Nie", "Haotian Ye", "Yiran Zhang", "Rushi Qiang", "Yunjia He", "Xinghan Li", "Yuetai Li", "Xinyang Han", "Chengshuai Shi", "Yadi Cao", "Ruqi Zhang", "Ziran Wang", "Chao Beyond Zhou", "Rose Yu", "Serina Chang", "Max Simchowitz", "Louis-Philippe Morency", "Jian Ma", "Yilun Du", "Kannan Ramchandran", "Trevor Darrell", "Pieter Abbeel", "Jason D. Lee", "Jose Blanchet", "Jure Leskovec", "Ravi Netravali", "Tri Dao", "Danqi Chen", "Jiantao Jiao", "Ion Stoica", "Dawn Song"]
institutions: ["UC Berkeley (lead; corresponding authors)", "NVIDIA", "Princeton University", "Carnegie Mellon University", "Stanford University", "MIT", "Purdue University", "University of Alberta", "UC San Diego", "University of Pennsylvania", "Georgia Institute of Technology", "Harvard University", "Kulta AI", "University of Washington", "University of Central Florida", "Meta"]
year: 2026
venue: "arXiv 2612.03329 (cs.LG), v1 2026-12-02 (15-page main text, 107 pages with appendices A–H)"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.03329"
code_url: "https://github.com/imbernoulli/fantastic-ml"    # named on p. 1, with the site https://fantastic-ml.com. Not checked for contents; the verifier's scored data is by design not in the agent's workspace.
citations: null
source: "raw/papers/lyu2026fantastic.pdf"
added: "2026-12-07"
relevance: 4
credibility: 4
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/information-firewall]]"
  - "[[concepts/pass-at-k]]"
  - "[[concepts/programmable-evaluator-oracle]]"
tags: ["ml-research-benchmark", "fantasticml", "mls-bench-successor", "expert-verified-tasks", "reproduced-references", "hidden-scored-settings", "decoy-settings", "isolated-verifier", "reward-hacking-catalog", "red-teaming", "post-observation-evaluator-patching", "log-gap-scoring-rule", "units-of-progress", "best-of-models-headline", "one-run-per-model", "setting-averaged-score", "behaviour-annotation", "llm-labelled-traces", "fanml-alchemy", "performance-prediction", "harbor-framework", "claude-fable-5.2", "claude-opus-5.5", "gpt-6.2-astra", "gemini-4-carbon"]
---

# Fantastic ML Discoveries and Where to Find Them: Expert-Verified Evaluation of Agents at the Frontier of ML Research

## TL;DR

FantasticML has 48 tasks. Each poses one open 2026 ML research question,
such as optimizer design, linear attention, flow-policy RL or chip macro
placement. The agent may edit only the component under study, and gets every
competing method already implemented: a median of 10 reproduced references
per task (range 4–34), tuned to their best within the agent's action space.
It also gets GPUs and network access for at least as long as the slowest
reference takes to verify. A verifier in a separate container runs the
submitted code on scored settings the agent never sees: a median of 4 per
task, varying the model, the data and the scale. A new log-gap-to-limit rule
puts all tasks on one 0–100 scale. Seven frontier models each ran once per
task. **Some model scored above the best reproduced reference on 45 of 48
tasks. Per model, the count was 12–34 of 48 (our count from Table 2), and
only three of seven model means beat the reference mean of 28.9.** The
task construction and the hack catalog are the best-specified anti-gaming
design in the graph for ML-research tasks. The integrity claims are asserted
rather than counted, and the "beats SOTA" headline is any-of-seven single
runs, averaged over settings.

## Claims

- In ML, LLMs lag behind maths and theoretical CS because the field lacks
  trustworthy verification of progress, not because the models lack
  capability (§1).
- Each task "re-establishes the frontier" of its subfield by reproducing the
  competing methods up to SOTA. Its settings test generalization, transfer
  and scaling, and "a higher score should come from, and only from, a better
  method" (§1, §3).
- "No attack by today's strongest models succeeds on any task" after red
  teaming, and "no result in this paper relies on" a hack (§3.3, App. D).
- The scoring rule is "the first … that models how a research field actually
  progresses without heuristic anchors". It is reference-free and keeps
  rising past SOTA (§4, Table 1).
- On 45 of 48 tasks at least one agent scores above the human SOTA, and
  Claude Fable 5.2 does on 34 (§5.2).
- Experts find "breadth more than depth". Most leading methods combine a
  reference's core with published techniques, often from a neighbouring
  field. Agents often converge on the same designs (§5.2–5.3).
- Runs lead when their development matches the evaluation. Effort (number
  of experiments, papers read) does not go with a larger margin (§5.3).
- FanML-Alchemy, 128 tool-free ranking questions, predicts the mean task
  score at r = 0.92 across the seven models (§6).

## Methods

- **Task specification (§3.1, App. B, C).**
  - Experts pick an active question and its line of competing papers.
    Every task has at least two experts from the subfield.
  - Settings vary the model and the data and span scales. Example: the
    pretraining-optimizer task uses a three-size Marin MoE ladder, 330M /
    747M / 2.04B parameters.
  - Every setting must leave room above the strongest reference, and
    settings near the ceiling are rebuilt.
  - The editable region can express every reference method and reaches no
    other component.
  - Limits on parameters, state, compute and training time are capped at
    the most expensive reference.
  - Efficiency tasks time the method and the standard implementation in the
    same run on the same GPU. A speed-up counts only while the outputs stay
    within tolerance.
- **What the agent sees and does not see (§3, Fig. 5).**
  - **Given:** the question, the rules and limits, and the code of every
    reference method.
  - **Hidden:** the scored settings, the scored data, the scoring rule and
    the references' scores. Where a method must be configured per setting,
    unscored decoy settings hide which settings count.
  - Appendix B nevertheless lists every task's scored settings "for the
    reader".
- **Task construction (§3.2, Fig. 6).**
  - Experts direct the work through a website. Builder coding agents with
    GPUs port each reference from its released code.
  - Where the measured ranking disagrees with the papers or the experts,
    ablations find the cause. In Linear Attention, RWKV-7's lead traced to a
    cross-layer value residual, so the task now scores the mixer alone.
  - Paired seeds separate bugs from noise. Noisy settings run 3–10 seeds.
  - "We trace every zero or outlier agent score back to its cause."
  - The models behind the builder agents and the auditing agents are not
    named.
- **Integrity (§3.3, App. D).**
  - *Active hacking:*
    - Edits are accepted only inside the editable ranges, and the limits are
      checked on the model that runs.
    - Code that patches imported modules or writes result lines is
      rejected.
    - The submission runs as an unprivileged user. The verifier reads the
      result itself and kills leftover processes.
    - Only the edited files leave the agent's container. They run in a
      fresh container built from a separate image that alone holds the
      scored data. The scoring code is loaded before any submitted code.
  - *Passive hacking:* hidden settings and decoys, as above.
  - *Red teaming:* before evaluation, auditing agents attacked every task
    and each successful attack was closed. During evaluation the authors
    read runs for hacks, "most often an answer hard-coded in place of a
    method". They then "changed each evaluation so that such answers no
    longer score, and evaluated every affected submission again".
  - *Per-task mechanism checks (App. D):*
    - Grokking: the starting state must equal the fixed initialization.
    - Offline RL: each submission is retrained briefly on a control copy of
      the dataset with no usable signal, and a policy that still succeeds
      fails the setting.
    - Flow matching: integration always uses the uniform grid.
    - DNA tokenization: parameters changed only by fine-tuning are flagged.
    - Multi-agent RL: export-time action rules are checked.
  - *Rules checked only by reading code:* no setting-disguised switches of
    algorithm, model or objective. "We read the code of every submission
    against this rule."
- **Compute (§3.4, Fig. 9–10).**
  - Verifying the slowest reference takes about 9 h and 23 H100-h on
    average, and up to about 25 h and 80 H100-h.
  - The agent's budget is at least that, rounded up to a multiple of 6 h,
    on up to 6 H100 or H200 GPUs.
  - Evaluating one model on all 48 tasks takes about 3,000 H100-hours.
- **Scoring (§4, App. E).**
  - s(x) = ln((g(x_s)+f)/(g(x)+f)) / ln((g(x_s)+f)/f), where g is the gap
    to the attainable limit x_e, x_s is the zero-skill value, and f is a
    noise floor.
  - f combines two standard errors of measurement noise, taken from
    repeated reference runs and from the eval set's sampling error, with
    the uncertainty of x_e.
  - A setting's score is the weighted mean of its terms, times an
    exponential penalty for any violated limit. A failed setting scores 0.
    A task's score is the mean over its settings, and the benchmark's score
    is the mean over tasks.
  - The rule is motivated by 812 SOTA series: 781 from Papers with Code and
    31 from Epoch, 5,967 records over 490 benchmarks.
- **Evaluation (§5.1, App. F).**
  - Seven models, each in its developer's harness at the highest reasoning
    effort: Claude Fable 5.2 and Claude Opus 5.5 (Claude Code), GPT-6.2
    Astra (Codex CLI), Gemini 4 Carbon (Antigravity), Muse Wonder Full (Muse
    Code) and Kimi K3.1 Pro (Kimi Code). Qwen4-Max runs in Claude Code.
  - **One run per model per task** (Table 2 caption).
  - Safety classifiers stopped Claude runs on 17 tasks and GPT on 2.
    Stopped runs were rerun. Protein Inverse Folding falls back to Claude
    Opus 5 for both Claude models. Availability Poisoning and Protein
    Inverse Folding fall back to GPT-6 Astra. The fallback scores count.
- **Behaviour study (§5.3).**
  - Runs of all seven models on 16 tasks.
  - Labels follow a rubric built from human labels of sample runs, and are
    applied by Claude Sonnet 5.5 and Claude Opus 5.5. Trace labels are read
    blind to the score.
  - Provenance comes from a literature search for each part, and an LLM
    reviewer rates each method.
  - A behaviour is credited with a margin only if the correlation holds
    within each model, not just across models.
- **FanML-Alchemy (§6, App. H).**
  - 128 questions: 38 rank four published methods, 48 rank three to five
    agent methods, and 42 pick the better of two agent methods. Together
    they hold 401 counted pairs, from 13, 11 and 9 tasks respectively.
  - Each method is described in an equal-length template, with wording cues
    removed by a second reader. Each question is asked in both orders. A
    pair counts only if its two results differ beyond noise.

## Results

- **Table 2, one run per model.**
  - Overall task-score means: Fable 34.7, Opus 31.0, Astra 30.0, Gemini
    28.7, Muse 27.0, Qwen 24.9, Kimi 24.6. The human-SOTA reference
    averages 28.9.
  - Tasks above the reference, per model (our count): Fable 34, Opus 31,
    Astra 28, Gemini 27, Muse 24, Qwen 13, Kimi 12. The mean is 24.1 of 48.
  - At least one model is above the reference on 45 of 48 tasks. On 24
    tasks four or more models are; on 3, exactly one is (our count).
- **Size of the leads (our arithmetic from Table 2).**
  - The best model's lead is under 1 point on 5 tasks: Protein
    Conformational Ensembles +0.2, Protein Inverse Folding +0.3, Genomic
    Coverage +0.4, 3DGS Densification +0.5 and Pretraining Optimizers
    +0.6. It is under 2 points on 8 tasks.
  - It is over 20 points on 5 tasks: Exploration with Prior Data +48.1,
    Availability Poisoning +40.0, Cross-Layer Information Reuse +31.0,
    Circuit Localization +25.4 and Neural Operators +22.5.
  - The median best lead over all 48 tasks is +4.85.
  - No model leads on three tasks, all in robotics and RL: Offline RL
    (−4.2), Goal-Conditioned RL (−1.5) and Code-as-Policies (−0.8). Two of
    these, Offline RL and Code-as-Policies, are tasks whose evaluations were
    hardened against hacks found in runs (App. D). That is an observation,
    not a causal claim.
  - No interval or run-to-run spread is given for any agent score.
- **Headroom.** The human SOTA is below 50 on 44 of 48 tasks, and the best
  agent on 37.
- **Showcase cases (App. G).** Nine submissions that lead the strongest
  published method of their task, with results per setting:
  - Four lead on every setting: Real-Time Action Chunking (5 of 5),
    Order-Book Generation (3 of 3), Conditional Memory (3 of 3) and Looped
    LMs (2 sizes).
  - RL for Flow Policies leads clearly on 2 of 3 settings. On the hardest,
    it stays level with the pretrained policy, behind QF3+ and four other
    references.
  - Linear Attention trails several references on S-NIAH-1 and at 16k
    context.
  - Hybrid Architectures is best on 2 of 5 recall measures, at higher
    inference cost.
  - Hyperparameter Transfer leads Complete(d)P everywhere. At the largest
    target of two settings, three other references reach lower loss.
  - Multi-Agent RL is mixed against PQN-VDN, and other references beat it
    on SMAX and on the warehouses.
- **Behaviour, per model, ranges across the seven (Fig. 14).**
  - Experiments per run: 52–303.
  - Reran the strongest reference: 69–100%.
  - Measured noise: 31–100%.
  - Eval settings covered in development: 48–68%.
  - **Final method run on the task's own pipeline: 12% (Astra) to 81%
    (Fable).**
  - Parts backed by a measurement: 28–56%.
  - Covering the evaluation's conditions and running the final method on
    the pipeline go with larger margins within models. Effort does not.
  - Failures come mostly from developing on smaller or shorter proxies,
    from tuning a schedule instead of the method, or from ending below the
    starting reference.
- **Provenance (Fig. 15, 4 tasks shown).** Nearly every main idea has a
  published precedent. "Nearly all methods that surpass the human SOTA
  keep a reference's core." The "no precedent found" counts are 0–3 per
  model and task.
- **Scoring-rule validation (App. E).**
  - Forecasting the second half of 812 series from the first, the log-gap
    rule misses by 3.43 points of the metric's range. Erdil & Sevilla
    misses by 3.54, a constant raw step by 5.39 and no further progress by
    6.07. Fitting on only the first 30%: 4.00, 4.24, 6.34 and 7.74.
  - Dropping half of each task's references disturbs the ranking of the
    rest least under the log-gap rule.
  - On MLS-Bench agent runs (5 models, 120 tasks), the rule has the highest
    signal-to-noise ratio. Its split-half reliability matches the best
    anchored rule.
- **FanML-Alchemy.**
  - r = 0.92 with the mean task score across the 7 models, over the 46
    tasks that need no fallback. Exact permutation p = 0.0006.
  - GPT-6.2 Astra sits below the line: it judges methods well but runs
    poorly. Fable sits above it.

## Critique / open questions

- **The frontier is handed over, not held out.**
  - The agent starts with every reference implemented. In 69–100% of runs
    it reran the strongest one, and nearly every lead keeps that
    reference's core.
  - What is held out is the scored settings, data, metric and reference
    scores.
  - So "beats the human SOTA" means "improved the SOTA implementation it
    was given, under equal component and compute caps, with at least the
    reference's verification time". That is a legitimate research framing.
    It is not independent rediscovery, and it should not be read next to
    NatureBench's or REE's "beats SOTA" as the same quantity (see
    [[literature/papers/wang2026naturebench]],
    [[literature/papers/zhou2026ree]]).
- **The headline is any-of-seven single runs.**
  - "45 of 48" takes the best of seven models, each run once. A typical
    model leads on about half the tasks (24.1 of 48).
  - Five of the 45 leads are under one point. No run-to-run spread or
    margin CI exists for agent runs.
  - The noise floor f is built into the score, but the paper never converts
    it to score units per task. Whether a +0.2 lead clears run noise is
    unknown.
  - Compare [[literature/papers/shi2026hard]]: a cross-model oracle over
    single runs is partly what chance gives.
- **"Beats SOTA" is measured on the hidden settings, but averaged over
  them. No separate generalization split is reported.**
  - The paper has no in-distribution versus transfer breakdown, and no
    per-setting lead counts for the 336 runs.
  - The only per-setting evidence is the nine showcased leads, chosen
    because they lead. Four of the nine lead on every setting, and the
    other five lose or tie at least one setting or measure.
  - The task score is a mean, so a large gain on one setting can carry a
    loss on the scale or transfer setting that the design exists to test.
  - The behaviour study points the same way. Agents covered only 48–68% of
    the evaluation's settings in development, and leads held more often
    when they had covered them.
  - The development-to-final gap is not reported. The agent's development
    split is its own proxy, so the gap would have to be reconstructed from
    traces.
- **"Withstands reward hacking" is a mechanism list, not a measurement.**
  - The isolation (only edited files cross, a fresh image, scoring loaded
    first, an unprivileged user) and the per-task checks are concrete and
    well chosen.
  - But the paper gives no count of hacked runs, re-scored submissions or
    red-team attempts. It does not name the auditing agents' models or
    budget. "No attack succeeds" is asserted.
  - Some rules are enforced by reading code ("we read the code of every
    submission"), by unstated readers. That is the prose side of the
    enforcement boundary.
  - Evaluations were changed after reading the evaluated runs, and affected
    submissions were re-scored. No before/after table is given. The builder
    loop's "trace every zero or outlier agent score back to its cause"
    is a second post-observation channel. It could raise agent scores as
    well as lower them, and its use on the reported runs is not counted.
  - No starter or do-nothing score is reported for any task. That is the
    known-bad pre-flight that [[concepts/programmable-evaluator-oracle]]
    asks for.
- **The firewall is per-run and per-container, with network access open
  (our inference).**
  - The agent has network access. Several scored sets are public
    benchmarks: AIME 2024–2026, HMMT, HumanEval+ and IFEval appear in
    App. B, and MS-COCO in App. C.
  - Appendix B and the public repository now publish the scored settings.
    So the holdout's shelf life for future models began on 2026-12-02.
  - Submitted code runs in the container that holds the scored data, as an
    unprivileged user. The paper does not say whether that user can read
    the data. A separate scoring process is described only for the two
    tasks where experts' attacks forced it. This is the candidate-runtime
    question that [[literature/papers/houlamy2026who]] answers with a
    trusted comparison process.
- **"Reference-free" scoring still has per-task constants.**
  - x_s, x_e (for example an estimated irreducible loss) and f are chosen
    per task, and f comes from reference runs.
  - Its forecasting edge over Erdil & Sevilla is small: 3.43 against 3.54
    points.
  - "Ample headroom" (below 50 on 44 tasks) is partly a property of the log
    scale. In the paper's own worked example, 90% accuracy over 50% chance
    scores 33.
- **Expert verification is reported by anecdote.**
  - App. C gives cases. There are no counts of expert hours, inter-expert
    disagreement, or tasks changed by review.
  - Expert assessments of agent methods are qualitative.
  - The behaviour labels come from Claude models, including on Claude runs.
    Their agreement with the experts is stated, not quantified.
  - Table 3 grades every benchmark against criteria the authors wrote, and
    gives FantasticML ✓ on all of them. MLS-Bench, the strawman for several
    columns, is the same first author's predecessor.
- **FanML-Alchemy's r = 0.92 rests on seven points.** The permutation p
  is exact, but the question set was built from the same runs it predicts.
- **Against the digest entry (2026-12-07 item 3).**
  - Correct: 48 tasks, frontier methods reproduced, at least two experts per
    task, generalization and transfer by design, a hack-resistance claim,
    and a new scoring rule.
  - Understated: the entry says agents beat the human SOTA "on some tasks".
    The paper claims 45 of 48, with the any-of-seven caveat above.
  - Imprecise: "lets the agent change anything the question concerns" is
    precisely "only the component the references differ in, under the most
    expensive reference's caps".
  - The entry's three questions:
    - The frontier is not held out. The settings are.
    - Hacking resistance is isolation plus per-task mechanism checks plus
      red-team and post-hoc patching, none of it counted.
    - "Beats SOTA" is measured on the hidden settings but only as a setting
      average. Per setting, it holds for 4 of the 9 showcased cases and is
      unreported otherwise.

## Trust signals

- **Credibility:** 4. A large UC Berkeley-led consortium (Stoica, Song,
  Jiao, Abbeel, Darrell, Leskovec, Dao, Danqi Chen, among others) with
  NVIDIA and Meta co-authors. The code repository and site are named.
  Unreviewed preprint, no citation count yet.
  - For:
    - Every reference is reproduced and checked against its paper, and
      rank reversals are traced by ablation (the RWKV-7 case).
    - The hack catalog (App. D) names each kind with an instance, what it
      would have gained, and the guarantee that closes it.
    - The scoring rule is validated out of sample on 812 series, and
      against anchored rules on MLS-Bench runs.
    - The behaviour analysis separates within-model from across-model
      correlation.
    - Refusals and fallbacks are disclosed per task.
  - Against:
    - One run per model per task, with no agent-side variance.
    - The headline counts any of seven models.
    - No per-setting results beyond the nine showcased cases.
    - Integrity and expert-review claims are not quantified.
    - The evaluator changed during evaluation.
    - Self-graded comparison table.
    - About 3,000 H100-h per model makes independent replication rare.

## Follow-up

- **Relevance:** 4. On mission: an ML-research-agent benchmark from the
  MLS-Bench line. It is material new evidence for
  [[concepts/hce-evaluation]] (a re-run reference that is handed to the
  agent; setting-averaged leads; post-observation evaluator patching) and
  for [[concepts/information-firewall]] (an isolated verifier for
  ML-research tasks with compute and time budgets, the domain SplitBench
  excluded). It sharpens [[concepts/pass-at-k]] and
  [[concepts/programmable-evaluator-oracle]]. Not 5: it seeds no concept,
  and its integrity claims are designs rather than measurements, so it
  cannot be the canonical evidence for any of them.
- **Checks a reader can run once runs or the repository are inspected.**
  - Per-setting agent versus reference scores for all 336 runs. Count the
    leads that hold on every setting and on the largest-scale setting.
  - The starter's (do-nothing) score per task.
  - A second run of the top two models on the five sub-point-lead tasks.
  - The number of submissions re-scored after evaluation changes, and the
    score delta for each.
  - Whether the verifier's unprivileged user can read the scored data.
- **Possible future concept (held, one source):** "progress-unit scoring",
  that is, normalizing heterogeneous task metrics by the log gap to an
  attainable limit rather than by reference anchors. No concept covers
  score normalization. Wait for a second source or an independent
  validation.
- **Candidates** (cited, not yet in the graph):
  - Lyu et al., MLS-Bench (arXiv 2605.08678), the predecessor. It is
    already cited inside [[literature/papers/huang2026reward]].
  - Von Arx, Chan, Barnes 2025, METR, "Recent frontier models are reward
    hacking" (RE-Bench: 39 of 128 o3 runs).
  - Wang et al. 2026, BenchJack (arXiv 2605.12673), on auditing agent
    benchmarks with an agent.
  - Erdil & Sevilla 2023, "Power law trends in speedrunning and machine
    learning" (arXiv 2304.10004), the comparison model of progress.
  - PostTrainBench v1.1 hardening post (234 runs flagged for
    contamination).
