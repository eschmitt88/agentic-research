---
kind: paper
title: "From Flags to Fixes: What Should Verifiers Tell LLM Writing Agents?"
authors: ["Xing Zhang", "Guanghui Wang", "Yanwei Cui", "Ziyuan Li", "Wei Qiu", "Bing Zhu", "Peiyang He"]
institutions: ["AWS Forward Deployed Engineering", "HSBC Holdings Plc. (HSBC Technology Center, China)"]
year: 2026
venue: "arXiv 2612.40515 (cs.CL), v1 2026-12-24, preprint, 34 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.40515"
code_url: null    # no code or data link in the PDF
citations: null
source: "raw/papers/zhang2026from-a.pdf"
added: "2026-12-28"
relevance: 3
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/programmable-evaluator-oracle]]"
  - "[[concepts/scripted-tool-pipelines]]"
  - "[[concepts/skill-library-lifecycle]]"
tags: ["verifier-feedback", "numerical-errors", "report-writing", "error-localization", "computed-values", "executable-checks", "self-correction", "qwen3-next", "sonnet-4-6", "small-sample", "answer-in-feedback", "skill-distillation", "null-transfer", "judge-order-effects", "unit-conversion", "double-ratchet"]
---

# From Flags to Fixes: What Should Verifiers Tell LLM Writing Agents?

## TL;DR

A Qwen model revises twelve short reports holding 35 wrong numbers. Told which
entries are wrong, why, and to recalculate, it fixes **0 of 35**. Given the
calculated values with no flags, **33**; given both, **35** (Table 7, p.16).

**The calculated value is the answer being scored.** All 35 supplied values
match the scorer's own reference (p.14), so the "fix" is copying a number into
a table. The result shows that this writer does not redo arithmetic when told
to. It does not show that it understood or repaired the report.

**One writer model.** The writer is Qwen3-Next-80B-A3B with no calculator. In the
paper's own pilot **Sonnet 4.6 fixed all 10 of its errors under every condition,
including a bare "reconsider"** (Table 9, p.17). The abstract names Qwen but
leaves the Sonnet result out.

## Claims

- Locating an error does not repair it; the calculated value accounts for nearly
  all of the gain (abstract, p.4–5).
- Calculation programs written for one report can be reused on others: 94 of 96
  revisions fully correct (Table 2, p.5).
- Turning feedback into written skills gives no consistent gain on later tasks
  (p.6–7).
- Advice: a verifier that can calculate the right value should hand it over (p.9).

## Methods

- **Task.** Compare two countries' CO2 records in a short narrative plus a table
  of **six requested numbers**. Only the table is scored, by separate code, with
  a tolerance of 0.05 units or 0.5% (p.4, p.13).
- **Sample.** Twelve reports on 24 countries, 72 numbers, 35 wrong at the start.
  One revision per report and condition (p.4).
- **Checks.** Sonnet 4.6 writes up to five arithmetic expressions from three
  development reports. People supply the six quantities, the sixteen source
  bindings and the unit conversions (p.2). A check is admitted only if it
  matches the development answers.
- **Feedback conditions (p.14).** Full; the same without values; "something is
  wrong"; all calculated values with no flags; reconsider. The first
  confirmation and this follow-up each had a protocol fixed in advance.
- **Learning studies.** Skills distilled from feedback are tested on new tasks
  with model judges, each pair shown in both orders (p.6).

## Results

- **What the message contained (Tables 7 and 8, p.16).**

  | Message | Correct /72 | Fixed /35 | Full minus this, points |
  |---|---|---|---|
  | Flag, diagnosis, advice and value | 72 | 35 | |
  | All values, no flags | 70 | 33 | +2.8 [0.0, 6.9], p = 0.50 |
  | Flag, diagnosis, advice, no value | 37 | 0 | +48.6 [40.3, 56.9], p = 0.002 |
  | "Something is wrong" | 37 | 0 | +48.6 [40.3, 56.9], p = 0.002 |
  | Reconsider | 37 | 0 | +48.6 [40.3, 56.9], p = 0.002 |

- **It mostly did not try.** Without values only two of the twelve tables changed
  at all (p.14).
- **Other sources of help (Table 5, p.15).** Ordinary critique by Qwen itself fixed
  31 of 35 and broke 2. Critique by Sonnet fixed 19. A calculator planned by
  Qwen fixed 25; one planned by Sonnet fixed all 35, the same as the stored
  checks. The gap between stored checks and Qwen's critique is not significant
  after correction (+8.3 points, p = 0.0625).
- **It did not copy blindly.** In the Qwen calculator arm all 48 right values
  ended up right, and 13 of 19 *wrong* values were corrected in the revision
  (p.15).
- **Reuse (Table 2, p.5).** Twelve saved programs on eight new drafts: 574 of 576
  numbers right. The 96 revisions share eight drafts, which had 20 errors
  between them, so this is far fewer than 96 independent tests; the paper calls
  it descriptive.
- **Units.** With population given in millions, all three check libraries were
  wrong by a factor of a million on the per-person figure (p.19). Admission on
  three examples in one unit had not shown it.
- **The prose stays wrong.** Kazakhstan's gap was corrected from +12.00% to
  −22.46%, and the text still says consumption "exceeds" territorial emissions
  (p.14).
- **Skills.** In the pilot, instructions learned from repairs gave 11 of 24
  correct against 14 of 24 without them (Table 10, p.17). On 32 research-report
  tasks no contrast is significant with either judge (Table 3, p.7). Swapping
  the order of the two reports changed the verdict on 44–57 of 96 pairs (p.6).

## Critique / open questions

- **The main contrast is close to true by construction.** One arm has the answer
  in its prompt and the other does not. What was not obvious is the size of the
  other side: zero, even with the exact entry and an instruction to recalculate.
- **The abstract generalises from "a Qwen writing agent" to what verifiers should
  tell writers.** Its numbers are right, but Sonnet's 10 of 10 on reconsideration
  suggests the effect belongs to writers that cannot, or do not, do the
  arithmetic. The five-way test was not run on Sonnet.
- **A writer with a calculator was not tested on flags alone.** That is the normal
  setup for an agent, and the case where a flag might be enough.
- **Wrong values were hardly tested.** The checks were right on all 35. What a
  writer does with a confident wrong value from a broken check, such as the unit
  error above, is the risk in the advice. The 13 of 19 is the only hint.
- **Zero of 35 is not 35 independent trials.** They sit in twelve reports and five
  repeated question types. The paper's tests do use the report as the unit.
- **People did much of the work**: fixed questions, bound fields, stated unit
  factors. Most claims in a research report have no such formula.
- **Scoring the table alone hides new contradictions.** Correcting the number
  without the sentence can leave a report that disagrees with itself. The paper
  shows one case and gives no rate.

## Relation to the graph

- [[literature/papers/lyu2026where]]: on code, a pass/fail report was worth
  0.007–0.033 and a specification of the right behaviour 0.064–0.136. The same
  ordering here in a starker form: saying what is right helps, saying what is
  wrong barely does.
- [[literature/papers/zhang2026who]]: the same group's earlier grader. This paper
  re-analyses those runs at the last round and not the peak: on SQL the
  unguarded grader ends highest (38.5% against 30.5%), and on code level
  (62.5% each) (p.8). That agrees with our reading there that task score does
  not validate a grader.
- [[literature/papers/shen2026how]]: reviewers often named a defect and passed the
  patch anyway. Another gap between naming a fault and acting on it.

## Trust signals

- **Credibility:** 3. Industry group, protocols fixed before the main runs, exact
  tests with correction, every condition kept, and nulls reported at length.
  Held from 4 by no code or data, no peer review, a very small sample and one
  writer model.

## Follow-up

- **Relevance:** 3. A clean, small demonstration of a useful design rule, with an
  answer-in-the-prompt contrast and one weak writer. It adds to a point the
  graph already holds.
- **For this box (our inference).**
  - When a script checks a number in a report, have it print the value and its
    source, not just "mismatch". Better still, let the script write the number.
  - After a number changes, recheck every sentence that interprets it.
  - Test a checking formula in a second unit before trusting it.
  - Keep the calculation as a script. Do not expect a written lesson to replace it.
- **What would change this note:** the five-way test on a current strong model and
  on a writer with a calculator, and an arm with wrong values.
