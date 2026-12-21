---
kind: paper
title: "When Self-Evolution Backfires: Pre-Commit Gating against Skill Contamination in LLM Agents"
authors: ["Linfang Shang", "Ming Xu", "Yiding Sun", "Tianle Xia", "Lingxiang Hu", "Lan Xu", "Ning Zheng"]
institutions: ["Tencent"]
year: 2026
venue: "arXiv 2608.05810 (cs.AI), v2 2026-09-17, preprint, 9 pages; supplement cited but not included"
peer_reviewed: false
url: "https://arxiv.org/abs/2608.05810"
code_url: null    # none named; the agent framework is cited as "Agentica" (Xu 2026) with no link
citations: null
source: "raw/papers/shang2026when.pdf"
added: "2026-12-21"
relevance: 4
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/skill-library-lifecycle]]"
  - "[[concepts/shared-substrate-contagion]]"
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/pass-at-k]]"
tags: ["skill-contamination", "skill-admission", "pre-commit-gate", "rollback", "lineage", "library-size", "non-monotone-evolution", "marginal-gain-selection", "subset-selection", "ab-replay", "training-split-result", "single-run", "terminal-bench-2", "intercode", "cross-model-transfer", "hy3", "tencent"]
---

# When Self-Evolution Backfires: Pre-Commit Gating against Skill Contamination in LLM Agents

## TL;DR

An agent writes skills from its own runs over five rounds on Terminal-Bench 2.
If every skill is kept, pass@1 rises from 48% to 62% and then falls to 50% as
the library grows from 35 to 179 skills. Removing 8 harmful skills afterwards
gets back about 2 points. A gate that tests each skill before use ("VaG")
climbs every round to 72% with 37 skills.

**All of that is measured on the 50 tasks the skills were written from**, in
one evolution run per arm. The paper calls these numbers "an optimistic upper
bound". The abstract does not say so. On the 25 reserved test tasks, VaG beats
the three-skill starting set by 12 points on the main model (32% → 44%), and
**the ungated library's test score is not reported**. On the one outside
benchmark with both arms, gated beats ungated by 3.5 points, within noise.
"Irreversible" is an interpretation; the data do not isolate it.

## Claims

- Past a critical library size, new skills lower performance: a
  "capability-contamination phase transition".
- A bad skill shapes later skills, because they are written with it in context.
  So deleting it later can't undo the harm: contamination is "structurally
  irreversible".
- Gating before use is therefore "a structural requirement, not an optional
  refinement".
- The three checks each catch "a largely disjoint class of harmful skills".

## Methods

- **Split of Terminal-Bench 2 (89 tasks).** Event (50): skills are written from
  these runs *and* the main results are scored on them. Holdout (14): used only
  inside the gate. Test (25): final evaluation only.
- **Arms.** Seed (3 hand-written skills), Ungated, Ungated + rollback, VaG. Main
  model Hy3. Five rounds, 3 runs per task, deterministic grading.
- **Gate 1, one skill alone.** A format check; a replay with and without the
  skill on the 14 holdout tasks, which passes if the rate is **no lower**; one
  LLM review for invented or contradictory advice.
- **Gate 2, skills together.** Greedy selection: add the skill with the largest
  joint gain on the holdout, keep it if the measured rate is strictly higher.
  Each estimate is the mean of 3 replays.
- **Rollback.** Remove the 8 skills identified as harmful, or, as an "oracle",
  those plus everything derived from them.

## Results

- **Main table, Event split (Table 1).**

  | Round | Ungated pass@1 (skills) | VaG pass@1 (skills) |
  |---|---|---|
  | R1 | 48% (35) | 52% (5) |
  | R2 | 60% (68) | 58% (15) |
  | R3 | 62% (105) | 62% (25) |
  | R4 | 52% (141) | 68% (30) |
  | R5 | 50% (179) | 72% (37) |

  Seed is 46%. Through R3 the two arms are level.
- **Rollback, Event split (Fig. 4).** Peak 62.3, final 50.0, after removing
  sources 51.7, after removing sources and descendants 56.7.
- **Removing one part of the gate, Event split (Table 2).** Holdout replay −10,
  joint selection −8, LLM review −4, format check −2 points.
- **Test split (Table 3), Seed → VaG.** Hy3 32 → 44, DeepSeek-V4-Pro 32 → 40,
  GPT-5.4 44 → 56, Claude Sonnet 4.5 48 → 56, Qwen3.6-35B 36 → 52. No ungated
  arm.
- **InterCode NL2Bash, 200 tasks (Table 4).** Seed 57.5, Ungated 65.5, VaG 69.0.
- **Tokens per trial (Table 1).** VaG 0.77-0.94M, Ungated 1.07-1.30M, Seed
  0.35M.

## What the gate asks for in evaluation runs

- **42 agent runs per estimate** (14 tasks × 3), if gate 1 also uses 3 replays
  as gate 2 does.
- **No significance rule.** Gate 1 passes a tie. Gate 2 passes one extra success
  in 42. With 42 independent runs an arm at a 50% pass rate (our simplification),
  the difference has an SE of about 11 points. A useless skill then passes gate
  1 about 54% of the time, and one that costs 10 points about 21%.
- **The cost claim is misleading.** The paper says the first two checks "use no
  LLM calls". The replay needs no LLM *judge*, but each replay is a full agent
  run. At 0.8-0.9M tokens a run, 42 runs is about 32-39M tokens per skill (our
  estimate, using Event token counts), with about 35 skills written a round. No
  gating cost is reported.
- **Gate 2's count looks too low.** "At most |W| − 1 joint replays" fits one
  pass down a list. Picking the best remaining skill each time, as described,
  takes up to 120 estimates for 15 skills.
- [[literature/papers/shawn2026pace]] has a table comparing this with PACE and
  SAGE. By their standard, both VaG gates are "keep it if the number went up".

## Critique / open questions

- **The peak is not resolved.** Each arm is one evolution run. The fall from 62%
  to 50% on 50 tasks is z ≈ 1.2 (ours, treating tasks as the unit). The paper
  says the opposite trends are something "50 tasks cannot produce by chance",
  while agreeing that single rounds are underpowered. No repeat run supports
  that. The R5 gap between arms (72 vs 50) is clearer, z ≈ 2.3, but it is on the
  training tasks.
- **Table 1 disagrees with itself on where the peak is.** From the difficulty
  columns (2 easy, 31 medium, 17 hard) we get 62.3% for R2 and 60.3% for R3, the
  reverse of the printed 60% and 62%. The other ten rows match. If the columns
  are right, the peak is at 68 skills, not 105.
- **"Irreversible" is not isolated.** Removing the bad skills *and* all their
  descendants still leaves 5.6 of the 12.3 points missing. If inherited flaws
  were the cause, that removal should have fixed most of it. The authors read
  the remainder as damage "baked into the pool's state". A simpler reading is
  that a library of well over 100 skills costs something by its size, or that
  the peak was partly luck. There is no arm that removes a random set of the
  same size or cuts the clean library to 37 skills.
- **The fractions of a gap are tiny counts.** 1.7 points is under one task in
  50. The introduction says rollback recovers 17%; Fig. 4 gives 14% (1.7 of
  12.3). Also, 62.3% and 51.7% are not possible scores for 50 tasks × 3 runs, so
  the base of Fig. 4 is unclear.
- **Eq. 5 is an assumption, not a finding.** It "holds whenever" a descendant
  inherited a flaw. How often that happens is not counted. One git example is
  given, with details in a supplement that is not in the PDF.
- **"Disjoint" checks are asserted.** No table shows what each check rejected or
  the overlap. The ablation shows drops of 1 to 5 tasks, one run each.
- **The holdout is spent too.** The same 14 tasks score every skill and every
  combination over five rounds. Nothing corrects for that.
- **Library size and quality move together.** VaG has a fifth of the skills, so
  "fewer skills" and "better skills" are not separated.

### Held-out against development data

| Claim | Data it rests on |
|---|---|
| Rise and fall, "phase transition" | Development (Event-50) |
| 72% for VaG, +22 over ungated | Development |
| Rollback recovers little | Development |
| Each check matters | Development |
| VaG beats Seed, five models | Held-out (Test-25), +8 to +16, i.e. 2-4 tasks |
| VaG beats Ungated | Outside benchmark only: +3.5 on 200 tasks, z ≈ 0.7 (ours, unpaired) |

VaG's gain over Seed on the same model falls from +26 on development tasks to
+12 on test tasks. The ungated library was run on at least some test tasks,
since the paper cites 4 of 7 git tasks failing after rollback. So the missing
test score is a real gap. On InterCode the ungated 179-skill library **beats**
Seed by 8 points, so the collapse did not carry over. The authors put that down
to short tasks.

## Trust signals

- **Credibility:** 2. An industry group with a sensible three-way split and an
  honest line about the development split. Held at 2: one run per arm, no code,
  a missing supplement, an inconsistent main table, and an abstract that gives
  training-task scores without saying so.

## Follow-up

- **Relevance:** 4. It measures removal against prevention for a self-written
  skill library, with a source-only and a full-lineage rollback arm. That is a
  question [[concepts/skill-library-lifecycle]] holds open. The design is worth
  more than the numbers.
- **Earlier second-hand account.** [[literature/papers/zeng2026resolution]]
  lists this paper as a candidate only, so there was nothing to check.
- **What would change this note:** the ungated library on Test-25; three or more
  evolution runs per arm; a random-removal arm of equal size; counts of what
  each check rejected.
- **For this box (our inference).** One cheap habit follows even if the effect
  is smaller than claimed: when a skill or lesson is written, record which
  skills were loaded at the time. Without that, removing a bad one can't reach
  what was derived from it.
- **Candidates** (cited, not in the graph): Lin et al. 2026, AHE (arXiv
  2604.25850); Xia et al. 2026, MetaClaw (arXiv 2603.17187).
