---
kind: paper
title: "Decentralized Agent Swarms: How Do Agents Communicate and Coordinate?"
authors: ["Haizhou Shi", "Srijan Bansal", "Zeyu Liu", "Shrey Pandit", "Yiran Zhao", "Yang Li", "Jiayu Wang", "Shafiq Joty", "Semih Yavuz"]
institutions: ["Salesforce AI Research"]
year: 2026
venue: "arXiv 2612.31265 (cs.AI), v1 2026-12-18, preprint, 62 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.31265"
code_url: null    # none named, including for SimSwarm, the authors' own harness
citations: null
source: "raw/papers/shi2026decentralized.pdf"
added: "2026-12-21"
relevance: 4
credibility: 3
status: read    # main text, appendices A-K and the main tables; the per-dataset score tables in App. L only in part
related_experiments: []
related_concepts:
  - "[[concepts/async-worker-pool]]"
  - "[[concepts/hierarchical-delegation]]"
  - "[[concepts/file-as-bus]]"
  - "[[concepts/harness-prescription]]"
  - "[[concepts/shared-substrate-contagion]]"
tags: ["multi-agent", "decentralized-swarm", "agensh", "simswarm", "codex", "communication-channels", "pull-requests", "workspace-isolation", "worktrees", "ownership", "stopping-rule", "standup-planning", "swarm-debt", "adjusted-horizon", "auto-research", "programbench", "nl2repobench", "doc2repobench", "terminal-bench", "gpt-6-luna", "glm-5.3-flash", "qwen3.8-27b", "qwen3.5-9b", "own-harness-evaluated"]
---

# Decentralized Agent Swarms: How Do Agents Communicate and Coordinate?

## TL;DR

Swarms of 1, 4 and 8 Codex workers, with no coordinator, on four models and
five coding benchmarks. More workers beat a one-worker swarm everywhere. They
beat a **plain single agent** by 6 points or more in half the settings, while using
far more compute. Richer chat between agents added little for frontier models,
and a rule for when to stop saved a third to a half of the tokens.

**The abstract's gains are measured against a one-worker swarm, which is
usually worse than a plain single agent.** Its "32% on NL2RepoBench" for
Qwen3.8-27B is +1.2 points over the plain agent. Its "19%" for GLM-5.3-Flash
is −0.4. The "up to 2×" from a shared workspace is one cell.

For research agents the paper has two small tests. At equal wall-clock on CPU
tasks, 4 to 12 agents tied one agent. At equal researcher and GPU budget, one
agent finished ahead of the swarm on both tasks, one run each.

## Claims

- Swarm gains depend on "task headroom beyond a single worker" (abstract).
- Running one agent inside a swarm harness costs performance, a "swarm debt"
  that extra workers must first repay (§3.1).
- More parallel activity does not reliably become shared progress (§4).
- How a swarm is organized "often matters more" than how richly its agents
  communicate (§6).
- Better communication, written by a stronger model, does not reliably raise
  reward (§5).

## Methods

- **Harnesses.** *Agensh* (outside work, one container per worker) for the
  frontier models. *SimSwarm*, the authors' lighter version, for the
  open-weight ones. Workers run in Codex CLI on private Git branches and merge
  through pull requests (PRs).
- **Channels.** PR threads only, PR + shared Board, or both plus direct
  messages ("Full").
- **"Shared workspace" does not mean a shared working tree.** It is one shared
  container, still with a private Git worktree per worker. "Separate" is one
  container each (§2.1, App. A).
- **Budget.** 15 minutes to 2 hours of "adjusted time": each model call is
  charged a reference latency instead of its real one. This equalizes time,
  **not tokens or money** (§2.2). At n=8 Agensh made 14 to 60 times the model
  calls of the single agent (App. E).
- **Scale.** 32 to 77 tasks per benchmark, three runs. Spread is the standard
  deviation over those runs. The main comparisons have no significance tests.

## Results

**Against the plain single agent (Tables 2–5).** Points, Full communication,
each model in its primary harness. "Headline %" is n=8 over n=1, the
abstract's measure. Differences computed from the tables.

| Model, harness | Benchmark | n=1 | n=4 | n=8 | Headline % |
|---|---|---|---|---|---|
| GPT-6-Luna, Agensh | NL2RepoBench | −2.8 | −0.4 | −0.5 | +5 |
| | ProgramBench | +3.8 | +8.0 | **+11.1** | +21 |
| | TB2.1 | −3.1 | +5.2 | +6.2 | +17 |
| GLM-5.3-Flash, Agensh | NL2RepoBench | −8.2 | −2.1 | **−0.4** | +19 |
| | ProgramBench | +1.5 | +7.6 | **+10.2** | +27 |
| | TB2.1 | −8.3 | +3.2 | +1.1 | +19 |
| Qwen3.8-27B, SimSwarm | NL2RepoBench | −7.5 | −2.2 | **+1.2** | +32 |
| | Doc2RepoBench | −5.0 | +4.0 | +7.1 | +29 |
| | TB2.1 | −9.4 | +3.1 | +9.3 | +54 |
| Qwen3.5-9B, SimSwarm | NL2RepoBench | −2.0 | −1.1 | +0.2 | +26 |
| | Doc2RepoBench | +1.7 | +3.1 | +8.3 | +135 |
| | TB-Lite | −16.1 | −6.1 | −4.5 | +38 |

**What holds broadly, and what rests on one cell:**

| Finding | How far it holds |
|---|---|
| Eight workers beat one worker *in the same swarm harness* | 12 of 12 primary cells. Not in SimSwarm-separate on ProgramBench, where both frontier models get worse |
| One-worker swarm is below the plain agent | 9 of 12. Reverses on ProgramBench |
| Eight workers beat the plain agent by 6 points or more | 6 of 12 |
| Simultaneous peer checking is rare (max 8.3%) | All models, under a strict definition. Checking in general "occurs more often" |
| Surviving code comes from few workers (top one 44–85%) | Both frontier models, three benchmarks. Partial attribution for GLM |
| PR-only is about as good as Full | Frontier models in Agensh on two benchmarks (within 2.9 points). On TB2.1 it ranges −6.2 to +4.1, noisy. Not true for Qwen3.8-27B, where PR-only is never best |
| Shared workspace gives **2×** | **One cell:** GPT-6-Luna, ProgramBench, n=8, SimSwarm (37.9 vs 19.1). GLM there: 1.4× |
| Stronger-model messages give **+27 points** | **One pair:** Qwen3.5-9B on TB-Lite (44.7 to 71.8 at n=4, +25.4 at n=8). Same model on NL2RepoBench: +3.6 and +0.6 |
| Rules cut tokens by a third or more | One model (GPT-6-Luna), four workers, two benchmarks |
| Swarm loses at equal GPU budget | Two tasks, **one run each** |

**Workspace (§6.1).** At n=8, sharing the container wins 7 of 12 cells and
loses 5 (our count). It reverses on TB2.1 for GLM (61.5 vs 69.8).

**Ownership and stopping rules (§6.2, App. J).** Baseline is SimSwarm, which
never stops early.

| Rules | TB2.1 success, tokens | NL2RepoBench pass rate, tokens |
|---|---|---|
| None | 68.8%, 23.9M | 50.2%, 81.6M |
| Fast messages + ownership + stopping vote | 66.7%, 13.2M | 49.1%, 52.8M |
| The above + standup plan + standby | 64.6%, 9.0M | 51.3%, 53.0M |

- **The vote saves the tokens; ownership does not.** Removing the vote raised
  tokens from 12.8M to 22.7M. Removing ownership barely moved them (12.5M) but
  raised runs with a duplicate PR from 3 to 12 of 42 (p = 0.020).
- After the first merge, only 2.8% of tool calls in no-vote runs touched files
  or integration.
- The vote stopped on a failing commit in 18% of voted TB2.1 runs.

**Automated research, CPU (§7.1, App. K).** GPT-6.2-Sol, six tasks, one hour,
four shared cores, 12 runs at n=1 and 3 at each larger size.
- No swarm size differs significantly from one agent on any task. A 12-agent
  run read about 385M input tokens against 28M.
- Two tasks favour swarms only when the sizes are pooled, uncorrected
  (p = 0.033 and 0.007). The benchmark's own time-averaged score favours
  neither.
- From 4 to 12 agents, refused merges rose from 9% to 35%. Hands-on research
  fell from 84% of the hour for one agent to 57% each for twelve.
- New directions fell from 15% of ideas to 2%, and 61% of ideas at n=12 hit a
  mechanism a peer had just claimed. At equal agent-hours (40 runs, ten other
  tasks) this reverses: the single agent narrows more.

**Automated research, GPU (§7.2, App. L).** Same total researcher and GPU
hours per group, 16 h.

| | One agent | Four independent | Four-worker swarm | Start |
|---|---|---|---|---|
| Knowledge-graph querying | **25.84** | 14.81 | 23.11 | 15.25 |
| Text embedding | 67.70 | **67.94** | 65.95 | 66.85 |

Coordination and Git took 54–59% of swarm time against 9% for one agent. On
the first task the team froze its model at 4 h 46 min and spent eleven more
hours checking it.

## Critique / open questions

- **The headroom claim leans on percentages.** Qwen's 32% and GLM's 19% on
  NL2RepoBench are +8.7 and +7.8 points, from a lower and a higher start. In
  the *same* harness (SimSwarm, separate) the gains are +8.7 and +9.0, and on
  TB2.1 +18.7 and +20.8 (Tables 3, 5). "Stronger workers leave less for peers"
  is not visible there.
- **No compute-matched baseline in the coding study.** Nothing compares eight
  workers with eight independent runs plus a pick. The nearest check lets both
  sides keep the best of three: GLM's swarm then ends 6.2 points *below* the
  single agent on TB2.1 (App. E).
- **The best swarm result has a simpler rival explanation.** On ProgramBench
  every single-agent run ended before its budget (App. E). One agent in Agensh,
  which keeps it working, already gained 1.5 to 3.8 points. A single agent told
  to continue was not run. [[literature/papers/luyten2026what]] finds that such
  a loop closes most of the multi-agent gap on newer models, in document search.
- **"Organization matters more than communication" compares different setups.**
  Channels were varied in Agensh and the workspace in SimSwarm. The 2× is
  measured against an arm that gets worse with every added worker (26.3 to
  19.1) and is far below the plain agent (31.7). Agensh with *separate*
  containers scores 42.8, above the shared arm.
- **The +27 points are not a communication result.** GPT-6.1-Sol writes the
  messages, and they can carry the solution. The authors say so. No arm gives
  the same advice to a single agent.
- **"Preserving performance" is a null result, not equivalence.** On TB2.1 the
  full rule set scored 4.2 points lower with a spread of 9.0.
- **Judges.** GPT-6.1-Sol writes the assisted messages and also grades their
  quality. LLM labels define duplicates, races and idea novelty.
- **GPU study.** The text does not name the worker model, and does not
  reconcile 16 shared researcher-hours with four workers active over a 16-hour
  timeline.
- **Not covered:** Claude models, swarms with a lead agent, horizons beyond
  two hours for coding.

## Trust signals

- **Credibility:** 3. A major industrial lab, an outside harness as well as
  their own, full tables with spreads, and candid appendices. Held at 3:
  unreviewed, no code named, three runs, no tests on the main comparisons, and
  an abstract that reports its gains against the weaker baseline.

## Follow-up

- **Relevance:** 4. New evidence for [[concepts/async-worker-pool]] and
  [[concepts/hierarchical-delegation]] on stopping rules, ownership and
  integration, with two direct tests on research tasks. Most of it is short
  coding work.
- **Agrees with** [[literature/papers/lange2026agentic]] and
  [[literature/papers/lyu2026when]] (workers buy speed, little at equal cost),
  and with [[literature/papers/zhang2026agora]] and
  [[literature/papers/cao2026full]] (shared results pull a pool onto one line).
- **For this box (our inference).** If a pool is ever run, give it a stopping
  rule first. One GPU plus several researchers is the setting where the swarm
  lost.
- **What would change this note:** an equal-token best-of-n arm, a
  keep-going single agent on ProgramBench, or repeats of the GPU study.
- **Candidates** (cited, not in the graph):
  - Zhan et al. 2026 (Agensh, arXiv 2609.26781): the swarm harness tested here.
  - Shah et al. 2026 (GitSwarm, arXiv 2610.04862): coordination through
    version-controlled artifacts.
