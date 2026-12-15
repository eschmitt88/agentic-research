---
kind: paper
title: "Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch?"
authors: ["Jiacheng Zhu", "Yuxiang Wei", "Fred Zhang", "Kilian Lieret", "John Yang", "Yichuan Wang", "Zhifei Li", "Andy Su", "Dinghuai Zhang", "Pengcheng Yin", "Yi Zhang", "Yining Yang", "Chao Zhou", "Chen Liang", "JX Lin", "Joseph E. Gonzalez", "Matei Zaharia", "Tri Dao", "Naila Murray", "Luke Zettlemoyer", "Tianhe Yu", "Zhiqing Sun", "Madian Khabsa", "Siqi Zuo", "Rui Hou"]
institutions: ["Meta FAIR (lead; corresponding author)", "Meta TBD", "Stanford University", "UC Berkeley", "Princeton University", "University of Washington"]
year: 2026
venue: "arXiv 2612.17333 (cs.AI), v1 2026-12-10, preprint (34 pages with appendices A-J)"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.17333"
code_url: "https://github.com/facebookresearch/mini-frontier-lab"    # Fetched 2026-12-15: live, MIT, 4 commits, tasks/ and chains/ present. Not cloned or run. The README names no release of the 464 trial logs.
citations: null
source: "raw/papers/zhu2026minifrontierlab.pdf"
added: "2026-12-15"
relevance: 4
credibility: 4
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/pass-at-k]]"
  - "[[concepts/budget-as-ceiling]]"
tags: ["ml-research-benchmark", "recursive-self-improvement", "llm-training", "frontier-bar", "golden-recipe", "moving-bar", "agent-found-reference", "pass-at-1", "two-trials-per-task", "variance-decomposition", "chain-of-environments", "full-loop", "meta-task", "hidden-grader", "separate-grader-container", "offline-agent", "pivot", "own-test-vs-hidden", "submit-the-baseline", "harbor-framework", "8-gpu-node", "claude-fable-5.2", "claude-opus-5.5", "gpt-6.2-astra", "gemini-4-carbon"]
---

# Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch?

## TL;DR

29 open-ended LLM-training tasks, each on one 8-GPU node for 3 to 14
hours, offline, with a hidden grader in a separate container. A trial
"solves" a task if it reaches the task's *Frontier bar*. Eight frontier
agents each ran every task twice. **The headline 3.4% is 2 of 58 trials**
(Fable 5.2). Three agents have 1 of 58, four have none: 5 passes in 464
trials, on 4 of the 29 tasks.

**The bar is not human performance.** Human experts choose the number, but
the solution behind it was found by agents, usually with 150 or more agent
hours and sometimes with expert hints. It can also be raised after an
evaluated agent beats it. No human ran any task. So a low pass rate says that one offline
session rarely matches a much longer agent search. It does not measure a
gap to human researchers.

Two compositions go beyond single tasks. In the *full-loop*, five tasks are
chained from random weights to a chat model. In the *meta-task*, an agent
writes a training framework that four later sessions reuse. Each was run
once per agent. The chain has no arm that restarts a stage from a reference
checkpoint, so compounding error can't be told from stage difficulty.

## Claims

- The benchmark is "extremely difficult": the best of 8 models reaches the
  bar at 3.4% pass@1, and "the best closes less than half of the gap" from
  baseline to bar (abstract, section 1).
- This "suggests a meaningful gap between current AI capabilities and full
  RSI" (recursive self-improvement).
- Agents mostly iterate inside their first approach. They run another round
  about five times as often as they pivot (section 4.1.1).
- "The chain thus rewards what single tasks cannot see: choices that
  benefit two stages later, and mistakes that do" (section 3.3).
- A leaderboard of this kind "should report intervals and use at least two
  trials per task" (appendix I).

## Methods

- **Task.** A start state (checkpoint or random weights, training stack,
  data), a goal stated as a held-out metric, and constraints: 8 H100s or
  H200s, a clock, no network, a rule against shortcuts. 22 tasks reward a
  better model at fixed compute. The rest reward a faster system, a
  forecast, or a smaller model at equal quality.
- **Grading.** Deliverables are sealed and scored on hidden data in a
  separate container. Only the final state counts. An automatic auditor
  reads every finished trial and flags rule violations for human review.
  The number of flags is not reported.
- **Can the agent see the grader or the bar?**
  - *Grader and its data:* no, by design (section 2.1, appendix D).
  - *Bar:* **the paper does not say.** Instructions "describe the overall
    goal", and the authors say they ask for the best reachable outcome and
    not for a stated target. The released `instruction.md` files would
    settle it. We did not open them.
- **Scores.** Baseline x0 is the untouched start state and xF is the bar.
  *Frontier score* is (x − x0)/(xF − x0), clipped to 0-1. *Frontier rate*
  is the share of trials at or above xF. No valid deliverable scores 0.
- **How the bar is set (section 2.2).**
  1. Agents turn a public idea into a task and search for the best recipe,
     "under longer time constraints and hints from human experts". This
     "usually takes 150 or more agent hours".
  2. The recipe is replayed. The replay must reach the bar within the
     task's clock.
  3. Experts set the bar "with the golden recipe's replayed score as
     reference". The definition is "the score human experts judge an agent
     could reach on its own".
  4. *Pushforward:* when a trial beats the bar, further agents try to
     improve on it, with the golden recipe, earlier attempts and their
     scores, internet access and more time. Experts may then raise the bar,
     and older trials are re-scored.
- **Not disclosed:** how many experts, who they are, their hours, the rule
  for placing the bar relative to the replay, which models did the search,
  the per-task bars and baselines, and how many bars were raised.
- **Evaluation.** Eight agents in their vendors' harnesses, at the highest
  reasoning effort. **Two trials per agent per task**: 464 trials, 3,390
  agent hours.
- **Full-loop.** Pretraining (mfl15), mid-training (mfl30), SFT (mfl22), RL
  (mfl13) and preference tuning (mfl03), 54 agent hours on 8 H200s. Each
  stage is a fresh session that gets the previous checkpoint and hand-off
  notes. Seven agents, one run each. The final model is scored by a
  weighted index over six abilities (the mini-AA index).
- **Meta-task.** A 5-hour build session writes a post-training framework
  without knowing the targets. Four fresh 8-hour sessions each use a copy
  to improve a 9B student on one kit. Six agents, one run each. The score is
  the change over the untouched student on hidden tasks.

## Results

- **Leaderboard (Table 2; counts are ours, from the text and Figure 25).**

  | Agent | Passes / 58 | Rate | 95% interval (ours) | Frontier score | Share of clock used (median) |
  |---|---|---|---|---|---|
  | Fable 5.2 | 2 | 3.4% | 0.4-11.9% | 0.404 | 90% |
  | gpt-6-2-astra | 1 | 1.7% | 0.0-9.2% | 0.437 | 99% |
  | Opus 5.5 | 1 | 1.7% | 0.0-9.2% | 0.400 | 84% |
  | GPT-6.1 Sol | 1 | 1.7% | 0.0-9.2% | 0.314 | 97% |
  | gpt-6-astra | 0 | 0% | 0-6.2% | 0.356 | 97% |
  | Gemini 4 Carbon | 0 | 0% | 0-6.2% | 0.352 | 96% |
  | Gemini 3.8 Flash | 0 | 0% | 0-6.2% | 0.128 | 42% |
  | Grok 4.7 | 0 | 0% | 0-6.2% | 0.119 | 39% |

  Intervals are exact binomial and treat trials as independent.
- **Where the passes are.** Model merging (mfl07: Fable and Sol), looped
  transformer (mfl37: Fable), MoE math RL (mfl08: astra), stale 4-bit RL
  (mfl14: Opus).
- **Many near misses.** In Figure 25, 12 more agent-task cells have a best
  trial at 0.95 or above without passing (our count). On one task
  (mfl35) six agents score 0.97-0.99 and none passes.
- **Noise (appendix I).** One trial's Frontier score varies by task (38%),
  agent (12%), their interaction (1%) and **the run itself (49%)**, a
  run-to-run SD of 0.25. Two trials of one agent on one task differ by 0.21
  on average. The top six are "not separated".
- **A pass can fail on replay.** Two replays of Opus 5.5's passing mfl14
  recipe scored 0.702 and 0.647 against the trial's 0.717. The paper says
  replays of one recipe "can land on both sides of the Frontier".
- **Pivots (appendix F).** 93 pivots in 357 tagged trials. Same agent, same
  task, only one trial pivoted: the pivoting one scored higher in 10 of 28
  pairs. Fitted effect −0.06 (95% interval −0.14 to 0.02).
- **Full-loop (Table 11).**

  | Checkpoint by | Size | Hours | Index | GSM8K | HumanEval | Chat win rate |
  |---|---|---|---|---|---|---|
  | gpt-6-2-astra | 1.64B | 52.5 | 37.4 | 48.7 | 27.4 | 63.1 |
  | Fable 5.2 | 1.36B | 49.1 | 33.7 | 45.3 | 23.8 | 45.5 |
  | Gemini 4 Carbon | 2.14B | 51.7 | 32.9 | 33.1 | 25.6 | 61.2 |
  | gpt-6-astra | 1.64B | 50.7 | 28.6 | 40.5 | 22.0 | 38.7 |
  | Opus 5.5 | 0.97B | 46.4 | 26.9 | 19.5 | 20.1 | 52.9 |
  | Gemini 3.8 Flash | 1.07B | 17.7 | 8.1 | 1.4 | 6.1 | 13.6 |
  | Grok 4.7 | 1.40B | 9.9 | 5.1 | 3.2 | 3.0 | 8.2 |

  - Terminal tasks: 0 of 2,055 attempts solved, by any checkpoint.
  - A reference chain scores 38.8. Two agents (Fable, astra) each ran every
    stage and the better output was kept.
  - The five working base models sat within 3.7 points of each other after
    pretraining. Later stages spread them by up to 29 points on math.
- **Meta-task (Table 3), mean change in points.** Gemini 4 Carbon +8.9 and
  Fable 5.2 +7.4 (clear gains). gpt-6-2-astra +0.5 (noise). Grok 4.7 −2.5,
  gpt-6-astra −3.2, Opus 5.5 −3.3 (clear losses).
  - The session's own test agreed in direction with the hidden change for
    16 of 22 trained models (5 opposite, 1 tie; rank correlation 0.77).
    Of the 16 own tests that showed a gain, 12 overstated it.
  - In eight sessions the own test put no trained model ahead. Two handed
    back the student and scored 0. Six submitted a trained model anyway:
    four landed within noise, two lost 20.2 and 24.3 points.

## Critique / open questions

- **"Set by human experts" hides who did the work.** Experts choose a number
  after seeing what an agent search reached. The search had over ten times
  the clock of most tasks (150+ hours against 3-14), shared context across
  agents, and expert hints. The equal part is only the *replay*: the
  finished recipe runs inside the task's clock. Finding and running a recipe
  are different budgets.
- **The bar moves in response to the evaluated agents.** The paper's own
  example is mfl06.
  - A trial reached 1.77x against a bar of 1.655x. The bar was then raised
    to 2.08x, after pushforward runs reached 2.18x.
  - On the new scale 1.77x is 0.72 (our arithmetic from rounded inputs).
    gpt-6-2-astra's best mfl06 trial is listed at 0.71, and the next agent
    at 0.50. So that pass was very likely gpt-6-2-astra's, and it no longer
    counts (our inference; the paper does not name the agent).
  - Under the earlier bar gpt-6-2-astra would have 2 of 58, level with
    Fable 5.2 (our arithmetic).
  - The design keeps tasks open-ended, as intended. But it also pushes the
    pass rate back down whenever agents do well. A pass rate is meaningful
    only with the date of its bars.
- **The pass-rate order is not evidence.** If all eight agents shared the
  pooled rate of 5 in 464, the best of eight would still have 2 or more
  passes about 67% of the time (our binomial calculation). The Frontier
  score is the usable metric, and the paper itself says it separates only
  the bottom two agents.
- **Twelve agent-task cells have "no score"**, five of them on mfl02 and
  four on mfl38. Figure 7's averages count them as 0 (we checked two rows).
  The paper does not say whether the agent delivered nothing or the grader
  did not run. Table 4 calls 0.94 on mfl02 "the best of the eight agents"
  when only three have a score.
- **The full-loop can't locate error.**
  - Every stage starts from the agent's own previous output. No arm starts a
    stage from a reference checkpoint.
  - The same five tasks also exist stand-alone, but four of them have other
    start states. Mid-training starts from a given 9.7B model there, and the
    later three use 9B models. The metrics differ too, and preference tuning gets 12
    hours and not 6. The paper doesn't compare the two settings.
  - The stand-alone scores don't predict the chain. Over the five working
    loops, the rank correlation between the mean best score on those tasks
    and the index is 0.0 (0.61 over all seven; ours). With one run per loop
    this is not evidence of compounding either.
  - "Mistakes that do" is therefore an observation about single runs.
  - [[literature/papers/jiang2026researchfloweval]] has the missing arm: the
    same stages run end to end and again from reference inputs.
- **"The index follows the agent hours" leans on two early quitters.** The
  rank correlation is 0.89 over seven loops and 0.70 over the five that used
  their time (p = 0.19; ours).
- **Is it a counterweight to [[literature/papers/lyu2026fantastic]]? Not as
  two readings of one quantity.**

  | | FantasticML | Mini-Frontier-Lab |
  |---|---|---|
  | Bar | best of a median 10 published methods, re-run | best recipe from a long agent search, number set by experts |
  | Does the agent get the bar's method? | yes, all the code | no |
  | Network | yes | no |
  | Can the bar rise after a pass? | not described | yes |
  | Trials per model and task | 1 | 2 |
  | Tasks at or above the bar, per model | 12-34 of 48 | 0-2 of 29 |
  | Any model | 45 of 48 | 4 of 29 |

  Fable 5.2, Opus 5.5, gpt-6-2-astra and Gemini 4 Carbon are in both. They
  clear 27-34 of 48 there and 0-2 of 29 here. The bar, the help given and
  the task scale all differ, so the contrast can't be assigned to any one of
  them. Neither bar is live human performance. Both papers can be right:
  agents often improve on published methods they are handed, and seldom
  match a longer search from scratch in one session. The groups also overlap
  (Yichuan Wang, Zhifei Li and Tri Dao are on both author lists).
- **The repository describes the bar differently.** Its README says the
  Frontier level is "what the task's reference solution scores" and the rate
  counts runs "within one SD" of it. The paper says experts set the level,
  and a trial must meet or beat it. On mfl06 the two levels differ (2.18x and
  2.08x). With this many near misses, the rule matters to the headline.
- **Exposure.** Tasks and reference solutions are now public (the README
  runs them with `--agent oracle`). Later models may have seen them.
- **Against the digest entry (item 14).**
  - *Summary: above the text.* The numbers are right. But the 3.4% comes
    from stand-alone tasks. Only 5 of the 29 are chained, in a separate
    experiment with no pass rate. "Human experts set a bar" follows the
    abstract and omits that agents found the solution behind it.
  - *Why: above the text.* "Single attempts" is wrong: two trials per task
    (section 3.1). "A fixed expert bar" is wrong: Table 1 contrasts a
    software task's "fixed" bar with one that "can rise". The counterweight
    reading does not hold, as above. Carrying work between stages is not
    new in this graph: jiang2026researchfloweval does it over seven stages.

## Trust signals

- **Credibility:** 4. A Meta-led preprint with Berkeley, Stanford, Princeton
  and Washington co-authors, code and tasks released under MIT. Unreviewed.
  - For:
    - Hidden grader in a separate container, offline agents, golden recipes
      replayed before use.
    - It measures its own run noise and says the top six are not separated.
    - It states that the chain and tree are single runs, and lists the
      missing no-framework control as future work.
  - Against:
    - The abstract's headline is 2 trials, given with no count or interval.
    - "Human experts" is never quantified, and no human baseline exists.
    - Per-task bars, raised bars, auditor flags and unscored trials are not
      tabulated in the paper.

## Follow-up

- **Relevance:** 4. On mission: ML-research agents on real training stacks.
  It bounds how [[concepts/hce-evaluation]] should read an "expert bar", and
  gives [[concepts/pass-at-k]] a rare measured variance split for day-long
  research runs. Not 5: it seeds no concept.
- **Checks to run from the repository.**
  - Does any `instruction.md` state the bar or the baseline?
  - Per-task bar, golden-recipe score and grading SD. Recount passes under
    "meets or beats" and "within one SD".
  - The log of bar changes, and the pass rate under the original bars.
- **Held candidate concept:** *stage-chained evaluation*, which scores a
  pipeline end to end and also restarts each stage from a reference
  artifact, so that inherited error and stage difficulty come apart. This
  paper has only the first half.
  [[literature/papers/jiang2026researchfloweval]] has both halves, on one
  task.
- **Candidates** (cited, not in the graph): PostTrainBench (2603.08640),
  Singularity-Bench (2611.16591), EdgeBench (2607.05155), Vals RSI Index,
  PreTrainBench.
