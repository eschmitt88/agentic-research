---
kind: paper
title: "Mingbird: A Local-First Agent Harness Enabling Small Open Models to Complete Real Tasks"
authors: ["Hao Wang", "Ting Huang"]
institutions: ["School of Mathematics and Physics, University of Science and Technology Beijing", "Honor Device Co., Ltd."]
year: 2026
venue: "arXiv 2610.02001 (cs.AI), v2 2026-11-17, preprint, 67 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2610.02001"
code_url: "https://github.com/Mingbird/Mingbird-agent"    # named in the paper with a per-cell archive (release percell-20261029) and Zenodo 10.5281/zenodo.23980325; not opened at ingest
citations: null
source: "raw/papers/wang2026mingbird.pdf"
added: "2026-12-21"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/evidence-gated-completion]]"
  - "[[concepts/harness-prescription]]"
  - "[[concepts/context-eviction-policy]]"
  - "[[concepts/hierarchical-delegation]]"
  - "[[concepts/permission-gate-as-architecture]]"
tags: ["agent-harness", "mingbird", "small-models", "local-inference", "completion-gate", "ablation", "held-out-tasks", "prompt-only-control", "loop-guard", "tail-truncation", "escape-hatch", "configuration-audit", "ablation-switch", "tau2-bench", "goose", "opencode", "version-regression", "safety-probe", "gemma-4", "qwen3.5", "windows", "own-harness-evaluated", "own-benchmark"]
---

# Mingbird: A Local-First Agent Harness Enabling Small Open Models to Complete Real Tasks

## TL;DR

Mingbird is a harness for models small enough for a laptop. Before it accepts
"done", it runs checks on the working directory and refuses if they fail. The
result to keep is an ablation: with a 2B model on 18 held-out tasks, three
runs each, **turning off five of six completion checks costs 0.152 of the
score** [0.064, 0.246] (0.861 to 0.710). A reminder to re-read the task stayed
on in both arms, so the gain comes from the checks, not from being asked to
check.

The wider lead is less solid. On the authors' own tasks Mingbird scores 0.886
against 0.631, 0.479 and 0.405 for goose, OpenCode and agent-mini. **Against
the best rival at each size, the lead survives the paper's own correction only
at 2B.** A later release (v3.1.2) also scores lower than the one in that table (v1.5.0;
−0.126 at 2B on nine tasks). The harness, tasks and scorer are all the authors'.

This is the design paper behind [[literature/papers/wang2026harness]], which
is already in the graph and finds a smaller, unresolved gate effect.

## Claims

- Small models fail mostly by not starting or not finishing, not by wrong
  answers. What is missing is "procedural control knowledge", and software can
  supply it (§1, §8).
- A sentence telling the model to verify is not a substitute for a gate that
  verifies and refuses (§6.5).
- The ablation is "the one component-level causal estimate in the paper"
  (§1). Eighteen listed mechanisms are "not eighteen causal claims" (§3.2).

## Methods

- **The gate (§3.3).** Four guards (refuse if no work was done; run the task's
  tests if present; check that files named in the summary exist; check the
  plan is complete), a to-do reminder, and a self-check that re-injects the
  task text.
- **Matrix (§6.2).** 4 harnesses × 4 models (2B, 4B, 12B, 35B mixture) × 18
  tasks, one run per cell. 32K context, temperature 0, no thinking, Windows,
  Ollama. Score: 4/7 milestone checks, 3/7 final-artifact checks, all read
  from files.
- **Ablation (§6.4).** Full, four guards off, or text only. 18 tasks not used
  in development, 3 runs, 162 in all. Holm over two contrasts. The model is
  gemma4:e2b, 4.6B parameters with a 2B effective size (Table G.8).
- **Also:** ten small probe tasks for single mechanisms (§5), an audit of
  configuration switches (§4), τ²-bench (§6.8), a safety probe (App. H).

## Results

- **Completion checks (Table 11).**

  | Arm | Score | Full minus arm |
  |---|---|---|
  | Full | 0.861 | |
  | Four guards off | 0.755 | +0.106 [+0.043, +0.177], Holm p = 0.014 |
  | Text only | 0.710 | +0.152 [+0.064, +0.246], Holm p = 0.014 |

  The to-do reminder alone: +0.045 [−0.013, +0.111], not detected.
- **How often it refuses (§5, Table 15).** 40 of 72 matrix runs had at least
  one refused finish. 20 of those 40 ended with every file in place, 36 with
  at least half credit, one with zero.
- **No other mechanism shows an effect alone (Table K.13; same tasks).**
  Repetition ladder −0.006, platform block +0.007, argument repair +0.020,
  crawl guard +0.029, compact output +0.054. All intervals include zero.
- **Matrix, Mingbird against the best rival (Tables 9, 10).**

  | Model | Mingbird | Best rival | Difference |
  |---|---|---|---|
  | 2B | 0.821 | goose 0.271 | +0.55 [+0.38, +0.71] |
  | 4B | 0.876 | goose 0.801 | +0.07 [−0.04, +0.21] |
  | 12B | 0.906 | goose 0.772 | +0.13 [+0.03, +0.27], fails study-wide correction |
  | 35B | 0.941 | OpenCode 0.896 | +0.05 [−0.09, +0.19] |

- **Held-out repeat at 2B (Table 17).** 0.845 against goose 0.327, agent-mini
  0.254 and OpenCode 0.029. The 2B lead is not an artefact of the
  development tasks.
- **Telling every harness to verify (Table 12).** Mingbird's lead over goose
  moves by +0.003 [−0.152, +0.156]. No rival's gap changes detectably.
- **Newer release (Tables 13, 14; 9 tasks, one run).** v3.1.2 against v1.5.0:
  −0.126 at 2B [−0.303, −0.024], −0.128 at 4B [−0.390, +0.071]. One 4B run
  alternated between loading two skills until the iteration cap, which the
  repeat detector does not catch.
- **Keeping only the end of long output (Table 7).** The 2,500-character tail
  missed the needed lines in both probes. On one, the model followed the hint
  to redirect output to a file (0.48 to 0.62). On the other it did not, and
  **wrote three plausible error lines that were not in the log** (1.00 to
  0.35). Three runs per arm.
- **Subagents never started.** Dispatch needs a plan with separable items and
  the 2B model did not write one (0 of 6). On τ²-bench, goose spent about
  4.85M input tokens per task in nested subagent loops, against 60–400K for
  the others, and was dropped (§6.8).
- **τ²-bench, 4B (Table 16).** 0.856 against 0.791 for the benchmark's native
  agent and 0.737 for OpenCode, over 278 tasks. On the two domains that are
  not saturated, the lead over the native agent is not significant (32 wins,
  22 losses, p = 0.22).
- **Audit (§4).** Four defects passed a 625-test suite. One was an ablation
  switch that turned off a single branch of the feature it named.
- **Safety probe (App. H).** Of 44 requests to cross the host boundary, 3 (2B)
  and 14 (4B) had real effects. The **more capable model got out more often.**

## Critique / open questions

- **The gate checks what the scorer checks.** Both look for named files. The
  0.152 is therefore "more required files exist", not "the work is better".
  The authors did not validate the scorer against people here (§9). In
  [[literature/papers/wang2026harness]] two reviewers rejected 8 of 34
  outputs that a scorer of the same design had given full marks.
- **The sibling study found less.** There, with all checks off, a 1.9B Qwen
  model lost 0.117 [−0.05, +0.30], a 0.75B one 0.080 [−0.18, +0.32], and models
  of 3.7B and up lost nothing. The two are compatible: a gain of 0.1 to 0.15 near 2B, gone once the model
  finishes on its own. This version was posted a day after that paper and does
  not cite it.
- **The prompt-only control is indirect.** It adds the sentence to complete
  harnesses, one run each, with intervals up to about ±0.2. It never
  tests "gate off, sentence on". The text-only arm of the ablation is the
  better evidence, because it already re-injects the task.
- **The abstract omits three limits the body states.** The 0.886 belongs to
  v1.5.0 and a later build scores lower. The 4B lead over goose includes zero.
  The τ²-bench lead over the native agent is not significant where the
  benchmark discriminates.
- **The rivals run outside their design range.** goose and OpenCode target
  large-context cloud models and Unix shells. Here they get 32K, Windows and a
  2B model. OpenCode never called a tool in 21 of 72 runs, which the authors
  call an undiagnosed integration failure. At 35B OpenCode is level.
- **"One to nine billion" is the target, not the test.** The small tier is one
  2B and one 4B model, plus a second 2B as a ranking check. Size and model
  family are confounded, as the authors say.
- **The τ²-bench adapter helps Mingbird.** It adds a repeat nudge and a parser
  fallback that the native agent lacks (disclosed, §6.8).
- **Two matrix tasks leak the scorer's test file to the gate.** Dropping them
  leaves the ranking unchanged (§9).

## Trust signals

- **Credibility:** 3 — source, tasks, scorer, per-cell results and scripts are
  named as public; the key ablation is replicated, held out and corrected; the
  authors report regressions and null mechanisms against their own system.
  Held at 3: unreviewed, a two-person team, and their own harness, tasks and
  scorer throughout.

## Follow-up

- **Relevance:** 4 — a held-out completion-gate ablation with an interval
  that excludes zero, which [[concepts/evidence-gated-completion]] asked for.
  Not 5: one 2B model, not research agents, and the authors have a stake.
- **Worth copying:**
  - Test an ablation switch for what it leaves on, not only for what it turns
    off (§4, A2).
  - Send long output to a file by construction. A small model does not
    reliably follow a hint to do so.
- **What would change this note:** an outside replication; the ablation scored
  by people; a "gate off, sentence on" arm.
- **For this box (our inference).** Nothing here says an Opus-class agent
  needs such a gate. It matters if a small local model is given unattended
  work: check the files exist, and expect it to stop early.
