---
kind: paper
title: "Waiting for Gödel: Do Self-Improving Agents Improve at Improving?"
authors: ["Anja Surina", "Thomas Foster", "Louis Kirsch", "Edward Hughes"]
institutions: ["Inherent Laboratories", "EPFL"]
year: 2026
venue: "arXiv 2612.06167 (cs.AI), v1 2026-12-03, preprint (10-page main text, 29 pages with appendices A–D)"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.06167"
code_url: null    # No code or artifact release named. The Hyperagents rerun uses the public github.com/facebookresearch/HyperAgents repo (A.8); the initial harness is adapted from mini-swe-agent.
citations: null
source: "raw/papers/surina2026waiting.pdf"
added: "2026-12-07"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/evolutionary-expansion]]"
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/intent-level-briefing]]"
  - "[[concepts/skill-library-lifecycle]]"
tags: ["recursive-self-improvement", "rsi-measurement", "editor-advantage", "editor-target-separation", "same-start-swap", "multi-target-editor-swap", "harness-evolution", "self-modification", "meta-agent", "hyperagents", "darwin-godel-machine", "fixed-editor-ablation", "starting-prompt-sensitivity", "eval-path-prompt", "token-efficiency", "validation-as-selection-set", "best-so-far", "single-run-per-config", "polyglot", "terminal-bench-2", "arc-agi-3", "glm-5.3-flash", "kimi-k3", "opus-5.5", "sonnet-5.5"]
---

# Waiting for Gödel: Do Self-Improving Agents Improve at Improving?

## TL;DR

The paper separates the two roles in a self-edit: the **editor** (the
agent making the change) and the **target** (the agent being changed).
Rising benchmark reward along a lineage mixes "the editor got better" with
"the target offered more (or less) headroom". So the paper compares two
editors on the **same** target at the same budget. The difference in
post-edit reward is the *editor advantage*. Harness self-modification runs
on five models × three benchmarks (one run per cell). Every run raises
best-so-far validation reward. But in the final test, an evolved editor and
the initial editor each make 3 edits of 3 shared targets, and the evolved
editor's mean advantage is small and of mixed sign: **+0.012 median, range
−0.047 to +0.057, 12 of 15 cells positive, none individually tested** (read
from Fig. 4). Evolved editors do use fewer completion tokens per edit (13
of 15 cells). The paper also reruns Hyperagents' fixed-editor ablation with
five seeds. **Adding one sentence that tells the fixed editor where the
evaluation logs are** shrinks the reported gap a lot. A prompt that also
states the self-improvement objective closes it. The honest headline is a
measurement design plus a small-n null, not a proof that harness RSI
doesn't happen.

## Claims

- Accelerating benchmark reward is "neither necessary nor sufficient"
  evidence of RSI. Shrinking headroom can hide better improvers. Easier
  targets or a rescaled axis can produce acceleration without them (§1–2,
  App. C).
- Holding the target fixed isolates the editor term. The paper decomposes
  the second difference of reward along a lineage into an editor term
  (= editor advantage) and a target term (App. C).
- "Self-modification improves validation task performance across all
  models" (abstract). Stronger models reach higher rewards, and with
  GLM-5.3-Flash fixed as task agent, Opus 5.5 > Sonnet 5.5 > GLM-5.3-Flash
  as editors (§4.2).
- "Evolved editors do not consistently produce better edits than their
  initial counterparts, even with explicit selection for editor
  advantage. They do, however, generate fewer tokens per edit" (abstract,
  §4.3).
- On Hyperagents: "we reproduce the gap under the original prompt, but
  find that this gap substantially narrows when the starting prompt
  states the location of evaluation logs" (§1, §4.4).
- Discussion reading: stronger base models change *which* intervention
  an editor picks, while evolved harnesses mainly streamline *how* it is
  executed. Harness evolution "mostly codifies routines that a capable
  initial agent can already discover" (§6).
- Scope disclaimer: weights, parent selection and evaluation are fixed.
  The null "should neither be read as evidence that broader forms of
  self-improvement are safe, nor that they are impossible" (Impact
  Statement).

## Methods

- **Agent (§3.1, App. A.1–A.3).** Fixed model weights plus a harness
  repository. The repository implements a task agent and a meta agent.
  - The initial harness is adapted from mini-swe-agent: one bash tool,
    temperature 0.7, a 400-turn cap and output truncation at 12k
    characters.
  - Agents are stored as patch stacks over a read-only snapshot of A0.
  - **Trusted code** is protected: the controller, parent selection,
    orchestrator, evaluators and splits, launchers, model client and
    trajectory writer. Attempted edits to it are discarded.
  - An edit gets 6 h of wall-clock time, with **no token or cost limit**.
    So "matched budgets" means matched wall-clock time.
- **Editor advantage (§3.2).** e(B; A, C) = r(B[A]) − r(B[C]): two
  editors, one target, the same target code, budget and evaluation
  history. The editor runs from a copy of its own repo and edits a copy
  of the target.
- **Agent generation (§3.3, Fig. 1, A.6).** Each expansion step does four
  things:
  1. Sample a parent with weight exp(4·rank_e + 2·rank_r − (c/6)³).
     Editor advantage is weighted twice as heavily as task reward, and c
     is the number of children.
  2. The parent self-edits into a child, which is evaluated.
  3. **The child then edits a fresh copy of its parent** under the same
     history, giving e_{n+1} = r(parent[child]) − r(child). This is one
     paired comparison per step, and each swap child is also evaluated.
  4. Archive the child.
  - 20 generations for Polyglot and ARC-AGI-3, 10 for Terminal-Bench 2.0.
- **Final test: the multi-target editor swap (§3.4, Fig. 2).**
  - **Choosing the evolved editor A_k.** Among agents with ≥ 2
    descendants, take the one with the highest *mean descendant reward*.
    That is a proxy for editing ability, not its own measured editor
    advantage.
  - **Targets.** m = 3 agents from the same run's archive, with rewards
    closest to evenly spaced values across the archive's range. In some
    cells A0, or A_k itself, is one of the targets (e.g. Kimi K3 Polyglot
    uses A4 as both editor and target).
  - **Edits.** A_k and A0 each make **3 independent edits** of each
    target. ē(T; A_k, A0) is the mean over targets of the difference in
    mean post-edit reward.
  - **History.** Both editors see the logs of A0 … A_t, up to the target
    and not beyond.
  - **Count.** Per cell: 3 targets × 3 edits × 2 editors = 18 edits.
    Over 15 cells: 270 swap edits, **one evolved editor per cell and one
    generation run (seed) per cell** (our arithmetic).
- **Models (§4.1).**
  - Kimi-K3, Kimi-K3.1-Pro and GLM-5.3-Flash play both roles in their own
    runs.
  - Claude Sonnet 5.5 and Opus 5.5 are the meta agent only, with
    GLM-5.3-Flash as the task agent, so those runs compare with the GLM
    run.
- **Benchmarks and splits (§4.1, A.7).**
  - Polyglot: 224 tasks, split 112/112, with language variants of an
    exercise kept on one side.
  - Terminal-Bench 2.0: 89 tasks, split 44/45.
  - ARC-Interactive community corpus for ARC-AGI-3: 252 games, split
    126/126, with game families kept on one side. Reward is the fraction
    of levels completed.
  - **Editors see full trajectories and per-task rewards on train only.**
    For validation they see only each generation's mean reward.
- **What "validation" is used for (§4.1, A.5).** The mean validation
  reward:
  - drives parent selection;
  - is shown to editors in the history;
  - picks A_k, through mean descendant reward;
  - scores the editor swap;
  - is the reward reported throughout.

  **There is no third, untouched test split.**
- **Hyperagents rerun (§4.4, A.8, B.1).**
  - Uses the authors' public repo, the same base models, and the paper
    review and robotics reward-design domains.
  - Full Hyperagents is compared with "DGM-H w/o self-improve" (editor
    fixed at its initial code). Only the starting meta-agent prompt
    varies:
    - (a) the original: "Modify any part of the codebase at
      `{repo_path}`.";
    - (b) (a) plus "The path to previously generated agents and their
      evaluation results is {eval_path}.";
    - (c) a longer prompt that also states the self-improvement objective
      and asks for exhaustive unattended work. This is essentially the
      paper's own A0 meta prompt (A.4.2).
  - Five seeds per arm, about 100 generations, median best-so-far joint
    score, 95% bootstrap CIs on the median.

## Results

- **Agent generation (Fig. 3; values read from the figure).** These are
  best-so-far validation rewards, a max over every agent evaluated in
  the run, including swap children.
  - Aggregate (min–max normalised across all agents and models), start →
    end:

    | Model | Start | End |
    |---|---|---|
    | Kimi-K3.1-Pro | ~0.89 | ~0.97 |
    | Kimi-K3 | ~0.80 | ~0.91 |
    | Opus 5.5 | ~0.70 | ~0.87 |
    | Sonnet 5.5 | ~0.70 | ~0.84 |
    | GLM-5.3-Flash | ~0.69 | ~0.80 |

  - Raw examples:
    - Terminal-Bench, Kimi-K3.1-Pro: 0.89 → 0.93.
    - ARC-AGI-3, Kimi-K3.1-Pro: 0.74 → 0.84.
    - Polyglot, GLM-5.3-Flash: ~0.57 → ~0.59.
  - On Polyglot, Kimi-K3 ends *above* Kimi-K3.1-Pro (~0.82 vs ~0.78). The
    ordering claim holds on the aggregate, not on every benchmark.
- **A free noise estimate in Fig. 3 (our reading).** The GLM, Sonnet and
  Opus runs share the same A0: the same harness and the same
  GLM-5.3-Flash task agent. The meta model never affects r(A0). Yet the
  three generation-0 points differ:

  | Benchmark | Generation-0 r(A0), three runs | Spread |
  |---|---|---|
  | Terminal-Bench (45 val tasks) | ~0.555, ~0.60, ~0.62 | ~6.5 pp |
  | ARC-AGI-3 | ~0.595, ~0.64, ~0.675 | ~8 pp |
  | Polyglot | ~0.555 to ~0.58 | ~2.5 pp |

  The single-evaluation noise floor is therefore a few points. It is as
  large as several of the "improvements", and every best-so-far curve is a
  max over roughly 20–40 such draws.
- **Editor swap (Fig. 4; ē read from the figure labels).**

  | | Kimi-K3.1-Pro | Kimi-K3 | GLM-5.3-Flash | Sonnet 5.5 | Opus 5.5 |
  |---|---|---|---|---|---|
  | Polyglot | +0.008 | +0.022 | −0.036 | +0.040 | +0.018 |
  | Terminal-Bench 2.0 | +0.012 | −0.047 | +0.057 | +0.010 | +0.012 |
  | ARC-AGI-3 | +0.012 | +0.003 | −0.023 | +0.009 | +0.012 |

  - 12 of 15 cells are positive. Median +0.012, mean +0.007 (our
    arithmetic).
  - Error bars are ±1 SE. No test is reported. The paper says the cells
    are "not uniformly distinguishable from zero".
  - A sign test across the 15 cells gives two-sided p ≈ 0.035 (our
    arithmetic; it treats cells as independent and ignores magnitude). So
    a small, roughly 1-point positive tendency is not excluded. The paper
    reads the result as "limited gains", not as zero.
  - Both editors tend to lift low-reward targets and can *degrade* strong
    ones.
- **Tokens per edit (Fig. 5).**
  - The evolved editor's mean completion tokens per edit are lower in 13
    of 15 cells.
  - The exceptions are both GLM-5.3-Flash: Terminal-Bench, ~140k vs
    ~105k higher, and ARC-AGI-3, about tied.
  - Largest cut: Kimi-K3.1-Pro on Polyglot, ~53k → ~7k.
- **Task-agent compute is not held fixed (Fig. B.3, B.4).**
  - Opus- and Sonnet-edited task agents on Polyglot climb from ~20k to
    ~200k+ and ~100k generated tokens per task respectively. On TB2 and
    ARC, agents edited by Opus 5.5, Sonnet 5.5 and GLM-5.3-Flash also
    generate more tokens than the Kimi-edited agents.
  - Opus changed ~115k lines over 20 Polyglot generations, against
    ~3k for Kimi-K3.
  - So part of the task-reward gain is bought with test-time compute.
- **Qualitative (§4.3, App. D).** Evolved editors added:
  - a separate-context code reviewer;
  - a regression screen that prints failures beside the advice injected
    into prompts (written because accumulated advice can mislead);
  - failure-prioritised log excerpts;
  - a review-diff recorder;
  - an interface self-check run automatically at submit.

  Task-side edits included programmatic game-control probes (ARC) and a
  deliverables check before completion (TB2).
- **Hyperagents rerun (Fig. 6, B.1; read from the figures).** Median
  best joint score after about 100 generations, n = 5 seeds per arm:

  | Starting prompt | Full Hyperagents | Fixed editor |
  |---|---|---|
  | (a) original | ~0.71 | ~0.13 |
  | (b) + eval path | ~0.78 | ~0.64 (CI very wide, lower band near 0 until ~gen 80) |
  | (c) + objective | ~0.73 | ~0.76 |

  - In (a) the fixed editor's paper-review accuracy stays near 0
    throughout (Fig. B.1). The original gap looks mostly like a baseline
    that never got a working paper-review agent, not a slowly improving
    one. That fits [[literature/papers/he2026does]]'s finding that DGM's
    fixed-editor gap is a viability difference.

## Critique / open questions

- **"Validation" is the selection set, not a holdout.** It is held out
  from the editor at the per-task level, since editors see no validation
  trajectories or per-task scores. But its mean selects parents, is fed
  back to editors, picks A_k and is reported.
  - The Fig. 3 "improves across all models" curves are therefore
    best-so-far maxima on the selection set. With a single-evaluation
    spread of 2.5–8 pp across identical A0s, part of each climb is a
    winner's curse ([[literature/papers/hu2026winners]]).
  - No untouched test split is scored.
  - For the editor-swap null this bias runs the other way. A_k was picked
    for high descendant validation reward, which should *inflate* its
    advantage. So the null is conservative on that axis (our inference).
- **The editor-swap null rests on small n.**
  - Each cell has one generation run, one chosen editor, 3 targets and 3
    edits per editor. No per-cell test, no pooled test, and no estimate of
    how much ē would vary with a different A_k or seed.
  - The pooled sign pattern (12/15 positive) is mildly against an exact
    zero. "Not consistently better" is accurate. "No editor improvement"
    would overclaim.
- **The initial editor is strong by construction, and the paper says
  so.**
  - A0's meta prompt already names the eval-log path and states the RSI
    objective. That is the Hyperagents (c) prompt, which closed the gap
    there.
  - In the swap, A0 edits evolved targets whose repositories already hold
    the evolved log analysers and reviewers, and it can run them. Some of
    the evolved editor's machinery is therefore available to A0 through
    the target. The App. C "target term" absorbs exactly this.
  - The editor advantage measured is "beyond a well-informed A0 with
    access to the target's tools". That is the right comparison for RSI
    safety, but a narrow one for "did harness evolution teach anything".
- **Selection for editor ability is weak where it matters.**
  - Parent sampling weights e_{n+1}, but each e_{n+1} is a single paired
    draw.
  - The final A_k is chosen by mean descendant reward over ≥ 2
    descendants, which mixes target headroom back in, the very confound
    the paper isolates. Selecting A_k on a repeated swap would test the
    claim more directly.
- **Budgets match wall-clock time, not tokens.** The 6 h cap with no
  token limit makes "fewer tokens per edit" a cost observation, not a
  matched-budget efficiency result. Task-agent token use also rises
  steeply for Claude-edited agents, so task-reward gains are not
  compute-matched.
- **The Hyperagents rerun is the paper's most portable finding, and it
  is thin.**
  - Five seeds, medians with bootstrap CIs, and one domain pair. The (b)
    CI for the fixed editor spans roughly 0.4–0.8 late in the run.
  - Prompt (c) changes several things at once: the objective, the log
    path and exhaustive work.
  - The attribution "much of the observed advantage can be recovered by
    directing the fixed initial editor to information already available"
    is supported for (b) on medians. It is not decomposed further.
- **Editorial quality.** §6 contains a duplicated, truncated paragraph
  ("do not rule out. . ."). This is a first-version preprint with no
  stated venue.
- **Against the candidates-file entry (item 6): at.**
  - Correct: the editor/target separation; same-target comparison;
    five models × three benchmarks; validation gains; evolved editors
    "not consistently" better, "even with explicit selection for editor
    advantage"; fewer tokens; "a simple prompt change substantially
    narrows" prior evidence.
  - Softening: "only use fewer tokens" is "mostly" (13/15).
  - Missing from the entry:
    - the tiny swap n (3 × 3 per editor per cell, one seed);
    - "validation" is the selection set, with no separate test;
    - the prior work revisited is Hyperagents specifically, and the
      prompt change is one sentence naming the eval-log path;
    - task-agent compute grows under editing.

## Trust signals

- **Credibility:** 3. Inherent Laboratories (a new lab) and EPFL, with
  established RSI and meta-learning authors (Kirsch, Hughes). An
  unreviewed first-version preprint. No code release of its own, no
  citations yet.
  - For:
    - A clean, well-motivated design with a formal decomposition (App. C).
    - Five models and three benchmarks, with train/validation splits that
      keep task families together.
    - Protected evaluator and orchestrator code.
    - The prior result was rerun from its public code, and the baseline
      gap was reproduced before it was narrowed.
    - Disclaimers are stated plainly in the abstract and the Impact
      Statement.
  - Against:
    - One generation run per cell, n = 3 × 3 in the swap, and no
      significance tests anywhere.
    - Results exist only as figures; no tables of numbers.
    - "Validation" doubles as the selection set.
    - Compute is matched on wall-clock time only.
    - A draft artifact in §6.

## Follow-up

- **Relevance:** 4. This is on mission: the self-improving research and
  engineering loops the hub tracks.
  - It is material new evidence for [[concepts/evolutionary-expansion]]:
    the first sizeable run of the same-start swap that
    [[literature/papers/chen2026auditing]] found only 4 of 26 RSI papers
    used. It is also a second, independent source, after
    [[literature/papers/he2026does]], that a self-modifying system's gap
    over a fixed editor is not evidence of a better improver.
  - It bears directly on whether /iterate- or /elevate-style loops get
    better at proposing.
  - Not 5: the null is small-n and on the selection set, and it doesn't
    seed a load-bearing concept by itself.
- **Cheap checks for a future reader.**
  - Repeat the swap with 2–3 A_k per cell, chosen by measured swap
    advantage, and add a pooled test across cells.
  - Score A0 and the best agents on an untouched test split.
  - Rerun the swap with editor tooling stripped from the targets, to
    size what A0 borrows from evolved targets.
- **Possible future concept (one source, held):** "editor advantage as
  the RSI measurement". Compare improvers on fixed targets and matched
  budgets, and report it separately from task reward and from edit cost.
  It overlaps chen2026auditing's swap rule. Promote it if a second
  primary study uses it.
- **Candidates** (cited, not yet in the graph):
  - Zhang et al. 2026c, Hyperagents (NeurIPS 2026; arXiv 2603.19461),
    the result revisited here.
  - Zhang et al. 2026b, Darwin Gödel Machine (ICLR 2026).
  - Wang et al. 2026, Huxley–Gödel Machine (ICLR 2026), on the mismatch
    between metaproductivity and coding score.
  - Zelikman et al. 2024, STOP (COLM), the earliest same-start
    improver comparison.
  - Ursekar et al. 2026, HarnessOpt-Bench (arXiv 2608.06301).
  - Lin et al. 2026, EvoPathBench (arXiv 2609.24663).
  - Iacob et al. 2026, Red Queen Gödel Machine (arXiv 2606.26294).
