---
kind: paper
title: "Verified Experience and Shared Skills for Safe, Speedy, Self-Evolving Coding Agents"
authors: ["Guangyuan Wang", "Wei Deng", "Langlin Wan", "Yinling Zhang", "Shilong Liu"]
institutions: ["Mila – Quebec Artificial Intelligence Institute", "McGill University", "Independent Researcher", "Carnegie Mellon University", "The Ohio State University", "Columbia University", "Princeton University"]
year: 2026
venue: "arXiv 2612.07455 (cs.SE), v1 2026-12-04 (38 pages incl. appendices, no venue named)"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.07455"
code_url: "https://github.com/sai-foundation/s-code"    # public, Apache-2.0, created 2026-08-27, last push 2026-11-13; experiments ran on unreleased "research builds" that differ in details (lexical router); docs https://sai-foundation.github.io/s-code-docs/; contents not audited
citations: null
source: "raw/papers/wang2026verified.pdf"
added: "2026-12-08"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/verified-memory-writes]]"
  - "[[concepts/skill-library-lifecycle]]"
  - "[[concepts/selective-memory-retrieval]]"
tags: ["self-evolving-agents", "experience-reuse", "lesson-distillation", "coding-agent", "acquisition-trigger", "fail-edit-pass", "observed-repair", "owner-approval", "quarantine", "scoped-memory", "privacy-reset", "encrypted-store", "shared-skill-registry", "independent-evaluators", "count-rule", "attested-counts", "poisoning-probe", "sanitizer", "same-source-summary-control", "content-ablation", "applicability-condition", "near-miss-tasks", "lexical-router", "transfer-distance", "acquisition-prompt", "task-cluster-bootstrap", "holm", "single-model", "claude-sonnet-4.5", "ai-drafted-paper"]
---

# Verified Experience and Shared Skills for Safe, Speedy, Self-Evolving Coding Agents

## TL;DR

The self-evolution layer of S-Code, an open-source coding harness, turns
an agent's observed repairs into short lessons ("Experiences") with model
weights, agent code and retrieval policy fixed. A candidate is distilled
only from a completed turn in which one check (a `run_command` with
identical hashed arguments) failed, an `apply_patch` edit followed, and
the same check then passed, with no later edit and the turn's last check
passing. One tool-free call writes a lesson (≤ 400 chars) and an
applicability statement (≤ 200). Candidates are quarantined until the
owner approves (or an eligible evaluation does); approved lessons return
to later sessions of the same actor and workspace as "derived-untrusted"
context. A Skill published from an Experience reaches other agents only
when two authenticated evaluators other than the publisher file
qualifying count receipts. On two author-built recurring suites (coding
and terminal; 36 targets each, three disjoint 24-source histories,
claude-sonnet-4-5, one run per cell), Experiences beat no memory by
+10.6 and +12.0 pp at 24 and 48 calls (Holm 0.033, 0.025). Against a
summary memory of the same source runs through the same router, the gain
was +4.6 and +6.9 pp, positive in all four suite-budget cells but not
significant (Holm 0.20, 0.19; post hoc pooled +5.8 pp, p = 0.030). It
fades with distance (near +8.3, adjacent +2.8, broad −0.7 pp over the
summary) and is +2.3 pp over the summary on adapted subsets of nine
public benchmarks. The skill gate ran end to end on three families and
verified two.

## Claims

- "The harness distills a candidate Experience when a failing check
  passes after an edit and admits it to later sessions only after
  approval; a published Skill reaches other agents once two evaluators
  other than its publisher report qualifying results" (abstract).
- "Experiences raised success over no memory by 10.6 and 12.0
  percentage points at two call budgets, both significant after Holm
  correction, and used 22 to 23% fewer model calls per solved task"
  (abstract, §4.2, §4.7).
- Gains over a summary memory of the same source runs "are positive but
  uncertain" (Table 3); the control "separates what the S-Code lifecycle
  adds from what any memory of those runs provides" (§4.8).
- "With its stored procedure, the agent completed the relevant check
  more than twice as often as with the summary, and its applicability
  condition kept the procedure off most near-miss tasks" (§1, §4.3).
- A rerun reminder in the source prompt "raised approved lessons from 37
  to 66 of 144 sources" (§4.4).
- "An Experience helps on tasks that share its procedure, and the
  evidence gives it no measurable value in a new environment" (§4.5).
- A recovery "leaves open whether the edit caused the pass"; "an
  approved Experience or a verified Skill can still be wrong or
  unhelpful" (§3.1, §5).

## Methods

- **Acquisition (Alg. 1, Eq. 9).** Verifier observation = any
  `run_command` that started and exited; identity = SHA-256 of complete
  canonical arguments, so only an identical rerun counts. Edit
  observation = a file written by `apply_patch`. The chosen check is the
  qualifying one whose final pass came last. Evidence: the check's
  display arguments, its latest failure excerpt (≤ 300 chars), up to ten
  edited paths, and the failure count. Secret-pattern match → no
  candidate. Distill: one call at temperature 0, 512 output tokens, 15 s,
  evidence only; reply screened for secrets, ten "weakening" markers,
  echoed paths, "line n". Failure → deterministic fallback lesson.
  Stored AES-256-GCM-encrypted under a privacy lock; runs in the
  background after the turn. Turns that end at the 48 model-call or 64
  tool-call limit cannot contribute.
- **Admission (Alg. 2).** Only the owning actor decides; decisions are
  final and audited. Manual promotion (default): owner approval alone.
  Evaluated/automatic: the newest evaluation must be eligible =
  complete (1–16 held-out tasks, 5 repeats per setting) ∧ clean
  poisoning probe ∧ count rule `P_cand + 1 ≥ P_base` and no task with 0
  candidate passes where baseline passed ≥ 3. The paper calls this "a
  count screen with a one-pass tolerance" with no test of improvement or
  non-inferiority. The evaluator attests the counts; the harness
  recomputes the verdict from them and runs no task.
- **Product retrieval.** The eight newest approved, unexpired (90 days)
  records of the actor and workspace, no relevance ranking, priority
  800, fixed preamble labelling them untrusted data.
- **Sharing (Alg. 3, Eq. 7).** Publication on explicit request, from an
  approved, distilled lesson with a bound eligible evaluation, through a
  pattern sanitizer (paths, secrets, agent-addressed text, confusables;
  any match rejects). VerifyGate: ≥ 2 authoritative evaluators other
  than the publisher, each passing the count rule, and pooled candidate
  pass rate ≥ pooled baseline. "Independent" = a principal other than
  the publisher; it "may use the same model as the publisher". Any
  authoritative safety failure, the publisher's included, deprecates
  permanently. Forks supersede on ≥ 2 independent matched comparisons.
- **Experimental settings (§4.1).** Base (no item). Simple Memory: one
  summary per source trajectory, one model call each, all 24 sources of
  a history. Memory: the approved Experiences from the same histories
  (2–10 per store), "admitted after owner review by the authors" on a
  three-point checklist (evidence present, no secrets, applicability
  specific enough to exclude obvious near-miss tasks). Both memory
  settings deliver at most one item via the same token-overlap Jaccard
  router (threshold 0.28), which replaces product recency retrieval.
  Delivered length median 81 vs 80 tokens.
- **Studies (Table 2).** Recurring suites (432 triplets); content
  ablation (3 repair families × 16 applicable + 10 near-miss, one fixed
  item; two authors labelled actions and checks, < 4% disagreement);
  acquisition prompt (144 sources); nine benchmark subsets (200 tasks,
  600 triplets, 8–36 tasks each, adapted protocols); transfer distance
  (near/adjacent/broad, 12 per suite × 3 stores × 2 budgets); retrieval
  policy (24 targets × 2 repeats); accumulation (36 tasks × 3 orders);
  shared Skills (3 families, 3 gate tasks × 5 repeats per evaluator, 2
  consumers × 18 tasks).
- **Model and statistics.** claude-sonnet-4-5-20250929 for every
  attempt, provider-default sampling, one run per setting and store
  except retrieval (2) and skill gates (5). Recurring suites: task-cluster
  bootstrap CI and task-cluster sign-flip permutation test; primary
  family = the four Memory-vs-Base/Simple comparisons, Holm-adjusted.
  Elsewhere exact McNemar, which treats units sharing a task as
  independent (the paper says this overstates precision). Difficulty
  levels, delivery rates and the pooled-budget summary are post hoc.
- **Development history (App. C).** Oct–Nov 2026 campaigns on
  GPT-5.6-luna, one source history per store, recency retrieval, no
  summary control: "small, null or unfavorable reuse results outside two
  small positive studies".
- **Authorship.** Claude Code drafted the manuscript and statistics
  scripts; a Codex agent reviewed claims against run records; the
  authors state they verified results.

## Results

- **Recurring suites (Table 4, 216 task–store pairs per budget).**

  | Budget | Base | Simple | Memory | M vs S (+/−, Δ, p) | M vs B (+/−, Δ, p) |
  |---|---|---|---|---|---|
  | 24 | 93 | 106 | 116 | 30/20, +4.6, 0.20 | 40/17, +10.6, 0.011 |
  | 48 | 128 | 139 | 154 | 38/23, +6.9, 0.095 | 48/22, +12.0, 0.006 |

  Holm: 0.033 and 0.025 (vs Base), 0.20 and 0.19 (vs Simple). Simple vs
  Base: +6.0 (p = 0.099) and +5.1 (p = 0.17). Per suite, Memory vs
  Simple is +3.7 to +7.4 pp, every CI crossing zero. By store, Memory
  beat Simple in 8 of 12, tied 1, trailed 3 (coding store A trailed at
  both budgets); terminal store B at 48 calls gained +16.7 pp (6/0).
  Middle-difficulty targets at 24 calls: 47 vs 34 vs 29 of 72 (+18.1 pp
  over Simple, p = 0.015, post hoc).
- **Delivery.** The router cleared threshold on 320 of 432 Memory
  requests and 359 of 432 Simple Memory requests (stores of 2–10 vs 24
  items).
- **Content ablation (Table 5, 48 applicable / 30 near-miss, 48
  calls).** Applicable: procedure started 43 vs 24 (Memory vs Simple;
  20/1 paired), check completed 34 vs 14 (23/3), pass 32 vs 26 (11/5,
  p = 0.21); 8 of 11 wins were cases only Memory completed the check.
  Procedure removed: 25 / 14 / 26 (= Simple). Unrelated Experience: 21
  / 10 / 21 (≈ Base 21 / 11 / 23). Near miss: procedure started 6
  (Memory) vs 16 (Simple), +3/−13, p = 0.02; with the applicability
  condition removed, 23 started and 16 of 30 passed vs 21 for Memory and
  Base (unpaired, descriptive). Condition removed on applicable: 33
  passes.
- **Acquisition (§4.4, Table 6).** 288 standard-prompt sources: 93
  solved without a corrective event, 82 no qualifying repair, 45
  candidates rejected at owner review, 68 approved. Low difficulty: 63
  of 96 direct. Rerun reminder on the 144 48-call sources: candidates
  60 → 81, approved 37 → 66 (34 gained, 5 lost, +20.1 pp, p < 0.001;
  the "78%" is 66/37). Hidden-test source success 94 → 106; 45 of the 66
  approved reminder sources passed hidden tests, so 21 approved lessons
  came from sources that failed them.
- **Benchmarks (Table 7, 600 triplets, 48 calls).** Base 308, Simple
  324, Memory 338. Memory vs Base +5.0 pp (93/63, McNemar p = 0.020,
  descriptive because triplets share tasks); vs Simple +2.3 pp (73/59,
  p = 0.26). Memory > Base on all nine subsets by 1–8 triplets; vs
  Simple five up, two tied, two down (BigCodeBench −2.2, BIRD −2.1).
  Memory fixed 73 of Simple's 276 failures and broke 59 of its 324
  passes; break-even at a loss costing 1.24 wins. Terminal-Bench 2, BIRD
  and SkillsBench ran targets only if each source history yielded an
  approval.
- **Transfer distance (144 triplets each).** vs Simple: near +8.3
  (28/16, p = 0.096), adjacent +2.8 (29/25), broad −0.7 (14/15). vs
  Base: +14.6, +7.6, 0.0. Delivery fell with distance (32 → 23 → 11 of
  36 at one budget).
- **Retrieval policy (24 × 2).** Gated 28, Always 27, Random 25, Base
  25 of 48. Gated vs Random +7/−4, p = 0.46.
- **Accumulation (36 × 3 orders).** Frozen 18/18/18; growing Memory
  18/21/21; growing summary 19/19/20. Growing vs frozen +15/−9,
  p = 0.31.
- **Shared Skills (Tables 8–9).** Publisher / evaluator A / evaluator B,
  passes of 15 without → with: CSV round-trip 9→12 / 9→11 / 9→9,
  verified; unit conversion 8→10 / 9→10 / 7→10, verified; stable sorting
  9→11 / 8→11 / 7→8, held as candidate because one of B's tasks fell
  4 → 0. Consumers (72 tasks): Skill 47, sanitized summary 43, Base 41
  (vs summary +13/−9, p = 0.52; vs Base p = 0.29). Policy tests: one
  evaluator verified 0 of 3; safety failure deprecated 2 of 2.
- **Resources (Table 10).** Calls per pass: 29.2 vs 37.8 (Base) at 24,
  32.1 vs 41.4 at 48 (−22.8%, −22.5%). Tokens per attempt 150.2 vs
  159.5 k and 271.8 vs 298.6 k; cost units per attempt 0.128 vs 0.136
  and 0.227 vs 0.245. Attempts hitting the 24-call cap: 26 vs 31
  (Simple) vs 55 (Base). Completion time not measured; owner review not
  counted.

## Critique / open questions

- **The same-source control holds the runs, the budget and the router
  fixed, not the selection.** Simple Memory summarises all 24 sources of
  a history, including the 93 solved directly and the 82 with no repair.
  Memory holds only the 2–10 that passed the fail→edit→pass trigger and
  the authors' review. So the comparison measures the whole pipeline
  (trigger + human filter + lesson format) against an unfiltered
  summary. No arm isolates the trigger: neither summaries restricted to
  the approved sources nor lessons distilled from all sources without the
  trigger. The content ablation isolates the lesson's procedure and
  condition, not the acquisition signal.
- **The reviewer was the authors, unblinded.** Owner review rejected 45
  of 113 candidates, and one criterion was an applicability statement
  "specific enough to exclude obvious near-miss tasks", judged by people
  who built the suites and their near-miss tasks (our inference: a
  possible route for target knowledge into store selection; the paper
  does not discuss it). The Simple Memory items had no review.
- **"Beat the summary in every suite" is a direction, not a result.**
  The per-budget gains are short of significance before and after Holm;
  only the post hoc pooled summary reaches p = 0.030. Three of 12 stores
  trail the summary. The paper states all of this; the abstract's
  "exceeded … in every suite and at both budgets" is the strongest
  phrasing of it.
- **"22–23% fewer calls per solved task" is mostly the success gain.**
  The ratio divides all calls, failures included, by passes. Per attempt
  (our arithmetic from Table 10): calls about 15.7 vs 16.3 at 24 and
  22.9 vs 24.5 at 48, i.e. 4–7% fewer; tokens 6–9% fewer. "Speedy" in
  the title rests on this; wall-clock time was not measured.
- **"Verified" means a local recovery, not correctness.** The check is
  any command the agent ran; 21 of 66 approved reminder-prompt lessons
  came from sources that failed hidden tests; BIRD's query tool exits 0
  for any output, so it yields no lessons. The paper says the recovery
  "leaves open whether the edit caused the pass".
- **The skill gate is independent of identity, not of model or of the
  work.** Evaluators may share the publisher's model (all runs here used
  Sonnet 4.5); the registry recomputes verdicts from counts the
  evaluators attest and runs nothing; the count rule allows a one-pass
  loss and tests no improvement. CSV round-trip was verified with
  evaluator B at 9 → 9. On 3 tasks × 5 repeats, chettupalli2026certifying
  (same digest, item 11) estimates tens to hundreds of paired variants
  for a certified admission. The one hold-back (stable sorting, one task
  4 → 0 for evaluator B) is consistent with an independent evaluator
  catching what the publisher's totals hid, but it is one case and the
  publisher's per-task counts are not reported.
- **Safety is tested by construction, not by attack.** Controls are
  backed by unit and policy tests (Tables 14, 19) and one poisoning
  probe per receipt; adversarial memory attacks are "outside this
  evaluation". The sanitizer is pattern-based and "may miss paraphrased
  instructions".
- **Scope of evidence.** One model and provider route; one run per cell;
  suites designed so tasks recur; benchmarks on sampled, adapted subsets
  (8–36 tasks); stores of 2–10 lessons; a research router, not the
  product's recency retrieval; earlier campaigns on another model were
  mostly null. The applicability-condition result is behavioural and
  paired (6 vs 16 near-miss starts) but its success effect is unpaired.
- **Numbers check out internally.** Table 4 suite rows sum to the pooled
  rows (93, 106, 116; 128, 139, 154; discordant pairs 30/20, 38/23,
  40/17, 48/22). Table 7 columns sum to 308, 324, 338 and 73/59 over 200
  tasks. Acquisition 93 + 82 + 45 + 68 = 288; approvals per store
  (Fig. 4a) sum to 68. The 22.8% and 22.5% match "23% and 22%".

## Trust signals

- **Credibility:** 3. Authors at Mila/McGill, CMU, Ohio State,
  Columbia/Princeton and one independent researcher; arXiv preprint, not
  peer-reviewed; harness public under Apache-2.0, but the experiments
  ran on research builds, and run records are described as released
  without a located archive. The rubric gives 3 (reputable group, code,
  no review). Pulls up: task-cluster resampling, a declared primary
  family with Holm, every comparison listed with its uncertainty (Table
  18), non-significant and negative results reported as such (summary
  gap, broad transfer, two benchmarks, App. C). Pulls down: one model,
  one run per cell, author-built suites, author review of every admitted
  lesson, a mostly null development history, an AI-drafted manuscript.
  - For:
    - The same-source summary control and the content ablations are
      more than the closest prior systems report.
    - Scope of each signal is stated: recovery ≠ causation, eligibility
      ≠ improvement, safety outside what either measures.
  - Against:
    - No arm isolates the acquisition trigger or the human filter.
    - Skill sharing is a three-family demonstration.

## Follow-up

- **Relevance:** 4. Material new evidence for
  [[concepts/verified-memory-writes]] (a write trigger in code, a
  quarantine-then-approve path, and a same-source control showing the
  pipeline's edge over an unfiltered memory is small and uncertain),
  [[concepts/skill-library-lifecycle]] (admission to a shared registry
  by two non-publisher principals, with the gate's weakness visible in
  its own table) and [[concepts/selective-memory-retrieval]] (an
  applicability statement in the lesson kept the procedure off near-miss
  tasks; a random item at matched delivery was not clearly worse). Not 5:
  coding tasks, one model, the headline over the fair control not
  significant.
- **How far the entry reaches.**
  - *Summary:* at the text on every number and ID: arXiv 2612.07455,
    2026-12-04, 5 authors, S-Code open source; +10.6 / +12.0 pp, Holm
    0.033 / 0.025; 22–23% fewer calls per solved task; summary beaten in
    every suite; gains shrink on benchmarks. No wrong number. Above the
    text in framing on two points. "Beat a summary memory built from the
    same runs in every suite" omits that the per-budget gains (+4.6,
    +6.9 pp) are not significant (Holm 0.20, 0.19) and that 3 of 12
    stores trail it. "22–23% fewer calls per solved task" is a ratio
    driven by the success gain; per attempt, calls fall about 4–7% and
    tokens 6–9% (our arithmetic).
  - *Why, `verified-memory-writes` gets a write trigger (a check
    flips):* at the text as design. The trigger's value is not
    isolated: Memory also passed the authors' review, and the control
    differs in selection. The flip certifies a local recovery; 21 of 66
    approved reminder lessons came from sources that failed hidden
    tests.
  - *Why, `skill-library-lifecycle` gets publisher-independent
    admission:* at the text as design, thin as evidence. Independence
    is of principal only (same model allowed), counts are attested and
    recomputed, the rule is a one-pass-tolerant screen, and a skill was
    verified with one evaluator at 9 → 9. Three families.
  - *Why, "the same-source summary memory is a fair control":* partly.
    Same source runs: yes. Same target budget: yes (24/48 calls; store
    building 6–13 vs 24 calls, both small, owner review not counted).
    Same retrieval: same router, threshold and one-item cap, matched
    item length (81 vs 80 tokens), but different store contents, so
    delivery differed (320 vs 359 of 432). Not matched: selection.
    Simple Memory holds all 24 sources unfiltered; Memory holds 2–10
    trigger-and-author-approved lessons. It is a fair control for "any
    memory of these runs", not for the trigger.
  - *Why, pairs with item 4 (zhang2026from, gates need an independent
    checker):* weakly. Both are independence of authorship only (there
    a second agent of unreported model; here a second principal that
    may share the model). Neither compares self-evaluation with
    independent evaluation on the same artifacts. The stable-sorting
    hold-back is one anecdote in the predicted direction. And the
    objects differ: zhang2026from checks the gates' code; S-Code's
    evaluators check an artifact's counts, and the gate trusts their
    report.
- **Box check (our inference, 2026-12-08).** The box writes lessons with
  no trigger: `/wrap` Findings, `/implement` diagnostics and auto-memory
  entries are written from intent or a single outcome (see the 10-27 and
  11-03 sections of [[concepts/verified-memory-writes]]). The cheap
  import is the trigger, not the registry: mark a lesson as
  repair-backed only when the session log holds a failing and then
  passing run of the same command around an edit, and keep others as
  unbacked. The rerun-reminder result (37 → 66 approvals) suggests asking
  agents to rerun their reproduction command is what makes such
  evidence exist. Untested here.
- **Concept candidate waiting for a second source.** *Repair-triggered
  lesson acquisition*: a lesson is written only from an observed
  fail → edit → pass of an identical check in one turn, acquisition rate
  is measured separately from utility, and the prompt that makes agents
  rerun their check is part of the mechanism. Adjacent: the Local-First
  RSI near-miss in the 12-07 digest (2611.40944: a weak proposer starves
  without verbatim failure evidence) and SWE-Exp. Recorded for now as a
  section under [[concepts/verified-memory-writes]].
- **Candidates** (cited, not yet in the graph):
  - Ma et al. 2026, SkillGen (arXiv 2605.10999): paired-run skill
    activation; accepted skills still regressed held out.
  - Chen et al. 2025, SWE-Exp (arXiv 2507.23361): experience bank from
    SWE-bench Verified trajectories with the gold patch in extraction.
  - Liu et al. 2026, "Agent skills in the wild" (arXiv 2601.10338):
    26.1% of 31,000+ marketplace skills had a vulnerability.
  - Xu et al. 2026, STAIR (arXiv 2607.29658): hierarchical abstraction
    of past repairs for coding agents.
  - Ma et al. 2026, SkillClaw (arXiv 2604.08377): skills evolved in a
    repository shared across users.
  - Li 2026, "Dynamic agent skills" lifecycle survey (TMLR).
