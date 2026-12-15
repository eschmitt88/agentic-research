---
kind: paper
title: "ASSAY: Testing Harness Edits Where the Agent Fails"
authors: ["Yang Meng", "Jiachun Li", "Qizheng Zhang", "Zhenya Liu", "Zhuokai Zhao", "Yuxin Chen"]
institutions: ["University of Chicago", "Massachusetts Institute of Technology", "Stanford University"]
year: 2026
venue: "arXiv 2612.17171 (cs.LG), v1 2026-12-10, preprint (8-page main text, 17 pages with appendices A–C)"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.17171"
code_url: "https://github.com/ymeng3/assay"    # Placeholder on 2026-12-15: the repository holds only a README saying the code "is being prepared". No code, logs or admitted harnesses.
citations: null
source: "raw/papers/meng2026assay.pdf"
added: "2026-12-15"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/skill-library-lifecycle]]"
  - "[[concepts/budget-as-ceiling]]"
  - "[[concepts/pass-at-k]]"
tags: ["harness-evolution", "accept-rule", "admission-gate", "paired-test", "on-off-continuation", "prefix-replay", "trigger-activation", "prefix-tree", "failure-localization", "sequential-test", "predictive-probability", "mcnemar", "beta-posterior", "held-out-states", "single-search-run", "webshop", "scienceworld", "appworld", "gaia2", "gepa", "skillopt", "meta-harness", "best-of-n", "qwen3.8-27b", "deepseek-v4.1-flash"]
---

# ASSAY: Testing Harness Edits Where the Agent Fails

## TL;DR

ASSAY improves the harness (prompts, notes, guards, action rewrites)
around a frozen model. Every edit has a **trigger** that says when it
acts. To test one, ASSAY replays a logged run up to the step where the
trigger first fires, then continues once with the edit and once without.
An edit that helps on the proposer's tasks must then pass the same paired
test on tasks the proposer never saw, checked after every five pairs.

Testing where the edit acts finds many more helpful edits: 27 of 31,
against 12 of 31 for comparing whole-run scores. **It does not keep
useless edits out.** It also admitted 6 of 11 edits with no measurable
effect, and the authors say the rule "does not control a frequentist
error rate". Three wins and no losses are enough to pass.

The headline (best of the evolution methods in all eight settings, 5.6
points above the strongest baseline on average) **rests on one search run
per method per setting, tested twice, with no intervals**. The direction
is well supported because it holds eight times. The size of any one
margin is not.

## Claims

- Run outcomes are poor evidence for both decisions in harness evolution:
  where to edit, and whether to keep the edit (§1).
- A rerun can pass along a path where the edit never acts, "and the pass
  is credited to the change" (§1).
- ASSAY returns the best harness among the evolution methods in all eight
  settings, "on average 5.6 points above the strongest baseline under the
  same rollout budget" (abstract).
- "Testing an edit where it acts keeps far more of the edits that help
  than comparing outcomes." "The cost is precision" (§4.3).
- Limits the authors state: ASSAY cannot improve a weak proposal, and it
  is "less suited to environments that cannot be restored from a logged
  prefix" (§5).

## Methods

- **An edit is (trigger, action).** The trigger is code that reads only
  the steps so far. The action adds a note, blocks an action or rewrites
  it. The proposer is the executor model itself.
- **Locate.** Run each task under 2–4 seeds. Merge a task's runs into a
  prefix tree. Rank the states where passing and failing runs part. Show
  the proposer the top 20 cases plus one per task with mixed outcomes.
- **Offline screen, no model calls.** Replay each trigger over the logs.
  It must fire on the failing run and not on its closest passing run.
  About 8 of some 53–60 proposals per round survive (read from Fig. 7a).
- **Local test (proposer's tasks).** Up to 20 states where the trigger
  fires, two on/off pairs each. Stop after 10 states if the mean effect is
  not positive. Pass if the posterior probability of a positive average
  effect is at least 0.9, with at least 4 states.
- **Admission test (held-out tasks).** At most 3 candidates per round.
  - *What is paired.* One state per held-out task: the first step where
    the trigger fires in a logged run of the current harness. From that
    state, one fresh continuation with the edit and one without. Both arms
    are new runs, so a lucky or unlucky logged outcome is not reused.
  - *The statistic.* Count rescues (off fails, on passes) and regressions
    (the reverse). Ties do not count. Admit when
    P = Pr[Bin(rescues + regressions + 1, ½) ≤ rescues] is at least 0.9,
    the mean difference is positive and there are at least 4 states.
  - *When it stops.* Check after each batch of 5, against a plan of 20.
    Stop when simulated completions of the plan agree with the current
    decision at least 99% of the time. A borderline candidate may continue
    to 120 states.
  - *What it controls.* The posterior probability that the average effect
    is positive, for one candidate. Not the false-admission rate, not
    repeated looks, not the number of candidates, and not the reuse of the
    same held-out tasks across rounds.
- **Edits that act from the first step** have no prefix to replay. They
  are tested as paired whole runs on the same tasks.
- **Branching means replay.** The environment is rebuilt by re-executing
  logged actions, not from a saved snapshot. How faithfully replay
  restores the state is not reported.
- **Evaluation.** WebShop (400 test tasks), ScienceWorld (224), AppWorld
  (168), GAIA2 (160), with Qwen3.8-27B and DeepSeek V4.1-Flash. Budget
  2,000 rollouts per search (1,400 on GAIA2). A continuation counts as one
  rollout. Each returned harness is run twice on the test set.
- **Baselines.** GEPA, SkillOpt ([[literature/papers/yang2026skillopt]]),
  Meta-Harness, and Best-of-N (ASSAY's proposer, one scoring pass per
  edit, no tests).

## Results

- **Main table (Table 1, checked against the PDF).** Margins are our
  subtraction.

  | Setting | Start | Best baseline | ASSAY | Margin |
  |---|---|---|---|---|
  | WebShop, 27B | 15.5 | 51.5 Meta-Harness | 60.0 | 8.5 |
  | WebShop, Flash | 39.0 | 53.5 GEPA | 58.6 | 5.1 |
  | ScienceWorld, 27B | 74.1 | 85.2 SkillOpt | 89.2 | 4.0 |
  | ScienceWorld, Flash | 81.2 | 89.3 SkillOpt | 92.4 | 3.1 |
  | AppWorld, 27B | 14.0 | 68.2 SkillOpt | 78.6 | 10.4 |
  | AppWorld, Flash | 40.3 | 78.0 SkillOpt | 83.1 | 5.1 |
  | GAIA2, 27B | 45.9 | 49.7 SkillOpt | 54.5 | 4.8 |
  | GAIA2, Flash | 52.8 | 57.5 GEPA | 62.3 | 4.8 |

  The margins average 5.7, not the printed 5.6. The lead over Best-of-N
  averages 10.9, not 10.7. Neither matters.
- **Rollouts used.** ASSAY spent 1,207–1,682, fewer than every baseline in
  7 of 8 settings. The exception is ScienceWorld 27B (1,477 against
  Best-of-N's 1,352).
- **The unchanged harness is noisy (App. B.1).** A failing task passes on
  a rerun 23.5% of the time on ScienceWorld and 28.8% on AppWorld. A
  passing task fails 17.8% and 21.5% of the time.
- **Audit of the admission test (Fig. 6).** 42 WebShop candidates that
  passed the local test, each also measured on the 400 test tasks:

  | Rule | Admits, of 31 with a significant gain | Admits, of 11 with no significant effect |
  |---|---|---|
  | Held-out on/off test | 27 | 6 |
  | Whole-run score, before vs after | 12, all above 20 points | 0 |

  None of the 42 had a significant negative effect.
- **Cost per decision (Fig. 7).** Held-out states per decision average
  16.0 (WebShop), 5.0 (ScienceWorld), 16.7 (AppWorld) and 10.0 (GAIA2).
  Replaying the prefix saves 35–52% of tokens per pair. The variance of
  the effect estimate is 0.07–0.54 of a whole-run comparison's.
- **Ablation (Table 2, 27B only).**

  | Variant | WebShop | ScienceWorld |
  |---|---|---|
  | ASSAY | 60.0 | 89.2 |
  | Random failures, no tree | 47.0 | 80.2 |
  | One run per task, no tree | 15.3 | 75.4 |
  | Paired whole runs, no replay | 50.1 | 82.3 |
  | Held-out test replaced by score before vs after | 53.4 | 84.2 |
  | Fixed 20 held-out states | 57.0 | 85.1 |

- **One run in detail (Fig. 5, WebShop 27B).** 23 candidates tested, 16
  stopped locally, 2 rejected on held-out states, 5 admitted. Test success
  goes 15.5 → 46.0 after the first two admissions and 60.0 after the next
  three.

## Critique / open questions

- **"Highest in all eight" is supported as a direction, not as sizes.**
  - The protocol evaluates one returned harness per method twice. No
    repeated search, no interval and no test is reported for Table 1.
  - Our rough standard error for a margin, from task sampling alone and
    treating the arms as unpaired, is 2.5–3.5 points on WebShop, 3.0–4.8
    on AppWorld and 3.9–5.6 on GAIA2. (The range covers the second test
    pass adding full or no information.) The two GAIA2 margins are about
    one standard error. WebShop 27B and AppWorld 27B are above two.
  - That leaves out the larger unknown, which is how much a *rerun of the
    search* would move each score. [[literature/papers/fang2026where]]
    reran four loops from the same root and got held-out standard
    deviations of 1.0–4.9 points on LoCoMo.
  - Eight wins of eight is still strong evidence that ASSAY is better on
    average. If the five methods were equal, one method leading every time
    would be very unlikely (our reasoning; it assumes the reported runs
    were not picked).
  - Table 4 gives the constants "as run in the formal round". Earlier
    tuning rounds, if any, are not described.
- **"Strongest baseline" leaves out the hand-written agent.** On AppWorld
  with Flash it scores 82.1, so ASSAY leads by 1.0 there, not 5.1.
- **The admission bar is low.**
  - 3 rescues and 0 regressions pass (P = 0.94). So do 5 and 1. A
    one-sided exact sign test gives those p = 0.125 and 0.11.
  - We simulated the printed rule. An edit with no effect is admitted
    about 9–15% of the time when 20–40% of pairs disagree by chance. An
    edit that nets +10 points where it fires (20% rescues, 10%
    regressions) is admitted about 39% of the time. Mean states used is
    about 16, which matches the paper's WebShop figure.
  - Fig. 6 shows the same thing. A cluster of admitted edits sits at a
    held-out estimate near 15 points and a test effect near zero.
- **The held-out estimate is not the gain to expect.** It is the effect
  where the trigger fires. One edit estimated at 60 points gave about 11
  on the test tasks (read from Fig. 6).
- **The audit's comparator is under-described.** The threshold for the
  before-vs-after rule is not given. It admitted none of the 11 no-effect
  edits, so it is the stricter rule. Part of "27 against 12" may be a
  looser threshold and not a better measurement. The variance figures
  (Fig. 7c) are the cleaner evidence for pairing at the state.
- **The ablation may compare one round with several.** The caption says
  each variant "runs one round". ASSAY's row is its full-search result. In
  Fig. 5 the same 60.0 arrives only after a second set of admissions, and
  the harness stood at 46.0 after the first. If the caption is literal,
  all three "whether to keep" variants beat ASSAY at one round. The paper
  does not say which reading is right. One run per variant either way.
- **The cost figures do not fully add up.**
  - Algorithm 1 runs both the proposer's and the held-out tasks under 2–4
    seeds every round. On WebShop that is at least 480 rollouts a round.
    Two rounds plus the tests in Fig. 5 would not fit in the 1,250
    reported. Some logging may be uncharged, or Fig. 5 may be another run.
  - ScienceWorld's average of 5.0 states means every decision stopped
    after one batch. With a uniform prior, we find that even 5 rescues of
    5 reach only about 0.95 agreement, below the 0.99 needed to stop. The
    paper does not say how a rescue is defined on its 0–100 score either.
- **Admitted edits are not tested together.** Up to three enter at once,
  each tested alone against the old harness. No admitted edit is ever
  removed.
- **Against the two notes on accept rules.**
  - [[literature/papers/fang2026where]]: both count repairs and
    regressions per item. Fang's rule first drops items that flip on a
    re-evaluation, then accepts on as little as one stable repair and no
    regression. ASSAY needs three, but filters nothing. ASSAY adds the point Fang lacks: it
    restricts the comparison to where the edit acts. It does not measure
    what share of its own accepted steps are noise beyond the 6 of 11.
  - [[literature/papers/jalaian2026your]]: ASSAY's simulated 9–15% false
    admission sits between Jalaian's one-run rule (45.8%) and fixed
    five-run Welch test (4.6%), near its test-after-every-run rule
    (11.4%). The settings differ (binary pairs against continuous scores),
    so this is a rough placement. Both papers peek. Only Jalaian measures
    what peeking costs.
- **Without branching.**
  - The paper's own no-replay arm, paired whole runs, scored 50.1 and 82.3
    against 60.0 and 89.2. The advantage is in the branch, as far as one
    run per arm can show.
  - `/iterate` changes a training recipe that usually acts from the first
    step. ASSAY treats such edits as paired whole runs too, so its gain
    does not apply there even in principle (our inference).
  - What is left is set out in [[concepts/budget-as-ceiling]]: an
    activation check, and counting wins and losses per item.
- **Against the digest entry (item 7).**
  - Summary: at the text. All numbers match the paper. It leaves out that
    each cell is one search run with no interval, and that the hand-written
    agent is not counted as a baseline.
  - Why: slightly above. The activation confound is real and is the
    paper's contribution. But "complements `fang2026where` on accepted
    gains that are noise" suggests a rule that filters noise, and this one
    admitted 6 of 11 no-effect edits. The branching requirement is right.

## Trust signals

- **Credibility:** 3. Chicago, MIT and Stanford preprint; the code link is
  a placeholder; headline numbers from single searches.
  - For:
    - Three current baselines under one budget, model and starting harness.
    - An audit of its own gate against 400-task effects, with the false
      admissions reported.
    - The authors state that the rule has no frequentist guarantee.
    - Constants, prompts, set sizes and token costs are tabulated, with
      estimated entries marked.
  - Against:
    - No repeated searches and no intervals on Tables 1 and 2.
    - Ablation rounds and rollout accounting are unclear.
    - The Zhou et al. (2026) reference still carries a drafting note:
      "no paper of that name was found ... confirm it is the intended
      reference". The bibliography was not fully checked.

## Follow-up

- **Relevance:** 4. New evidence on the accept step for harness and skill
  edits: where to measure an edit matters as much as which test is used.
  Not 5: the rule admits many null edits, and its main device needs a
  replayable environment, which this box's experiment loop lacks.
- **Checks once code is released.**
  - Repeat the search 3–5 times on one WebShop setting.
  - Run ASSAY and the ablation variants at equal rounds.
  - Rerun the Fig. 6 audit with both rules set to the same false-admission
    rate.
- **Candidates** (cited, not yet in the graph):
  - Liu et al. 2026, successive scale racing for harness evolution (arXiv
    2610.28815).
  - Qian et al. 2026, ParetoSaddler, uncertainty-aware promotion (arXiv
    2611.02079).
  - Lin et al. 2026, "Harness updating is not harness benefit" (arXiv
    2605.30621), also listed by fang2026where.
  - Lee et al. 2026, Meta-Harness (arXiv 2603.28052).
