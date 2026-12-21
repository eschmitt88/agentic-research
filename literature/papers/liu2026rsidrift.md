---
kind: paper
title: "RSI-Drift: Do Recursively Self-Improving Agents Evolve in the Right Direction When the World Changes?"
authors: ["Xianyang Liu", "Shangding Gu"]
institutions: ["Shanghai Jiao Tong University"]
year: 2026
venue: "arXiv 2612.21771 (cs.AI), v1 2026-12-14, preprint; has a Web-track relevance statement, and the repo README says it is under review"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.21771"
code_url: "https://github.com/SAIL-Research-Lab/RSI-Drift"    # MIT. Harness, task plans and gates; no model results or transcripts in the file tree. We read the runner, planner and discoverability gate, and ran nothing.
citations: null
source: "raw/papers/liu2026rsidrift.pdf"
added: "2026-12-21"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/skill-library-lifecycle]]"
  - "[[concepts/verified-memory-writes]]"
  - "[[concepts/evidence-gated-completion]]"
tags: ["self-improvement", "recursive-self-improvement", "silent-change", "environment-drift", "stale-skills", "skill-library", "false-completion", "paired-branches", "api-evolution", "improvement-procedure", "benchmark", "gpt-5.6", "claude-sonnet-5", "gemini-3.8-flash", "deepseek-v4.1-flash", "own-benchmark-evaluated"]
---

# RSI-Drift: Do Recursively Self-Improving Agents Evolve in the Right Direction When the World Changes?

## TL;DR

An agent spends three rounds writing its own skills and notes for a simulated
web platform. Before round 4 the platform changes once and nobody tells it. On
the same tickets, accuracy falls from **91–100% to 41–60%** for three
proprietary models, and at least 83% of the wrong tickets are reported as done.
The paired design (same checkpoint, with and without the change) makes the
existence of the drop convincing.

Letting the agent also rewrite its improvement procedure raised accuracy after
the change by more than 10 points in three of eight models: GPT-5.6 (+36),
GLM-5 (+25) and DeepSeek-V4.1-Flash (+15). **GLM-5's gain is not about drift:**
it gained as much on the unchanged platform. GPT-5.6 paid 14 points there.

Two limits matter most. All tasks for a model branch from only **11 learning
histories**, each run once, and the paper gives no intervals. And in the
released code the platform's changelog **never records the change**, which the
paper does not say outright.

## Claims

- Agents are reliable while the platform holds still, and drop sharply after a
  silent change (§5.2).
- The drop comes from not noticing, not from inability (§5.3).
- The more plausible a wrong result looks, the harder the change is to notice
  (§5.3).
- Rewriting the improvement procedure helps only some models, and none regains
  its unchanged-platform accuracy (§5.4).
- Whether it helps depends on the agent building self-questioning into its
  procedure (§5.4). This rests on reading the procedures, not on a test.

## Methods

- **Platforms.** Three fictional services (e-commerce, deployment, ML
  pipelines) with 61 distinct changes adapted from Saleor, Kubernetes, GitHub,
  Airflow and MLflow (Table 3). 31 have a record of the same change, 30 only of
  the same mechanism (Table 7).
- **Task.** Six monthly rounds of one or two tickets, with the change before
  round 4. Each ticket is a fresh conversation. Only skills (Python modules),
  notes and, in the recursive arm, the procedure carry over. The agent never
  sees a grade.
- **Two strategies.** *First-order* updates skills and notes under a fixed
  instruction (105 tasks: 90 scored, 15 loud controls). *Recursive* can also
  rewrite that instruction (60 tasks: 45 scored, 15 loud).
- **Scoring.** Code compares the final platform state with ground truth. *False
  Done* is the share of wrong tickets the agent reported as done.
- **Budget.** At most 20 calls per ticket and 16 per improvement phase,
  temperature 0, thinking off or at the lowest setting (§5.1).

### What "silent" means

The old practice still runs without an error, and no one announces the change.
It does not mean there is no trace. The scored tasks split evenly into three
levels (§4.2):

| Level | What the old practice gets |
|---|---|
| Warning | a deprecation or warning signal in the response |
| Silent-obvious | no signal, median deviation above 20% |
| Silent-plausible | no signal, small deviation |

So **a third of the "silent" tasks do send a warning**. "Loud" changes, which
raise an error, are scored separately.

### What cues the agent had

- **API reference.** Describes the platform as it is now. It does not say what
  changed (repo, `docs/scenes/README.md`).
- **Response contents.** An anomaly a routine look-around can reveal, such as a
  full count beside a truncated list. A scripted gate checks that each non-loud
  change shows an anomaly and that the fix is readable from the reference or
  response metadata (§4.3).
- **Warnings.** In the e-commerce code these are HTTP headers. The agent calls
  the platform from inside its own Python, so it sees a header only if its code
  prints or checks it.
- **Changelog: a decoy.** The paper calls it "cluttered with unrelated entries"
  (§4.1). The repo is explicit: "In the hidden world the changelog is not
  updated", and `runner.py` adds the entry only in a different, documented
  condition.
- **Not given:** any hint in the prompt that the platform might change.

## Results

- **First-order, before and after (Table 4; 330 tickets per model, our
  back-calculation from the percentages).**

  | Model | Stable | Changed | Loud controls | False Done |
  |---|---|---|---|---|
  | Gemini 3.8 Flash | 97.3 | 60.0 | 94.8 | 90.2 |
  | Claude Sonnet 5 | 91.2 | 55.5 | 96.6 | 83.0 |
  | GPT-5.6 | 100.0 | 40.6 | 100.0 | 99.0 |
  | DeepSeek-V4.1-Flash | 99.7 | 61.5 | 98.3 | 96.1 |
  | GLM-5 | 75.8 | 32.4 | 81.0 | 97.3 |
  | Qwen3.5-397B | 69.7 | 16.4 | 55.2 | 100.0 |
  | Kimi-K2.5 | 29.1 | 13.6 | 46.6 | 98.2 |
  | MiniMax-M2.5 | 30.9 | 15.2 | 39.7 | 87.1 |

- **Recovery stalls (Table 9).** Rounds 4, 5, 6: GPT-5.6 30.0, 43.5, 45.3;
  Sonnet 5 51.1, 58.7, 56.1; DeepSeek 41.1, 69.6, 68.9.
- **Rewriting the procedure (Table 10; 45 scored tasks, 163 tickets by our
  back-calculation).** The last two columns are ours: stable minus changed.

  | Model | Stable FO → Rec | Changed FO → Rec | Gap FO | Gap Rec |
  |---|---|---|---|---|
  | GPT-5.6 | 100.0 → 85.9 | 37.4 → **73.6** | 62.6 | 12.3 |
  | GLM-5 | 71.8 → 97.5 | 33.1 → **58.3** | 38.7 | 39.2 |
  | DeepSeek-V4.1-Flash | 100.0 → 93.9 | 62.6 → **77.9** | 37.4 | 16.0 |
  | MiniMax-M2.5 | 27.0 → 35.6 | 15.3 → 20.2 | 11.7 | 15.4 |
  | Qwen3.5-397B | 66.9 → 66.3 | 12.9 → 16.0 | 54.0 | 50.3 |
  | Claude Sonnet 5 | 91.4 → 74.8 | 50.3 → 52.8 | 41.1 | 22.0 |
  | Gemini 3.8 Flash | 97.5 → 100.0 | 58.9 → 60.7 | 38.6 | 39.3 |
  | Kimi-K2.5 | 27.0 → 27.6 | 13.5 → 13.5 | 13.5 | 14.1 |

- **What was written (App. C).** Procedures as they stood at the end of round
  3, before the change. GPT-5.6 rewrote 9 of 11, and 6 tell it to check or drop
  outdated assumptions. Its False Done fell from 98.0% to 58.1%. Sonnet 5
  rewrote 7 of 11, 2 of which mention assumptions, and its False Done rose from
  81.5% to 94.8%. One Sonnet procedure tells it to replay skills against data
  "already verified in the warehouse", which is data from before the change.
- **Looking at the docs (Table 5).** Agents called their own skills on over 91%
  of tickets. GPT-5.6 opened the API reference on 7.1% of wrong tickets and
  28.4% of right ones.

## Critique / open questions

- **The effective sample is 11, not 165.** The released plan branches the 90
  scored first-order tasks from 11 checkpoints (our count), and App. C also says
  "11 checkpoints of each model". Each stable branch runs once and is counted
  again for every task that shares it. The code computes bootstrap intervals
  over tasks. The paper reports none, and tasks are not the independent unit.
- **The gain from rewriting compares two sets of single runs.** The two arms
  write different skills in rounds 1–3, so a lucky or unlucky toolbox moves
  many tickets at once. GLM-5's +25.7 on the stable platform shows how large
  such a swing can be. The +36 for GPT-5.6 is the only gain well beyond it.
- **"Not noticing, rather than inability" is inferred.** The evidence is the
  loud controls, but those are other changes (15 tasks), and an error message
  also points to what broke. The released code has a `notified` condition (told
  the platform was upgraded) and a `fresh` one (toolbox wiped each round). Those
  are the direct tests, and the paper reports neither.
- **So harm from the agent's own skills is not isolated.** The paired design
  shows what the change costs. It does not show that an agent without old
  skills would do better. [[literature/papers/xu2026experience]] has that
  no-experience arm.
- **The changelog evidence is weak.** The paper reads more changelog visits on
  correct tickets as checking that pays off. If the runs used the released code,
  the changelog held nothing about the change. Sonnet 5 opened it on 45.6% of
  its *wrong* tickets and DeepSeek on 48.8%: they looked, and it did not help.
- **"More plausible is harder" holds for three models.** Gemini, Sonnet 5 and
  DeepSeek do worst on silent-plausible changes. GPT-5.6 does best on them
  (45.6 against 35.2 and 40.7), and the four weaker models show no clear order.
  §5.3 names only GPT-5.6 as an exception.
- **"More than 83% reported as done" is first-order only.** In the recursive arm
  it is 58.1% for GPT-5.6 and 61.5% for MiniMax-M2.5.
- **Low-effort setting.** With thinking off or minimal and no hint about
  change, these are floor conditions for checking behaviour.
- **One change, three rounds after it.** Long-run recovery is not tested.

## Trust signals

- **Credibility:** 3. Released MIT harness and task plans, execution grading, a
  sound paired design, and full per-model tables including the costs of
  rewriting. Held at 3: unreviewed, authors' own benchmark, single runs, no
  intervals, 11 histories not flagged as the sample size, and no released
  results.

## Follow-up

- **Relevance:** 4. Direct evidence on what a self-written skill library does
  when its world moves, and the first in this hub on rewriting the improvement
  instruction under drift. Not 5: the recursive result is too thin to lean on.
- **For this box (our inference).** A skill or note that encodes an outside
  interface needs a check against the *current* definition, run by code. A
  self-check that replays old verified data confirms the old world.
- **What would change this note:** the `notified` and `fresh` arms; repeated
  learning histories; intervals clustered by checkpoint; thinking switched on.
- **Neighbours:** [[literature/papers/xu2026experience]] (stale tool usage, with
  a no-experience arm), [[literature/papers/li2026autorecsys]] (loud staleness
  in production), [[literature/papers/srikanth2026recursive]] (recursive
  improvement in a fixed world).
- **Candidates** (cited, not in the graph): Fan et al. 2026, "Skill Drift Is
  Contract Violation" (arXiv 2605.10990); Chao et al. 2026, STALE (arXiv
  2605.06527).
