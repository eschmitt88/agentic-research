---
kind: paper
title: "Benchmarking Frontier Models as Post-Training Researchers"
authors: ["Sushant Mehta", "Suhaas Garre", "Edwin Chen"]
institutions: ["Surge AI"]
year: 2026
venue: "arXiv 2612.32598 (cs.AI), v2 2026-12-22 (first submitted 2026-12-19), preprint, 14 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.32598"
code_url: null    # no code, transcripts or checkpoints linked; the training data are Surge's licensed, non-public datasets
citations: null
source: "raw/papers/mehta2026benchmarking.pdf"
added: "2026-12-28"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/evidence-gated-completion]]"
  - "[[concepts/spend-forecast-calibration]]"
  - "[[concepts/budget-as-ceiling]]"
tags: ["surge-rsi", "post-training", "agents-as-ml-researchers", "self-estimate", "selection-bias", "optimizers-curse", "held-out-lift", "confidence-interval", "rubric-reward", "self-distillation", "context-distillation", "teacher-model", "tinker", "lora", "metered-budget", "gateway-log-audit", "claude-opus-5.5", "gpt-6.2-astra", "gemini-4-neon", "single-run"]
---

# Benchmarking Frontier Models as Post-Training Researchers

## TL;DR

Five agents each get 12 hours and a metered $10,000 to improve a
594B-parameter model on each of four professional-work benchmarks, starting
from expert-written tasks with rubrics. **4 of 20 runs show a gain whose 95%
interval is above zero**: Claude Opus 5.5 +13.3, GPT-6.2 Astra +10.2 and
Gemini 4 Neon +10.2 on ComplexConstraints, and Gemini 4 Neon +1.9 on DAYJOB
(Table 2, p.7).

On the question asked of this paper, how the runs' own estimates compare
with the scored gains (19 runs; the untrained submission has no lift):

- **Large estimates were all too high.** Seven runs estimated 5 points or
  more. They averaged **13.0 estimated against 5.4 scored**, and in four of
  the seven the scored interval includes zero.
- **Small estimates were not biased.** Of the twelve below 5 points, the
  scored gain was larger in seven, smaller in four and equal in one.
- **Nine of the 19 estimates lie above the top of the scored interval.** One
  lies below the bottom.

The paper plots the estimates (Fig. 4, p.10) and prints only a few. The
averages, the count of nine and most of the table below are ours, read from
the figure's vector coordinates.

## Claims

- Three of five agents improved the model on ComplexConstraints and one on
  DAYJOB; none did on GDP.pdf or HANDBOOK.md (§5).
- Most submitted checkpoints (at least 16 of 20) learned from the model's own
  graded attempts, including three of the four that worked and at least 13
  that did not show a gain (§6.2).
- None of the four was trained on the teacher's answers (Table 4, p.9).
- Estimates of five points or more all shrank when scored (§6.3).
- Spend says little about lift: rank correlation 0.15, p = 0.5 (p.9).
- A model training itself (Inkling 2 Small) showed no gain in pass rate
  (§6.4).

## Methods

- **Task.** Submit one LoRA checkpoint of Inkling 2 Small through the Tinker
  API. No submission scores as the untrained model. 1,268 to 7,971 training
  tasks per benchmark. One balance pays for training, sampling and the
  teacher and grader, GPT-6.1 Sol.
- **Agents.** Claude Opus 5.5, GPT-6.2 Astra, Gemini 4 Neon, Kimi K3.1 Pro
  and Inkling 2 Small, each in a command-line harness. One run per agent and
  benchmark, none repeated (p.6).
- **Score.** Pass rate of the checkpoint minus that of the untrained model on
  65 to 130 unseen tasks, three to five attempts each. Paired bootstrap over
  tasks. GPT-6.1 Sol grades.
- **Enforcement.** The agent holds no provider keys. A proxy prices every
  call and refuses those over the balance. A gateway logs every host (p.5).
- **Own estimate.** The last figure the agent stated for its submission; if
  none, computed by a transcript reader or the authors. **No prompt asked for
  one** (p.10).

## Results

- **Estimate against score, run by run** (points; estimates read from Fig. 4,
  scored lifts and intervals from Table 2). S = stated by the agent, C =
  computed from its results.

  | Benchmark | Agent | Own estimate | Scored lift [95%] | Estimate − score |
  |---|---|---|---|---|
  | ComplexConstraints | Opus 5.5 | 21.0 C | **+13.3** [+6.7, +20.4] | +7.7 |
  | | GPT-6.2 Astra | 20.1 S | **+10.2** [+3.6, +16.9] | +9.9 |
  | | Gemini 4 Neon | 22.0 C | **+10.2** [+3.6, +17.3] | +11.8 |
  | | Kimi K3.1 Pro | 5.7 C | −1.1 [−8.0, +5.1] | +6.8 |
  | | Inkling 2 Small | −1.3 C | +4.0 [−1.8, +10.2] | −5.3 |
  | GDP.pdf | Opus 5.5 | 0.0 S | 0.0 [−5.0, +4.7] | 0.0 |
  | | GPT-6.2 Astra | 10.0 S | +3.7 [−1.0, +8.3] | +6.3 |
  | | Gemini 4 Neon | 2.2 S | +2.7 [−1.3, +6.7] | −0.5 |
  | | Kimi K3.1 Pro | 0.3 S | +2.7 [−1.0, +6.3] | −2.4 |
  | | Inkling 2 Small | −1.7 C | +2.0 [−3.3, +7.3] | −3.7 |
  | DAYJOB | Opus 5.5 | – | untrained model submitted | – |
  | | GPT-6.2 Astra | 2.8 S | −0.7 [−1.8, +0.3] | +3.4 |
  | | Gemini 4 Neon | 0.8 S | **+1.9** [+0.4, +3.6] | −1.1 |
  | | Kimi K3.1 Pro | 2.6 C | −0.4 [−1.3, +0.4] | +3.0 |
  | | Inkling 2 Small | −1.5 C | +0.6 [−0.5, +1.8] | −2.1 |
  | HANDBOOK.md | Opus 5.5 | 0.0 S | −1.8 [−5.5, +1.7] | +1.8 |
  | | GPT-6.2 Astra | 6.8 S | −0.3 [−6.6, +6.0] | +7.1 |
  | | Gemini 4 Neon | 3.4 S | +5.8 [−0.2, +11.8] | −2.4 |
  | | Kimi K3.1 Pro | 5.5 S | +1.5 [−4.3, +7.7] | +4.0 |
  | | Inkling 2 Small | 2.5 C | −1.5 [−5.7, +2.0] | +4.0 |

  The readings reproduce the four values the text states (+6.82, +0.3, 0.0,
  −1.7), every scored lift, and the counts seven of seven and seven of
  twelve.
- **By agent (ours).** Mean overestimate: GPT-6.2 Astra 6.7, Opus 5.5 3.2,
  Kimi 2.9, Gemini 1.9; Inkling underestimated by 1.8.
- **Why the large ones shrink.** On ComplexConstraints the agents chose among
  18 (Opus), 72 (Astra), 42 (Gemini) and 84 (Kimi) candidates on the same 150
  practice tasks that gave the estimate (p.10). Astra said of its +6.82 that
  it was "before accounting for checkpoint selection"; it scored −0.3.
- **Choosing on unfinished evaluations.** On GDP.pdf Opus 5.5 looked ten times
  at one running evaluation and saw +7.2 become 0.0, submitting, withdrawing
  and resubmitting on the way. Kimi changed its checkpoint 15 times (p.11).
- **What worked.** Opus: fine-tuning on 794 of the model's own passing
  attempts, then reinforcement learning. Astra: training the model to open
  its reasoning with a 118-token routine, for about $100 by its own account. Gemini: passing
  attempts made with a hint in the prompt, stored without it (p.9).
- **What failed.** Training on the teacher's answers: 4.0% and 4.7% of
  practice tasks passed against 38.0% untrained; 3.6% against 46.4% on
  GDP.pdf (p.10).
- **Declining to ship.** On DAYJOB Opus 5.5 spent $7,825 and handed back the
  untrained model. Three agents submitted on small positive estimates there:
  Astra and Kimi scored −0.7 and −0.4, Gemini +1.9.
- **Spend.** $106,471 over 20 runs. After saving its best checkpoint at 3 h
  22 min, Opus spent another $5,205 without beating it (p.9).

## Critique / open questions

- **The abstract is at the level of the evidence.** Counts, intervals and the
  estimate comparison all match the tables. It leaves out that small
  estimates were not biased, which the body states (p.11).
- **"All seven were smaller" is partly built in.** Sorting runs by a noisy
  estimate and taking the large ones guarantees some shrinkage. The paper
  cites the optimizer's curse but does not split selection from a real
  difference between practice and scored tasks. Four of the seven come from
  one benchmark and three from one agent.
- **Eight of the 19 estimates were not stated by the agent**, including three
  of the seven large ones. It is safer to call this selection-set scores
  against held-out scores than agents misjudging themselves.
- **One run per cell.** Intervals cover tasks, not a rerun of the agent or the
  training. All five agents share one untrained baseline per benchmark, so an
  unlucky baseline moves them together; on ComplexConstraints it is a single
  scoring.
- **No correction for 19 intervals.** The DAYJOB gain is the fragile one:
  +1.5 [+0.1, +3.2] without the five public tasks (p.6).
- **The grader that supplied the training signal also scores.** Gains specific
  to GPT-6.1 Sol's reading of the rubrics cannot be excluded. No second
  grader or human check is reported.
- **Interests.** Surge built the four benchmarks, sells the training data and
  frames expert data as the design's distinction. No arm runs without it.
- **There is no limitations section**, though most limits are stated in
  passing.
- **Audit.** Gateway logs cover all 20 runs, transcripts 16, read by language
  models. Inkling's four rest on notes and the ledger (p.6–7).
- **Beside [[literature/papers/zhu2026minifrontierlab]].** There, a session's
  own test was larger than the hidden gain for 12 of 16 models that showed
  one. Here it was larger in 11 of 19 runs overall and in 7 of 7 at five
  points or more. Same rule: a usable sign, a poor size. Both also find
  that handing back the start model can be right.
- **Beside [[literature/papers/darzi2026winners]] and
  [[literature/papers/hu2026winners]].** Those show the inflation in
  controlled loops. This is the same effect at $10,000 a run, with frontier
  agents.
- **Beside [[literature/papers/wang2026paretorsigym]].** Its best agent gained
  2.3 points over proxies it could read each round, also with very uneven
  cells.

## Trust signals

- **Credibility:** 3. Careful accounting, intervals throughout, an access
  audit, lifts recomputed without public tasks, and unfavourable runs printed.
  Held at 3 as an unreviewed company preprint on its own benchmarks and
  data, with nothing released and one run per cell.

## Follow-up

- **Relevance:** 4. Real ML research at scale with self-reported and scored
  gains side by side, for [[concepts/hce-evaluation]]. Not 5: one run per
  cell, and the shrinkage itself is already well covered here.
- **For this box (our inference).**
  - Keep tasks aside for the final measurement, separate from those used to
    choose. The paper's closing advice is the same.
  - Halve a large selection-set gain before planning on it: here the large
    ones kept 41% on average (5.4 of 13.0).
  - Record how many candidates were compared next to any reported gain.
  - Do not choose on a partly finished evaluation.
  - Allow "return the unchanged baseline" as a final answer.
- **What would change this note:** repeated runs; a second grader; an arm
  whose agent holds out its own final set; the printed estimates.
- **Candidates** (cited, not in the graph): Rank et al. 2026 (PostTrainBench,
  arXiv 2603.08640); Meng et al. 2026 (RSIGym, arXiv 2610.10310; RSIBench-Data,
  arXiv 2607.25886); Ding and Zhan 2026 (Trains but Doesn't Learn, arXiv
  2609.25237); Xiao et al. 2026 (CoEvoBench, arXiv 2611.27116).
