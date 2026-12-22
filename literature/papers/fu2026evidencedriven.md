---
kind: paper
title: "Evidence-Driven Discovery Loops for AI-Train-AI: From Trials to Better Decisions"
authors: ["Yu Fu", "Weizhi Wang", "Che Jiang", "Yuru Wang", "Junlin Yang", "Bowen Zhou", "Kaiyan Zhang"]
institutions: ["Horizon Research, Frontis.AI", "Zhejiang University", "Tsinghua University"]
year: 2026
venue: "arXiv 2612.26017 (cs.AI), v1 2026-12-16, preprint, 32 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.26017"
code_url: "https://github.com/FrontisAI/OpenRSI"    # EDL/ folder present (checked 2026-12-22, not run); MLE-Lite trajectories on HF: Rich740804/EDL-MLE-Lite-Trajectories
citations: null
source: "raw/papers/fu2026evidencedriven.pdf"
added: "2026-12-22"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/structured-world-model]]"
  - "[[concepts/evolutionary-expansion]]"
  - "[[concepts/evolutionary-search-grain]]"
  - "[[concepts/selective-memory-retrieval]]"
  - "[[concepts/harness-prescription]]"
tags: ["direction-cards", "trial-journal", "failed-trials", "operation-source-selection", "llm-controller", "on-demand-retrieval", "mle-bench-lite", "naturebench-lite", "ai4ai-bench", "nanogpt-speedrun", "openmle-evo", "aira-evo", "mlevolve", "evox", "ml-master", "three-runs", "no-significance-tests", "own-benchmark-own-baseline", "code-released"]
---

# Evidence-Driven Discovery Loops for AI-Train-AI: From Trials to Better Decisions

## TL;DR

Every trial, failed or not, goes into a journal. Code parsing (no LLM)
groups the implementations into "directions" and writes one compact card
per direction, plus success, improvement and cost rates per operation. An
LLM controller (OEC) reads the cards, pulls histories and exemplar code on
demand, and commits a portfolio of up to five experiments. For each one it
picks the operation (improve, component transfer, pipeline fusion, new
direction) and the source implementations together. On 22 MLE-bench Lite
tasks, at the same 12-hour sandbox and 18-hour total budget as five search
harnesses, EDL has the best Human Rank on all three open backbones: 0.823
against 0.786 (Kimi K2.6), 0.736 against 0.717 (GLM 5.2) and 0.862 against
0.838 (DeepSeek-V4.1-Flash) (Table 1, p. 7).

The design is careful and released. The evidence is thin: three runs per
cell, no significance tests, and gaps of four or five task-runs out of 66.
By our Welch tests from the reported SDs, none of the headline gaps or
ablations reaches p < 0.05. The cards hold failed trials, but no arm removes
them, so the paper does not show what failures add.

## Claims

- Scalar parent-selection utilities lose information. A source's value
  depends on the operation applied to it, and a utility "does not capture
  how source value can depend on the operation being considered, nor does it
  use the reasons why earlier modifications succeeded or failed" (§3, p. 3).
- Choosing operation and source jointly from inspected evidence beats
  numeric routing and fixed evidence bundles (§5.3).
- Successful and failed attempts make "trial and error cumulative without
  changing controller parameters" (abstract).

## Methods

- **Outer loop (§4.1, App. C.1).** Five Draft attempts, then rounds of
  controller portfolios. Each trial is stored with its operation, source
  roles, plan, status, score and cost. Debug is an execution-level repair
  step, not a controller decision.
- **Direction cards (Table 7, p. 22).** Rules on pipeline type, sorted model
  families and an ensemble flag decide the direction. Changing LightGBM's
  leaf count stays inside it, and so does adding PCA. Switching to CatBoost
  makes a new direction. A card holds attempt, valid and failed counts,
  the best exemplar, median runtime, failure signatures and timeouts, repair
  rate, the last five nodes, and the controller's last plan and its result.
  Operation signals give valid, improve and frontier-hit rates (eq. 14).
  The authors call these summaries "deliberately lossy". They are an index
  into the journal, not a replacement (p. 5).
- **Controller (§4.2, App. C.2–C.3).** One conversation per round with
  tools: inspect history, get exemplar code, check novelty, estimate cost,
  reserve portfolio. The harness prescribes a lot:
  - at most 36 steps, code from six directions, 24,000 characters per call
    and 100,000 in total, and a 60,000-character registry;
  - the full code of every chosen source must be read before commit;
  - at most five slots, two repeats per intent and one new direction;
  - minimum slot counts, and stop/defer allowed only under time and
    no-progress rules (pp. 25–26).

  The prompt also says to treat the rates "as descriptive evidence, not an
  allocation rule" (Fig. 11, p. 24).
- **Settings and budgets.**

  | Setting | Budget per run | Repeats | Reported score | Baselines |
  |---|---|---|---|---|
  | MLE-Lite, 22 tasks, 6 vCPU + RTX 4090 slice | 12 h sandbox, 18 h model + sandbox, same for all | 3 | submission, medal, Human Rank on graded final submission | AIRA-Evo (two variants), OpenMLE-Evo, ML-Master 2.0, MLEvolve, EvoX |
  | NatureBench Lite, 10 tasks | 4 h effective search, same for all | 3 | RankScore (rank among the compared set), M-/S-SOTA | OpenMLE-Evo, ML-Master 2.0, MLEvolve, EvoX |
  | nanoGPT speedrun | 24 h wall clock | one curve per arm shown | steps to val loss < 3.27859 | single-session Claude Code |
  | AI4AI-Bench, 8 of 10 tasks, one L20X | same exploration and Formal budgets | one score per cell | task metric | single-session Claude Code |

- **Equal budget.** Wall clock and hardware match on MLE-Lite. Tokens do
  not: with Kimi, EDL uses 1.49M tokens per task-run, against 0.69M for
  OpenMLE-Evo, 0.74M for ML-Master 2.0, 1.62M for EvoX and 2.18M for
  MLEvolve (p. 29). Controller work and summaries take 55.4 minutes per
  task-run, 31.9% of model-call time. The abstract says the budget "accounts
  for decision and execution costs", so this time sits inside the 18 hours.
  In nanoGPT the GLM baseline is "the official GLM 5.2 Claude Code run"
  (Fig. 6, p. 11), a public trajectory whose hardware is not stated, while
  EDL ran locally on eight L20X GPUs.
- **Who ran the baselines.** The authors ran every baseline. OpenMLE-Evo,
  the strongest baseline on Kimi and DeepSeek, is the group's own system
  (Yang et al. 2026, same lab), and NatureBench is the group's own
  benchmark (see [[literature/papers/wang2026naturebench]]). MARS, the
  closest prior method, was not compared because no runnable release was
  found (App. A, p. 16).

## Results

- **MLE-Lite (Table 1, p. 7).** Means over 3 × 22 tasks. Gap is EDL minus
  the best baseline.

  | Model | EDL medal % | Best baseline medal % | EDL Human Rank | Best baseline HR | HR gap |
  |---|---|---|---|---|---|
  | Kimi K2.6 | 72.73 ± 3.71 | 66.67 ± 5.67 (OpenMLE-Evo) | 0.823 ± 0.020 | 0.786 ± 0.029 (OpenMLE-Evo) | 0.037 |
  | GLM 5.2 | 62.12 ± 4.29 | 62.12 ± 5.67 (OpenMLE-Evo) | 0.736 ± 0.021 | 0.717 ± 0.038 (AIRA-Evo meta) | 0.019 |
  | DeepSeek V4.1 Flash | 75.76 ± 5.67 | 68.18 (three harnesses) | 0.862 ± 0.019 | 0.838 ± 0.039 (OpenMLE-Evo) | 0.024 |

  One task-run is 1.52 medal points, so the leads are four (Kimi) and five
  (DeepSeek) task-runs out of 66 (ours). EDL's GLM submission rate is 92.4%
  against 100.0% for AIRA-Evo with meta signals.
- **NatureBench Lite (Table 2, p. 8).** RankScore 0.7089 against 0.6367
  (EvoX, Kimi), 0.6500 against 0.6156 (ML-Master 2.0, GLM) and 0.6172
  against 0.5567 (EvoX, DeepSeek). The GLM lead is smaller than EDL's own SD
  (0.0850). With DeepSeek, MLEvolve leads on S-SOTA, 70.00% against 63.33%.
- **Speed, Kimi only, on validation scores (Fig. 3, Table 9, p. 28).**
  Validation-derived medal rate at 2 h: 43.94% against 42.42% (EvoX). At
  6 h EDL reaches 62.12%, the best baseline's 12-hour rate. Share of runs
  reaching a common high-quality target at 12 h: 46.97% against 24.24%
  (EvoX). Three of the six reference runs that set that target are EDL's own
  (App. D.3).
- **Per-attempt outcomes (Table 10, p. 30; Fig. 4).** Share of Improve and
  Crossover attempts that beat the incumbent, OpenMLE-Evo → EDL: Kimi Improve
  10.49 → 19.79%, Crossover 8.72 → 28.24%. GLM Improve 14.03 → 22.83%,
  Crossover 10.56 → 21.15%. Valid children rise from 57–77% to 87–92%. The
  share that beat the selected parent falls (35.0 → 21.8%, Kimi), because
  EDL more often picks the incumbent as parent, where the two comparisons
  coincide (p. 9).
- **Ablations, DeepSeek only (Table 3, p. 10; Table 11, p. 31).**

  | Variant | Medal % | Human Rank |
  |---|---|---|
  | Full OEC | 75.76 ± 5.67 | 0.862 ± 0.019 |
  | No groups (one card per candidate) | 69.70 ± 2.14 | 0.837 ± 0.008 |
  | Fixed route (numeric operation/source) | 69.70 ± 2.14 | 0.833 ± 0.022 |
  | Fixed evidence (preloaded bundle) | 68.18 ± 6.43 | 0.832 ± 0.013 |
  | Static histories (same source rule) | 69.70 ± 2.14 | 0.841 ± 0.003 |
  | Adaptive histories (same source rule) | 74.24 ± 2.14 | 0.854 ± 0.018 |
  | LLM routing, Fixed route's action limits | 72.73 ± 3.71 | 0.857 ± 0.012 |
  | Four semantic admission checks off | 75.76 ± 2.14 | 0.843 ± 0.005 |
  | Batch 1 (one experiment per round) | 74.24 ± 2.14 | 0.863 ± 0.012 |
  | Batch 5, repeat 1 | 74.24 ± 4.29 | 0.848 ± 0.009 |

- **What grouping buys (Fig. 5a, pp. 9, 31).** At 12 h, 6.12 direction
  entries against 21.45 candidate entries (71.5% fewer), and 14.7% fewer
  cumulative input tokens.
- **Joint choice against Fixed route (Fig. 5b).** 50.7% more improvements
  on the best score, from 14.1% fewer attempts.
- **On-demand reading (p. 31).** OEC reads 1.96 full exemplars and 3.00
  histories per round, against 3.44 and 5.14 in the fixed bundle. In 59 of
  292 rounds (20.2%) it read something outside the bundle. It costs 33.5%
  more tokens (2.477M against 1.855M per task-run).
- **Evidence changes plans, sometimes.** In 32 of 292 rounds OEC rewrote
  the substance of a draft after inspecting evidence (p. 31). Of 1,020
  post-initialization experiments, 55 were fusions and 27 new directions.
  Two fusions and one new direction produced a final candidate directly.
- **Fixed numeric signals, own 35B model (App. B, Table 6, p. 19).** Over
  13 fixed-operation source-selection rules, Improve with historical
  best-hit has the best medal rate at 56.06 ± 2.14%, against 50.00 ± 3.71%
  for current score and 40.91% for lineage trend. All repetitions used the
  same configured seed (p. 18).
- **Beyond MLE (§5.4).**
  - *nanoGPT (Fig. 6).* At 24 h, 3,120 against 3,175 steps with DeepSeek
    and 3,225 against 3,262 with GLM. That is 1.7% and 1.1% fewer steps
    (ours). Fig. 1's "2.83% fewer steps" uses a 33.7-hour window.
  - *AI4AI-Bench (Table 4, p. 12).* EDL with Claude Code beats single-session
    Claude Code on 7 of 8 tasks with DeepSeek. Two scores beat the published
    best on a different GPU: DDPO 18.71 against 17.668 (Claude Opus 5, max)
    and DiGress NLL 42.26 against 63.72 (GPT-5.6 Sol, xhigh). The DDPO jump
    (9.33 → 18.71) traces to one lineage that reused an operation from the
    lowest-scoring trial (Fig. 7).

## Critique / open questions

- **Nothing here is tested for significance.** At three runs, our Welch
  tests on the reported means and SDs give p ≈ 0.15 (Kimi), 0.50 (GLM) and
  0.41 (DeepSeek) for the Human Rank leads. They give 0.16 for Full OEC
  against Fixed route, and 0.34 for adaptive against static histories. If
  the SDs are population SDs, as Table 6 states for App. B, these are
  optimistic. The direction is consistent across 3 backbones × 2 benchmarks,
  which is the real evidence.
- **"Successful and failed trials" is never isolated.** The cards carry
  failed counts, failure signatures, timeouts and repair rates (Table 7),
  but no arm drops failures from the journal or the cards. The DDPO case
  (Fig. 7) shows one anecdote of a low-scoring trial being useful. The
  guo2026guiding gap is the same one.
- **The controller ablations do not separate evidence from controller.**
  Fixed route swaps the LLM for a numeric router *and* restricts actions.
  With the same restrictions, LLM routing gets 72.73% against 69.70%
  (Table 11). Most of the Full-OEC lead over Fixed route is therefore the
  LLM choosing under limits, not the extra operations.
- **Much of the prescribed contract is not shown to matter.** With the four
  semantic admission checks off, the medal rate is identical (75.76%) and
  Human Rank drops 0.019. Batch size 1 equals or beats batch 5. Second
  implementations were 10 of 1,020 executions (0.98%). The step, character
  and slot caps are never varied.
- **The token bill is not matched.** EDL uses 2.2× OpenMLE-Evo's tokens with
  Kimi, though fewer than EvoX (1.62M) and MLEvolve (2.18M) (p. 29). The
  time cost sits inside
  the shared 18-hour budget, which is the fair accounting for this question.
- **The speed results use the search metric.** Fig. 3 and the "matches at
  six hours" claim use validation scores, and EDL's own runs help set the
  high-quality target. The final Table 1 numbers are graded submissions.
- **Own benchmark, own strongest baseline, open backbones only.** No
  frontier closed model is in the main comparison, and there is no single
  long-session arm on MLE-Lite. brilliantov2026how found one long session
  beat these same search harnesses with GLM 5.2 on MLE-bench. Here, EDL beats
  single-session Claude Code on nanoGPT and AI4AI-Bench, but at one curve or
  score per cell, and the GLM nanoGPT baseline is an outside public run.
- **Published-best comparisons on AI4AI-Bench mix hardware and harness.**
  The two wins over the leaderboard came on one L20X against single-B300
  entries, one run each.

## Trust signals

- **Credibility:** 3. Tsinghua and an industry lab, with code (`EDL/` in
  FrontisAI/OpenRSI) and MLE-Lite trajectories released, full prompts and
  limits in the appendix, SDs reported, and null ablations reported. Held at
  3: unreviewed, three runs with no tests, gaps within one SD, and the
  authors' own benchmark and own system as the strongest baseline.

## Follow-up

- **Relevance:** 4. Material new evidence for
  [[concepts/structured-world-model]] and [[concepts/evolutionary-expansion]]:
  a deterministic, code-parsed index over a full trial journal, read by an
  LLM controller on demand. It has priced arms for grouping (tokens),
  on-demand vs preloaded evidence, and LLM vs numeric parent/operation
  choice, all inside an equal-time budget on MLE-bench Lite.
- **Beside earlier notes.**
  - [[literature/papers/guo2026guiding]] records what each edit was
    *predicted* to do against what it did. EDL records only outcomes
    (valid, improved, frontier hit, failure, cost) but indexes them by
    direction and lets the agent choose what to read. Both keep failed
    trials, and neither has an arm that drops only them. Both gains are
    small at three runs.
  - [[literature/papers/brilliantov2026how]] is the counterweight: with a
    strong model, search layers like these did not beat one long session.
    EDL's single-session comparisons are on other benchmarks, with one run.
  - [[literature/papers/tang2026polyphonic]] found directions pay only when
    merged. EDL's direction cards plus component transfer and pipeline fusion
    are the same pairing, with an LLM in place of a schedule.
- **For this box (our inference).** The cheap import is the direction card:
  group past runs by a parsed recipe (model family, pipeline, ensemble), keep
  failures in the counts, and hand the agent the cards plus a tool to open
  any run's log or code. That cut overview entries by 71.5% here. The many
  slot and admission rules are not shown to be needed.
- **What would change this note:** ten or more runs or paired tests; an arm
  that hides failed trials; a frontier-model or single-session arm on
  MLE-Lite; an independent rerun from the released code.
- **Candidates** (cited, not in the graph): Toledo et al. 2025 (AIRA-Evo,
  arXiv 2507.02554); Yang et al. 2026 (Frontis-MA1 / OpenMLE-Evo, arXiv
  2607.28568); Chen et al. 2026 (MARS, arXiv 2602.02660); Liu et al. 2026
  (EvoX, arXiv 2602.23413); Zhu et al. 2026 (ML-Master 2.0, arXiv
  2601.10402).
