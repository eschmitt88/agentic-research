---
kind: paper
title: "How Much of a Harness Does a Strong Agent Need for Autonomous ML Engineering?"
authors: ["Kirill Brilliantov", "Alejandro Hernández-Cano", "Emmanuel Abbé"]
institutions: ["EPFL", "Apple"]
year: 2026
venue: "arXiv 2609.40303 (cs.AI), v1 2026-09-30, preprint, 45 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2609.40303"
code_url: null    # none named in the paper; exact MLE-bench task fixes are printed as diffs (App. A.2)
citations: null
source: "raw/papers/brilliantov2026how.pdf"
added: "2026-12-17"
relevance: 5
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/harness-prescription]]"
  - "[[concepts/evolutionary-expansion]]"
  - "[[concepts/context-proprioception]]"
  - "[[concepts/context-eviction-policy]]"
  - "[[concepts/file-as-bus]]"
tags: ["harness-design", "harness-comparison", "harness-vs-model", "minimal-harness", "single-session", "malena", "opencode", "mle-bench", "naturebench", "arbor", "aiscientist", "mlevolve", "scienceflow", "independent-rerun", "search-policy-ablation", "time-nudge", "resource-nudge", "compaction", "selection-gap", "glm-5.2", "kimi-k3", "deepseek-v4", "gemma-4", "open-weight-models", "own-harness-evaluated"]
---

# How Much of a Harness Does a Strong Agent Need for Autonomous ML Engineering?

## TL;DR

On 30 MLE-bench tasks with the model, GPU and 24 h budget held fixed, one
long coding-agent session with three small tools ("Malena") was level with
or ahead of four published ML-engineering harnesses on the two strongest
models. With GLM 5.2 it took a medal in **62.5%** of runs, against 47.1% for
the best of them. Search policies, delegation, skills, parallel workers and
reminders added nothing detectable on top of it, and two kinds of reminder
hurt. **On the weakest model the order flips:** with Gemma 4 31B, MLEvolve
beats the single session by 10.5 percentile points [6.4, 14.7].

This is the question of [[concepts/harness-prescription]] asked on this hub's
own setting, and an outside rerun of three harnesses the hub leans on
(AiScientist, Arbor, MLEvolve). Three limits: Malena is the authors' own and
no code is named; all models are open-weight, with **no Claude, GPT or
Gemini**; and most ablations use one model, 3–4 seeds and no correction for
the number of comparisons.

## Claims

- Giving the model a shell and files instead of a chat interface is "by far
  the largest effect we measure" (§1).
- Once that is in place, no further intervention tested improves performance
  significantly (§4, App. C.6).
- Malena "matches or beats every harness on every tested pair", with Gemma
  as the stated exception (§5.1).
- Weaker models "still benefit from hand-crafted workflow priors", and a
  plain loop closes the gap as agentic ability grows (§1, App. G.2).
- Offered as hypotheses, not results: post-training inside coding agents
  replaces the scaffolding, and the harness "is not where the durable
  advantage lives" (App. G.2).

## Methods

- **Malena.** One OpenCode 1.15.6 session for the whole budget, re-prompted
  with the remaining time whenever a turn ends. It adds a submission
  registry, a `system` tool (hardware use and time left) and background-job
  tools. It is minimal, not bare: there is a command whitelist, a memory
  watchdog, and a 10-minute cap on foreground commands when job tools are on.
- **Ladder of ablations (§4).** Chat script-writing; one-production-run agent
  sessions ("Oneshot"); Oneshots chained by Chain, Greedy, UCB1 or Best-of-N;
  Malena; Malena plus delegation, three parallel workers or broadcast. Extra
  arms add time and resource nudges, a Hugging Face search tool, validation
  guidelines and eight ML skills (App. C.6).
- **Outside harnesses (§5).** MLEvolve, AiScientist, Arbor and ScienceFlow,
  as released plus bug fixes, at maximum reasoning effort (one exception
  below).
- **Setting.** 1×A100 80 GB, 12 CPU cores, 144 GB RAM. GLM 5.2 unless stated.
  29 tasks for most ablations, harder subsets of 14 and 10 for others, 30 for
  the harness comparison (four with repaired data). Mostly Medium
  difficulty: 5 Lite, 21 Medium, 4 High.
- **Scoring.** Any-medal rate and leaderboard percentile. "Self-select" is
  the agent's best-by-validation submission; "oracle" is the best on the
  hidden test.
- **Statistics.** 95% bootstrap over seeds with the task set fixed, paired by
  task. 3–4 seeds at 24 h, 6–10 for shorter arms.

## Results

- **Against published harnesses (Table 16).** Malena minus the other, paired,
  self-selected. \* = interval excludes zero.

  | Model | Opponent | Percentile | Medal rate (points) |
  |---|---|---|---|
  | Kimi K3 | Arbor | +4.3* | 0.0 |
  | | AiScientist | +8.6* | +7.8 |
  | | MLEvolve | +8.9* | +10.0* |
  | GLM 5.2 | Arbor | +10.5* | +16.7* |
  | | AiScientist | +8.4* | +15.4* |
  | | MLEvolve | +15.4* | +23.3* |
  | | ScienceFlow | +22.2* | +38.1* |
  | DeepSeek V4 Flash | Arbor | −2.7 | −5.6 |
  | | AiScientist | −0.6 | −1.1 |
  | | MLEvolve | +16.0* | +17.8* |
  | | ScienceFlow | +8.5* | +10.0* |
  | Gemma 4 31B | AiScientist | −0.7 | −2.2 |
  | | MLEvolve | **−10.5*** | −4.4 |

  Over the 13 pairings, Malena is clearly ahead in 9 on percentile and 7 on
  medals, and clearly behind in 1 and 0 (our count).
- **NatureBench (Table 2; 40 tasks, 8 h).** Share of tasks beating the
  published result: GLM 21.7% vs AiScientist 17.5% and MLEvolve 10.8%. Kimi
  26.7% vs **27.1%** and 11.7%. Level with AiScientist, ahead of MLEvolve.
- **Shell against chat (Fig. 2, read from the plot).** One GLM attempt: about
  21% to 37% medals. Kimi: about 32% to 43%. The gain is near zero for GPT
  OSS 120B, Agents-A1, Gemma and the DeepSeek previews.
- **Search policy does not matter (Table 5).** No pair among Best-of-N, UCB1,
  Greedy and Chain differs significantly. Malena beats all four on medals
  (+6.6 to +11.9) and two of four on percentile.
- **Against Best-of-N, by model (Table 8).** Malena's percentile edge is +4.5
  to +9.4 on DeepSeek V4 Pro, GLM and Kimi, none on V4 Flash (+1.2, n.s.),
  and **−4.0* on Gemma**, where its medal rate is still higher (+7.9*).
- **Selection gap (Table 6).** What is lost between the best submission made
  and the one chosen: Malena 1.9 percentile points, Best-of-N 6.8. The
  authors suggest one session keeps one validation split, so its scores are
  comparable. They did not test that.
- **What hurt or did nothing (Table 10; GLM only).**

  | Change to the base | Percentile | Medal rate |
  |---|---|---|
  | Scheduled time reminders at 25/50/75/90% | **−5.5*** | **−10.6*** |
  | Reminder when CPU or GPU use is under 50% † | **−7.8*** | −10.0 |
  | Three workers that can broadcast | **−7.6*** | **−22.4*** |
  | Three workers, no messages | +1.3 | −3.3 |
  | Encouraged subagents | −2.9 | −10.5 |
  | Eight ML-strategy skills † | −0.8 | −2.2 |
  | Remove job tools | +1.2 | +2.6 |
  | Remove job tools and `system` tool | −4.0 | **−8.9*** |

  † 12 h, 14 tasks, measured on top of the time reminders.
- **Compacting at 64K instead of 1M (Table 12; 10 tasks × 4 seeds).** Medals
  50.0% vs 57.5%, percentile 73.5 vs 77.1. Intervals overlap. 9.5 compactions
  per run on average.
- **Cost (Fig. 4).** Malena's modelled token cost with GLM is $12.12 a run,
  6.2× AiScientist's $1.95, nearly all of it re-read context. A 24 h A100
  costs $24–85, so the GPU still dominates. Cache use was modelled, not
  measured.
- **Time.** Quality rises fast for a few hours and flattens by 5–10 h.

## Critique / open questions

- **The weak-model loss is played down.** §5.1 says MLEvolve is ahead on
  Gemma "by mean estimate" with overlapping medal intervals. The paired
  percentile loss excludes zero (Table 16), which App. D.2 does say. The
  abstract mentions no exception.
- **The flip is between model families, not inside one.** Gemma also has a
  256K window against 1M for GLM, and the authors name this as a possible
  cause. MLEvolve calls the model through short, separate completions, so it
  never meets that limit. "Weaker models need structure" and "small windows
  break long sessions" are not separated here.
- **MLEvolve may be handicapped on GLM and Kimi.** On DeepSeek V4 Flash,
  dropping it from maximum to medium effort tripled its search steps (18.5 to
  62.8) and took medals from 0% to 25% on ten tasks. The authors adopted
  medium there only. The same check is not reported for GLM or Kimi, where it
  ran at maximum.
- **The tuning checks on rivals are weak evidence.** Arbor's two ablations
  have medal intervals of 0–50% and 0–100%. "None moved outcomes beyond
  noise" mostly describes the noise. No tuning of AiScientist is reported.
- **Development and headline tasks overlap.** Malena was ablated with GLM on
  29 of the 30 headline tasks, and GLM is where its lead is largest. The
  choice of tools does not look tuned to the score, since the job tools were
  kept although removing them did slightly better. The Kimi lead is smaller.
- **What the intervals cover.** Seeds only, with 3–4 per task. They say
  nothing about new tasks, and no multiple-comparison correction is
  mentioned for dozens of contrasts. The two reminder results are the ones
  this hub would reuse, and each rests on one model and one comparison.
- **"No benefit" is often "not detected".** Delegation's medal interval runs
  from −22 to +1 and parallel workers' from −15 to +8. Only the four search
  policies have intervals narrow enough (about ±6 percentile points) to rule
  out a large gain.
- **The harness comparison does not isolate components.** AiScientist loses
  with its file workspace in place. No arm removes that workspace, so this is
  not a counter-ablation to [[literature/papers/chen2026toward]].
- **Published figures are not contradicted directly.** AiScientist's 81.8%
  and Arbor's 86.4% are on MLE-bench Lite with other models. This set has 5
  Lite tasks in 30.
- **NatureBench is scored as best-of-run** against an endpoint the agent can
  query without limit, so it rewards attempts. MLEvolve made half as many
  calls (median 8 vs 16).
- **Contamination checks are sensible but partial.** Code similarity to 1,350
  public solutions shows no heavy tail. That rules out copying, not
  remembered strategy.
- **Earlier second-hand account confirmed.**
  [[literature/papers/pakhomov2026computewise]] cites this paper for "low
  utilisation reminders lowered scores" and "removing job tools made no
  difference". Both hold, the first on percentile only.

## Trust signals

- **Credibility:** 3. EPFL and Apple; large matched runs, paired intervals,
  negative results and tuning effort disclosed, limitations stated plainly.
  Held at 3: unreviewed, the authors' own harness wins, and no code,
  trajectories or per-task results are named as released.

## Follow-up

- **Relevance:** 5. The main evidence for [[concepts/harness-prescription]]
  on ML-research agents, this hub's dominant setting, and a same-budget rerun
  of [[literature/papers/chen2026toward]], [[literature/papers/jin2026toward]]
  and [[literature/papers/du2026mlevolve]], all scored 5 here on their own
  numbers.
- **What would change this note:** an outside rerun with Claude Opus or
  GPT-6; MLEvolve at medium effort on GLM; a weak model with a 1M window; the
  reminder arms on a second model.
- **For this box (our inference).** A single long session that can ask for the
  time left is the baseline an `/experiment` chain should beat. Do not add
  mid-run reminders about time or idle hardware without testing them.
- **Candidates** (cited, not in the graph):
  - Zhao et al. 2026 (ScienceFlow, arXiv 2608.14354), the fourth harness
    here.
  - Sghaier et al. 2026 (arXiv 2607.03691): 35 releases of coding harnesses
    on a fixed model, no significant SWE-bench gain. *Read since (2026-12-21):
    [[literature/papers/sghaier2026dont]]. It is one harness (Qwen Code), one
    mid-strength model and 50 tasks run twice; a gain of up to about 7 points
    is not ruled out.*
  - *ScienceFlow is also in the graph since 2026-12-21:
    [[literature/papers/zhao2026scienceflow]].*
