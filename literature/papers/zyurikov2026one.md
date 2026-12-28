---
kind: paper
title: "One Session or Many? Comparing How LLM Agents Search Code for Specification Violations"
authors: ["Lev Zyurikov", "Maria Khodorchenko"]
institutions: ["ITMO University"]
year: 2026
venue: "arXiv 2612.37939 (cs.SE), v1 2026-12-22, preprint, 10 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.37939"
code_url: null    # no code or data link in the PDF
citations: null
source: "raw/papers/zyurikov2026one.pdf"
added: "2026-12-28"
relevance: 3
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/hierarchical-delegation]]"
  - "[[concepts/harness-prescription]]"
  - "[[concepts/evidence-gated-completion]]"
tags: ["code-review", "specification-checking", "session-partitioning", "planner", "critic", "code-aware-mapper", "swe-bench", "nemotron", "single-run", "mcnemar", "llm-judge", "unvalidated-judge", "token-cost", "incomplete-reviews", "union-of-runs", "null-result", "python"]
---

# One Session or Many? Comparing How LLM Agents Search Code for Specification Violations

## TL;DR

A reviewer agent gets a specification and a repository, with no diff, and
looks for code that breaks the specification. Split across one session per
group of requirements it finds the known historical bug in **26 of 87** cases;
one session for all requirements finds **18**. **The paired difference does not
reach significance**: 13 gained, 5 lost, exact McNemar **p = 0.096**
uncorrected (p.5, Table 5), about +9.2 points [−0.2, +18.6] (interval ours).
The paper says "suggestive rather than established"; the abstract gives the
counts with no test.

**Tokens were not matched.** Both arms had the same ceiling of 465 model
responses, but the split arm used **962M tokens against 631M, 1.52×** (Table 2,
p.5). Detections per token are about equal (27 and 29 per billion, ours). Two
runs of one identical workflow differed by 4 detections (20 and 24, p.6). The
critic and the code mapper added no detections.

## Claims

- Separate sessions per requirement group detect the most targets and leave the
  fewest reviews incomplete, at the highest token cost (abstract, p.5).
- The mapper cuts tokens by 21–24% and the critic removes 11–21% of candidate
  findings, with no significant change in detection (p.5–6).
- Workflows are complementary: six together cover 34 of 87 (p.6).
- On code that matches the specification the agent never reports the fixed bug
  and produces 82% fewer findings (p.6–7).

## Methods

- **Tasks.** SWE-bench development split: 225 instances from six Python
  projects, cut to 87 by an LLM screen that saw the issue and asked whether the
  specification mentions the broken behaviour. They cover 85 distinct issues
  (p.4). pvlib, Astroid and pydicom supply 63 of the 87 (p.9).
- **Specifications.** Written by an LLM from the *latest* version of each
  repository, one per module. The agent also gets a hint naming the module (p.4).
- **Workflows (Table 1, p.4).** Direct (one session) or Partitioned (a planner
  splits the requirements, each has one owning group, groups run one after
  another), with optional acceptance criteria, code-aware mapper and critic.
  The critic does not see the target issue.
- **Model.** Nemotron 3.5 Super 120B for agent *and* judge, temperature 0. One
  review and one judgment per instance and workflow (p.4).
- **Budget.** At most 465 model responses per review. Calls reserved for a stage
  that is switched off can go to discovery (p.4).
- **Outcome.** An LLM judge that sees the issue decides whether any finding
  describes the same behaviour, location or mechanism (p.4). Incomplete reviews
  stay in the denominator.

## Results

- **Six workflows (Table 2, p.5; last column ours).**

  | Workflow | Detected /87 | Findings | Incomplete | Tokens (M) | M per detection |
  |---|---|---|---|---|---|
  | Direct | 18 | 930 | 43 | 631 | 35 |
  | Direct + Criteria | 14 | 912 | 54 | 304 | 22 |
  | Partitioned | 26 | 1,191 | 36 | 962 | 37 |
  | Partitioned + Mapper | 24 | 1,031 | 50 | 730 | 30 |
  | Partitioned + Critic | 22 | 917 | 47 | 911 | 41 |
  | Full Pipeline | 20 | 1,014 | 57 | 719 | 36 |

- **Paired contrasts (Table 5, p.9; intervals ours, Wald on paired counts).** We
  recomputed the p-values from the counts and they match.

  | Contrast | Gained / lost | Points | p |
  |---|---|---|---|
  | Direct → Partitioned | 13 / 5 | +9.2 [−0.2, +18.6] | 0.096 |
  | Direct → Full Pipeline | 7 / 5 | +2.3 [−5.5, +10.1] | 0.77 |
  | Direct → Direct + Criteria | 3 / 7 | −4.6 [−11.7, +2.5] | 0.34 |
  | Partitioned → + Mapper | 4 / 6 | −2.3 [−9.4, +4.8] | 0.75 |
  | Partitioned → + Critic | 2 / 6 | −4.6 [−10.9, +1.7] | 0.29 |

- **Every added stage left more reviews unfinished**, by 7 to 14 (Table 3, p.6).
- **The critic.** It rejected or merged 247 of 1,170 candidates (21.1%) without
  the mapper and 126 of 1,147 (11.0%) with it. In both settings it came with
  four fewer detections. Whether it removed false or true findings is unknown
  (p.6).
- **Union.** At least one workflow finds 34 targets, all six find 8, none finds
  53. The union is post hoc over 522 reviews, 287 of them incomplete (p.6).
- **An outside tool did as well.** Open Code Review, with two reviewer roles on
  the same model, finds 24. It shares only 13 with Partitioned (p.6), so the two
  together reach 37 (ours), more than all six workflows.
- **Code that matches the specification.** Full Pipeline finds 24 targets at the
  buggy commit and 0 at the current one; findings fall from 1,000 to 178 and 47
  of 87 reviews are empty (Table 4, p.7).
- **Edited specifications.** 13 of 14 completed reviews keep their outcome, on
  seven instances picked because they had been detected (p.7).

## Critique / open questions

- **The abstract puts 26 against 18 first and leaves out p = 0.096**, although it
  does say "no significant change" for the mapper and critic. Read alone, it
  implies the headline contrast passed the test the others failed.
- **Partitioned is also the best of six.** With eight uncorrected tests in
  Table 5, a Bonferroni correction gives p ≈ 0.77. The other partitioned arms
  find 20–24, and Full Pipeline, also partitioned, is 2 above Direct.
- **The gain cannot be told apart from more compute.** Nobody ran Direct twice,
  or with a larger allowance. Given that two runs of one workflow differ by four
  and that workflows find different bugs, two pooled Direct runs might match 26.
  The paper does not claim equal cost, but offers no arm to settle it.
- **Unfinished work is a second confound.** Direct ended incomplete in 43 reviews
  and Partitioned in 36. The advantage may come from finishing more often and not
  from closer attention. Of Partitioned's 26 detections, 18 come from finished
  reviews (p.5); the same split for Direct is not given.
- **Judge and agent are the same model and the judge has no human check**, which
  the paper states (p.7). A finding in the same location counts as a match, and
  a longer report has more chances to match: Partitioned files 28% more findings
  than Direct.
- **Precision is unknown.** 1,191 findings for 26 known bugs, none labelled.
- **Leakage favours all arms.** Specifications describe the fixed code, and a
  screen that knew the bug chose the cases. Absolute rates do not transfer.
- **The 0-of-87 check is weaker than it looks.** The current code differs in many
  ways, and a judge asked for a bug that is no longer there should find nothing.
- **One mid-sized open model.** Nothing here speaks to stronger ones.

## Relation to the graph

- [[literature/papers/lyu2026when]]: parallel subagents gained 1.2–4.7 points at
  2.6–3.8× the cost, and nothing at equal cost. The same shape as here, but that
  study ran the equal-cost comparison this one lacks.
- [[literature/papers/farrag2026elephantgoldfish]]: a five-stage review recalled
  less than one reviewer (44.9% against 50.4%), and its consolidation step lost
  detections. This paper's critic points the same way, not significantly.
- [[literature/papers/piriyakulkij2026subagents]]: fresh contexts helped weaker
  models and were a wash for frontier ones. That would predict a smaller effect
  here with a stronger model.
- [[literature/papers/shen2026how]]: single reviewer, effort varied. Most misses
  were defects seen and passed, so more search is not the only lever.

## Trust signals

- **Credibility:** 2. Two authors at one university, no code or data, no peer
  review, one run per cell, an unvalidated same-model judge. The reporting is
  candid: exact paired tests, gains and losses, incomplete reviews and rerun
  noise are all printed, and the limitations name most of the points above.

## Follow-up

- **Relevance:** 3. Useful prior art on splitting a checklist across sessions,
  with token counts. It shifts no concept: the main contrast is not significant
  and not matched for compute.
- **For this box (our inference).** When an agent must check many requirements,
  giving each one an owner and recording what was left unchecked is cheap and
  sensible. Do not cite this paper as proof that more sessions find more. Before
  adding a critic, check whether plain repeat runs find more.
- **What would change this note:** Direct at 1.5× the budget or pooled over two
  runs, three or more runs per cell, and human labels on a sample of findings.
