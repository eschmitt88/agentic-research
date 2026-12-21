---
kind: paper
title: "Can Coding-Agent Leaderboards Tell Whether a Harness Advantage Is Model-Specific? An Audit of Terminal-Bench and SWE-bench"
authors: ["Yuanyuan Tan", "Yingxin Jia", "Youwen Zhu", "Weijia Han", "Shijin Wang", "Jinming He"]
institutions: ["Independent Researchers", "University of Washington"]
year: 2026
venue: "arXiv 2612.00693 (cs.AI), v1 2026-12-01, preprint, 10 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.00693"
code_url: null    # App. A mentions an artifact with frozen board copies; no link in the paper
citations: null
source: "raw/papers/tan2026can.pdf"
added: "2026-12-21"
relevance: 3
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/harness-prescription]]"
  - "[[concepts/hybrid-model-backends]]"
tags: ["harness-vs-model", "model-harness-interaction", "leaderboard-audit", "difference-in-differences", "two-by-two-design", "minimum-detectable-effect", "paired-standard-error", "task-sampling-floor", "protocol-mixing", "experiment-design", "terminal-bench-2", "swe-bench-verified", "observational"]
---

# Can Coding-Agent Leaderboards Tell Whether a Harness Advantage Is Model-Specific?

## TL;DR

Whether a harness helps one model more than another takes four scores: two
models, each in the same two harnesses, under one protocol. The authors look
for such "squares" among the top 20 of Terminal-Bench 2.0 and SWE-bench
Verified. About half the single-model entries have the four scores. **None has
four scores from within 30 days with matching recorded harness versions.** So
these boards cannot certify that any top entry's harness advantage is specific
to its model.

The part to reuse is the noise estimate. On 88–89 Terminal-Bench tasks with up
to five trials each, a typical four-cell contrast has a standard error of 4
points. **It must be about 11 points to be found 80% of the time** (our
arithmetic). No number of extra trials brings that below about 9.5.

## Claims

- The public records "cannot certify this comparison for any top-20 entry"
  (abstract).
- The gaps are in the newest entries (§4).
- A few added runs would give every single-model top-20 entry a square. A
  clean comparison needs a fresh design (§5).
- A leaderboard answers "which complete system scored highest", not "would
  this model keep its lead in my harness" (§6).

## Methods

- **Boards.** Terminal-Bench 2.0 as archived on 2026-08-26 (142 rows) and
  SWE-bench Verified as served on 2026-10-13 (180 rows).
- **Measure.** The difference of differences between two models and two
  harnesses, in percentage points. It removes any additive model or harness
  effect.
- **Screen.** First, does a square exist? Then, are the four dates within 30
  days, and does each harness show one identical version string? Neither board
  records comparable budgets for every cell.
- **Noise.** Paired by task. Terminal-Bench uses archived traces with up to
  five trials per cell and task. **SWE-bench uses one run per cell** on 500
  tasks.
- **Planning.** Integer programs find the fewest added runs, given assumptions
  on which vendor harnesses are locked to which models.

## Results

- **Coverage among single-model top-20 entries (Table 1).**

  | | Terminal-Bench 2.0 | SWE-bench Verified |
  |---|---|---|
  | In a square | 9 of 17 | 8 of 13 [4–8 by label rule] |
  | Square within 30 days | 6 of 17 | 3 of 13 |
  | Also matching versions | **0 of 17** | **0 of 13** |
  | Posted in the last 30 days, in a square | 0 of 6 | 1 of 4 |

- **Observed contrasts (Table 5).** Ten can be scored.

  | Board | Contrasts | Size | SE |
  |---|---|---|---|
  | Terminal-Bench | 4 | −6.29 to +5.34 | 3.8–4.2 |
  | SWE-bench, recent models | 3 | −1.6 to −0.8 | 1.7–2.1 |
  | SWE-bench, EPAM AI/Run | 3 | −19.0, −9.4, +6.4 | 2.4–2.9 |

- **Trials (App. C).** Median paired SE is 6.0 points at one trial, 4.4 at
  three and 4.0 at five. Ignoring the pairing gives 9.8 and 8.4 at one and
  five. The floor from task sampling is about 3.4.
- **SWE-bench (§5).** One run on 500 tasks finds 5–6 points at 80% power. That
  is more than any gap between neighbours in the top 20.
- **Price (Table 3).** Five added model–harness combinations on Terminal-Bench
  and three on SWE-bench give each target a square. A clean version needs 28
  and 20, or 12,460 and 50,000 task attempts at five trials.
- **Holistic Agent Leaderboard (§3).** 66 of 304 model pairs change order
  between scaffolds, counting only gaps of at least five points on both sides.

## Does it survive the noise?

Our reading of Table 5, taking a contrast over its standard error:

- **All seven outside the EPAM rows are within noise.** The largest is
  −6.29 with SE 3.82, or 1.6 standard errors.
- **The three EPAM rows exceed noise** (6.6, 3.9 and 2.5 standard errors). With
  Bonferroni over ten contrasts the first two remain. They compare Sonnet 4
  with Sonnet 3.5 and GPT-4o, their cells lie up to 14 months apart, and the
  sign depends on the reference chosen. The errors do not cover protocol
  differences, so this is not evidence of a model-specific harness effect.
- **So the boards show no clean interaction, and could not show one under
  about 11 points on Terminal-Bench.** That is absence of evidence. Purpose-built
  crossed studies are the place to look, and
  [[literature/papers/li2026finding]] has one contrast large enough to clear
  this bar (38 points on TB4).

## Critique / open questions

- **A missing version string counts as a failure.** The zero describes what
  the metadata can certify (App. A, stated). Some squares may have been
  consistent. The abstract's "cannot certify" is the right strength.
- **The abstract leaves out the label sensitivity.** 8 of 13 on SWE-bench drops
  to 5 if effort settings are kept apart and to 4 with raw labels.
- **"Five more runs" fixes only the bookkeeping.** Those squares would mix new
  runs with old submissions and still fail the authors' own screen. The useful
  figures are 28 and 20.
- **The newest-entries point rests on six and four entries**, which the
  authors say supports no general rule.
- **The noise floor is a two-point fit** on four blocks, three of which share
  the same models and tasks. The three-trial check uses overlapping runs.
- **The floor applies to a wider population of tasks.** For a claim about
  these tasks only, more trials keep helping (§5).
- **The 66-of-304 count has no noise test.** Five points is within reach of
  run noise on small benchmarks, so some of these may be noise.
- **It bears on [[literature/papers/bulut2026model]].** That study fits a 4–5%
  model–scaffold share to the same two boards. If the squares mix versions,
  dates and budgets, part of that share is protocol, not fit. Bulut says as
  much.

## Trust signals

- **Credibility:** 2. Mostly independent researchers, unreviewed, and the
  artifact is mentioned but not linked. In its favour: the boards are public,
  every scorable contrast is listed without selection, limits are stated, and
  the arithmetic we rechecked holds (noise fit, attempt counts).

## Follow-up

- **Relevance:** 3. It adds no harness result. It says what evidence a
  model-specific claim needs, and gives [[concepts/harness-prescription]] a
  detection threshold to hold such claims to.
- **For a downstream project (our inference).** To claim a harness suits one
  model, run all four cells under one protocol, pair by task, and report the
  interval of the four-way difference. At 89 tasks and five trials, do not
  expect to see less than about 11 points.
- **Candidates** (cited, not in the graph):
  - Hardy et al. 2026 (arXiv 2610.00651): agent boards rank systems reliably
    and the models inside them poorly.
  - Liu et al. 2026 (arXiv 2609.17394): SWE-bench's top entries can no longer
    be ordered; the source of the paired four-cell test.
