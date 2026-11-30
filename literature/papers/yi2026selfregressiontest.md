---
kind: paper
title: "Self-Regression-Test: Persistent Behavioral Contracts for Skill-Evolving Agents"
authors: ["Xinjian Yi", "Rui Qian", "Xutao Mao", "Yingbo Zhou", "Boxue Yang", "Junming Liu", "Jiulin Cai", "Zhisheng Chen", "Jingyu Sun", "Yu Li", "Yuhe Wu"]
institutions: ["Southeast University", "Fudan University", "City University of Hong Kong", "Shanghai Jiao Tong University", "Tongji University", "University of Science and Technology of China", "University of the Chinese Academy of Sciences", "University of Manchester", "The Hong Kong University of Science and Technology (Guangzhou)"]
year: 2026
venue: "arXiv 2611.36802 (cs.AI), v1 2026-11-27, preprint (11-page main text, appendices A–V, 36 pages); no venue named"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.36802"
code_url: null    # the PDF names https://github.com/xinjian-Yi/SRT. Checked 2026-11-30, it holds only a README reading "stay tuning" (created 2026-11-21, size 0). The "anonymized artifact prepared for review" (App. V) is not public.
citations: null
source: "raw/papers/yi2026selfregressiontest.pdf"
added: "2026-11-30"
relevance: 4
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/skill-library-lifecycle]]"
  - "[[concepts/evidence-gated-completion]]"
  - "[[concepts/refusal-cost-symmetry]]"
  - "[[concepts/programmable-evaluator-oracle]]"
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/pass-at-k]]"
tags: ["skill-evolution", "admission-gate", "regression-suite", "behavioral-contract", "capability-erosion", "commit-repair-rollback", "trace-predicates", "negative-predicates", "llm-judge-ensemble", "persistent-vs-regenerated-tests", "matched-verifier-budget", "suite-size-confound", "candidate-conditioned-tests", "suite-refresh", "coverage-bound", "mutation-audit", "two-sided-audit", "same-family-blind-spot", "human-review-study", "lifelong-agentbench", "sealqa", "officeqa-pro", "internal-inconsistency", "code-not-released"]
---

# Self-Regression-Test: Persistent Behavioral Contracts for Skill-Evolving Agents

## TL;DR

SRT is an admission layer for skill libraries. An upstream operator
(EvoSkill, SkillRL, SkillOS or ALITA-G) proposes a skill edit. SRT
replays the skill's cached test suite against the candidate: 8 typed
predicates (outcome, trace, negative), each marked critical or warn,
synthesized by Claude Opus 4.7 from up to 64 past trajectories. All pass:
commit. Critical-failure fraction above β = 0.5: reject. Otherwise up to
K = 3 repair rounds against the same frozen suite, then commit or reject.
The suite is re-synthesized every 50 rounds. The policy is GPT-5.1.

Five results matter for this graph:

1. **The headline numbers are right, and the CIs are over episodes.**
   Retained accuracy rises 8.3–11.4 points and adaptation falls 0.8–1.5
   in all 12 benchmark × operator cells (Table 9). Table 1 is 3 seeds.
   The CIs come from a separate 5-seed re-run, by episode-level bootstrap
   stratified by seed. The proposal stream is held fixed between arms.
   So the interval is over tasks within 5 evolution streams, not over
   streams. Per-seed SDs are 0.2–0.6, so the effect is far outside
   seed noise, *if the numbers stand* (see 5).
2. **A one-shot judge at matched budget gets most of the gain.** In the
   six-cell attribution (Table 3), vanilla → SelfVerify-Once → SRT is
   97.4 → 103.3 → 106.3 micro-average CPI. One-shot verification takes
   5.9 of SRT's 8.9 points, **about two-thirds** (our arithmetic).
   Rejecting on a rerun of raw historical failures takes 4.7 (53%). SRT's
   margin over the best matched baseline is +2.0 to +4.5 CPI.
3. **"Persistent beats regenerated at equal budget" is 8 reused tests
   against 4 fresh ones.** The budget-matched regeneration arm makes 4
   tests per update so its cost equals SRT's 8 cached ones (Table 11).
   With 8 regenerated tests the arms tie: **CPI 120.0 vs 119.9**, at
   23.1% vs 14.0% overhead. So persistence buys the same result for about
   40% less verifier cost. It does not buy better detection at equal
   suite size.
4. **The clean persistence effect is that the candidate must not shape
   its tests.** Among repair-admitted versions, 9% regress with a frozen
   suite, 13% with tests regenerated from history per attempt, and **24%
   with tests conditioned on the candidate** (Table 13). Among all
   admitted versions: 6.0 / 6.8 / 8.9%. And a never-refreshed suite is
   the *worst* maintenance arm (coverage 0.71, CPI 116.4, Table 4).
   Persistent here means frozen within a cycle and refreshed on a
   schedule, not fixed forever.
5. **Several tables are inconsistent with the stated run structure.**
   The 5-seed paired differences in Table 9 equal the 3-seed differences
   in Table 1 in all 36 numbers. In Table 10, the 5-seed Vanilla and SRT
   means equal Table 1's 3-seed means in all six cells and three metrics,
   with different SDs. App. E says only Lifelong × SkillRL shares its
   first three seeds with the main study, and "all other attribution runs
   are separate". Also, the code repository is empty.

## Claims

- Aggregate safeguards (weight regularization, replay, the CPE
  rate-of-change regularizer) do not say which behavior an edit puts at
  risk. Per-skill assertions do, and give a decision object.
- Behavioral tests synthesized from a skill's history, reused across
  edits and frozen during repair, admit useful updates and block
  regressions.
- Persistence, not extra verification, explains the matched-budget gain.
- Trace and negative predicates catch regressions that outcome
  agreement hides (e.g. a dropped dedup helper).
- A coverage accounting bound: under a sound verifier, erosion ≤ 1 − Cov.
  The paper reads it "strictly as an accounting identity", not a
  guarantee.
- Generated tests help human reviewers: accuracy 54.8% → 84.6%.
- Stated scope: replayable, reversible, single-skill behavior. Joint
  multi-skill edits, stateful side effects and irreversible actions are
  outside it.

## Methods

- **Agent.** Frozen policy, mutable skill library, upstream evolution
  operator. SRT wraps the operator's proposals and never touches weights
  or the operator.
- **Suite synthesis.** Buffer of ≤ 64 trajectories per skill (reservoir
  sampling over retrievals; 41% of skills have fewer at the start).
  Synthesizer returns L = 8 entries of (paraphrased input, predicate,
  severity), with at least one negative from a failed run. Semantic
  outcome checks use a five-vote mixed-family judge (2 × GPT-5.1, 2 ×
  Opus 4.7, 1 × Llama-3.1-405B), temperature 0.
- **Truth source.** Refresh reads only trajectories of the accepted
  version and drops any new predicate the accepted version fails. An
  outcome predicate is retired when a candidate matches the gold label
  but contradicts it.
- **Operations.** Edits 71%, additions 18% (admitted with no test), merges
  7% (must pass the union of suites), deletions 4%.
- **Benchmarks.** Lifelong AgentBench (1,000 rounds), SealQA and OfficeQA
  Pro (600 each), following Yu et al. 2026's lifelong protocol. Old tasks
  seed the library, new tasks drive evolution, and a held-out old-task set
  (500 / 400 / 400) is scored every 50 rounds. The task verifier is a
  program, exact match and an LLM judge respectively.
- **Retained accuracy is on held-out instances from the same
  distribution.** The retention set is listed apart from the old-task
  pool (4,120 / 1,480 / 2,050) and from the 400-task tuning split. The
  paper says audit and hidden-input splits are excluded from synthesis
  and repair. It does not say the same for the retention set, nor
  whether the 50-round retention evaluations enter the buffers. 86% of
  retention tasks are "covered", meaning they share a behavior cluster
  with a predicate input (Table 6).
- **Defaults** (β 0.5, K 3, L 8, T 50, buffer 64) were tuned once on
  Lifelong × SkillRL and fixed for all cells. Per-benchmark tuning moves
  test CPI by ≤ 0.4.
- **Metric.** CPI = A_ret + λ·A_adapt with λ = 1. The ranking holds for
  λ from 0.25 to 4.
- **Run counts.**
  - Main table: 3 seeds {7, 19, 42}.
  - CIs, attribution, 2×2: 5 seeds {7, 19, 42, 88, 137}, 300 proposals
    per cell.
  - Ablations, buffer and threshold sweeps, 5 × 5 backbone grid: 3 seeds,
    Lifelong × SkillRL only.
- **What the six-cell matched-budget comparison holds fixed.** The same
  300 proposals, the same five seeds, and judge and synthesizer
  temperatures. The verifier-token budget is matched for SelfVerify-Once
  (original and candidate skill plus 8 trajectories, one judgment, no
  repair, no persistence, no typed predicates). Vanilla and Replay spend
  no verifier budget. App. C describes a "random control tests" arm that
  spends the same verifier calls on unlearned checks. **No table reports
  it.** So "separates the effect from extra computation" rests on
  SelfVerify-Once and the 2×2, not on a compute placebo.
- **The 2×2 (Lifelong × SkillRL, 5 seeds, identical proposals, same
  synthesizer, same typed predicate families, same repair loop).** Only
  two things switch:
  - tests: cached and frozen between 50-round refreshes (SRT, 8 tests),
    or synthesized afresh for each update (4 tests at matched budget, 8
    uncapped);
  - repair: on or off.

  The paper doesn't say whether the regenerated arm draws from history
  or from the candidate. Table 13 separates those two only inside the
  repair loop.
- **Audits.**
  - 600 curated mutations (300 harmful: over-specialization 108, tool
    substitution 96, dependency removal 96; 300 benign: refactor 104, bug
    fix 92, equivalent tool 104), excluded from synthesis and repair.
  - 150 natural proposals from the main runs, stratified by decision.
  - 60-skill seeded-bug history study.
- **Human study.** 18 SE graduate students, 1,080 judgments, Latin
  square, ground truth from the execution audit.
- **Off-policy replay** on 204 skill-modifying PRs from one unnamed public
  repository.

## Results

- **Main table (Table 1, 3 seeds; Table 9, 5 seeds).**

  | | A_ret V → SRT | A_adapt V → SRT | Erosion V → SRT | ΔCPI [95% CI] |
  |---|---|---|---|---|
  | Lifelong × SkillRL | 47.6 → 59.0 | 62.4 → 60.9 | 18.7 → 7.3 | +9.9 [8.7, 11.1] |
  | SealQA × SkillRL | 23.1 → 33.5 | 40.2 → 39.4 | 13.5 → 4.8 | +9.6 [8.4, 10.8] |
  | OfficeQA × SkillRL | 54.4 → 63.1 | 68.5 → 67.3 | 11.6 → 3.7 | +7.5 [6.7, 8.3] |
  | Mean of 12 cells | 42.6 → 52.4 | 55.1 → 54.1 | 13.9 → 5.0 | — |

  - Overhead 11.4–16.4% of wall-clock across cells (14.0% default).
  - Erosion is not defined operationally. A_ret + erosion differs between
    arms that start from the same library, e.g. SealQA × SkillRL 36.6 vs
    38.3, ALITA-G Lifelong 65.6 vs 66.6 (our arithmetic). So erosion is
    not simply start minus end.
- **Against replay and CPE (Table 2, Lifelong × SkillRL).** SRT 7.3
  erosion / 60.9 adapt against CPE λ = 0.7 at 7.9 / 49.1 and replay at
  13.1 / 58.5. SRT is better on both axes.
- **Attribution (Tables 3, 10; 5 seeds).**
  - Micro-average CPI: Vanilla 97.4, Replay 101.0, failure-set reject
    102.1, SelfVerify-Once 103.3, SRT 106.3.
  - SRT − SelfVerify-Once: +2.0 to +4.5, all CIs exclude zero after
    Bonferroni.
  - On Lifelong × SkillRL the steps are (our arithmetic): vanilla 110.0
    → typed persistent tests, reject only, 116.4 (+6.4) → add repair 119.9
    (+3.5). SelfVerify-Once with the same repair loop reaches 117.3.
- **The 2×2 (Table 11).**

  | Tests | Repair | Erosion | A_adapt | CPI | Overhead |
  |---|---|---|---|---|---|
  | Regenerated, 4/update | no | 9.2 | 57.4 | 114.5 | 12.3% |
  | Regenerated, 4/update | yes | 8.9 | 60.4 | 117.8 | 14.0% |
  | Regenerated, 8/update | no | 7.4 | 57.6 | 116.5 | 21.0% |
  | Regenerated, 8/update | yes | 7.1 | 60.8 | **120.0** | 23.1% |
  | Persistent, 8 | no | 7.6 | 57.7 | 116.4 | 12.3% |
  | Persistent, 8 | yes | 7.3 | 60.9 | **119.9** | 14.0% |

  - Across six settings the matched persistent − regenerated gap is +1.5
    to +2.8 CPI (Table 12).
  - The suite-size sweep (Fig. 11) gives persistent SRT at L = 4 a CPI of
    116.0. That is below regenerated-4-with-repair's 117.8. These come
    from different tables and seed sets, so read it only as "no sign
    that persistence wins at equal suite size" (our arithmetic).
- **Tests during repair (Table 13).** Regressing among repair-admitted:
  frozen 9%, regenerated from history 13%, conditioned on candidate 24%.
  No seeds or intervals are given.
- **Suite maintenance (Table 4).**

  | Strategy | Coverage | Erosion | CPI | Cost |
  |---|---|---|---|---|
  | Fixed (never refreshed) | 0.71 | 10.6 | 116.4 | 11.2% |
  | Append-only | 0.81 | 8.5 | 118.6 | 12.6% |
  | Periodic T = 50 (default) | 0.86 | 7.3 | 119.9 | 14.0% |
  | Every update | 0.89 | 6.9 | 119.7 | 23.5% |

  - Of behavior clusters protected at round 0, 78% are still covered
    after the last refresh. Carrying critical predicates across refreshes
    raises that to 91% (erosion 7.1, +0.6 points overhead).
- **Decisions (Table 16).** Micro-average commit 75.3%, repair 16.9%,
  immediate reject 7.8%, eventual reject 12.0%. Repair succeeds 75.4% of
  the time.
- **Ablations (Table 22).** No negatives: erosion +4.1. No paraphrases:
  +2.5. No severity: +1.1. Exact-match outcomes: erosion 6.9 but adapt
  54.1 and eventual reject 33.0%, which is filtering, not discrimination.
- **Hidden inputs (Table 23, 300 episodes).** Hidden pass 90.3% vs
  snapshot exact match 71.0%. The hidden inputs are "controlled lexical
  and order variants" plus ten older tasks per cluster. Predicate-only
  repair (answer withheld) gives 88.6%.
- **Audits.**
  - Curated 600: F1 0.90, false rollback 0.08, missed regression 0.11.
    SelfVerify-Once 0.81, failure-set reject 0.78, outcome-only 0.83.
  - Natural 150: F1 0.85 [0.79, 0.90] vs SelfVerify-Once 0.76.
  - The β sweep trades the two errors (Table 33): β = 0.3 gives 0.13 /
    0.08, β = 0.7 gives 0.05 / 0.17.
  - Missed regressions concentrate in over-specialization (0.14), where
    eight tests sample a narrowed trigger too sparsely.
- **Stress (Table 37).** Stateful side effects F1 0.74, irreversible
  actions 0.61. 10% reversed predicates push false rollback to 0.27.
- **Coupling (Tables 17–18).** Per-skill contracts leave 8.9% of
  two-skill shared-helper edits both broken. A joint fixture cuts that to
  3.1%. Capture falls from 71% at two skills to 52% at five.
- **Backbones (Table 34).** The same-family policy–synthesizer pair is
  the lowest cell in all 5 rows (114.1–115.8 vs up to 119.9).
- **Human review (Table 40).** Accuracy 54.8 (diff) → 67.1 (+ three
  trajectories) → 84.6 (+ suite). Median time 95 → 61 s.
- **Public PRs (Table 39).** 23 of 204 later needed a regression fix. The
  reject bucket holds 7 of 16 (43.8%) against 12 of 171 commits (7.0%).

## Critique / open questions

- **Against the digest entry: below.** The numbers it quotes are in the
  body. Three of its readings don't survive the appendices.
  - "Paired CIs excluding zero in all 12 cells" are 5-seed episode-level
    bootstraps whose means reproduce the 3-seed table to 0.1 everywhere.
  - "Separates the gain from rejection alone and from extra compute":
    rejection alone takes about half the gain, a one-shot judge about
    two-thirds, and the compute-placebo arm is described but never
    reported.
  - "Persistent tests beat regenerated tests at the same verifier
    budget" compares 8 tests with 4. At 8 each they tie. Its "supports a
    fixed control set" reading is contradicted by Table 4, where the
    never-refreshed suite is the worst arm.
- **The decomposition is useful even with discounted numbers.** It is
  the first source in the graph that splits a skill-admission gate's gain
  into "verify at all", "typed tests", "repair" and "how tests are
  produced", at a matched budget. The ordering is plausible: verification
  is most of it, repair adds about 3 adaptation points, and the
  test-production rule matters mainly in the repair loop.
- **Persistence is a cost result and an independence result, not a
  detection result.** The 2×2 shows the same CPI at equal suite size.
  What persistence buys is (a) amortized synthesis and (b) a grader the
  candidate cannot fit. (b) is the 9% vs 24% contrast, and it matches
  [[concepts/evidence-gated-completion]]'s "the worker that also judges
  its own gate relaxes it" (10-06).
- **What this says about /elevate's rotating control.** /elevate re-tests
  one accepted proposal per cycle, oldest first, against today's gates.
  Its controls come from a fixed pool and are never written by the cycle
  under test. So the 9%-vs-24% risk doesn't apply, and the paper gives no
  evidence that a fixed set beats rotation through a fixed pool. Three
  design points do transfer:
  1. SRT replays the whole suite on every candidate; one control per
     cycle is a suite of one.
  2. Never refreshing loses coverage; pinning critical items while
     refreshing the rest was best.
  3. SRT's audit is two-sided (harmful and benign edits), and its β
     sweep moves the two errors in opposite directions. /elevate's
     control uses accepted proposals only, so it sees drift toward
     strictness only, as its own text says.

  The paper itself can't clear /elevate's Gate 1: not peer reviewed, no
  released code, credibility 2.
- **Retention is in-distribution by design.** The held-out old tasks come
  from the same pools, and 86% share a cluster with a predicate input.
  The hidden paraphrases are controlled lexical and order variants. This
  tests "the skill still does what it did on tasks like these", which is
  what a regression suite is for. It is not out-of-distribution transfer.
- **CIs are over episodes inside fixed streams.** Holding proposals fixed
  across arms is the right pairing for "effect of the gate given a
  stream" (App. B.2 says so). It leaves out variance across evolution
  streams, which is the unit [[concepts/pass-at-k]] says to resample. With
  5 streams and effects 20× the seed SD this matters little here, if the
  numbers are genuine.
- **No label-shuffle or placebo arm.** The random-control-tests arm would
  be the compute placebo. It is missing. [[literature/papers/zhang2026what]]
  found a skill-gating rule's gain survives label shuffling on
  SkillsBench. Nothing here shows SRT's matched-budget margin would fail
  the same test.
- **Revision traces in a v1.** App. E says "earlier text quoted only the
  former as 'reject rate'" and "every rate in the paper is now re-derived
  from the run logs". Table 22 says "the previous version reported a
  rollback frequency from an earlier configuration". App. P mentions an
  earlier pilot. Table 23 says three seeds and Table 24 five for the same
  300 episodes. Table 16 slices a Lifelong-only audit by benchmark. Each
  is small. Together with the duplicated means they lower trust in the
  tables as independent measurements.
- **Model identities.** GPT-5.1 policy, Opus 4.7 synthesizer, Gemini 2.5,
  Llama-3.1-405B and DeepSeek-V3 in the grid. Token counts are in Table 20
  (about 15 kt per episode, our sum). Dollar cost is not reported.

## Trust signals

- **Credibility:** 2.
  - For:
    - Unusually complete design on paper: matched-budget baselines, a
      2×2, a two-sided 600-edit audit plus 150 natural edits, a human
      study, stated limits with measured stress cells.
    - Defaults tuned once on a disjoint split and transferred.
    - Many negative or bounding results reported (stateful 0.74,
      irreversible 0.61, five-skill capture 52%).
  - Against:
    - Not peer reviewed, no venue. Eleven authors across nine
      universities with personal email contacts. No major lab.
    - The named repository is empty ("stay tuning").
    - 5-seed means and differences reproduce 3-seed values exactly
      across 72 numbers, against the paper's own statement that most
      attribution runs are separate.
    - A described control arm (random tests) is never reported.
    - Revision language and seed-count mismatches in a v1.
    - Erosion is not operationally defined, and A_ret + erosion is not
      constant within a cell.
  - Not 3: the table duplication is a concrete internal inconsistency,
    and with no code it can't be checked. Not 1: authorship is
    verifiable and the design is checkable once artifacts appear.

## Follow-up

- **Relevance:** 4.
  - It is material new evidence for [[concepts/skill-library-lifecycle]]
    (a per-skill regression gate with matched-budget controls),
    [[concepts/evidence-gated-completion]] (a grader the candidate can
    shape admits more regressions) and [[concepts/refusal-cost-symmetry]]
    (a two-sided audit with an explicit β trade-off). It bears directly
    on `/elevate`'s control design.
  - Not 5: the setting is QA and tool-use benchmarks, not ML-research
    agents, and the numbers can't yet be trusted to the decimal.
- **Checks a future reader can run cheaply.**
  - If the repository fills, recompute Table 9 from per-seed logs and see
    whether seeds 88 and 137 move any cell mean.
  - Look for the random-control-tests rows.
  - Check whether the 2×2's regenerated arm conditions on the candidate.
    If it does, the 2×2 measures the Table 13 effect, not persistence.
- **Candidates** (cited, not yet in the graph):
  - Yu et al. 2026, "Do Self-Evolving Agents Forget? Capability
    Degradation and Preservation" (CPE). The lifelong protocol and
    erosion definition used here.
  - SEVerA (Banerjee et al. 2026, arXiv 2603.25111). Verified synthesis
    of self-evolving agents against formal specs.
  - Testora (Pradel et al. 2025) and CLEVEREST (Liu et al. 2025).
    Change-conditioned regression tests, the "tests derived from the
    edit" design SRT argues against.
