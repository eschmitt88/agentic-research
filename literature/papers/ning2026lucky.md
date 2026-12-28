---
kind: paper
title: "Lucky Runs or Real Lessons? Evidence-Gated Memory for Self-Improving Multimodal Agents"
authors: ["Munan Ning", "Hao Li", "Li Yuan"]
institutions: ["Peking University Shenzhen Graduate School", "Peng Cheng Laboratory"]
year: 2026
venue: "arXiv 2612.32088 (cs.AI), v1 2026-12-19, preprint, 12 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.32088"
code_url: null    # none named in the paper
citations: null
source: "raw/papers/ning2026lucky.pdf"
added: "2026-12-28"
relevance: 3
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/evolutionary-expansion]]"
  - "[[concepts/pass-at-k]]"
  - "[[concepts/verified-memory-writes]]"
tags: ["meta-agent-search", "adas", "self-improvement", "acceptance-rule", "re-evaluation", "winners-curse", "single-run-selection", "failure-diagnosis", "trace-analyst", "issue-board", "ablation", "three-seeds", "run-to-run-noise", "multimodal", "tir-bench", "measurebench", "deepseek-v4.1-flash", "qwen3.8-flash"]
---

# Lucky Runs or Real Lessons? Evidence-Gated Memory for Self-Improving Multimodal Agents

## TL;DR

A meta agent edits a tool-using agent's code. EGM keeps an edit only if it
passes a small-count gate once and again on the mean of two runs, and it
aims edits at failures an analyst model finds in labelled traces. Over 12
searches (two benchmarks × two models × three seeds) every selected agent
beat the starting ReAct agent on test, by 4.8 to 10.0 points on average per
setting; a score-only search (ADAS-MM) did so in 4 of 12 (p.4–5, Table 6).

**"Evaluating each change only once lowers test accuracy by up to 4.2
points" rests on one ablation: three searches per benchmark, one model,
each selected agent tested once.** The drops are 4.2 on TIR-Bench and 3.3 on
MeasureBench (p.5–6). The second is within seed noise. On the first, the
search's own log undercuts the explanation: in those three EGM searches **the
second evaluation rejected 0 of 7 candidates** (p.11). The variant also
changes how the base is measured. So the drop is plausible, but it is not
shown to come from lucky passes being caught.

What is solid is the noise measurement: the same agent on the same 100
questions scored 66.6, 63.9 and 58.9, and 34 candidates that passed once
scored 2.6 points lower on average when run again.

## Claims

- The value of a change can be lost at four stages: execution, attribution,
  summarization, selection. Most work invests in summarization (§2).
- Failure diagnosis and repeated evaluation contribute more than how the
  search history is organized (abstract, §4.2).
- Passing the gate does not show that the lesson behind a change is right
  (§6).

## Methods

- **Gate (Eqs. 4–6, p.4).** Count questions gained on the target task families
  (∆T) and on the rest (∆O) against the base's mean. Pass if ∆T ≥ 1 and
  ∆O ≥ −2, or if the total is ≥ 2. A pass is run again, and the mean must pass
  too. The rule admits a change that loses one question overall (p.10).
- **Thresholds and three repair rules** were set by hand on early TIR-Bench
  validation runs, then fixed (p.4).
- **Attribution.** A model-free health check (step limits hit, empty answers,
  Python errors), plus an analyst that sees questions, images, **correct
  answers** and traces. Findings that cite questions the base got right are
  dropped.
- **Budget.** 10 validation evaluations per search, re-runs included; 100
  validation questions; 883 and 1,080 test questions.
- **Models.** DeepSeek-V4.1-Flash in all roles; repeated with Qwen3.8-Flash
  for the main comparison only.

## Run counts behind each claim

| Claim | Runs |
|---|---|
| One agent spans 7.7 points | 3 runs, 100 questions, one model |
| EGM beats ReAct in 12 of 12 | 3 searches × 4 settings, one test run each |
| ReAct test baseline | DeepSeek: mean of 2 runs; Qwen: not stated |
| ReAct-12 (more steps) | 1 run, DeepSeek only |
| Every ablation, single-score gate included | 3 searches × 2 benchmarks, **DeepSeek only** |
| Second score 2.6 points below the first | 34 candidates pooled over the 12 searches |

## Results

- **Main comparison (Table 2, test %).**

  | | TIR, DeepSeek | Measure, DeepSeek | TIR, Qwen | Measure, Qwen |
  |---|---|---|---|---|
  | ReAct | 66.9 | 42.8 | 69.0 | 42.0 |
  | ReAct-12 | 70.9 | 45.1 | – | – |
  | ADAS-MM | 71.1 ± 1.8 | 40.8 ± 1.9 | 65.4 ± 1.5 | 39.5 ± 3.0 |
  | EGM | 76.9 ± 0.5 | 49.2 ± 2.8 | 74.9 ± 3.0 | 46.8 ± 2.7 |

  In each setting EGM's worst seed beats ADAS-MM's best (p.5).
- **Ablations (Table 3, test %).**

  | Variant | TIR-Bench | MeasureBench |
  |---|---|---|
  | EGM | 76.9 ± 0.5 | 49.2 ± 2.8 |
  | No analyst | 72.1 ± 0.8 | 43.9 ± 4.9 |
  | No images for the analyst | 74.8 ± 0.9 | 47.2 ± 1.0 |
  | No history or pointers | 74.5 ± 1.9 | 47.7 ± 1.2 |
  | **Single-score gate** | **72.7 ± 1.6** | **45.9 ± 1.1** |

  The single-score gate's *validation* figures are 0.4 and 2.0 points higher
  than EGM's.
- **Second look at passes (p.6, p.11).** Of 34, 22 scored lower and 7 failed
  the gate: 0 of 7 and 2 of 9 with DeepSeek (TIR, Measure), 3 of 9 and 2 of 9
  with Qwen. The largest drop was 11 points.
- **More budget did not rescue ADAS-MM.** At EGM's token spend it chose the
  same agents on TIR-Bench and fell from 40.8 to 38.5 on MeasureBench (p.6).
- **Much of the gain is one visible fix.** ReAct ran out of steps on every
  maze and spot-the-difference question. In all three seeds the first accepted
  repair raised the limit (p.10).
- **Analyst citations are unreliable unfiltered.** Before the filter, only 112
  of 212 cited questions had actually been failed (p.5).

## Critique / open questions

- **The single-score ablation changes two or three things at once.**
  - It judges against "the base's first evaluation", not its mean over three.
    For DeepSeek on TIR-Bench the three runs behind Figure 1 are 66.6, 63.9
    and 58.9, listed in that order. If the first is 66.6, this gate was
    *harder* to pass at the start, not easier.
  - Re-runs count toward the 10 evaluations, so without them a search tries
    more candidates (about three more, our estimate from 34 passes in 12
    searches), which by itself inflates the best score.
- **The mechanism is not visible where the effect is largest.** With 0 of 7
  passes rejected on TIR-Bench with DeepSeek, the second run changed no
  accept decision there. It can only have mattered through the updated base
  mean or by chance between searches. The paper gives the 0 of 7 in an
  appendix and does not connect it.
- **Strength of the two drops (our Welch tests on printed mean ± std, n = 3
  per arm).** TIR-Bench p ≈ 0.04; MeasureBench p ≈ 0.17. Uncorrected, over
  eight ablation cells. The paper reports no test and says MeasureBench seeds
  overlap. The abstract's "up to 4.2" is the better of two cells.
- **"Increases validation accuracy" is partly built in.** The single-score
  figure is one selected run; EGM's is a mean of runs (Table 2 caption).
  Selected single runs fell 2.6 points on re-running, more than either gap
  (0.4 and 2.0).
- **"Contribute more than organizing the history" compares point estimates.**
  Analyst 4.8 and 5.3, second evaluation 4.2 and 3.3, history 2.4 and 1.5
  points, three seeds each, with history's TIR spread at ± 1.9.
- **The comparison with ADAS-MM is not about the gate alone.** EGM also sees
  labelled traces and edits a base; ADAS-MM sees scores and is asked for new
  agents. No arm gives ADAS-MM a second evaluation.
- **Extra steps explain part of it.** Against ReAct-12 the gain is 5.9 and 4.1
  points (p.5), and that control is one run.
- **Thresholds were tuned on TIR-Bench validation with early runs**, so the
  other three settings are the fairer test. They hold up against ADAS-MM.

## Trust signals

- **Credibility:** 3. Peking University and Peng Cheng Laboratory;
  unreviewed; no code named. Raised by per-seed results, an equal-token
  baseline and rejection counts that let a reader test the story. Three seeds
  and no statistics hold it there.

## Follow-up

- **Relevance:** 3. Another measurement of selection noise in keep-if-better
  loops, on multimodal question answering. It adds a data point and does not
  settle the gate question.
- **For this box (our inference).** Re-running a candidate that passed is
  cheap and corrects the *reported* gain. Reading the failures first (a
  step-limit check needs no model) bought at least as much as the gate.
- **Compare, on whether a second evaluation helps whole searches:**
  - [[literature/papers/fang2026where]]: **no.** Evaluating twice and selecting
    by the mean gained +2.59 ± 2.12 against +3.24 ± 1.40 for the plain loop,
    five runs per arm, held out.
  - [[literature/papers/hu2026winners]]: **no** on a reused set.
    Select-then-confirm −1.6 ± 1.2 against greedy, 32 paired runs.
  - [[literature/papers/darzi2026winners]]: yes, 12 paired runs per setting,
    with doubts about its baseline.
  - This paper: yes, three runs per arm. The evidence stays split, and the
    larger or better-paired tests lean against.
- **What would change this note:** the single-score arm with the base measured
  the same way and the same number of candidates, ten or more searches per
  arm.
- **Candidates** (cited, not in the graph): El et al. 2025 (Inefficiencies of
  meta agents for agent design, EMNLP Findings), showing only top designs.
