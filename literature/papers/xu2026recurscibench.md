---
kind: paper
title: "RecurSciBench: Benchmarking Recursive Self-Improvement in Data-Driven Scientific Research"
authors: ["Wenxi Xu", "Chuan Qin", "Zihan Wang", "Zixing Chen", "Le Zhang", "Jingbo Zhou", "Hao Wang", "Yuanchun Zhou", "Hengshu Zhu"]
institutions: ["Chinese Academy of Sciences (Computer Network Information Center, Data Intelligence for Scientific Innovation Lab)", "Baidu Inc."]
year: 2026
venue: "arXiv 2611.32508 (cs.AI), v1 2026-11-24, technical report (17 pages incl. two appendices)"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.32508"
code_url: "https://www.scihorizon.cn/SelfEvolution"    # online platform with tasks and leaderboard; whether task packages, scorers and adapters are downloadable was not checked
citations: null
source: "raw/papers/xu2026recurscibench.pdf"
added: "2026-12-01"
relevance: 3
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/evidence-gated-completion]]"
  - "[[concepts/selective-memory-retrieval]]"
  - "[[concepts/pass-at-k]]"
  - "[[concepts/skill-library-lifecycle]]"
  - "[[concepts/verified-memory-writes]]"
  - "[[concepts/evolutionary-expansion]]"
tags: ["recursive-self-improvement", "rsi-benchmark", "frozen-state-evaluation", "disjoint-evolve-test", "held-out-transfer", "cross-domain-transfer", "auto-generated-tasks", "llm-task-review", "evoscientist", "sia", "hyperagents", "internagent", "glm-5.3-flash", "shared-baseline", "within-noise", "no-significance-tests", "lesson-misapplication", "self-written-verifier", "single-backbone", "three-runs-per-task"]
---

# RecurSciBench: Benchmarking Recursive Self-Improvement in Data-Driven Scientific Research

## TL;DR

A four-agent pipeline (RecurSciPipe, built on GLM-5.3) turns raw
scientific datasets into paired tasks: a modeling task F, with held-out
targets, and a data-analysis task A built only from F's public training
data. LLM reviewers check that each pair runs and is scientifically
valid. The benchmark has 58 families across physics, chemistry,
earth/space and life sciences. 38 families (F + A) form the evolution
pool G-evolve, and 20 F tasks, five per domain, form the test pool
G-test. Four self-improving systems (EvoScientist, SIA in harness-only
mode, HyperAgents and InternAgent-1.5), all on GLM-5.3-Flash with frozen
weights, evolve on six source settings: all F, all A, or the F tasks of
one domain. That gives 24 evolved states. Each frozen state and its
initial state run on the same 20 test tasks, up to three valid runs each.

Four results matter for this graph:

1. **No overall gain is distinguishable from run noise, and the paper
   runs no test.** Δ* spans −3.34% to +2.62% (Tables 2–3). Using the
   paper's own Table S1 standard errors, none of the 24 overall changes
   reaches 1.96 SE. The largest is SIA-H A-evolved, z = −1.80 (our
   arithmetic). The text concedes this once: EvoScientist A-evolved
   "stays within test variation" (0.5053 ± 0.0058 → 0.5090 ± 0.0035).
2. **"Improves in all six" and "declines in all six" are each one
   baseline draw.** Each system's six evolved states are compared with a
   single initial measurement. SIA-H's initial, 0.5178 ± 0.0046, is the
   highest of the four systems. The mean of its six evolved states is
   0.5089, 1.9 initial-SEs lower. EvoScientist's six evolved states
   average 0.5102 against an initial of 0.5053 ± 0.0058, 0.84 SE higher
   (our arithmetic). One low or high initial draw moves all six signs
   together. The paper reads them as six results about the system.
3. **The one clear domain effect is a regression, and the cross-domain
   claim rests on a single cell.** Across the 96 domain cells (24 states
   × 4 domains), 8 exceed |z| 1.96 (our arithmetic). About 4.8 would be
   expected by chance if the cells were independent, which they are not.
   Seven of the eight are declines, six of them in life sciences, where
   EvoScientist's and HyperAgents' run-noise SEs are smallest
   (0.002–0.006). The strongest is
   HyperAgents evolved on physics, scored on life sciences:
   0.4993 → 0.4808, z = −5.2 (our arithmetic). That cell has a traced
   cause (result 4). The only positive cell beyond 1.96 is EvoScientist
   evolved on chemistry, scored on physics (+7.28%, z = 2.16). That is
   the cell behind the abstract's "benefit other domains even without
   measurable gains in the source domain".
4. **The case studies trace mechanism; the scores do not show effect
   size.** Rules learned in evolution reappear as behaviour on the test
   tasks:
   - HyperAgents' memory says "submit the simplest of candidates within
     one SE". On a three-fold CV task this makes two of three runs
     submit a climatology that ignores the conditioning weather.
   - EvoScientist's evolved verifier skill is written in 38 of 60 test
     runs, against 2 of 60 before evolution. It catches a bug on one
     task and does not help when the weak point is model choice.
   - A rule that "validation should mimic the scored evaluation" leads
     five of six physics runs to forward-extrapolation validation.
   - A "simple smooth models win on small data" lesson leads three runs
     to average a ridge into their tree ensembles on a life-science
     task.
   Under exchangeability, three evolved runs all landing on one side of
   three initial runs has probability 1/10 per task. That is about two
   such tasks per state by chance (our arithmetic). The traces show the
   rule acting. The run counts do not show that it mattered on average.

## Claims

- Self-improvement benefits vary by system and domain. Half of the 24
  evolved states have negative overall gains.
- Positive overall gains can coexist with regressions on a majority of
  test tasks. Every evolved state regresses on at least 8 of 20 tasks.
- Experience from data analysis (A) can improve modeling (F), even where
  evolution on F yields a negative gain (HyperAgents: −1.64% F → +0.55% A).
- Experience from one domain can benefit others without a measurable
  gain in its own domain.
- SIA-H's negative gains in all six settings "suggest poor
  generalization of its learned experience".
- Uneven transfer arises because source-task optimization makes
  particular choices persist beyond the conditions where they help.
  Agents should keep the conditions under which experience is useful,
  and evolved states should be evaluated on diverse tasks.

## Methods

- **Task construction (§3).**
  - SciDataProfiler writes a data profile covering schema, sampling
    structure and provenance.
  - SciTaskDesigner jointly designs F (held-out split, metric) and A (a
    bounded question about measurement semantics, dependence or
    uncertainty).
  - SciTaskBuilder builds the packages. A's inputs and grading come only
    from F's public training data.
  - SciTaskReviewer runs four execution checks: contract consistency,
    information isolation, executability via a reference solution, and
    scorer behaviour on varied submissions. It then runs three
    scientific checks on goal, input and evaluation validity.
  - Failures route back for redesign or rebuild, up to a repair-round
    limit.
  - The generator is GLM-5.3. **No human validation, no reviewer
    agreement and no rejection rate are reported.**
- **Splits (§4.1).** 58 families. G-evolve holds 38 F/A pairs (physics
  10, earth 10, chemistry 9, life 9). G-test holds 20 F tasks, 5 per
  domain. That is 96 tasks in total.
- **State and protocol (§4.2).**
  - The agent state is A = (R solutions, M memory, H harness,
    I improver, θ weights), with θ fixed.
  - A* is selected using only evolution-task information and frozen
    before testing.
  - Fresh copies of A0 and A* run on each test task, carrying nothing
    across tasks.
  - The test pool's held-out targets and scores are invisible to every
    system.
- **Update scopes (Table 1).**
  - EvoScientist: R, M, H.
  - SIA-H: R, H.
  - HyperAgents: R, M, H, I.
  - InternAgent-1.5: R, M.
- **Feedback during evolution is not uniform (App. A).** EvoScientist
  "receives no score computed on the held-out targets of source tasks".
  The other three read held-out-target scores on source tasks:
  - SIA-H: 2 per task.
  - InternAgent: up to 5, with self-reported results replaced by the
    adapter's scoring.
  - HyperAgents: 5 per task, used as archive fitness.

  HyperAgents' A* is the highest-fitness state "among the initial agent
  and valid archived candidates", so it could be A0 itself. Which state
  was picked is not reported.
- **Budgets.**
  - EvoScientist: one learning workflow per source task, AutoSkills
    capped at 400 steps.
  - SIA-H: 2 Target generations, 120 turns.
  - InternAgent: 6 ideas, 2 selected, up to 2 iterations, PromptEvolver
    off.
  - HyperAgents: 4 generations of 1 candidate each, with 400/120
    tool-call budgets.
  - Per test task: one A800, 15 cores, 96 GiB and 6 h, no network.
- **Metric (Eqs. 1–3).** Each run is normalized as q = e_ref / (e_ref +
  e*), where e is the gap to the metric's optimum. The reference
  solution scores 0.5 and the optimum 1. Δ* is the mean of per-task
  percentage changes in the run-mean q.
- **Runs.** "Up to three valid runs" per task per state. Tasks with a
  single valid run get an imputed variance (the mean over the same
  system and domain). Starred states drop one task with no valid run.
  The maximum is (4 initial + 24 evolved) × 20 × 3 = 1,680 test runs
  (our arithmetic).
- **Statistics.** Table S1 gives SEs of the means over run noise only.
  There are no tests, no intervals on Δ* and no placebo (A0 rerun
  against A0).

## Results

- **Within-type (all F → test F; Table 2).**
  - EvoScientist +1.42%, InternAgent +1.05%, HyperAgents −1.64%,
    SIA-H −3.34%.
  - Domain-level Δ runs from −5.56% to +4.83%.
  - Overall z: +0.84, +0.36, −1.27, −1.75 respectively (our arithmetic).
- **Cross-type (all A → test F; Table 2).**
  - EvoScientist +1.13%, HyperAgents +0.55%, InternAgent −0.13%,
    SIA-H −2.74%.
  - All four systems gain on physics (+0.42% to +5.46%).
- **Cross-domain (one domain's F → all test F; Table 3).**
  - EvoScientist is positive from all four sources (+0.39% to +2.24%).
  - SIA-H is negative from all four (−1.65% to −0.46%).
  - EvoScientist and InternAgent gain on physics from every source
    (+2.20% to +7.28%, +3.71% to +9.49%).
  - HyperAgents on physics: +5.09% from physics, −8.73% to −0.86% from
    the other three domains.
- **Physics vs life, across all 24 states (our tally from Tables 2–3).**
  - Physics Δ is positive in 18 of 24 states, life in 7 of 24.
  - Physics has the largest initial SEs. InternAgent's is 0.4847 ±
    0.0249, and its six evolved physics scores average 0.5071 (0.9 SE).
    So a domain-wide "physics gains" pattern is also consistent with
    low initial draws.
- **Win/loss.** W/L ranges from 7/13 to 12/8. Scores are continuous,
  so with no effect a state is expected near 10/10, with SD ≈ 2.2 on
  the loss count (our arithmetic). "Every evolved state regresses on at
  least 8 of the 20 tasks" is what no effect looks like.
- **Tokens per test task (input).** EvoScientist: 4.08M initial,
  3.54–4.69M evolved. SIA-H rises from 2.74M to 1.96–10.48M; the life-sourced
  state uses 3.8× while scoring lower. InternAgent sits at about 12–15M
  throughout. Evolution-phase cost is not reported.

## Critique / open questions

- **Against the digest entry: below.** Each claim in the Summary is in
  the paper. None is tested against noise:
  - **"Gains vary by system and domain."** The overall variation is
    within run noise (max |z| 1.80). Most of the system ordering is the
    position of each system's single initial measurement.
  - **"Positive overall gains coexist with per-task regressions."**
    True, and expected under no effect: about 10 losses of 20 at three
    runs, continuous scores. No placebo is run.
  - **"Experience can transfer across domains even with no measurable
    gain in the source domain."** One cell (EvoScientist chem → physics,
    z 2.16), the only positive one of 96 domain cells past 1.96. A
    traced mechanism backs it: forward-extrapolation validation on two
    extrapolation tasks.
  - **The Why's "regressions-under-positive-mean is why item 6's
    per-skill contract exists"** overreaches. These per-task regressions
    are not shown to exceed run noise. The updates are whole-memory and
    harness states, not per-skill edits.
    [[literature/papers/yi2026selfregressiontest]] stands on its own
    evidence, not on this paper's.
  - **"`evolutionary-expansion` under an HCE-like split."** The HCE half
    is right (see below). Only HyperAgents is archive-based evolution.
    The other three accumulate memory or skills, so
    [[concepts/skill-library-lifecycle]] and
    [[concepts/selective-memory-retrieval]] fit better.
  - **"Check run counts per cell given item 1."** Up to 3 runs per task
    per state, one shared baseline per system, no placebo. Scores are
    continuous, so [[literature/papers/zhang2026what]]'s floor problem
    (58% of cells unable to lose) does not apply. Its point that losses
    at k = 3 are mostly undetectable does.
- **The protocol is the contribution.**
  - Disjoint evolve and test pools.
  - A* chosen only on evolution information and frozen.
  - Fresh copies per test task, so nothing carries across test tasks.
  - Test targets never reach the improver.
  - A paired, same-task A0 vs A* comparison.

  This is the [[concepts/hce-evaluation]] split applied to
  self-improvement, and cleaner than single-run sealed splits like
  [[literature/papers/wang2026rsihub]]'s. What it lacks is what that
  concept's 10-27 rule asks for: baseline repetitions at least equal to
  each arm's, and a same-arm placebo
  ([[literature/papers/wang2026beneath]]'s seed-vs-seed point in
  [[concepts/pass-at-k]]).
- **The feedback asymmetry is uncontrolled.** The only system with no
  held-out-score channel during evolution (EvoScientist) is the only
  one never negative. The system reading scores after every generation
  (SIA-H) is negative in all six. Two systems are not a comparison, and
  point 2 of the TL;DR explains much of both. Still, it is the opposite
  of what "more oracle feedback, more improvement" predicts, and worth
  one controlled arm.
- **Task validity rests on LLM reviewers.** The seven checks are well
  specified, notably counterexample tests of metric tolerances and
  "numerically plausible but scientifically invalid" probes. But they
  are run by the same model family that built the tasks, with no human
  audit, no pass/fail counts and no rejection rate. The agents' backbone
  (GLM-5.3-Flash) is from the generator's family.
- **The reference sits at the agents' level.** Initial scores are
  0.49–0.52, about the reference's 0.5. The reference is a
  reviewer-chosen solution. So "0.5" means "matches what the generator's
  reviewer wrote", not expert level.
- **The case studies are the paper's best evidence for this graph.**
  Each names a stored rule, shows it applied, and gives the score
  consequence:
  - **The HyperAgents tie rule.** It was written after CV overstated
    source-task accuracy. On a test task, the CV had only three folds,
    so the "within one SE" trigger fired, and the rule removed the
    covariates the task conditions on.
  - **The EvoScientist verifier.** It confirms "that the predictions are
    computed as intended, not that the chosen model is accurate". That
    is the reproducibility-vs-validity split
    [[literature/papers/kim2026divergent]] found in materials screening.
  - **Selection is post hoc.** The tasks are chosen as the cleanest
    separations, and about 1 in 10 tasks per state separates cleanly by
    chance.
- **One backbone, 20 test tasks.** The authors list both limits. All
  four systems run through adapters that the authors wrote. How
  faithfully each adapter matches its system's native workflow is
  asserted, not shown.
- **Neighbours.**
  - [[literature/papers/zhang2026rsi]] counts the evolution-side cost
    that this paper omits.
  - [[literature/papers/he2026does]] finds DGM's edits undirected, with
    selection sufficient to explain archive curves. Here, too, evolved
    states carry rules that act on the test tasks without a measurable
    average gain.
  - [[literature/papers/srikanth2026recursive]] is the positive case for
    research agents. It selects on a private held-out score, has two
    checkpoints beating the base on four external benchmarks, and two
    of those four sit within about one SE.

## Trust signals

- **Credibility:** 3.
  - For:
    - A clean frozen-state, disjoint-pool, same-task paired protocol.
    - Per-cell means with run-noise SEs for all 28 states × 5 columns
      (Table S1).
    - Per-system evolution budgets and feedback channels stated
      (App. A).
    - Case studies that name the stored rule and the run-level scores.
    - A limitations section that names the two main limits.
    - CAS CNIC with Baidu.
    - A public platform with a leaderboard.
  - Against:
    - Not peer reviewed.
    - No significance tests. The headline "half negative", "all six"
      and cross-domain claims are within run noise or rest on single
      cells.
    - One backbone family, which also generated and reviewed the tasks.
    - No human validation or rejection statistics for the generated
      tasks.
    - At most 3 runs per task and a single shared baseline per system.
    - Code and task release only through a platform. Downloadability
      is unverified.
  - Not 4: no tests, no released code verified, LLM-only task
    validation. Not 2: the protocol is sound and the reporting is
    complete enough to recompute the noise check above.

## Follow-up

- **Relevance:** 3.
  - It is a frozen-state, held-out-transfer benchmark for
    self-improving *research* agents, and a useful protocol
    reference for [[concepts/hce-evaluation]].
  - Its traced case studies give [[concepts/selective-memory-retrieval]]
    and [[concepts/evidence-gated-completion]] concrete
    lesson-misapplication and verifier-scope instances.
  - Not 4: the headline transfer results are within run noise, so it
    adds no effect-size evidence for or against self-improvement. It
    repeats the shared-baseline pattern the graph already holds
    ([[literature/papers/wang2026rsihub]]).
- **Checks a future reader can run cheaply.**
  - On the platform, look for per-run scores. A seed-vs-seed placebo
    can be built from the initial state's three runs (run 1 vs runs 2–3)
    at no cost.
  - Check which HyperAgents archive member was selected as A* in each
    setting. If it was the initial agent in any setting, that state's Δ
    is pure noise.
  - Check whether the task packages and the four adapters are
    downloadable.
- **Candidates** (cited, not yet in the graph):
  - Gao et al. 2026, EvoAgentBench (arXiv 2607.05202), and Zheng et al.
    2026, SEAGym (arXiv 2606.17546). These are held-out transfer of
    evolved agents. Check whether either runs a placebo.
  - Lei et al. 2026, SkillEvolBench (arXiv 2605.24117), and Zhang et al.
    2026, SkillFlow (arXiv 2604.17308). Skill accumulation benchmarks.
  - Hebbar et al. 2026, SIA (arXiv 2605.27276), and Zhang et al. 2026,
    Hyperagents (arXiv 2603.19461). Two of the four evaluated systems,
    both cited in several notes with no note of their own.
  - Lyu et al. 2026, EvoScientist (arXiv 2603.08127). The only system
    here evolved without a score channel.
