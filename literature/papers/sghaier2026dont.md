---
kind: paper
title: "Don't Blame the Large Language Model: How Agent Harness Evolution Shapes Coding Agent Quality"
authors: ["Oussama Ben Sghaier", "Hao Li", "Bram Adams", "Ahmed E. Hassan"]
institutions: ["Queen's University"]
year: 2026
venue: "arXiv 2607.03691 (cs.SE), v2 2026-07-20, preprint formatted for ACM TOSEM, 46 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2607.03691"
code_url: null    # replication package listed as a contribution, but ref. [43] says "to be made publicly available upon acceptance"
citations: null
source: "raw/papers/sghaier2026dont.pdf"
added: "2026-12-21"
relevance: 3
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/harness-prescription]]"
  - "[[concepts/context-eviction-policy]]"
  - "[[concepts/pass-at-k]]"
tags: ["harness-design", "harness-evolution", "harness-cost", "longitudinal", "fixed-model", "qwen-code", "qwen3-next-80b", "swe-bench-verified", "token-inflation", "release-regression", "agentic-regression-testing", "null-result", "uncorrected-multiple-comparisons", "internal-inconsistency", "figure-reanalysis", "reference-architecture"]
---

# Don't Blame the Large Language Model: How Agent Harness Evolution Shapes Coding Agent Quality

## TL;DR

35 consecutive releases of **one** harness, Qwen Code CLI, run the same 50
SWE-bench Verified tasks twice each with one fixed open-weight model
(Qwen3-Next-80B). The share of tasks solved shows **no significant trend**
over releases (Spearman ρ = 0.208, p = 0.231; mean 30.5%). Tokens per task
rise (ρ = 0.743, p < 0.0001). The null result is real as stated.

Two parts of the story do not hold up. **The solve rate is not flat, and it
moves with tokens.** We recovered the plotted values from Fig. 6. The
ten cheap releases in the middle are also the worst ones (26% solved, against
36% before and 32% after), and across releases tokens and solve rate
correlate at ρ = +0.42 (p = 0.013), where the paper reports −0.02. And **the
analysis of which components cause regressions does not survive the correction
the paper says it applied.** Use this note for the null trend and for "test
each harness release", not for the causes.

## Claims

- Harness releases bring "no statistically significant improvement" in solve
  rate, while later versions "consume nearly double the computational tokens
  and tool calls" (abstract).
- Feature-heavy releases go with higher solve rates and higher cost; fix-heavy
  ones with higher cost only (§6).
- The LLM Provider and Context Management layers are "high-risk zones" (§7).
- Projects need regression tests on agent quality. None of the costly changes
  was flagged by the project's CI (§5.4, §8.2).

## Methods

- **Landscape (RQ0).** Release, commit and issue counts for Codex, Gemini CLI,
  OpenCode, OpenHands CLI and Qwen Code, against VS Code and GitHub CLI.
- **Controlled part (RQ1).** Qwen Code v0.0.10 to v0.10.3. v0.0.11 is dropped
  for a tool bug. 50 tasks stratified by difficulty (20 easy, 25 medium, 5
  hard), 2 runs, 3,500 runs in all. **600 s limit per task.** Self-hosted on
  vLLM, with each release's default sampling settings (§3.3).
- **Causes (RQ2, RQ3).** Correlations of 22 release-level factors, then nine
  factors in each of ten architecture components, with solve rate, tokens and
  tool calls.

## Results

- **Solve rate (Fig. 6a).** 23.0% to 39.0% by release. Trend slope 0.06 points
  per release, p = 0.334. The best release is an early one, v0.0.14.
- **Repeat runs.** Both runs agree on 87.7% of task outcomes (§5.3).
- **Tokens (Fig. 6c, §5.3).** First nine releases about 391K per task, the
  last ones about 668K (+71%).
- **Tool calls (Figs. 6b, 8a).** Raw ρ = 0.407, p = 0.015. After adjusting for
  task, ρ = 0.199, p = 0.25, not significant.
- **Failed tasks cost more:** 698K tokens and 13.0 calls, against 259K and 7.2
  for solved ones (Finding 7).
- **Release pace (Table 3).** 10 to 18 releases a week for four of the five
  harnesses, 1.5 for OpenHands CLI, 0.6 to 0.8 for the baselines.
- **Our reanalysis of Fig. 6** (vector paths in the PDF, scaled to values in
  the text). It reproduces the paper's own means, slopes and all three trend
  correlations, so the values are reliable.

  | Releases | Solved | Tokens per task | Tool calls |
  |---|---|---|---|
  | v0.0.10–0.0.14 (4) | 35.8% | 514K | 12.6 |
  | v0.1.0–0.2.3 (10) | 25.8% | 292K | 9.3 |
  | v0.3.0–0.10.3 (21) | 31.7% | 649K | 11.3 |

  - Tokens against solve rate: ρ = +0.42, p = 0.013. Tool calls against solve
    rate: ρ = +0.51, p = 0.002.
  - The first release used 669K tokens per task and the last 692K.
  - The solve-rate trend over the whole span is +2.2 points, 95% interval
    −2.3 to +6.7.

## Critique / open questions

- **Does the second-hand account hold?**
  [[literature/papers/brilliantov2026how]] cites this paper as "35 releases of
  coding harnesses on a fixed model, no significant SWE-bench gain". **The
  result holds, the scope does not.** It is 35 releases of *one* harness, with
  one mid-strength open model solving about 30%, on 50 tasks with a 10-minute
  limit. And "no significant trend" is not "no gain": the interval allows
  about 6 to 7 points. [[literature/papers/liu2026what]] cites it as "35
  harness releases, no score gain, nearly 2× tokens", which needs the same
  limits.
- **"Without corresponding quality gains" is contradicted by the paper's own
  figure.** At v0.3.0 tokens went from 259K to 600K and solve rate from 26% to
  33% (§5.4 reports both). The fairest reading is a U-shape: the cheap period
  was a worse period. That is an association, not proof that tokens buy
  success. The paper's ρ ≈ −0.02 (Finding 7) is not explained and does not
  match its plots.
- **"Nearly double" depends on the baseline, and does not apply to tool
  calls.** Tokens rose 71% between nine-release averages and 3% from the first
  release to the last. Tool calls rose about 12% on the same averages (our
  computation).
- **The largest token jump may be partly a logging change.** Tokens are read
  from the CLI's own logs. v0.3.0, where they jump 131% while tool calls rise
  15%, is also the release that rewrote its structured output (PR #926), and
  the turn counts in Fig. 9 start only there. The paper does not check this
  against the server's counts. Our inference. Tokens keep rising after v0.3.0
  (ρ = 0.61, p = 0.004), so it would not explain everything.
- **The turn count that is meant to explain the tokens is not significant**
  (Fig. 9: ρ = 0.291, p = 0.200, 21 releases).
- **The causes do not survive correction.** §6.2 and §7.2 say all p-values are
  Benjamini–Hochberg adjusted. The Spearman ones are not: ρ = 0.490 at n = 35
  gives the printed 0.003 with no adjustment. Our corrections:
  - For solve rate, only the bug-count and bug-to-feature factors survive.
    Those describe the issue tracker, not the harness. Feature share (the
    abstract's "feature additions") just misses (adjusted p = 0.055).
  - RQ3 tests up to 540 combinations and reports 11 below 0.05, where chance
    alone gives about 27. None survives in a family that size.
  - Signs are also read both ways. A positive link to token efficiency means
    *cheaper* for the LLM Provider and *costlier* for the UI (Table 10,
    Findings 14 and 16).
- **The same release has different numbers in different sections.** v0.4.1 to
  v0.5.0 is 33% to 27% solved in Fig. 6 and 39.4% to 32.5% in §7.3. The
  v0.1.5 token rise is 52% in §5.4 and 139% in §8.2; v0.3.0 is 131% and 182%.
- **Single-release changes are mostly within noise.** Run-to-run spread alone
  puts the standard error of one release at about 2.2 points, so a step under
  about 6 points is not readable (our estimate from the two plotted runs).
  "Ruling out LLM stochasticity" (Fig. 6 caption) is too strong. The block
  differences are larger than that.
- **Not only the harness varied.** Sampling settings came from each release's
  defaults, and one of the biggest steps up (v0.5.0 to v0.5.1, 27% to 34%)
  includes a change to them (PR #1269). The effect of the 600 s limit is not
  reported either.

## Trust signals

- **Credibility:** 2 — an established software-engineering group, a clean
  fixed-model design, and self-hosting that removes silent model updates.
  Against that: unreviewed, data withheld until acceptance, a correlation its
  own figure contradicts, corrections claimed but not applied, and conflicting
  numbers for the same releases. The Fig. 6 series is worth more than 2; the
  explanations are worth less.

## Follow-up

- **Relevance:** 3 — the only release-by-release study of a harness on a fixed
  model. It supports "more harness work does not reliably mean more solved
  tasks", without shifting a concept, because the model is mid-strength and
  the amount of prescription is not what varied.
- **Usable lesson.** Pin the harness version in any evaluation and record it
  beside the model. Within one model the release moved the solve rate between
  23% and 39%.
- **What would change this note:** the released per-task data; server-side
  token counts across v0.3.0; the same series with a stronger model.
- **For this box (our inference).** Claude Code updates itself. A small fixed
  task set, run before and after an update with tokens counted outside the
  CLI, would catch large shifts. Fifty tasks run twice would not catch a
  5-point one.
