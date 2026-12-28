---
kind: paper
title: "The Bitter Lesson in Retrosynthesis: Minimal Agent Shells vs. Specialized LLM Harnesses"
authors: ["Alejandro Flores Sepúlveda", "Jean-Louis Reymond"]
institutions: ["University of Bern (Department of Chemistry, Biochemistry and Pharmaceutical Sciences)"]
year: 2026
venue: "arXiv 2612.38860 (cs.LG), v2 2026-12-24, preprint dated 2026-12-25, ICML format, 14 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.38860"
code_url: null    # no repository link in the text; the Freehand shell, AOT*, RetroGraft and the classical planners are the authors' published versions
citations: null
source: "raw/papers/floressepulveda2026the.pdf"
added: "2026-12-28"
relevance: 4
credibility: 3
status: deep-read
related_concepts:
  - "[[concepts/harness-prescription]]"
  - "[[concepts/scripted-tool-pipelines]]"
  - "[[concepts/programmable-evaluator-oracle]]"
  - "[[concepts/evidence-gated-completion]]"
related_experiments: []
tags: ["harness-prescription", "minimal-harness", "tier-reversal", "freehand", "retrosynthesis", "scientific-agent", "no-local-oracle", "domain-harness", "tree-search", "template-repair", "verifier-false-accept", "route-ranking", "classical-baseline", "api-cost", "budget-cap", "reasoning-effort", "gpt-6.3-astra", "gemini-4-neon", "mcnemar", "difference-in-differences", "offline-evaluation"]
---

# The Bitter Lesson in Retrosynthesis: Minimal Agent Shells vs. Specialized LLM Harnesses

## TL;DR

Plan syntheses for 100 drug-like molecules that have never been made. The
minimal shell is **Freehand, the same harness as
[[literature/papers/zeng2026freehand]]** — its bash loop and default prompt,
unmodified, with no chemistry instructions — but **different authors**: two
chemists at Bern, no overlap with the Microsoft group.

**How routes are judged: by software, after planning, never in a flask.** The
score is ChemCensor's: every starting material must be purchasable and every
step must have a precedent for its reaction centre and compatible functional
groups. Two forward reaction predictors re-check the top route. The authors
say plainly that nothing was tested in the lab (p.8).

The headline holds against the weaker of the two domain harnesses. Against the
better one, on the frontier model, the shell's first route is **24% against
23%, p = 1.00** (Table 2, p.6). And a local, free, non-LLM planner scores
**26.0%**, above every LLM arm but one.

## Claims

- A minimal shell overtakes specialized harnesses as the model gets stronger,
  in a domain with no fast local check (abstract, §6).
- The two harnesses fail in opposite ways: tree search throws away valid
  routes, repair accepts invalid ones (§4).
- Local repair lengthens routes and loses stereocentres (§4).
- The shell's own weakness is ranking: it finds passing routes and does not put
  them first, because nothing tells it a reaction will work (§4).
- Independent forward predictors confirm the lead is not an artefact of the
  scorer (§4).

## Methods

- **Planners (Table 1, p.3).** Freehand-Pure: bash, Python, RDKit and a
  read-only lookup against the 255,436-molecule URSA catalogue.
  Freehand+MLP adds one command that suggests precursors for a single step
  (AiZynthFinder's USPTO network). AOT*: AND-OR tree search over 270k
  templates with route retrieval. RetroGraft: repair of a complete route with
  the same templates and a reaction database. Plus zero-tool prompting and
  four classical search planners on local hardware.
- **Models.** GPT-6-Luna, GPT-6.1 Sol, GPT-6.3 Astra, and Gemini 4 Neon for
  three of the planners. Medium effort in the main table; low/medium/high on
  Astra only.
- **Targets.** URSA-expert-2026, 100 molecules with no published route, plus
  100 known drugs and agrochemicals for a subset of the arms.
- **Scoring (p.2–3).** Solv-0: structurally consistent, everything in stock.
  Solv-1: adds a precedent for each reaction centre. Solv-2: adds the
  functional-group check. The headline is Solv-2@1, the first route named. No
  planner can reach the scorer or the internet.
- **Forward check.** RetroChimera-forward and ReactionT5v2-forward predict the
  product of each step. On 190 real literature routes they recover every step
  in their top five 52.6% and 28.9% of the time, which sets the scale.
- **Budgets.** A cap per target of $0.15 to $3.50 by model. A run that hits it
  is scored on whatever it saved. RetroGraft, which is cheaper, was given
  repeated attempts until its total spend matched the shell's.
- **Statistics.** Paired by molecule: exact McNemar, sign-flip tests for the
  capability interaction, 20,000-resample intervals, Holm across the six
  interaction tests.

## Results

- **First route passing, Solv-2@1 (%), 100 novel targets (Table 2, p.6).**

  | Planner | Luna | Sol | Astra | Neon |
  |---|---|---|---|---|
  | Zero-tool prompting | 0 | 4 | 9 | – |
  | AOT* (tree search) | 3 | 4 | 7 | – |
  | RetroGraft (repair) | 4 | 20 | 23 | 22 |
  | Freehand-Pure | 1 | 28 | 23 | 26 |
  | Freehand+MLP | 3 | 33 | 24 | 31 |
  | RetroChimera-Retro*, local, $0 | 26.0 ± 0.0 | | | |

- **Against AOT*, the result the abstract leads with.** +29 on Sol and +17 on
  Astra for Freehand+MLP, +24 and +16 for the bare shell, at about 26% of the
  cost ($0.072 vs $0.281; $0.244 vs $0.950). The interaction with model
  strength survives Holm correction (p = 0.00012 and 0.0038, Table 5).
- **Against RetroGraft, the comparison the abstract softens to "at least as
  high".** +13 on Sol (p = 0.011), +9 on Neon (p = 0.064), **+1 on Astra
  (p = 1.00)**. The interaction with strength is not detectable on Astra
  (+2 [−6, +10]). On the 100 known compounds the gaps are +16 and +18
  (p ≈ 0.0004). RetroGraft costs a half to a third as much per target.
- **Within ten routes (Solv-2@10).** Freehand+MLP 41, 44 and 48 against
  RetroGraft's 20, 23 and 22. Given the same total budget as the shell,
  RetroGraft's restarts reach 34, 33 and 37, and the gap stops being
  detectable on Sol (+7 [−3, +17]).
- **The harnesses' opposite faults (p.5).** AOT* returned a failing route when
  it had a passing one on 5 targets with Sol and 10 with Astra. Applied
  separately to 566 of the shell's own first routes, RetroGraft's template
  verifier rejected none of the 165 that passed and **accepted 355 of the 401
  that failed (89%)**.
- **Ranking is the shell's fault (Table 3, p.7).** When a passing route is
  among its ten, Freehand+MLP puts it first 80.5% of the time on Sol but
  54.5% on Astra; RetroGraft, which submits one route, is at 100% by
  construction. At high effort the shell finds a passing route for 54 of 100
  targets and names one for 32.
- **Why Astra looks worse than Sol at rank 1.** It submits more alternatives
  (6.2 against 2.4) and covers more targets (44 against 41), so coverage and
  choice come apart. The authors say model and route count varied together and
  they cannot separate the two (p.4).
- **Route shape (Table 10, p.14).** The shell's first routes are 1.6–2.0 steps
  shorter (5.4–6.1 against 7.3–7.7) and keep 98.9–100% of shared
  stereocentres against RetroGraft's 94.9–96.6% on Sol and Astra; on Neon all
  three are at 99.5% or better.
- **Forward checks (Table 9, p.13).** RetroChimera-forward recovers every step
  of Astra Freehand+MLP's first route 74% of the time, against 53% for
  RetroGraft, 21% for AOT* and 74% for the classical planner.
- **Weak model, opposite picture (Table 2).** On Luna the harnesses end in
  purchasable material 73–96% of the time and the shells 21–26%. Everything
  passes Solv-2 on 0–4 targets, so there is nothing to rank.
- **Effort (Table 7, p.12).** Astra Freehand+MLP from low to high: 27 → 32 at
  rank 1 and 38 → 54 within ten, at 5.3× the cost. RetroGraft gains 5 points
  too, and the lead between them does not change (0 points [−12, +12]).

## Critique / open questions

- **The free local planner is the result the abstract buries.**
  RetroChimera-Retro* scores 26.0 at rank 1 and 44.7 within ten, with no API
  cost, beaten at rank 1 only by Sol Freehand+MLP (33) and matched within ten.
  The paper reports this and the discussion returns to the LLM contrast. A
  bitter lesson about general methods is on display, but the general method
  winning is a trained single-step model in a search, not an LLM in a shell.
- **"Beats the specialized harness" rests mostly on AOT*,** which scored 3–7
  of 100 on every model and was cut off by its wall-clock limit on 13, 19 and
  27 runs of 100. A harness that times out on a fifth of targets is a weak
  reference. Against RetroGraft the frontier-model gap is one point.
- **The clean tier reversal is Freehand against AOT* only.** Against RetroGraft
  the sign changes from −1 at Luna to +13 at Sol, but Astra's interaction is
  +2 [−6, +10], so the gap does not keep growing with strength. The paper
  states this and the Holm correction covers the right rows.
- **Caps cut both ways.** Neon Freehand+MLP hit its $2.50 cap on 52 of 100
  runs, 30 of them with no route written, counted as failures. So 30 of its 69
  rank-1 failures are a stopping problem, not a chemistry one. Of the 48
  runs that finished, 26 passed at rank 1 (54%). The cost-matched RetroGraft
  arm on Neon hit a wall-clock cap on 46.
- **The "neutral" forward predictor's best score belongs to zero-tool
  prompting** (47% on Astra, against 43% for Freehand+MLP), because its routes
  stop at unpurchasable intermediates near the target and so have fewer steps
  to get right (p.13). The forward check rules out scorer bias between
  stock-terminated planners; it is not a quality measure on its own.
- **One run per target, planner and setting**, 100 molecules. The known
  compounds may be in training data, as the authors note.
- **The second author co-wrote AiZynthFinder,** which supplies the MLP tool in
  the winning arm and one classical baseline. Not a conflict in the result, but
  the tool choice is not independent.
- **The ChemCensor pass is evidence, not truth.** Among failing first routes
  that did end in purchasable material, 56–67% had a precedent for every
  reaction centre and failed only the functional-group check. One worked
  example (p.13) is a real selectivity trap the shell walked into and the
  repair harness avoided.
- **Beside [[literature/papers/zeng2026freehand]].** Same harness, independent
  group, a new domain, and partial support: the shell wins where the harness
  is a search controller and ties where the harness is a verifier-guided
  repair loop. It also reproduces the weak-model half of the reversal
  (stock termination at 21–26% against 73–96%), which Freehand itself showed
  only on Terminal-Bench. Both papers evaluate one bounded task with an
  offline scorer.
- **Beside [[literature/papers/sang2026generalization]]** (ingested today):
  the same shape on 20 non-coding benchmarks with the model held fixed, and the
  same two mechanisms — a pipeline that discards what the answer needs against a
  procedure the model would not choose. Here the discarded-route count is
  explicit: 10 of 100 on Astra.
- **Beside [[literature/papers/hu2026beyond]]:** domain tools written for the
  task can help a strong model. The MLP adds 5 points on Sol and 1 on Astra,
  so the tool's value also falls with strength here.

## Trust signals

- **Credibility:** 3 — a domain group with published software to its name,
  paired tests with intervals, a Holm sensitivity check, two independent
  forward predictors, documented evaluator isolation and frank limits. Held
  at 3: unreviewed, no repository link, one run per cell, and the authors
  chose the baselines.

## Follow-up

- **Relevance:** 4 — the first test in this graph of the minimal-harness claim
  in a science domain where the model cannot check its own answer, and the
  first outside reuse of Freehand. Not 5: 100 molecules, one run each, and the
  frontier-model comparison with the stronger harness is a tie.
- **For this box (our inference).**
  - A thin shell is a reasonable default for a strong model *and* a free
    local planner may still beat it. Run the cheap classical baseline before
    building anything agentic.
  - Where there is no local verifier, the harness earns its keep at the
    ranking step, not the search step. Ask for several candidates and then for
    a separate decision about which to submit.
  - A verifier that passes 89% of bad work is worse than none: it stops the
    repair loop. Check any gate's false-accept rate on known-bad output before
    trusting it.
  - Budget caps need a write-early rule. 30 runs here spent the whole budget
    and saved nothing.
- **What would change this note:** routes tested in a laboratory; a shell arm
  with a ranking step; RetroGraft and the shell at matched spend on the known
  compounds.
- **Candidates** (cited, not in the graph): Song et al. 2026 (AOT*, ACL
  Findings); Liao et al. 2027 (RetroGraft, AAAI); Zagribelnyy et al. 2026
  (URSA and ChemCensor, NeurIPS/ICML); Maziarz et al. 2026 (RetroChimera,
  Nature); Wang et al. 2026 (rethinking harness-evolution evaluation, arXiv
  2607.12227).
