---
kind: paper
title: "Generalization Beyond Coding: An Empirical Comparison of Coding Agents and Purpose-Built Agents"
authors: ["Jiacheng Sang", "Shicheng Liu", "Marquita Ellis", "Monica S. Lam"]
institutions: ["Duke University", "Stanford University", "IBM Research"]
year: 2026
venue: "arXiv 2612.33016 (cs.LG), v1 2026-12-20, preprint, 51 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.33016"
code_url: null    # "We will release our evaluation code and task definitions" (p. 11)
citations: null
source: "raw/papers/sang2026generalization.pdf"
added: "2026-12-28"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/harness-prescription]]"
  - "[[concepts/scripted-tool-pipelines]]"
  - "[[concepts/evidence-gated-completion]]"
  - "[[concepts/information-firewall]]"
tags: ["coding-agent-vs-specialist", "harness-comparison", "same-backbone", "codex", "claude-code", "gpt-5.6-sol", "claude-opus-5.5", "fixed-pipeline", "information-loss", "step-transfer", "paired-traces", "mcnemar", "underpowered-null", "multiple-comparisons", "answer-leakage", "answer-key-bias", "answer-format", "cost-ratio", "scientific-research-tasks", "llm-annotators"]
---

# Generalization Beyond Coding: An Empirical Comparison of Coding Agents and Purpose-Built Agents

## TL;DR

Codex and a published specialist agent answer the same questions on the same
model (gpt-5.6-sol, medium effort, one attempt) on 20 non-coding benchmarks.
**Codex is significantly better on 5, worse on 3, and not distinguishable on
12** (Table 2, p.8).

On the two questions asked of this paper:

- **How the specialists were ported.** Their released code was run with the
  model swapped and client settings patched. Only one had its prompt
  re-tuned for the new model. One ran without an unreleased component, and
  several with a substitute part. On the six benchmarks where the re-run can be compared with the paper's own
  score, it moved by −10.6 to +19.1 points (Table 17, p.41).
- **What the 12 nulls can show.** Six rule out a gap much above five points,
  two more just miss that, and **four cannot rule out ten points or more**
  (p.37). One of those four has 15 questions.

The most useful part is the ablation. Told to follow a specialist's own steps,
Codex recovered **32 of 43** questions that specialist had won, against 10 in
a plain re-run (p.9). It could do the steps and seldom chose them.

## Claims

- Once model and scoring are held constant, much of the specialists'
  published advantage disappears (abstract, §4.2).
- Fixed pipelines can discard the evidence an answer needs (§4.4).
- Specialists keep an edge where they bring tools or enforce a procedure, and
  most of it can be handed to a coding agent (§4.3).
- Where Codex loses on procedure, the gap is in choosing the steps, not in
  carrying them out (§1, §4.3).

## Methods

- **Choice of benchmarks (App. A).** 562 benchmarks screened, 31 built, 20
  paired. The specialist had to have public code and a replaceable model, so
  systems built on a trained model are out. On STaRK-PrimeKG two of those
  published 63.7 and 67.8 against 48.2 for the specialist used (Table 5).
- **Choice of specialist.** The highest-scoring one that could be run. 17
  agents cover the 20 benchmarks: 7 fixed pipelines, 6 with fixed stages
  around a loop, 4 plain model loops (Table 8).
- **Port to the shared model (App. D, I.1).**
  - Effort set to medium for all. Requested sampling temperatures were
    dropped because the model rejects them; the effect was not measured.
  - Seven agents run a helper step on the smaller gpt-5.6-luna.
  - Prompts were left as written for older models, except SciTab's, which was
    re-optimized. Two agents needed a parsing fix.
  - MoCA lacks its unreleased proposer, so its selector never runs. RARG runs
    without the entry-point module of its best variant. GSEM's memory was
    re-embedded with another model.
- **Codex** gets the task, data and tools the benchmark gives every entrant.
  Its instructions contain no strategy. It is not tuned either.
- **Tests (App. F).** Exact McNemar or sign-flip on paired questions, with
  intervals clustered by source. No correction for 20 tests is mentioned.
- **Leak check (App. I.2).** Every web trace was scanned. Leaking questions
  were re-run with sites blocked, or dropped for both.
- **Traces.** Claude Code with Opus 5.5 labelled why each side won. The paper
  says a human confirmed every label (p.6).

## Results

- **Significant gaps (Table 2; Codex minus specialist, points).**

  | Benchmark | n | Gap [95% CI] | p |
  |---|---|---|---|
  | SSTQA (tables) | 191 | +7.9 [1.2, 15.9] | .003 |
  | Biomni-Eval1 (biomedicine) | 203 | +6.9 [2.5, 11.3] | .007 |
  | Test of Time | 280 | +6.8 [2.9, 11.0] | <.001 |
  | STaRK-PrimeKG (graph search) | 700 | +5.6 [2.7, 8.6] | <.001 |
  | CRAG (graph questions) | 578 | +5.0 [0.9, 9.3] | .02 |
  | OOLONG (long context) | 79 | −7.7 [−13.4, −2.4] | .03 |
  | InsightBench (data analysis) | 25 | −10.3 [−14.5, −4.6] | .004 |
  | EarthBench (earth observation) | 54 | −20.4 [−35.2, −5.6] | .02 |

- **The 12 nulls.** The last column is our estimate, from the interval width,
  of the true gap the sample would detect 80% of the time.

  | Benchmark | n | 95% CI | Detectable gap |
  |---|---|---|---|
  | MatSciBench | 244 | −1.2 to 2.7 | 3 |
  | ChemBench | 330 | −1.2 to 4.8 | 4 |
  | MultiHiertt | 261 | −1.5 to 4.6 | 4 |
  | MedAgentsBench | 432 | −1.9 to 4.2 | 4 |
  | SciTab | 306 | −2.3 to 4.2 | 5 |
  | BRIGHT | 106 | −1.6 to 5.8 | 5 |
  | FinanceMath | 200 | −4.5 to 4.5 | 6 |
  | ELAIPBench | 403 | −5.1 to 4.0 | 6–7 |
  | IndustryOR | 100 | −1.0 to 11.0 | 9 |
  | MortarBench | 90 | 0.0 to 13.0 | 9 |
  | GISA | 50 | −16.5 to 3.5 | 14 |
  | FrontierScience | 15 | 0.0 to 33.3 | 24 |

- **Larger samples (Table 24, p.51).** GISA moves from −6.1 to +0.6 at n = 99.
  FrontierScience is +6.9 [−3.4, 17.5] at n = 58. EarthBench's gap halves to
  −10.6 [−17.9, −3.2] at n = 218. No verdict changes, except that OOLONG's is
  lost when tested over its eight context windows (p = .10).
- **Claude Code with Opus 5.5 (Table 23, p.51).** On nine benchmarks it is
  better on 1, worse on 2 and not distinguishable on 6. OOLONG widens to
  −26.7 [−32.0, −21.4].
- **Handing over the specialist's advantage (Tables 19–21).**
  - Its tools or data: 61 of 106 recovered, against 33 in a plain re-run.
  - Its steps: 32 of 43 against 10. On all 48 wins of four benchmarks, with
    no hand-picking, 32 against 14.
  - The same money spent on repeated attempts with a vote: 6 of 24, against
    17 with the steps.
- **Self-checking (p.48).** Codex re-read or format-checked its answer file in
  44% of runs, recomputed an answer in 5% and rewrote one in 1.7%.
- **Where pipelines lose (p.10, p.43).** In 44% of the 377 questions only
  Codex got right, the specialist had lost the answer inside its own pipeline
  [25, 62]. The two sides also fail together: when Codex is wrong the
  specialist is wrong 83% of the time.
- **Cost (App. I.1).** The specialist costs more on 14 of 20 with cached input
  priced at 10%, and on only 8 of 20 without that discount.

## Critique / open questions

- **"No significant difference" is not "equal".** The abstract gives the count
  with no warning. The appendix is candid about it. Fairly read: on six
  benchmarks a large gap is unlikely in either direction, on two it is
  probably small, and four are too small to say.
- **The 5–12–3 split depends on 20 uncorrected tests.** With a Holm correction
  only STaRK-PrimeKG, Test of Time and SSTQA stay significant (our
  calculation, from the paper's win counts and p-values). No loss does at the
  main sample sizes. Two wins also depend on the sample drawn: CRAG and
  Biomni-Eval1 are not significant on a 25% draw (p.37).
- **All three losses have a cause other than ability.** This favours Codex and
  is not in the abstract.
  - EarthBench's answer key was generated with the winning agent's own tools.
    Against the benchmark's second key the gap is not significant (p = .21).
  - InsightBench rewards longer lists. Codex gave a median of 8 insights and
    the specialist 33. Steps plus a longer list took Codex from 44.9 to 50.6,
    against 55.3.
  - OOLONG is the most convincing: the specialist labels every record and
    counts in code. It holds with a second model, by more.
- **The port may favour Codex.** Prompts, step limits and stop rules
  written for older models (GPT-4o to Claude Opus 4.6) were run mostly
  unchanged on a new one, while Codex is built for its vendor's models. DataSTORM, a winner, scored 5.6 points below
  its authors' own outputs. An LLM audit judged 22 of 25
  pairings misaligned (p.31), and the paper does not say how many of its 303
  findings were fixed before the final runs.
- **Test of Time turns partly on writing "3 years" for "3".** The specialist
  got none of 35 duration questions, 33 of them for the unit. One extra
  format sentence lifts Codex from 89.3 to 98.6, more than the gap between
  the two agents. The specialist was not given that sentence.
- **"A similar overall pattern" for Claude Code is generous.** 1 better and 2
  worse of 9 is not 5 and 3 of 20. Three of Codex's five wins were not
  compared: Opus 5.5 refused some of those specialists' requests.
- **The grouping by "who sees what" was made after reading the traces** (p.43).
- **Beside other notes.**
  - [[literature/papers/pan2026harnesstax]] finds the same shape among general
    harnesses: success rarely moves, cost does.
  - [[literature/papers/tan2026can]] makes the same point about power: on 88–89
    tasks a harness-by-model contrast must be near 11 points to be found. The
    paired gaps here are easier to detect, and samples of 15 to 100 still
    leave 9 points or more open.
  - [[literature/papers/zeng2026freehand]] argues that presets cost a strong
    model more than they save. Pipeline losses support that. The step transfer
    does not: some presets help a strong model that would not think of them.
  - [[literature/papers/hu2026beyond]] also finds that components written for
    the benchmark help strong models.

## Trust signals

- **Credibility:** 3 — Duke, Stanford and IBM; unreviewed; code promised but
  not released. In its favour: seeded samples fixed in advance, plain re-runs
  as controls, leak screening, and an appendix that reports results against
  its own headline.

## Follow-up

- **Relevance:** 4 — the broadest same-model test here of a general coding
  agent against specialists, five of the 20 benchmarks being science tasks. It
  adds a distinction [[concepts/harness-prescription]] lacks: between steps
  that filter what the model sees and steps the model would skip.
- **For this box (our inference).**
  - Start with a plain coding-agent session. Add a specialist's tool, or one
    named step, when a failure shows it is missing.
  - Write such a step as a required command or a binding rule. Offered as
    optional tools, MoCA's stages went unused on 9 of 16 questions (p.46).
  - Ask for exhaustive labelling and a recomputed answer. Codex rarely does
    either unprompted.
- **What would change this note:** specialists tuned by their authors for the
  same model, or the four weak nulls rerun at full size.
- **Candidates** (cited, not in the graph): Bandel et al. 2026 (General Agent
  Evaluation, arXiv 2602.22953); Cao et al. 2026 (coding agents as
  long-context processors, arXiv 2603.20432); Kim et al. 2026 (Towards a
  Science of Scaling Agent Systems, arXiv 2512.08296).
