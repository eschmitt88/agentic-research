---
kind: paper
title: "Beyond the Model: Demystifying Harness Effects in Software Engineering Agents"
authors: ["Haichuan Hu", "Quanjun Zhang", "Shengcheng Yu", "Zhifei Chen", "Tianyu Luo", "Chunrong Fang", "Zhenyu Chen", "Liang Xiao"]
institutions: ["Nanjing University of Science and Technology", "Technical University of Munich", "Nanjing University"]
year: 2026
venue: "arXiv 2609.32459 (cs.SE), v1 2026-09-26, preprint, 15 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2609.32459"
code_url: null    # none named; NanoHarness is described, not linked
citations: null
source: "raw/papers/hu2026beyond.pdf"
added: "2026-12-21"
relevance: 4
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/harness-prescription]]"
  - "[[concepts/context-eviction-policy]]"
  - "[[concepts/hierarchical-delegation]]"
tags: ["harness-design", "harness-comparison", "harness-vs-model", "capability-by-harness-interaction", "component-ablation", "nanoharness", "mini-swe-agent", "opencode", "claude-code", "programbench", "swe-bench-pro", "gittaskbench", "context-compression", "subagents", "tool-registry", "lazy-skills", "planning", "qwen", "deepseek", "open-weight-models", "single-run", "no-intervals", "own-harness-evaluated"]
---

# Beyond the Model: Demystifying Harness Effects in Software Engineering Agents

## TL;DR

Ten Qwen and DeepSeek models run in a minimal harness (mini-SWE-agent) and a
product harness (OpenCode) on three coding benchmarks. On issue repair, the
product harness's lead mostly shrinks as models get stronger. **On
open-ended tasks the direction flips: the strongest models are the ones that
gain.** On ProgramBench (rebuild a program from scratch), OpenCode adds 4.5
points for Qwen3.7-Max and 6.5 for DeepSeek-V4-Pro, and nothing or less than
nothing for most weaker models.

The authors then add five components one at a time to mini-SWE-agent. Typed
file tools (+4.6, +3.5) and subagents written for this benchmark (+5.9, +4.5)
help. Context compression (−4.9, −3.9) hurts.

This is the main evidence in the graph **against** a simple "stronger models
need less harness" rule. It is weak evidence: one run per cell, no intervals
or tests anywhere, open-weight models without thinking, and no code named.
On GitTaskBench the strongest models' gain is one task in each family.

## Claims

- The marginal benefit of a complex harness "generally decreases as model
  capability improves" on SWE-style repair (§5.1.1).
- On newer, open-ended tasks complex harnesses act as "capability
  amplifiers": only strong enough models can use them (§1, §5.1.2).
- Gains come "less from adding more scaffolding or spending more tokens, and
  more from regulating how agents explore" (§1).
- A small set of components recovers most of a product harness's gain
  (§5.2.2).

## Methods

- **Study 1, the matrix.** 2 harnesses × 10 models × 3 benchmarks. SWE-bench
  Pro (random 300 of 731), ProgramBench (random 70 of 200) and GitTaskBench
  (all 54). Models are ranked by an external coding index (Fig. 4).
- **Study 2, the components.** Qwen3.7-Max and DeepSeek-V4-Pro only, on all
  200 ProgramBench tasks. NanoHarness is mini-SWE-agent plus switches:
  - *Tools:* read, write, edit, glob, called natively.
  - *Context compression:* large tool outputs moved to files with a short
    preview; then snipping, then an LLM summary. Budget 350K tokens, last 20
    messages kept.
  - *Planning:* a to-do list of at most 10 items, with reminders when stale.
  - *Lazy skills:* six, including "CLI fuzzing", which compares CLI behaviour.
  - *Specific subagents:* behaviour analysis, differential testing,
    submission review.
  - *General subagents:* requirements, architecture, code, tests, repair.
- **Limits.** 250 steps (300 on ProgramBench, cut from the original 1,000 to
  save cost), 6 h per task, 3 min per command, temperature 0, "non-thinking
  mode" for all models (§4.3–4.4).

## Results

- **OpenCode minus mini-SWE-agent, by task (Figs. 5–10).** End points are
  printed; the rest is read off the plots.

  | Benchmark | Strongest Qwen | Strongest DeepSeek | Weaker models |
  |---|---|---|---|
  | SWE-bench Pro | 40.0 vs 37.3 | 34.3 vs 33.7 | Qwen3-Max +6.0; DeepSeek R1 ~0, V3 and V3.1 ~+9 to +10, V3.2 ~+3 |
  | ProgramBench | 52.3 vs 47.8 | 48.2 vs 41.7 | Qwen ~−6 to 0; DeepSeek ~−8 (V3.2) to +4 (V3) |
  | GitTaskBench | 74.1 vs 72.2 | 72.2 vs 70.4 | Qwen ~−4 to 0; DeepSeek ~−17 (R1) to +4 (V3.2) |

- **Components, ProgramBench, 200 tasks (Figs. 11, 12; Table 7).** Score
  change against mini-SWE-agent, and change in prompt tokens:

  | Added alone | Qwen3.7-Max (42.88) | DeepSeek-V4-Pro (45.14) |
  |---|---|---|
  | Tools | +4.57, tokens +8% | +3.54, +19% |
  | Planning | +1.36, +21% | +0.77, +4% |
  | Lazy skills | +0.81, +13% | +3.07, +3% |
  | Context compression | **−4.86, −54%** | **−3.85, −77%** |
  | Specific subagents | +5.91, +7% | +4.46, −10% |
  | General subagents | −0.70, +10% | −2.31, +52% |
  | All together | +7.37, +16% | +6.21, +7% |

- **Against product harnesses (Table 6).** OpenCode 51.68 and 52.48, Claude
  Code 52.33 and 52.76, NanoHarness 50.25 and 51.35. NanoHarness reaches
  78–82% of Claude Code's gain (our arithmetic). Claude Code is the best
  harness for both models.
- **Compression shortens the run.** Steps fall 41% (104 to 62) and 62% (142
  to 54), output tokens 43% and 63% (Table 7).
- **Probing (Fig. 13, Qwen only).** Agents either over-probe the reference
  binary or stop after a few checks. The authors say specific subagents narrow
  that spread. It is a plot plus two hand-picked cases.

## Critique / open questions

- **No measure of noise.** Each cell is one run. There are no intervals, no
  tests and no correction, for 60 matrix cells and 14 component contrasts.
  Temperature 0 does not make runs repeat. Consistent signs in both models
  are the only replication, and they support tools, specific subagents and
  compression. Planning, and general subagents on Qwen (−0.70), are too small
  to read.
- **Several headline gaps are a handful of tasks (our arithmetic).** On
  GitTaskBench both "strong models benefit" gaps are **one task of 54**. On
  SWE-bench Pro they are 8 and 2 tasks of 300. The *losses* of weak models on
  GitTaskBench are larger (about 9 tasks for DeepSeek R1, read off the plot).
  That strong models *gain* rests on ProgramBench.
- **The sample moves the answer.** OpenCode's lead with Qwen3.7-Max is 4.5
  points on the 70-task sample and 8.8 on all 200. The mini-SWE-agent score
  itself is 47.8 on one and 42.88 on the other.
- **The winning subagents are fitted to the benchmark.** Their three roles
  (analyse the binary's behaviour, test against it, review the submission)
  describe the ProgramBench task. No arm puts the same instructions in the
  main agent's prompt, so delegation is not separated from good task advice.
  [[literature/papers/lyu2026when]] found that a one-sentence probe
  instruction recovered most of a subagent gain for one model.
- **"Context compression hurts" does not isolate summarising.** Our
  inference: average prompt size is about 38K tokens per step for Qwen and 71K
  for DeepSeek (Table 7, prompt ÷ steps), far below the 350K budget, so most
  runs would never reach the summary stage. The part that acts at any size is
  moving large tool outputs to files. The runs also stop much earlier. The
  authors' explanation, lost requirements, is not tested.
- **No leave-one-out.** "All" includes the two parts that hurt alone. The
  paper never runs the full set without them, so "combine all" is not shown
  to be the best design. The full set beats specific subagents alone by only
  1.5 to 1.8 points.
- **Step limits may favour the richer harness.** mini-SWE-agent makes about
  one tool call per step; OpenCode makes about two with the strongest models
  (Tables 4, 5). A cap counted
  in steps then allows OpenCode more actions. How often the cap was hit is not
  reported.
- **Subagent cost is unclear.** Table 7 does not say whether it counts the
  subagents' own tokens. [[literature/papers/lyu2026when]] measured 2.6–3.2×
  cost for native subagents on the same benchmark.
- **The first evidence offered is leaderboard data.** Table 3 and Fig. 1
  compare separate SWE-bench submissions, not controlled runs.
- **"Strong" means strong open-weight, not thinking.** No Claude or GPT model
  is run. The authors list both this and the single-benchmark base of Study 2
  as threats (§7). They do not mention the lack of repeats.
- **Abstract against body.** The numbers match. "Diminishing marginal gains"
  hides DeepSeek's hump (about zero for the weakest, largest in the middle),
  and "most stable improvements" means two models on one benchmark.

## Trust signals

- **Credibility:** 2 — unreviewed, no code or per-task data named, single
  runs without intervals, and the authors' own harness in the main ablation.
  The matrix is large and the tables report costs openly, which keeps it
  usable for direction.

## Follow-up

- **Relevance:** 4 — the clearest counter-case to
  [[concepts/harness-prescription]]'s working claim, plus one-at-a-time
  ablations that bear on compaction and delegation. Not 5: too thin to
  settle anything.
- **Beside its neighbours.** [[literature/papers/fan2026empirical]] also
  changes one component at a time, with 500 tasks and significance tests. It
  found typed tools helped a 30B model and cost a 550B one. Here typed tools
  help both capable models tested, on a task that writes whole repositories.
  [[literature/papers/zeng2026freehand]] finds minimal ahead on frontier
  models. The task, the models and the minimal harness all differ.
- **What would change this note:** repeats on ProgramBench; the specific
  subagents' text given to one agent; full set minus compression; a frontier
  closed model.
- **For this box (our inference).** Advice written for the task, whether
  through a subagent or a skill, looks worth more than generic roles. That
  fits the hub's rule that delegation needs a stated, checkable piece of work.
