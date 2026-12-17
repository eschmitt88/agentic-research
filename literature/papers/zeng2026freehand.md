---
kind: paper
title: "Freehand: The Bitter Lesson Comes to Agent Harnesses"
authors: ["Zezi Zeng", "Yuke Zhao", "Muzhao Tian", "Yifan Yang", "Qi Dai", "Bei Liu", "Kai Qiu", "Zhaoxin Luo", "Ji Li", "Rao Fu", "Carlos Castro", "Shengyu Fu", "Bohan Zhuang", "Jihua Zhu", "Chong Luo"]
institutions: ["Microsoft", "Xi'an Jiaotong University", "Zhejiang University", "Fudan University"]
year: 2026
venue: "arXiv 2612.02442 (cs.AI), v2 2026-12-09 (v1 2026-12-01), preprint, 34 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.02442"
code_url: "https://github.com/microsoft/FreeHand"    # opened 2026-12-15: MIT, alpha, harness + Harbor adapter. No per-trial results or trajectories
citations: null
source: "raw/papers/zeng2026freehand.pdf"
added: "2026-12-15"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/harness-prescription]]"
  - "[[concepts/context-eviction-policy]]"
  - "[[concepts/context-proprioception]]"
  - "[[concepts/intent-level-briefing]]"
  - "[[concepts/scripted-tool-pipelines]]"
tags: ["harness-design", "harness-comparison", "harness-vs-model", "minimal-harness", "bitter-lesson", "crutch-to-cage", "tier-reversal", "capability-by-harness-interaction", "bash-only", "model-set-timeout", "self-managed-context", "editable-transcript", "resource-meter", "claude-code", "codex", "gemini-cli", "pi-harness", "terminal-bench-4", "terminal-bench-science", "claude-opus-5.5", "claude-sonnet-5.5", "gpt-6-astra", "own-harness-evaluated"]
---

# Freehand: The Bitter Lesson Comes to Agent Harnesses

## TL;DR

Freehand is a harness with a ~200-word descriptive prompt, one `bash`
tool whose timeout the model sets, the conversation history as a file the
model can edit, and a one-line meter (context, tokens, cost, time) after
each turn. On three frontier models over five benchmarks (11 settings) it
scores above each model's first-party harness every time, by **5.1 points
on average [3.3, 7.0] at 45% lower cost**. On three lower-tier models, on
one benchmark, **the order reverses**: Claude Code beats it by 6.7 points
on Sonnet 5.5, Codex by 5.7 on GPT-6 Sol, DeepSeek Harness by 5.1 on
DeepSeek V4.1 Flash. The authors read this as presets being a crutch for
weak models and a cage for strong ones.

Three things limit that. The harness under test is the authors' own and
its per-trial data is not released. Only 4 of the 11 first-party wins
survive correction one by one, and **on Terminal-Bench Science with Opus
5.5, the setting closest to this box, the result is a tie** (55.2 vs 54.3,
p = 0.89). And every run is one bounded task in a disposable container with
a verifier, not an always-on system with unattended jobs.

## Claims

- For frontier models, decisions a harness fixes in advance (strategy,
  execution, memory) "cost more than they save" (§1).
- A preset pays only while the errors it prevents outweigh the correct
  adjustments it blocks, and that balance flips as models get stronger (§1).
- Handing back a decision works only if the model also gets the lever for
  it: a timeout argument, an editable history, a meter (§1).
- Fewer tools alone do not explain the gain, because a bash-only harness
  with a fixed workflow and a 30 s timeout still trails (§5.2, App. I).
- Permissions, sandboxing and total budgets stay with the host. They "limit
  what an agent may do, not how it should solve the task" (§1).
- The authors call this "a paradigm signal rather than a harness claim"
  (App. I).

## Methods

- **Models and benchmarks (§4.1).** GPT-6-astra and Claude Opus 5.5 on
  Terminal-Bench 4 (63 tasks, 5 rounds), TB-Science (70, 3), Agents' Last
  Exam (105, 3), OSWorld 2.1 (108, 3) and AutomationBench (600, 2). Gemini 4
  Carbon on TB4 only. High reasoning effort throughout.
- **Baselines.** Codex, Claude Code and Gemini CLI as first-party; OpenCode,
  Pi and DeepSeek Harness in ten settings; mini-swe-agent on TB4. Default
  configurations, versions pinned (Claude Code 2.1.299, and 2.1.170 on
  OSWorld).
- **Lower tier (§5.2, Table 8).** GPT-6 Sol, Claude Sonnet 5.5 and DeepSeek
  V4.1 Flash, each in its first-party harness and in Freehand. TB4 only, 5
  rounds.
- **Ablations (§5.2, App. E).** Inside Freehand, GPT-6-astra only, on TB4
  and ALE: (a) replace self-managed context with 90% auto-compaction, which
  also removes the meter and adds an image tool; (b) swap in Codex's prompt
  and 22 tools together.
- **Statistics (App. G).** The task is the unit. Paired sign-flip tests,
  two-level bootstrap, Holm over 42 comparisons and over the 11 first-party
  ones, and a difference-in-differences test for the tier reversal.

## Results

- **First-party comparison, per setting (Tables 2, 12).** Score, Freehand
  minus first-party:

  | Benchmark | GPT-6-astra vs Codex | Opus 5.5 vs Claude Code |
  |---|---|---|
  | Terminal-Bench 4 | +2.5 (p = .41) | +7.0 (p = .060) |
  | TB-Science | +5.7 (p = .14) | **+1.0 (p = .89)** |
  | Agents' Last Exam | +3.9 (p = .045) | +4.2 (p = .007) |
  | OSWorld 2.1 | +8.0 (p = .001)* | +5.2 (p = .003)* |
  | AutomationBench | +4.8 (p < .001)* | +6.5 (p < .001)* |

  \* survives Holm over the 11 first-party tests (4 of 11). Gemini 4 Carbon
  on TB4: +7.6 (p = .047). The pooled +5.1 [+3.3, +7.0] is solid, and so is
  the lead over the best baseline picked per setting (+2.7 [+0.9, +4.5]).
- **Cost is the firmer result.** 45% lower on average, 30–71% per setting.
  10 of 11 first-party cost gaps survive correction. Opus on TB-Science:
  $8.16 vs $12.86.
- **Speed is weaker than the abstract.** Against first-party harnesses the
  normalized runtime gain is 1.2 min (p = .38). "17–62% longer" comes from a
  44-task rerun restricted to tasks all harnesses completed. On TB4 in that
  rerun, Codex and Claude Code were faster than Freehand.
- **The tier reversal (Tables 8, 13, 14; TB4 only).**

  | Model | First-party | Freehand | Difference |
  |---|---|---|---|
  | Claude Sonnet 5.5 (Claude Code) | 41.6 ± 6.3 | 34.9 ± 3.2 | −6.7 [−13.7, +0.3], p = .024 |
  | GPT-6 Sol (Codex) | 34.9 ± 1.9 | 29.2 ± 5.2 | −5.7 [−13.0, +1.3], p = .057 |
  | DeepSeek V4.1 Flash (DeepSeek Harness) | 28.9 ± 7.3 | 23.8 ± 6.3 | −5.1, no test reported |

  The swing from lower to frontier tier is **+13.7 [+4.1, +23.5] for Claude**
  (p < .001) and +8.3 [−1.6, +18.1] for GPT-6 (p = .052).
  Freehand still costs less at the lower tier ($1.32 vs $1.70 on Sonnet), and
  per solved task too ($3.78 vs $4.09, our arithmetic).
- **What carries the gain (Table 13; one model).**
  - *Prompt and tools:* putting Codex's back costs −3.8 on ALE (p = .016,
    .064 after Holm) and −2.5 on TB4 (p = .43), at 1.5–1.7× the cost.
  - *Self-managed memory:* **no score effect** (−0.3 and +0.3). Equivalence
    within ±3 points is shown on ALE only. It saves 18% of cost on ALE and
    5% on TB4 (n.s.).
  - On AutomationBench the model edits its context in 0.2–2.2% of tasks, and
    Freehand still leads. So the gain there is not memory.
- **Execution limits.** One mini-swe-agent run turned a single long wait into
  334 polls under its 30 s cap (403 calls, about $71, against 42 calls and
  about $2.50). Freehand sets its own timeouts up to 24 min. It **keeps a
  120 s default** when the model names none (App. B).
- **A heavy prompt changed refusals.** On one benign docking task, Codex's
  system prompt alone produced 10/10 first-turn refusals; Freehand's 0/10.

## Critique / open questions

- **The authors built and ran the winner.** Versions, flags and containers
  are stated, but per-task results and trajectories are not released.
  Issue #203 on the repository asks for them. No maintainer had answered in
  that thread when we read it on 2026-12-15.
- **The Claude Code baseline may be low.** Freehand reports 54.9 for Opus
  5.5 on TB4. [[literature/papers/pan2026harnesstax]] (Table 19) quotes the
  public leaderboard at 64.8 for the same pair, at max effort and on 66
  tasks, and itself measures 57.1 at max effort on these 63. Issue #203
  cites a published 64.2 at high effort, which we did not verify. Either
  figure is above Freehand's 61.9. The settings differ, so this is a reason
  to want a replication, not a refutation.
- **The cost headline moved between versions.** The v1 abstract, as our
  12-07 digest fetched it, said 49% lower cost; v2 says 45%. v2 prices cache
  writes at 1.25× input (App. C, I), which may be the cause.
- **OSWorld flatters the gap on one model.** The other harnesses hit API
  image and payload limits there. Dropping affected tasks shrinks the lead
  over Codex from 7.9 to 2.2 points. On Opus, Pi edges ahead (84.0 vs
  83.4). The ten-setting lead falls from 4.9 to 4.3 over first-party and
  from 3.9 to 2.4 over Pi (Table 5). Handling those limits well is a real
  merit of Freehand, but it is not "fewer presets".
- **The reversal is thinner than its headline.**
  - One benchmark, three models, one alternative harness per model. Both
    reported lower-tier intervals cross zero, and the third pair has no
    test. The interaction is firm for Claude and borderline for GPT-6.
  - Nothing is ablated at the lower tier, so *which* preset helps a weaker
    model (prompt, tools, compaction) is unknown.
  - "Tier" is one step within each family. Where the crossover sits, and
    whether effort moves it, is listed as future work.
  - Pi and mini-swe-agent were not run at the lower tier, so the reversal
    could be about Freehand rather than minimalism.
    [[literature/papers/pan2026harnesstax]] finds no first-party advantage
    over Pi on its weaker models.
- **The meter is not isolated.** The no-self-management arm removes the
  editable transcript and the meter together, and adds an image tool.
- **The ablation is Codex and GPT-6-astra only.** No arm puts Claude Code's
  prompt or tools into Freehand, so for this box the mechanism is inferred.
- **What does not transfer to an always-on system.**
  - Every run is one task with one verifier, a deadline, and a fresh
    container with nothing to damage. No multi-session work, user turns,
    standing rules, shared repository, hooks or scheduled jobs.
  - The repository says plainly that it has no sandbox and no approval
    prompt. The safety boundary is assumed, not tested.
  - A transcript the agent can rewrite is also an audit trail it can rewrite
    and a place where standing constraints can be pruned. The paper measures
    neither. See [[concepts/constraint-pinning]] and
    [[concepts/evidence-gated-completion]].
- **Against the digest entry (2026-12-07 near misses).** It appeared only as
  a pairing under HarnessTax, with no finding. The abstract had been fetched
  by the digest session; the entry dropped the tier reversal, the cost
  result and the 11/11 count.

## Trust signals

- **Credibility:** 3. Microsoft-led, harness released under MIT with active
  maintenance, and unusually careful statistics that report their own
  underpowered cells. Held below 4: unreviewed, the authors evaluate their
  own harness, per-trial data is withheld, and a key baseline sits below the
  public leaderboard.

## Follow-up

- **Relevance:** 4. Seeds [[concepts/harness-prescription]] as the only
  source here that tests frontier and lower tiers of the same family against
  the same harness pair. Not 5: one benchmark for the reversal, no
  independent replication.
- **What would change this note:** an outside rerun of Opus 5.5 and Sonnet
  5.5 in Claude Code and Freehand on TB4; per-trial data; a lower-tier arm
  that adds back prompt, tools and compaction one at a time.
- **Candidates** (cited, abstract read only, not in the graph):
  - Brilliantov, Hernández-Cano & Abbé 2026 (arXiv 2609.40303), *How Much of
    a Harness Does a Strong Agent Need for Autonomous ML Engineering?* The
    same question on this hub's own setting. Ingested 2026-12-17:
    [[literature/papers/brilliantov2026how]].
  - Hu et al. 2026 (arXiv 2609.32459): complex harnesses help stronger models
    on open-ended repository tasks, which points the other way.
  - Li et al. 2026 (arXiv 2610.00917): model rankings reverse across
    harnesses, 66 configurations.
