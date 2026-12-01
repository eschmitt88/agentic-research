---
kind: paper
title: "Simplicity is Enough: ReAct Agents for Prompt Optimization"
authors: ["Andrei Dumitrescu", "Andrei C. Rusu", "Adrian Catalin Badea", "Bai Li", "Cosmin Maria", "Ion Anghelina", "Tomasz Lukasz Religa", "Dragos H Bobolea"]
institutions: ["UiPath"]
year: 2026
venue: "NeurIPS 2026 (arXiv 2611.36061, cs.CL, v1 2026-11-26; arXiv comment 'Accepted at NeurIPS 2026', 59 pages)"
peer_reviewed: true
url: "https://arxiv.org/abs/2611.36061"
code_url: "https://github.com/UiPath/agents-gym-core"    # public; ReAPO + GEPA runners, every table's prompt versions, `gym reproduce <table>`, enterprise agents and splits
citations: null
source: "raw/papers/dumitrescu2026simplicity.pdf"
added: "2026-12-01"
relevance: 3
credibility: 4
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/evolutionary-expansion]]"
  - "[[concepts/programmable-evaluator-oracle]]"
  - "[[concepts/pass-at-k]]"
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/evolutionary-search-grain]]"
  - "[[concepts/intent-level-briefing]]"
  - "[[concepts/enforcement-boundary-placement]]"
tags: ["prompt-optimization", "gepa", "miprov2", "react", "single-lineage", "pareto-pool", "rollout-efficiency", "feedback-granularity", "optimizer-prior", "skill-as-protocol", "mcp-tools", "evaluation-only-cis", "one-optimizer-run-per-cell", "enterprise-agents", "industry-lab"]
---

# Simplicity is Enough: ReAct Agents for Prompt Optimization

## TL;DR

ReAPO is a prompt optimizer that is one ReAct agent. It reads the
target system's prompts, runs it on the training split, reads
per-datapoint scores, execution traces and gold solutions through ~20
MCP tools, edits prompts, and keeps or reverts. A fixed natural-language
skill prompt (σ_Full, a Claude-Code-style skill file) sets the protocol.
There is one prompt lineage, R = 5 rounds (6 on IFBench), and the final
pick is the round with the best training score. It is compared with
GEPA (reflective evolution over a Pareto pool) and MIPROv2 on GEPA's six
public DSPy benchmarks, and with GEPA on five enterprise tool-using
agents.

Five results matter for this graph:

1. **"Matches", yes; "beats", mostly at GPT-5.** With GPT-4.1 Mini as
   optimizer, every ReAPO-vs-GEPA interval overlaps (Table 1; GEPA-Merge
   beats ReAPO on PUPA, 95.3 vs 91.4). With GPT-5 as optimizer ReAPO wins
   HoVer (59.1 vs 54.6), AIME (54.0 vs 44.7) and PUPA (93.1 vs 91.1) with
   non-overlapping intervals and ties the other three (Table 2). Across
   all 29 GEPA head-to-heads with intervals (Tables 1–5), ReAPO wins 11,
   GEPA wins 2, and 16 overlap (our arithmetic).
2. **The cost saving is real but is a ratio of configured budgets.**
   ReAPO's rollouts are fixed at (R+1)×|D_train|. GEPA's are its
   published budget, set to match MIPROv2's and spent over train plus
   validation. That gives 2.5× (LiveBench) to 7.8× (HoVer) fewer rollouts,
   5.2× in total (23,619 vs 4,512; our arithmetic). Tokens are 1.3–5.7×
   fewer, cost $17.4 vs $64.5 and wall-time 5.3 h vs 20.5 h (Tables
   12–13). No public run lowers GEPA's budget to see where it would
   stop. On the enterprise agents the budgets are about matched (GEPA
   5×train, ReAPO 6×train). There ReAPO wins 3 of the 4 tasks that
   either optimizer changed (Table 5).
3. **Single lineage fails in a recognisable way.** On Claim History an
   early "return JSON" edit kept episodes from ending through the
   required submit tool, and every later round inherited it. GEPA's pool
   recovered: 90.3 vs 80.2 (Table 5). Forcing a final tool call in the
   harness, a code-level fix, lifted the same ReAPO prompt to 94.4 against
   GEPA's 89.6 (Table 11). On PUPA, successive rounds solved partly
   disjoint examples and the lineage could not keep both. On Customer
   Support Triage neither method beat the baseline.
4. **How much the optimizer needs diagnostics depends on what it
   already knows.** A GPT-5 optimizer that saw only aggregate scores was
   within 2.0 points of the full tool set on four public benchmarks.
   On enterprise Meeting Management it lost 35.0 points (71.1 → 36.1,
   below the 51.4 baseline). On SQL and Product Questions it lost under
   1 point (Tables 6–7). A GPT-4.1 Mini optimizer with aggregate scores
   only never left the baseline prompt on HotpotQA or LiveBench. With
   per-datapoint scores and evaluator feedback but no inputs or traces
   ("Macro") it ended below baseline on HotpotQA (36.1 vs 39.3). On PUPA
   with only the combined score, GPT-5 reached 85.3 against 93.1 with
   the decomposed scores, and Opus 4.6 reached 93.3 (App. G).
5. **The variance message is asserted, not shown.** The intervals are
   bootstraps over five *test-set evaluations* (temperature 1.0) of one
   optimized prompt per cell. The repo's REPRODUCING.md says each number
   is one prompt version evaluated 5 times, and Appendix M lists one
   prompt per cell. Every method in every cell is one optimizer run,
   and the GPT-4.1 Mini GEPA/MIPROv2 cells reuse GEPA's authors'
   released prompts. No table or figure shows a single-run ranking
   reversal. Run-to-run optimizer variance, the larger term in
   [[literature/papers/zeng2026resolution]], is never measured.

## Claims

- Prompt optimization does not need evolutionary operators, Pareto
  archives or surrogate models. One ReAct agent with evaluation and
  introspection tools matches or beats GEPA and MIPROv2 with 2–7× fewer
  rollouts and lower API cost.
- The optimized prompts transfer zero-shot to Qwen3.5-9B, and a 9B model
  can itself drive the optimizer.
- Single-run evaluations on small benchmarks can misstate the relative
  ranking of optimizers. Report CIs over multiple runs.
- Public benchmarks are saturated. A frontier optimizer distils its
  latent knowledge of them without diagnostics, while unfamiliar
  enterprise workflows need introspection tools.
- Population methods keep an advantage where an early edit must be
  undone or complementary candidates combined.

## Methods

- **Optimizer.** LangGraph ReAct agent. MCP tools in five groups:
  inspection, prompt editing, execution, results analysis, logging
  (Table 9). It has no code execution. Context pruning above 600K
  characters. A `post_model_hook` "anti-termination guard" appends a
  continuation instruction when the model stops early. Prompts are
  checkpointed per round.
- **Protocol as a skill.** σ_Full (App. L) is a Claude-Code-style skill
  (`$ARGUMENTS[0]`, "You do NOT have Bash, Read, Write, or Edit tools").
  It scripts round 0 and the per-round loop. Its rules include a failure
  taxonomy, gold-solution comparison, pipeline awareness, cumulative
  edits, anti-memorization, and a "stochastic task awareness" rule:
  differences under ~5 pp on <100 items may be noise, so check flipped
  datapoints before reverting. Keep/revert inside a run is the agent's
  call. The final pick is the arg-max training score over rounds, made
  in code (Alg. 1).
- **Selection.** Training split only, no validation split. The test
  split is held out.
- **Public benchmarks.** HotpotQA, HoVer, AIME 2025, LiveBench-Math,
  IFBench, PUPA, with GEPA's splits and DSPy programs from its artifact.
  System model GPT-4.1 Mini, except Qwen3.5 in Tables 3–4.
- **Optimizers compared.** GPT-4.1 Mini (Table 1): GEPA, GEPA-Merge,
  MIPROv2 and MIPROv2-ND use **the prompts GEPA's authors released, not
  re-optimized**. GPT-5 (reasoning effort low) and Qwen3.5: GEPA re-run
  from scratch by these authors. ReAPO with Claude Opus 4.6 only in
  App. G, against ReAPO-GPT-5, not GEPA.
- **Enterprise agents.** Claim History, Customer Support Triage, Meeting
  Management, Product Questions, SQL. ReAct agents with mocked or local
  tools, 60/40 train/test at seed 42, scored by batteries of GPT-4o
  judges plus deterministic tool-call checks. GPT-5 as optimizer and
  system model. GEPA-DSPy at 5×train budget with train used as its
  validation set.
- **Information is not matched (Table 17).** GEPA gets hand-crafted,
  gold-grounded feedback functions. MIPROv2 gets program source and
  demos. ReAPO gets generic evaluator results, full traces and gold
  solutions via `get_datapoint`. The paper says it compares complete
  procedures, not information-matched controllers.
- **Ablations.** Tools: Full / Score-Only / Macro, on GPT-5 and GPT-4.1
  Mini optimizers. The ablated arms also switch to σ_Ablate, which drops
  the gold-solution rule and the eval-set files, so tool access and
  gold access change together. Skill: σ_Full vs σ_Trimmed, which drops
  the analytical rules *and* narrows the worst-case window from 15 to 5
  datapoints.
- **Statistics.** "Mean of 5 runs, 95% bootstrap CI". Per the repo
  these are 5 test evaluations of one prompt version (10 for AIME in
  the Qwen3.5-9B tables). Comparisons are read by interval overlap. No
  tests, no optimizer-seed replication.

## Results

- **Public, GPT-4.1 Mini optimizer (Table 1).** ReAPO / GEPA:
  HotpotQA 68.5 / 68.5, HoVer 54.3 / 52.3, AIME 50.7 / 48.0, LiveBench
  61.6 / 61.2, IFBench 50.8 / 50.8, PUPA 91.4 / 93.0 (GEPA-Merge 95.3).
  All overlap against GEPA. MIPROv2 and GEPA-Merge are nominally above
  ReAPO on IFBench (51.6, 51.7).
- **Public, GPT-5 optimizer (Table 2).** ReAPO / GEPA: 68.2 / 68.5,
  59.1 / 54.6, 54.0 / 44.7, 61.8 / 61.2, 52.0 / 50.5, 93.1 / 91.1.
  GEPA's AIME prompt scored below the unoptimized 46.7.
- **Open models (Table 3).** Qwen3.5-9B self-optimization: GEPA wins
  HotpotQA (69.7 vs 67.1), ReAPO wins AIME (72.0 vs 60.7), two ties.
  Qwen3.5-122B-A10B: ReAPO wins HotpotQA (72.3 vs 69.1) and AIME (82.7 vs
  76.0), ties HoVer. Only 3–4 benchmarks per model.
- **Transfer to Qwen3.5-9B (Table 4).** ReAPO wins HoVer (53.5 vs 49.9)
  and PUPA (95.9 vs 90.5). Four ties. On PUPA, GPT-4.1 Mini followed
  GEPA's privacy instructions better (privacy 93.9 vs 88.9) and
  Qwen3.5-9B followed ReAPO's better (96.1 vs 86.9; Table 14). So which
  prompt wins depends on the system model, not only on the optimizer.
- **Cost (Tables 12–13).** Rollouts per benchmark, GEPA / ReAPO: 6,871 /
  900; 7,051 / 900; 1,839 / 270; 1,839 / 726; 3,593 / 1,050; 2,426 / 666.
  On AIME, GEPA's excess is output tokens (9.9M vs 1.1M).
- **Enterprise (Table 5).** ReAPO / GEPA / baseline: Claim History 80.2
  / 90.3 / 57.3. Meeting Mgmt 85.9 / 70.0 / 44.0. Product Qs 92.6 / 73.3
  / 83.7, so GEPA regressed below baseline. SQL 84.9 / 80.8 / 69.8.
  Customer Support 75.5 for all three: both optimizers reverted. With a
  forced final tool call (Table 11) ReAPO leads on all four modified
  tasks.
- **Tool ablation (Tables 6–7).** Full / Score-Only, GPT-5 optimizer:
  public gaps 0.6–2.0, with Macro at most 3.4 below Full (HoVer).
  Enterprise: Claim History 97.8 / 90.2, Meeting Mgmt 71.1 / 36.1,
  Product Qs 77.5 / 76.7, SQL 77.1 / 76.5, Customer Support 76.3 /
  72.3. Both of the last are below the 79.8 baseline: they improved
  on train and fell on test. GPT-4.1 Mini optimizer: HotpotQA 68.5 /
  39.3 (baseline prompt kept) / Macro 36.1. When the tools were removed
  but σ still named them, GPT-4.1 Mini "repeats these calls
  indefinitely". That is why σ_Ablate exists.
- **Skill ablation (Table 8).** σ_Full over σ_Trimmed: +4.6 HotpotQA,
  +7.4 HoVer, +4.0 AIME, +2.8 LiveBench, −0.2 IFBench (our
  arithmetic on the first and last). σ_Trimmed's LiveBench pick was the
  baseline prompt, and its AIME interval is [50.0, 50.0]. On HotpotQA
  and HoVer σ_Trimmed scored below Score-Only.
- **Frontier optimizer (Table 15).** Opus 4.6 vs GPT-5 as ReAPO's
  optimizer: equal or slightly higher on five of six. IFBench 55.1 vs
  52.0 is the only non-overlap.

## Critique / open questions

- **Against the digest entry: below.** The entry was listed "for the
  variance analysis", and there is little variance analysis.
  - "Reports CIs over independent runs": the runs are five test
    re-evaluations of a single optimized prompt per cell, at
    temperature 1.0. They size evaluation noise σ, not the run-to-run
    optimizer variance τ that [[literature/papers/zeng2026resolution]]
    found up to 12.3 pp. Calling them "independent runs" invites the
    wrong reading.
  - "Shows that single-run evaluations ... can reverse the relative
    ranking": no such reversal is shown. The paper's support is that
    many intervals overlap. That is consistent with the claim but does
    not demonstrate it.
  - "2–7× fewer evaluation rollouts": correct as 2.5–7.8× of configured
    budgets on the public benchmarks. It is not rollouts-to-equal-score.
    On enterprise tasks the budgets were matched.
  - "Matches or beats specialised evolutionary optimisers": fair
    overall (11 wins, 2 losses, 16 overlaps; our arithmetic). Under the
    paper's own lead optimizer, GPT-4.1 Mini, it is a tie, not a win.
- **One optimizer run per cell, both methods.** Each head-to-head is one
  ReAPO run against one GEPA run, with the GPT-4.1 Mini GEPA cell being
  the run its authors chose to release. The authors themselves note
  that the Claim History misdiagnosis appeared "in several independent
  optimization runs", so more runs existed for at least one cell. Their
  spread is not reported. Under zeng2026resolution's τ, a 2–5 point
  non-overlap of eval-only intervals is not a ranking.
- **Selection inflation is small by construction here.** ReAPO scores
  only R+1 = 6 candidates on the training set. GEPA pools hundreds over
  a validation set. Per [[literature/papers/hu2026winners]]'s
  candidates-scored argument (see the 10-26 section of
  [[concepts/evolutionary-search-grain]]), the train-best pick of 6 is
  inflated by at most about 1.3σ of the training-score noise (expected
  max of 6 normals; our arithmetic). Test scores are reported for every
  cell, so this does not bias the headline. It may explain why
  train-only selection held up.
- **The "latent familiarity" explanation is not tested.** Which tasks are
  "common" (SQL, Product Q&A) and which are "proprietary" (Meeting
  Management, Claim History) is the authors' judgment. The ablated arms
  also lose gold-solution access and change skill prompts. Meeting
  Management is also the most multi-step tool task. One optimizer run
  per cell.
- **Keep/revert sits inside the proposer, with a noise clause that
  biases toward keeping.** σ tells the agent to keep a slightly worse
  prompt "if it adds useful strategies". That is the in-prompt "none"
  option the 10-27 [[literature/papers/lehmann2026can]] section of
  evolutionary-search-grain warns about. The final arg-max over rounds
  is in code, which bounds the damage. Not ablated.
- **What it says about simple loops.** This adds a prompt-optimization
  data point to the one-incumbent-vs-population line in
  [[concepts/evolutionary-expansion]] (chen2026autoresearch,
  wang2026between). It is the first in that line with held-out test
  scores, repeated test evaluations, and a mostly budget-matched arm.
  The paper's own Appendix I names the conditions where the population
  earns its cost.
- **Interest.** UiPath employs all authors, funds the work and sells
  agent products. The enterprise tasks are theirs. The authors also
  choose which tasks count as "proprietary".

## Trust signals

- **Credibility:** 4.
  - For:
    - Accepted at NeurIPS 2026 (arXiv comment).
    - Public repository with both optimizers, every table's prompt
      versions, the enterprise agents and splits, and a `gym reproduce
      <table>` command per table.
    - All prompts and the three skill variants are printed.
    - Limitations and failure-mode analysis (App. I) are candid.
    - The cost methodology is explicit and re-priced for both methods.
  - Against:
    - One optimizer run per cell. The CIs cover evaluation noise only.
    - Interval overlap is used as the test.
    - GEPA's GPT-4.1 Mini cell is a borrowed single run.
    - Information channels are not matched.
    - Industry authors evaluating partly on their own tasks.
  - Not 5: new, not reproduced, and the core comparison rests on n = 1
    optimizer runs. Not 3: peer-reviewed with full artifacts.

## Follow-up

- **Relevance:** 3.
  - Useful prior art on two active themes: one lineage against a
    population ([[concepts/evolutionary-expansion]]), and what an
    optimizer needs from its evaluator
    ([[concepts/programmable-evaluator-oracle]]). It qualifies both and
    shifts neither, because every comparison is one optimizer run per
    cell.
  - It optimizes prompts of fixed pipelines and tool agents, not
    research agents. The transferable parts are the loop design and
    the skill-as-protocol form.
- **Checks a future reader can run cheaply.**
  - The repo keeps `round_*` workspaces and `run_metadata.json`
    (`best_round`). Check whether any per-round training scores or
    repeat optimization runs (Claim History) were released. That would
    give τ for at least one cell.
  - Re-run `scripts/run_react_benchmarks.sh` on HoVer or AIME for 3–5
    optimizer seeds at GPT-4.1 Mini. That is the cheapest test of
    whether the GPT-5 wins survive τ.
- **Candidates** (cited, not yet in the graph):
  - Agrawal et al. 2026, GEPA (ICLR 2026). The method this graph
    instruments most often has no note of its own.
  - Chen et al. 2026, AVO: agentic variation operators (arXiv
    2603.24517). It is the kernel-search counterpart of this paper's
    thesis.
  - Zhang et al. 2026, ACE: agentic context engineering (ICLR 2026).
