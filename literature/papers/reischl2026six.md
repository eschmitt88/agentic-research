---
kind: paper
title: "Six Pitfalls in Measuring the Cost of Coding Agents: Evidence from a Cross-provider Study of Code Mode"
authors: ["Max Reischl", "Alexander Feurer"]
institutions: ["Independent researcher, Vienna"]
year: 2026
venue: "arXiv 2612.15434 (cs.SE), v1 2026-12-09, preprint (23 pages with appendix)"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.15434"
code_url: "https://github.com/Max6617/agent-cost-pitfalls"    # Fetched 2026-12-15: live, 18 commits, MIT. Gateway, run records, logs, analysis code, PRE-REGISTRATION.md. The page shows no release, though the paper cites v1.0. Not cloned or run.
citations: null
source: "raw/papers/reischl2026six.pdf"
added: "2026-12-15"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/spend-forecast-calibration]]"
  - "[[concepts/scripted-tool-pipelines]]"
  - "[[concepts/pass-at-k]]"
tags: ["cost-measurement", "code-mode", "programmatic-tool-calling", "prompt-caching", "cache-breakpoint", "billed-cost", "cold-cache-cost", "gateway-metering", "price-card", "silent-failure", "execution-order", "counterbalancing", "a-a-test", "noise-floor", "cost-per-solved-task", "failed-replication", "preregistration", "haiku-4.5", "sonnet-5.5", "deepseek-harness"]
---

# Six Pitfalls in Measuring the Cost of Coding Agents

## TL;DR

The authors set out to learn whether code mode makes coding agents cheaper.
In code mode the model writes a program that calls the tools, instead of
issuing one tool call per request. They compared it with native tool calling
in one harness, on six models and two task suites, and metered every request
at a gateway. The answer is mixed: no model was reliably cheaper on the first
suite, two were on the second, and Claude Haiku 4.5 was dearer and solved
fewer tasks on the first.

The main product is a list of six measurement choices that would each have
changed or mis-sized that answer, with a checklist (Table 10).

## Claims

1. **Token volume is not cost.** Pricing every input token at the uncached
   rate gives the opposite sign for 3 of 6 models.
2. **Cache configuration is part of the treatment.** Where the cache marker
   sits decides whether an arm is cached at all.
3. **Accounting can be missing, and meters fail silently.** A default fills
   the gap with a number, not an error.
4. **Execution order carries cost.** A shared order can bias a contrast.
5. **Cost without quality misleads.** Report cost per solved task.
6. **One suite, one sample, one resolution.** Measure a noise floor and
   replicate before claiming a direction.

## Methods

- **Arms.** Ten per model. Six are settings of DeepSeek Harness (DSH):
  native or code mode ("PTC"), crossed with a context policy and a terseness
  instruction. Four are other harnesses (OpenCode, Cline, OpenHands, Goose).
  The central contrast is two of the ten: native shows 24 tool schemas, PTC
  shows one `run_code` tool.
- **Models.** DeepSeek V4.1 Flash, GLM-5.3-Flash, Qwen3.8-Flash, gpt-6-luna,
  Claude Haiku 4.5, Claude Sonnet 5.5. No Opus-class model.
- **Suites.** Batch 1: 31 tasks, graded by tests in the agent's own working
  directory. Tasks-b: 40 tasks written after batch 1 was read, graded by a
  hidden suite. Two seeds each.
- **Cells.** 8,520 planned: 3,720 on batch 1 and 4,800 on tasks-b.
- **Metering.** A gateway stores each provider's usage block. Billed cost
  uses separate prices for fresh input, cache writes, cache hits and output.
  "Cold" cost prices all input as fresh.
- **Statistics.** Paired by task, bootstrap over tasks, percent of the native
  mean. Holm correction over the filed family.
- **Re-run.** 1,260 new cells of the central pair with the leading arm
  counterbalanced (five models on batch 1, four on tasks-b), plus a 124-cell
  A/A test: one arm against a byte-identical copy of itself.

## Results

- **Cells that ran.** 8,071 of 8,520 were analysed (94.7%, our sum).
  - Batch 1: 3,719 of 3,720. One luna cell was excluded.
  - Tasks-b: 4,352 of 4,800 (our sum). Luna lost 1. Haiku lost 447 when the
    account hit its monthly limit, so its row is 353 cells from the 18 tasks
    that ran first.
- **Preregistered hypotheses (Table 11): one of four held.**

  | | Prediction | Verdict |
  |---|---|---|
  | H1 (primary) | code-mode penalty rises with output share | inconclusive; refuted on the four cheaper providers before Anthropic was added |
  | H2 | terseness reduces the penalty | inconclusive |
  | H3 | 24 schemas mean more requests than 1 | **supported**, +2.23 per run [1.23, 3.36] |
  | H4 | cache hit rate does not predict arm cost | refuted |
  | H5 | harness cost rankings are unstable across providers | exploratory, no verdict |

  - H3 rests on luna: without it, +1.01 [−0.08, 2.22] on batch 1. On
    tasks-b it is +8.38 [7.24, 9.61].
  - The filed replication failed. R1 (same classification on both suites)
    held for 0 of 4 providers, and R2 failed.
  - Re-run: the order-bias prediction held at its threshold (5 of 8 rows).
    The A/A prediction (copies within ±2%) failed at −5.3%.
- **Code mode against native, cost per task.** 95% intervals; bold excludes
  zero. Sonnet was not re-run.

  | Model | Batch 1 | Batch 1 re-run | Tasks-b | Tasks-b re-run |
  |---|---|---|---|---|
  | DeepSeek V4.1 Flash | +0.1 [−8.9, 9.8] | +0.9 [−10.0, 12.7] | **−21.8** [−37.5, −9.4] | **−16.8** [−29.8, −6.3] |
  | gpt-6-luna | +1.2 [−8.4, 11.3] | −2.1 [−13.5, 8.6] | **−16.6** [−24.4, −8.6] | **−19.0** [−29.0, −9.4] |
  | GLM-5.3-Flash | **−20.8** [−44.3, −2.8] | **+15.4** [1.0, 32.9] | −10.1 [−21.1, 0.1] | −3.8 [−16.4, 9.3] |
  | Qwen3.8-Flash | **+30.7** [10.0, 53.8] | **+33.1** [23.3, 42.5] | +5.7 [−3.9, 15.0] | **+12.9** [0.6, 28.2] |
  | Claude Sonnet 5.5 | +9.5 [−0.1, 18.0] | – | −0.5 [−7.9, 6.0] | – |
  | Claude Haiku 4.5 | **+53.8** [31.3, 76.7] | **+78.4** [56.9, 102.3] | +6.2 [−7.4, 19.7] | – |

  After Holm correction only Haiku survives on batch 1, and only DeepSeek and
  luna on tasks-b.
- **Pitfall 1 (Table 3).** Billed vs cold: luna +1.2 / −21.2, DeepSeek
  +0.1 / −9.8, Sonnet +9.5 / −15.1. All three billed intervals include zero.
- **Pitfall 2 (Table 4).** A 62-run Haiku pilot. With the marker on the tool
  list, PTC's one-tool prefix fell under Haiku's 4,096-token minimum and was
  never cached. Adding the top-level cache field took both arms to 99.9% hits
  and the total from $34.96 to $10.42. The code-mode penalty barely moved
  (+92% to +80%).
- **Pitfall 3.** 128.1M input tokens arrived with no cache split. The study's
  cost panel priced them as fresh and reported $266.87, against $144.33
  charged. Earlier, a model-name mismatch fell back to the wrong price card
  and under-counted 6.9-fold.
- **Pitfall 4.** One arm's mean cost varied 1.75 to 3.82-fold across its ten
  order slots. In the re-run the order effect excluded zero in 1 of 9 rows.
- **Pitfall 5.** Haiku on batch 1 solved 46 of 62 in code mode against 60.
  +53.8% per task is +100.7% per solved task. The re-run gave 48 against 62
  and +130.5%.
- **Pitfall 6.** The interleaved A/A differed by −5.3% [−17.7, 5.6]. The
  authors put ±5% resolution at about 170 paired tasks, ±3% at about 470.

## Critique / open questions

- **Pitfall 4 is the weakest of the six.** "5 of 8 rows closer to the
  adjusted estimate" happens by coin flip 36% of the time (ours). The paper
  says itself that GLM's reversal fits ordinary drift between collections.
- **Pitfall 1 reverses point estimates, not findings.** In all three models
  the billed effect is null. Cold pricing would turn "no clear difference"
  into "10 to 21% cheaper".
- **The Sonnet 5.5 price may be wrong (ours).** Table 1 lists cache hits at
  $0.20 per million. Anthropic's price page showed $0.10 on 2026-12-15. We
  don't know the price at collection time. The cent-level bill check in the
  re-run covered Haiku only.
- **"Pre-registered" needs its footnote.** There were 23 amendments, and the
  authors call the freeze "nominal". The solve-rate check on the central
  contrast was not filed; they added it.
- **Not all of it can be re-derived.** The pitfall 2 pilot, the 0.023% bill
  match and the 6.9-fold incident come from development records whose raw logs
  are not in the artifact.
- **Scope.** One harness's code mode with a 24-tool catalog. Model, provider
  and cache regime move together. Both noise floors are DeepSeek only.
- **LLM assistants** rewrote and expanded the manuscript and helped run the
  study (Section 11, disclosed).
- **Against the digest entry (item 19).**
  - Summary: above the text.
    - "The same matrix 3.4 times cheaper": it was a 62-run, one-model,
      two-arm pilot, not the study matrix.
    - "Savings on one suite did not replicate on the other for any of four
      providers": only GLM had a saving on batch 1. What failed for all four
      was the *classification* (dearer, cheaper or null). The two savings on
      tasks-b did reproduce in a re-run of tasks-b.
    - "Reverses the sign for three of six" is right for point estimates. The
      entry omits that all three billed intervals include zero.
    - 8,520 is planned cells, as it says. 8,071 were analysed.
  - Why: at the text, with one wrong count. The hub records two over-counts
    in its own metering (07-26 and 11-14), not one.

## Trust signals

- **Credibility:** 3. Two independent researchers, not peer reviewed, with an
  unusually open artifact.
  - For:
    - Gateway, run records, logs and analysis code are public.
    - The failed replication, failed predictions and withdrawn earlier
      figures are all reported.
    - The re-run's Haiku cost matched the account balance to the cent.
  - Against:
    - 23 amendments, and key pilots outside the artifact.
    - One harness, whose study conditions the authors wrote.
    - Sample sizes below what their own noise floor calls for.

## Follow-up

- **Relevance:** 4. It supplies a checklist for
  [[concepts/spend-forecast-calibration]], which we ran against this box's own
  meter, and the first multi-model billed-cost test of
  [[concepts/scripted-tool-pipelines]]. Not 5: the code-mode result is one
  harness and has no Opus-class model.
- **Candidates** (cited, not in the graph):
  - Patel et al. 2026, "The Bitter Lesson of Tool Calling" (2608.06370): a
    token crossover near 26 calls.
  - Mbat et al. 2026 (IJCA 187(136)): code mode 40.7% cheaper on six short
    workflows.
  - Yang, Yu, Desell 2026 (2607.10569): restricting an agent to
    `execute_code`.
  - Zhang et al. 2026, "Silent and Costly" (2610.34817): prompt-caching
    mistakes in 120 pull requests.
