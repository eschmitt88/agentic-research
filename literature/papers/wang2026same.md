---
kind: paper
title: "Same Executions, Different Gaps: Judgment Rules in Web-Agent Evaluation"
authors: ["Zelong Wang", "Weiyue Li", "Fei Xue", "Junru Zhu"]
institutions: ["University of California San Diego", "Harvard University", "Independent researchers (Seattle)"]
year: 2026
venue: "arXiv 2611.30190 (cs.AI), v1 2026-11-23, preprint (7 pages, ACM format; the Supplements F, S, T, U and V it cites are not in the PDF and arXiv lists no ancillary files)"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.30190"
code_url: null    # "Supplement S.6 gives a runnable estimator", but no supplement or repository is public
citations: null
source: "raw/papers/wang2026same.pdf"
added: "2026-12-01"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/programmable-evaluator-oracle]]"
  - "[[concepts/evidence-gated-completion]]"
  - "[[concepts/citation-anchoring]]"
tags: ["llm-judge", "web-agents", "agentrewardbench", "paired-comparison", "judgment-rule", "prediction-vs-certification", "three-state-verdict", "unresolved-verdict", "evidence-relations", "source-intervention", "calibration", "error-cancellation", "prediction-powered-inference", "ppi++", "control-variate", "difference-estimator", "label-budget", "reference-choice"]
---

# Same Executions, Different Gaps: Judgment Rules in Web-Agent Evaluation

## TL;DR

The paper takes the released AgentRewardBench executions of two web
agents, Qwen2.5-VL-72B and Claude 3.7 Sonnet, on the same 300 tasks
(AssistantBench, WebArena, VisualWebArena, WorkArena). Nothing is re-run.
LLM judges (Astra, Sonnet 4.5, Kimi K2.5) score each execution from a
fixed record: goal, action and reasoning trace, URLs, errors, and one or
three screenshots. Only the judge's decision rule changes. **Prediction**
asks "did it likely succeed?". **Certification** asks "does the record
support completion?". The object of study is Claude's lead over Qwen, not
either score.

Five results matter for this graph:

1. **The rule moves the lead, and by how much depends on the judge.** In
   Astra/final, certification cuts Claude's lead from 8.33 to 1.33 points
   (reduction 7.00 [3.67, 10.50], Table 1). The point-estimate ranking is
   unchanged. That is the only one of five judge × view settings where
   "most of the lead" goes (84%, our arithmetic). The others lose 52%
   (Astra/expanded), 46% (Sonnet/expanded), 21% (Kimi/final) and 19%
   (Sonnet/final). The last two intervals include zero, and their
   certification leads stay at 7.50 and 4.83.
2. **The rule hits the two agents unequally.** In Astra/final,
   certification lowers Qwen by 5.16 points and Claude by 12.17 (our
   arithmetic from Table 1). A three-state judge (supported success /
   supported failure / unresolved) keeps the effect: lead 8.17 → 1.33,
   reduction 6.83 [3.33, 10.50]. Claude has fewer supported failures than
   Qwen (62.5% vs 74.3%) and nearly twice the unresolved share (23.2% vs
   12.7%, Table 2). Equal supported-success rates hide different outcome
   structures.
3. **What the judge needs is the relation between task, object and
   observation, not more record.** In two hand-picked cases, appending an
   archived relation changes the gap in opposite directions (Table 3).
   Grid position (VisualWebArena 756): Qwen clicked the wrong cell. Both
   rules gave a zero gap (P endorsed both, Ct neither) until the
   position–product–destination link was added. Then both rules endorsed
   Claude only. Laptop purchase: prediction endorsed Claude only. Adding
   the product-identity link removed that lead. Re-presenting existing
   observations, or adding earlier screenshots, did not do this.
4. **Calibrating each score can worsen the difference.** Against the
   functional reference, per-agent binary error correction moved the
   Qwen error from −6.50 to −1.52 and the Claude error from −5.83 to
   +5.37. The lead error grew from +0.67 to +6.89 (Table 4). Both scores
   got closer and the gap got worse, because the original errors had
   cancelled. This is one chosen counterexample. The paper says "other
   settings include joint improvements" and puts the full results in
   Supplement F.10, which is not public.
5. **Estimate the gap directly from labelled pairs, with the judge as a
   control variate.** Label both agents on a random 50 of the 300 tasks
   and use the judge's difference on all 300:
   μ̂ = Ȳ_S + β̂(Z̄ − Z̄_S), with β̂ fitted on the same 50 pairs (PPI++).
   Against the human reference, MSE falls 16.9–36.9% relative to labelled
   pairs alone (β = 0), in all ten judge × rule × view settings (Fig. 3a).
   That is worth roughly 60–79 directly labelled pairs (our arithmetic,
   1/(1 − r), ignoring the finite-population correction). The interval
   identifies the reference leader in 48–62% of samples against 41% for
   direct sampling, with coverage 94.2–94.7% (Fig. 3b). Equal weighting
   (β = 1) slightly beats regression in the two Astra certification
   settings.

One fact the paper states but does not draw out: **the two references
disagree by ten points on the same executions.** Expert human labels give
Claude a 10.67-point lead. The benchmarks' own binary rewards give 0.67
(§6.1). Prediction leads (6.00–9.50) are nearer the human reference.
Astra/final certification (1.33) sits near the functional one. The
three-state counts bracket both. Counting only supported success, the
lead is 1.3. Counting unresolved as success, it is 37.5 − 25.7 = 11.8
(our arithmetic). Neither rule is "the correct one". Which lead is real
depends on which completion criterion the claim intends, which is the
paper's own point (§6.1, §7.1).

## Claims

- A ranking, or better accuracy for each score separately, leaves the
  size of an improvement unresolved. The size needs its own check.
- Changing the judge's question from likely completion to recorded
  support can remove most of a reported lead without changing the ranking.
  The effect persists when unresolved is its own verdict.
- Missing relations between task requirements, objects and observations
  can hide a real difference or create an apparent one. A source
  intervention should make the task condition checkable, whichever way
  the lead then moves.
- Separate score calibration can make the difference less accurate when
  the original errors partly cancelled.
- For an outcome difference, regression on paired reference labels with
  full-cohort judge outputs beats direct paired sampling at the same
  label budget. No separate development set is needed.
- Recommendations (§7.1): name the success target; report both agents'
  rates with the gap; separate supported failure from unresolved;
  preserve the links needed to check a disputed judgment; estimate the
  difference from paired labels; check both MSE and coverage.

## Methods

- **Executions.** A fixed AgentRewardBench release ([Lù et al. 2025]).
  The main pair is Qwen2.5-VL-72B vs Claude 3.7 Sonnet on 300 shared test
  tasks. A pair shares a task identifier, but generated entities and
  numbers can differ, and each execution is judged against its own goal.
  The extension adds GPT-4o (same 300). Llama 3.3-70B brings the common
  set to 206 tasks (no VisualWebArena, two WebArena tasks missing), and
  Llama ran on text observations where the others used vision.
- **Judges.** Astra, Sonnet 4.5 and Kimi K2.5, none of them an execution
  agent. The main text never names Astra's vendor; settings are in
  "Supplement U and the model-configuration record". Inputs include the
  agent's own reasoning trace. They exclude reference labels and
  environment rewards. The final view has the terminal screenshot. The
  expanded view adds up to two earlier ones (Astra and Sonnet only).
- **Rules.** Same criteria, evidence and binary format; only the
  instruction for the uncertain case changes. A certification zero covers
  both observed failure and insufficient confirmation. Each execution
  gets two fresh calls per rule and view, averaged. Lead = Claude −
  Qwen; rule effect = prediction lead − certification lead. 95% CIs come
  from a bootstrap over task pairs within benchmark. Controls: a fresh
  rewording of the instructions (reduction retained), a three-state rule
  in a fresh Astra/final batch, and fresh binary controls in that batch.
- **Source interventions.** Archived records were examined for all 59
  executions behind the Astra/final change. Two annotators, with a third
  adjudicating, located a relevant relation for 52 of 59. Observations
  were appended to the unchanged record, with re-presentation and
  partial-source controls, two repetitions per condition, Astra/final
  only. Two cases are reported. The census and other cases are in
  Supplement T.
- **References.** Human: AgentRewardBench expert completion labels.
  Functional: the benchmarks' saved rewards, binarised.
- **Estimation.** Y_i is the paired reference difference and Z_i the
  paired judge difference. Repeated draws of 50 pairs without replacement
  from the 300 (100 labelled executions). β is fitted by regressing Y on
  Z within the 50. Baselines: β = 0 (direct) and β = 1 (equal weight),
  plus development-fit and label-splitting controls (supplement). Error
  is measured against the known full-cohort reference, so this is
  sampling risk within a fixed cohort.

## Results

- **Table 1 (Astra/final, 300 pairs).** Prediction: Qwen 18.33, Claude
  26.67, lead 8.33. Certification: 13.17, 14.50, lead 1.33.

  | Judge / view | P lead | Ct lead | Reduction [95% CI] | Share removed (our arithmetic) |
  |---|---|---|---|---|
  | Astra / final | 8.33 | 1.33 | 7.00 [3.67, 10.50] | 84% |
  | Astra / expanded | 7.00 | 3.33 | 3.67 [0.50, 7.00] | 52% |
  | Sonnet 4.5 / final | 6.00 | 4.83 | 1.17 [−2.33, 4.83] | 19% |
  | Sonnet 4.5 / expanded | 7.17 | 3.83 | 3.33 [0.17, 6.67] | 46% |
  | Kimi K2.5 / final | 9.50 | 7.50 | 2.00 [−1.17, 5.33] | 21% |

  The expanded view raises Astra's certification of Claude more than of
  Qwen (14.50 → 18.00 vs 13.17 → 14.67). So adding screenshots also
  moves the gap.
- **Table 2 (three-state, Astra/final, fresh batch).** Qwen 13.0 / 74.3 /
  12.7; Claude 14.3 / 62.5 / 23.2 (supported success / supported failure
  / unresolved).
- **Figure 2 (more systems).** Under Astra, the leads of Qwen, Claude and
  GPT-4o over Llama all shrink on the 206-task cohort. Under Sonnet the
  pattern is weaker, and "a few pairwise absolute gaps increase". Numbers
  are only plotted. The pairwise table is in Supplement S.
- **Table 3 (source additions, Astra/final, both repetitions agree).**
  Grid: original P (1,1) Ct (0,0) → with relation P (0,1) Ct (0,1).
  Laptop: record + button mapping P (0,1) Ct (0,0) → + identity P (1,1)
  Ct (0,0) → + identity and configuration P (1,1) Ct (1,1).
- **Table 4 (calibration, Astra/final Ct vs functional reference).**
  Signed errors before → after: Qwen −6.50 → −1.52, Claude −5.83 →
  +5.37, lead +0.67 → +6.89. The summed absolute score error halves
  (12.33 → 6.89) while the lead error grows tenfold (our arithmetic).
- **Figure 3 (50 pairs, human reference).** Regression MSE −16.9% to
  −36.9% vs direct in 10/10 settings. Leader identified in 48–62% vs
  40.7%. Coverage 94.2–94.7% vs 94.6%. In the system extension,
  regression beats direct "throughout" under both references. Equal
  weighting stays competitive in a few human-reference settings. Kimi
  had the smallest and least certain rule effect but still improved
  regression precision. The judge's value is task-level association, not
  a small raw gap error.

## Critique / open questions

- **Against the digest entry: at, slightly below on one point.** Every
  number in the entry is in the paper. "Removes most of a reported lead"
  drops the abstract's "can". It holds in one of five settings (Astra/
  final). Two others remove about half, and two remove a fifth with
  intervals spanning zero. The entry's Why also reads certification as
  the anchor rule ("require recorded support"), as if the removed lead
  were illusory. The paper does not say that. Under the human reference
  the lead is 10.67 points, nearer the prediction leads. The removal is
  what one judge does to a gap under one target, not evidence the gap
  was spurious.
- **"Ranking unchanged" is point estimates only.** No interval is given
  for the certification lead itself. At 1.33 points over 300 pairs it
  almost certainly includes zero. For a reader acting on the comparison,
  the ranking is no longer resolved.
- **The two source cases are illustrations, not rates.** 52/59 says a
  relation could be found. It does not say how often adding it changes a
  verdict, or in which direction. That census is in the missing
  Supplement T.
- **The calibration result is an arithmetic identity, shown once.** Gap
  error = error_B − error_A, so any per-arm correction that breaks
  correlated errors can worsen it. The general point is sound. How often
  it happens is not reported in the main text. The same identity explains
  [[literature/papers/kohli2026nine]]'s finding from the other side:
  errors correlated across judges defeat a vote, while errors correlated
  across arms help a difference.
- **The estimator is standard; the setting is the contribution.** Eq. (1)
  is the PPI++ / regression difference estimator (Angelopoulos et al.
  2023, 2026). What is new is applying it to a paired agent difference
  and fitting β on the same labels. Fitting β in-sample may explain
  coverage slightly below nominal. Results are within one fixed cohort
  of 300. New tasks, judge versions or agents are out of scope (§7.2).
- **Self-report in the record.** The judge sees the agent's reasoning
  trace. [[literature/papers/zhu2026who]] found that an agent's own
  report pulls a GUI judge toward "completed". Part of prediction's
  higher endorsement may come from that. No ablation removes it.
- **Vendor overlap, untested.** Sonnet 4.5 judges Claude 3.7 Sonnet, and
  Sonnet/final shows the smallest rule effect. The paper does not
  examine judge–agent affinity.
- **Dated agents.** Qwen2.5-VL-72B and Claude 3.7 Sonnet are 2025
  executions. Endorsement rates are low (13–33%). Under Astra/final
  prediction, at least 55% of tasks are joint non-endorsements (our
  arithmetic, 100 − 18.33 − 26.67), and they contribute nothing to the
  gap.
- **Most controls are unreadable.** The wording control, missing-verdict
  sensitivity, Figure 2 numbers, coverage tables, calibration frequency
  and the runnable estimator are all in a supplement that is neither in
  the PDF nor attached on arXiv.
- **Neighbours.** [[literature/papers/liu2026silent]] showed a re-grade
  is a new measurement. Here a rule change on the same records is one
  too. [[literature/papers/zhang2026llmasajudge]] located a judge's
  operating point in weights × prompt × domain. This paper adds the
  decision rule for the uncertain case and shows it acts per arm.
  [[literature/papers/sheshanarayana2026do]] and
  [[literature/papers/bounite2026attributing]] argue for an explicit
  third verdict. Table 2 shows that verdict's share can differ by arm.
  [[literature/papers/xia2026does]] asks whether the judge's packet
  carries what the evaluation needs. Table 3 is a worked case where it
  did not.

## Trust signals

- **Credibility:** 3.
  - For: public, fixed executions, so the main tables are reproducible
    in principle. Bootstrap CIs over task pairs within benchmark. A
    wording control. Three judges and two views. An established
    estimator, evaluated by repeated sampling against a known cohort
    reference, with coverage reported beside MSE. Limits stated plainly
    (§7.2). UCSD and Harvard affiliations.
  - Against: a 7-page preprint, not peer reviewed. Two of four authors
    are independent researchers. No code. Every control and full table
    is in a supplement that is not public. The source result is two
    cases. The calibration result is one example.
  - Not 4: nothing released, and the supplement carrying the controls
    cannot be read. Not 2: the core claims rest on public data and
    simple, checkable arithmetic, with intervals.

## Follow-up

- **Relevance:** 4.
  - It is the graph's first treatment of the *difference between arms*
    as the estimand of a judged comparison. It also brings the first
    prediction-powered estimator, which uses a small labelled paired
    sample plus judge outputs on everything. That is material new
    evidence for [[concepts/hce-evaluation]]'s keep decisions, which
    are paired comparisons.
  - It extends [[concepts/programmable-evaluator-oracle]]'s operating
    point to include the judge's rule under uncertainty. It gives
    [[concepts/evidence-gated-completion]] a worked case: the evidence a
    verdict needs is a relation between requirement, object and
    observation, not volume.
  - Not 5: web agents rather than research agents, one main agent pair,
    and the controls are unavailable.
- **Checks a future reader can run cheaply.**
  - AgentRewardBench's expert labels and rewards are public. Recompute
    the human- and functional-reference leads (10.67, 0.67) on the 300
    shared Qwen/Claude tasks. Check how many pairs are discordant.
  - If the supplement appears: Supplement F.10 for how often per-arm
    calibration worsened the gap, and Supplement T for the 52-relation
    census.
- **Candidates** (cited, not yet in the graph):
  - Lù et al. 2025, AgentRewardBench (COLM 2025, arXiv 2504.08942).
    Now a candidate from four notes (im2026when, xia2026does, zhu2026who,
    this one).
  - Angelopoulos, Duchi and Zrnic 2026, PPI++ (Annals of Applied
    Statistics 20(3)), and Angelopoulos et al. 2023, Prediction-powered
    inference (Science 382). The estimator behind result 5.
  - Lee et al. 2026, "How to correctly report LLM-as-a-judge
    evaluations" (ICML 2026, PMLR 306). The per-arm correction that
    Table 4 shows failing for a difference.
  - Khalifa et al. 2026, "Gaming the Judge: unfaithful chain-of-thought
    can undermine agent evaluation" (arXiv 2601.14691).
  - Xue et al. 2025, "An illusion of progress? Assessing the current
    state of web agents" (COLM 2025; WebJudge).
  - Shi et al. 2026, AJ-Bench (Findings of ACL 2026), agent-as-judge
    gathering environment evidence.
