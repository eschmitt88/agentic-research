---
kind: paper
title: "What Survives Preregistered Testing in Multi-Agent Handoffs?"
authors: ["Xiaobo Chen", "Genliang Zhu", "Ziyuan Wang", "Chu Wang"]
institutions: ["University of Massachusetts Amherst", "Georgia Institute of Technology", "Duke University", "University of Illinois Urbana-Champaign", "Accentrust"]
year: 2026
venue: "arXiv 2612.04274 (cs.AI), v1 2026-12-02 (50 pages, no venue named). LLM coding and writing assistants used for scripts and drafting, per the paper's disclosure. Same four authors as chen2026signed (ref. [10])"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.04274"
code_url: null    # "finite reference and all frozen evidence are available from the authors on request"; plans hash-frozen (SHA-256) but not on a public registry
citations: null
source: "raw/papers/chen2026what.pdf"
added: "2026-12-08"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/hierarchical-delegation]]"
  - "[[concepts/intent-level-briefing]]"
  - "[[concepts/hce-evaluation]]"
tags: ["handoff", "parallel-fan-out", "merge", "conditional-requirements", "joint-constraint", "orchestrator-brief", "full-request-visibility", "structured-handoff", "summary-handoff", "merger-reread", "single-context-baseline", "quality-cost-frontier", "checklist-arm", "preregistered", "layered-preregistration", "manipulation-check", "instrument-artifact", "truncation-confound", "protocol-compliance", "fresh-roots", "random-effects-meta-analysis", "heterogeneity", "equivalence-testing", "tost", "ceiling-effect", "qwen3", "llama", "gpt-oss", "gemma", "glm", "gpt-6.1"]
---

# What Survives Preregistered Testing in Multi-Agent Handoffs?

## TL;DR

An orchestrator splits a request carrying a joint constraint ("a delay or a
packaging change, not both") across parallel subagents and a merger
combines their proposals. Over seven separately frozen layers (v3–v9),
about 8,800 workflows and nine models, scored exactly against a finite
specification, the paper crosses three interface factors: subagents see
the full request or an orchestrator-written brief; they return a free-text
summary or a structured record; the merger rereads the request or sees
only the handoffs. **No interface effect replicated.** The 8B models'
"effects" changed sign from one independently generated task set to the
next (I² 86–87%, between-set SD 12–14 points). Two headline effects were
made by the instrument: a 17-point structured-over-summary win compared
against empty summaries, and a GPT-5.6-luna visibility effect came from an
orchestrator that answered instead of delegating. Rereading at merge was
the only consistent sign (+3.9 pooled, I² 0%) and was not significant. On
five new models the interface contrasts were equivalent within ±10 points
for four. Two of those four were GPT-6.1 tiers at 100%, so the tasks could
not separate interfaces there. A single context that reads the whole
request was the cheapest arm for every model and never dominated on
quality and cost. It cost about a fifth of the cheapest parallel cell with
GPT-6.1. It was not always the most conformant: with Qwen3-8B on fresh
task sets it trailed the best parallel cell by 13.9–15.3 points.

## Claims

- Constraint loss at handoffs is already known (cited: Facts Without
  Rules, Governance at the Boundary, context compaction, MasDrift, their
  own Signed but Not Safe). The narrower question is which prompt-level
  interface choices keep conditional requirements across a parallel
  fan-out and merge, at what cost (§2.2, Table 2).
- Coverage of the actual joint tuple decides hard conformance: in a
  finite, model-free reference, concatenation and local-only checks give
  12 hard violations on 36 roots, pairwise-only 3, any global check 0
  (§5). So an interface means nothing without a complete-request control,
  which is the single context's role.
- Instrument artifacts produced or distorted every significant interface
  effect in the early layers (§7.4, §8, §9).
- Interface effects depend on the task distribution: with model, prompts,
  settings and lineages fixed, visibility and handoff form changed sign
  across three independently generated root sets (§10–11).
- On five newer models, equivalence tests turn the nulls into bounds:
  no interface difference larger than 10 points on these tasks, except
  where GLM-4.7-Flash's outputs hit the length limit (§13).
- Practical advice: start from a single context, treat interface advice
  derived from one request set with caution, and check truncation,
  format compliance and protocol compliance before attributing a
  difference to the interface (§15).
- The study does not attribute loss to the delegation or the merge
  stage and does not measure the latency benefit of parallelism (§1,
  §6.2).

## Methods

- **Task bank.** Six structural lineages (chained_condition,
  cross_entity_match, disjunctive_cover, graded_budget, nested_exception,
  preference_chain) × three fictional business domains × two variants =
  36 base roots per root set. Small Boolean domains. Hard requirements
  (feasible set F) and conditional ordinal preferences (quality set Q)
  are scored exactly. Lengths 1k–16k tokens via declared non-binding
  distractors, including out-of-scope near-miss conditions; source
  sentences verbatim and in order. Three independently generated root
  sets (original held-out; v6 fresh; v7 fresh), each with new rule
  templates, constants, variable names and domains, but the same six
  lineages.
- **Cells.** F/B: full request or orchestrator-written brief to the
  branch workers. U/S: free-text summary or structured record back. R/H:
  merger rereads the request or sees only handoffs. SC: one call reads
  the whole request. CHK (v5+): the orchestrator emits briefs plus a
  list of requirement sentences, kept only if they are verbatim
  substrings of the request; workers see brief + checklist, the merger
  checks every item without the request. The brief's prompt text is not
  printed and its content is not manipulated.
- **Endpoint.** Joint hard conformance: share of assigned workflows whose
  final assignment satisfies every hard requirement, under intention to
  treat (truncation, parse failures, an orchestrator that does not
  delegate all count as failures). One shared non-gold parser, an
  independent finite scorer, no LLM judge. Whole-workflow tokens counted
  (all calls, failed attempts included).
- **Statistics.** Matched cell pairs differing in one factor; cluster
  bootstrap over base roots (B = 10,000); Holm within each layer's
  family. v7: DerSimonian–Laird random effects over the three root sets
  at 1k, modified HKSJ test. v9: TOST at ±10 points, Holm over four;
  power for TOST on SC and H1 at a true zero stated in advance as at
  most 0.12 (Qwen3-8B variance). Pre-stated MDE about 11–13 points.
- **Layers.** Each layer's plan, collection and scoring code were
  SHA-256-frozen before its first test-model call.
  - v3 (confirmatory): Qwen3-8B and Llama-3.1-8B, 4-bit MLX, temperature
    0, seed 0; 612 workflows per family; a pre-registered throughput cut
    left 7 cells at 1k/8k and 3 at 16k, so each hypothesis has two
    matched pairs, not three. One disclosed pilot-informed instrument fix
    (a final-format instruction) before any held-out data.
  - v4 (sensitivity): Llama at max_tokens 2048; merger-only replays on
    the saved v3 handoffs (428 Qwen3, 370 Llama); Qwen3 summary cells
    rerun with an enforced-summary instruction.
  - v5 (extension): uncut 2×2×2 with a "genuine summary" instruction
    (quote each received requirement line, at most 12), CHK,
    Qwen3.6-35B-A3B, GPT-5.6-luna via a stateless Codex CLI call,
    a TravelPlanner-derived track (28 queries with author-added
    conditional rules, not the native benchmark); 2,032 workflows.
  - v6, v7: the eight parallel cells on two fresh root sets (576 and 288
    workflows), byte-identical prompts.
  - v8: SC on the fresh roots against the best parallel cell chosen on
    the data; Qwen3.6-35B-A3B on 18 roots of the third set.
  - v9: five new families (GPT-6.1-sol, GPT-6.1-terra at reasoning
    "high" via Codex CLI; gpt-oss-20b, Gemma-4-12B, GLM-4.7-Flash
    locally at 1k only), ten cells each on the v6/v7 roots, 4,464
    workflows. Nemotron-3-Nano failed the smoke gate and the pre-named
    reserve (GLM) ran. An independent JavaScript observer recomputed
    every cell, estimate, gate and dominance call (0 mismatches).

## Results

- **v3 confirmatory (pooled, Holm).** H3 structured − summary +17.0 ±
  23.9 (p < .001, supported); H1 full − brief −9.7 ± 17.5 (p = .002,
  contrary to prediction); H2 reread − handoff-only +4.5 (p = .127). H4:
  no length slope was negative. H3 lost significance under the 6-lineage
  bootstrap (p = .063); H2 reversed under the strict parser (−6.2).
- **The v3 artifacts.**
  - A post hoc manipulation check: every Qwen3 summary worker returned a
    bare JSON assignment (756 of 756, median 10 tokens). Llama's
    summaries were real (median 127). H3 for Qwen3 compared structured
    handoffs with an empty handoff; Llama alone gave +6.2 ± 33.5.
  - Llama truncated in 15–22% of full-visibility cells against 4–6% of
    brief cells, so visibility caused the truncation that scored as
    failure. Counting truncation as conformant moves pooled H1 from −9.7
    to −0.7, Llama's to +6.9.
  - Verbatim quote retention of cross-branch rules was ~0.84 in
    full-visibility cells and ≤ 0.24 in brief cells, yet brief cells
    conformed as well or better (descriptive). The authors suggest,
    untested, that the brief filters distractors; the post hoc split
    puts H1 mainly at 8k.
- **v4.** Llama H1 shrank to −4.2 at 2048 tokens (truncation still
  12.5–18%). Merger replays on fixed handoffs: reread +6.5 (layer-Holm
  p = .007; Qwen3 +11.2, Llama +1.1). Full − brief with the merger held
  fixed, rebuilt post hoc: −4.0 pooled. The enforced-summary rerun
  narrowly failed its manipulation check (88.9% vs 90%), so not
  interpreted.
- **v5 (original roots, genuine summaries).** Qwen3-8B: H2 +5.6 ± 13.2
  (Holm p = .028; three of four pairs positive, FSR − FSH −8.3); H1 +4.9
  n.s.; HM checklist − SC −5.6 n.s. H3′ structured − genuine summary
  −7.6 (p = .009), confirmatory under one of two readings of the plan.
  Qwen3.6-35B: structured parallel cells 92–100% vs SC 81–83%, nothing
  survives Holm. GPT-5.6-luna: the orchestrator answered instead of
  delegating in 29 of 144 brief and checklist workflows; H1 +20.8 and HM
  −19.4 under ITT, both 0.0 with those excluded. CHK never beat SC and
  cost 1.6–5.9× its tokens. TravelPlanner track: Qwen3-8B at the floor
  (4–14%), nothing supported.
- **v6 fresh roots.** H2 +2.4 ± 17.6 (p = .44), not replicated. H1 −19.8
  (Holm p = .005) and H3′ +11.5 (Holm p = .009): significant, in
  directions opposite to v5.
- **v7 meta-analysis (Qwen3-8B, 1k, k = 3).**

  | Contrast | v5 | v6 | v7 | pooled μ | I² | Holm p |
  |---|---|---|---|---|---|---|
  | H1 full − brief | +16.0 | −20.1 | −2.1 | −1.4 | 86% | .971 |
  | H2 reread − handoff-only | +3.5 | +3.5 | +6.2 | +3.9 | 0% | .473 |
  | H3′ structured − summary | −3.5 | +2.1 | +21.5 | +6.5 | 87% | .971 |

  Between-set SD 13.9 (visibility) and 12.3 (form), larger than either
  pooled mean. Prediction intervals exceed ±100 points at k = 3.
- **v8.** SC against the best parallel cell, chosen after seeing the
  data: −15.3 on v6 (Holm p = .018), −13.9 on v7 (n.s.). SC was still
  cheapest (4,307 vs 7,380 tokens; 1,240 vs 4,294), so never dominated.
  35B on 18 roots: H3′ 0.0, H2 +5.6, both n.s. at an MDE of 12–15.
- **v9 (Table 29).**
  - GPT-6.1-sol and -terra at the ceiling (every cell ≥ 97.5%): all four
    contrasts equivalent, bounds ≤ 2.7 and 0.0. No orchestrator answered
    instead of delegating. Retest of SC and FSR agreed on every workflow.
  - gpt-oss-20b: all four equivalent (bounds ≤ 6.6); SC and FSR at 100%.
  - Gemma-4-12B: H1, H2, H3′ equivalent (4.2–5.6); SC − FSR −8.3, not
    established (bound 13.9); SC 9.7 below the best observed cell (Holm
    p = .002, post hoc choice). Run resumed after an I/O halt; flagged.
  - GLM-4.7-Flash: SC − FSR +16.7 and H1 −13.9 supported, both from
    full-visibility structured cells with 16.7–18.1% length stops; under
    the truncation bound −1.4 and −4.9. H2 equivalent, H3′ not
    established (bound 9.4).
  - Post hoc, Qwen3-8B on the same roots: H1 −13.9, H3′ +14.8. None of
    the five new families reproduced them.
- **Cost (v9).** SC cheapest in every family and on every axis (tokens,
  seconds, USD); bootstrap probability on the frontier 1.00. GPT-6.1-sol:
  SC 12,464 tokens, $0.028, 7 s per workflow; parallel cells 56–67k
  tokens, $0.16–0.22, 71–115 s (5.8× the cost for the cheapest; terra
  5.4×). CHK never beat SC. GPT-6.1 spend $279 of a $400 cap.

## Critique / open questions

- **The frontier equivalence is a ceiling result.** Both GPT-6.1 tiers
  scored 100% in every cell. "Equivalent within ±10" there says these
  tasks are too easy to separate interfaces for frontier models, as the
  paper says itself (§13.4, §14.3). The informative bounds are
  gpt-oss-20b's (≤ 6.6) and Gemma-4-12B's (≤ 5.6), at 1k only.
- **±10 points is wide against the effects at issue.** The only
  consistent signal (rereading, +3.9) sits well inside it, and so would
  several briefing effects in [[concepts/intent-level-briefing]] (a
  1.7–4.2-point cost from a generic reminder; 4.6 points from deleting
  what the reader would not write itself). TOST power for SC and H1 at
  a true zero was stated as ≤ 0.12.
- **What "brief" and "summary" mean here.** The brief is whatever the
  orchestrator model writes for each branch; its prompt is not printed
  and its content is never varied. The "genuine summary" arm was
  instructed to quote each received requirement line verbatim. So the
  summary-vs-structured contrast is between two returns that both carry
  the requirement text, not between a lossy prose summary and a typed
  record.
- **Small, authored, synthetic bank.** Six lineages with small Boolean
  domains; the three root sets are new instances of the same lineages.
  The one natural-request track (TravelPlanner with author-added rules)
  floored the 8B model. One sample per workflow at temperature 0.
- **The single-context finding is "cheapest", not "best".** It was never
  dominated because it was always cheapest. With Qwen3.6-35B and with
  Qwen3-8B on fresh roots, the best parallel cell was 10–15 points more
  conformant (that cell chosen on the data). Latency gains from parallel
  execution were not measured; v9's wall-clock seconds are as run.
- **Artifacts are on request, plans are not on a public registry.** The
  layering is unusually transparent (every departure listed, a v3 H3
  that was later reversed is kept in the headline table), but nothing
  can be rerun from public materials.
- **Same group as chen2026signed.** Both papers use the
  orchestrator–branches–merger topology on synthetic joint-constraint
  tasks with Qwen3-8B, gpt-oss-20b and GPT-5.6-luna. Agreement between
  them is not independent replication.
- **Against the candidates-file entry (item 12).**
  - Correct: arXiv 2612.04274, 2026-12-02, 4 authors, seven
    preregistered layers, over 8,000 workflows, nine models, exact
    scoring with no LLM judge; the three factors; "no interface effect
    held up across task sets"; reread +5.6, Holm p = .028, not on fresh
    roots (+2.4, p = .44).
  - Wrong: "Equivalence tests bound every contrast within ±10 points for
    four further models." v9 ran five new models. All four primary
    contrasts were equivalent for three (GPT-6.1-sol, GPT-6.1-terra,
    gpt-oss-20b); for Gemma-4-12B only the three interface contrasts
    were (SC − FSR −8.3, not established, bound 13.9); GLM-4.7-Flash
    had two supported differences. Two of the four are at the ceiling.
  - Slip: "Two early effects came from the instrument" is the abstract's
    wording; the full text says only GPT-5.6-luna's were pure artifacts.
    The Qwen3-8B visibility and form effects were inflated by empty
    summaries and truncation but stayed large on fresh roots (−19.8;
    +11.5, +21.5) and changed sign between root sets.
  - Missing: the single context (cheapest, never dominated, ~1/5 the
    cost at GPT-6.1, but 13.9–15.3 points below the best parallel cell
    on fresh roots), which is in the abstract; I² 86–87%; the checklist
    arm never beating SC; artifacts only on request.
  - The Why is above the text. See Follow-up.
  - Verdict: summary at the text on its numbers, slightly above it on
    the equivalence sentence; the Why above it.

## Trust signals

- **Credibility:** 3. Four authors from UMass Amherst, Georgia Tech,
  Duke, UIUC and Accentrust; arXiv preprint, not peer-reviewed; LLM
  assistance disclosed. Weighs up: seven hash-frozen layers with every
  departure listed, intention-to-treat throughout, manipulation checks
  that overturned the authors' own confirmatory result, three
  independently generated task sets with a pre-specified meta-analysis,
  equivalence tests with power stated in advance, an independent
  re-implementation of scoring. Weighs down: no public code or data,
  plans not on a public registry, a small authored Boolean bank, one
  sample per workflow, frontier models at the ceiling.
  - For:
    - Reports the reversal of its own v3 headline (+17.0 → −7.6 with
      genuine summaries) and keeps it in Table 1.
    - Pre-named reserve model and smoke gate; two halted v9 runs
      disclosed and flagged.
  - Against:
    - Everything on request; the brief and summary prompts are not
      printed.
    - Several key reads (H1 merger-fixed, truncation bounds, GPT-5.6-luna
      exclusions, Qwen3 v9 reference) are post hoc, labeled as such.

## Follow-up

- **Relevance:** 4. Material new evidence for
  [[concepts/hierarchical-delegation]]: a second preregistered null on
  "field-indexed handoffs do not drift" (after chen2026signed, same
  group), and a single-context control that was never dominated and cost
  about a fifth as much at the frontier. It also gives
  [[concepts/hce-evaluation]] its clearest case of a design effect that
  flips sign between independently generated task sets. Not 5: one
  synthetic topology, no public artifacts, frontier at the ceiling.
- **How far the Why reaches (checked against both concepts).**
  - *hierarchical-delegation, guidance 2* ("free-text handoffs drift;
    field-indexed handoffs do not"): reached. The concept already
    rewrote it on chen2026signed's evidence to "handoffs need a checked
    contract, not fields". This paper agrees: structured vs summary was
    root-set dependent for Qwen3-8B and within 2.8–5.6 points for the
    newer models. Same authors and topology, so it strengthens the
    rewrite rather than adding an independent source.
  - *intent-level-briefing* (goal, hard constraints, reasons, missing
    context; method left to the reader): not reached. No arm varies
    brief style (intent vs procedure) or brief content. "Brief" here is
    the orchestrator model's own projection of the request, and "full"
    is the raw request with up to 16k tokens of distractors. If
    anything, a model-written brief did as well as or better than the
    raw request at the child, which fits P6 ("don't restate what the
    reader can discover") more than it contradicts P5 ("hand over
    context"). The merger could still recover the joint rule by
    rereading.
  - *"State the shape of what to send back"* (user's guide, P2): not
    tested as a contrast; both arms stated a format. The paper is
    evidence that compliance with the stated shape must be checked: the
    pilot mergers returned bare scalars, and every Qwen3 summary worker
    returned a bare assignment instead of a summary.
  - Models: no Claude reader or writer; the newer models are either at
    the ceiling (GPT-6.1) or run at 1k only, and a ±10 margin cannot
    exclude the few-point effects the briefing sections report. So the
    paper reaches "fields alone" and "the single-context default", not
    the briefing advice.
- **Box check (our inference).** For a task where the whole request fits
  one context, the default should be one agent, and a fan-out should
  have to show a gain that pays for 5× the tokens. That is already the
  reading of lyu2026when and he2026recursive in
  [[concepts/hierarchical-delegation]]. Nothing here argues for
  changing the writing guide's P1, P2 or P5.
- **Cheap checks.**
  - Ask the authors for the brief and summary prompts; the contrast
    cannot be read against briefing advice without them.
  - The rereading effect (+3.9, I² 0%) needs roughly 160 base roots at
    1k for 80% power at the v6 per-root SD of 17.6 (our arithmetic),
    against 108 run; two or three more root sets would settle it.
- **Concept candidate waiting for a second source.** *Task-distribution
  heterogeneity as the replication unit*: an interface or design effect
  is reported with a between-task-set variance from several
  independently generated banks, not from one bank's resampling. For now
  it stays a section under [[concepts/hce-evaluation]].
- **Candidates** (cited, not yet in the graph):
  - Wang, Goyal, Chandrasekharan & Sundaram 2026, "Facts Without Rules:
    Boundary Metadata Collapse in Multi-Agent LLM Handoffs" (arXiv
    2608.29028); already a candidate from chen2026signed and cited in the
    intent-briefing project's guide.
  - Li & Wang 2026, "Governance at the Boundary" (arXiv 2608.16055).
  - Xu et al. 2026, "MasDrift" (arXiv 2608.07556): re-anchoring pending
    calls to the original request, the closest prior to merger reread.
  - Li 2026, "When Single-Agent with Skills Replace Multi-Agent Systems
    and When They Fail" (arXiv 2601.04748).
  - Lin et al. 2026, "SquidAgent: Parallelize Wisely, Coordinate
    Efficiently" (arXiv 2610.08647).
  - Banerjee & Chadha 2026, "Routed Graph Handoff" (arXiv 2608.25277;
    author-reported EMNLP 2026 acceptance).
  - Kahani & Bagherzadeh 2026, "Mutation Testing for Multi-Agent
    Workflows" (arXiv 2611.09895).
