---
kind: paper
title: "Harness or Model? Isolating the Harness Effect in Agentic Coding with a Contamination-Controlled Private Suite"
authors: ["Mohsen Arjmandi"]
institutions: ["evolutionID GmbH"]
year: 2026
venue: "arXiv 2609.11987 (cs.AI), v1 2026-09-08, preprint, 25 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2609.11987"
code_url: null    # abstract says released; Data Availability says on request until a peer-reviewed version. No link given
citations: null
source: "raw/papers/arjmandi2026harness.pdf"
added: "2026-12-21"
relevance: 3
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/harness-prescription]]"
  - "[[concepts/hybrid-model-backends]]"
  - "[[concepts/spend-forecast-calibration]]"
  - "[[concepts/pass-at-k]]"
tags: ["harness-design", "harness-comparison", "harness-vs-model", "vendor-native-harness", "neutral-harness", "claude-agent-sdk", "codex", "deepagents", "langgraph", "private-benchmark", "contamination-control", "workload-interaction", "post-hoc-split", "wall-clock-ceiling", "cost-accounting", "cache-token-double-count", "billing-reconciliation", "claude-opus-4.8", "gpt-5.5", "single-author", "small-n"]
---

# Harness or Model? Isolating the Harness Effect in Agentic Coding with a Contamination-Controlled Private Suite

## TL;DR

The same 80 private tasks, run **twice per cell**, under a vendor's own harness
and under a neutral one (deepagents on LangGraph), with the model held fixed.
**Neither model shows an average advantage for its vendor's harness:** −1.25
points [−10.0, +7.5] for Claude Opus 4.8 and +1.25 [−4.4, +6.9] for GPT-5.5.
The intervals are wide, so this is "not resolved", not "equal".

For Opus the average hides two opposite effects. The vendor harness is 9.0
points behind on repository tasks and 23.7 ahead on contest tasks. That split
was chosen after seeing the data and rests on 19 contest tasks.

The more portable result is about cost. The author's own pipeline counted
cached tokens twice for one harness and overstated its cost 5–8×. An earlier
version of the paper drew its cost conclusions from that error.

## Claims

- Neither contrast resolves an average advantage (abstract, §4.2).
- On Opus the sign of the harness effect depends on the workload: a post-hoc
  pattern to be tested by a designed replication (§4.3).
- A correct patch and a finished run are different outcomes (§4.4).
- The neutral harness costs more per solved task on observed usage. The billed
  order on Opus is unresolved (§5.3).
- Fix each SDK's token conventions before pricing, then reconcile with money
  that left the account (§6).

## Methods

- **Cells (Table 1).** Opus 4.8 in claude-agent-sdk (C1) and deepagents (C2).
  GPT-5.5 in the Codex SDK (C3) and deepagents (C4). Side cells on deepagents:
  Gemini 3.5 Flash (C5) and DeepSeek V3.2 (C6).
- **Tasks.** 179 repository tasks from the company's four private codebases
  and 77 contest problems dated after the models' cutoffs. A pool of 80 was
  frozen from one screening run: 61 repository, 19 contest.
- **The pool is not a sample.** All 24 tasks on which C1 and C3 disagreed in
  screening were kept. They are 30% of the pool and 9.4% of the suite (§2.3).
- **Runs per cell.** Two per task for C1–C4, cut from three for cost. One for
  C5 and C6. 792 of 800 planned runs were graded.
- **Limits.** 20 minutes per run, after which the patch as it stands is graded.
- **Statistics.** Task bootstrap and sign-flip on per-task means.
  Benjamini–Hochberg over one primary test per hypothesis.
- **Planned power.** About 12 points detectable after the cut to two runs.

## Results

- **Average contrast (Tables 3, 4).**

  | Model | Vendor harness | Neutral | Difference | Sign-flip p |
  |---|---|---|---|---|
  | Opus 4.8 | 48.8% | 50.0% | −1.25 [−10.0, +7.5] | .89 |
  | GPT-5.5 | 55.6% | 54.4% | +1.25 [−4.4, +6.9] | .83 |

- **Harness × vendor.** 0.12 on the logit scale, SE 0.23, p = .60 (§4.2).
- **Harness × workload, Opus only (Table 5).**

  | Stratum | n | Vendor | Neutral | Difference | p |
  |---|---|---|---|---|---|
  | Repository | 61 | 37.7% | 46.7% | −9.0 [−17.2, −0.8] | .061 |
  | Contest | 19 | 84.2% | 60.5% | +23.7 [+2.6, +44.7] | .092 |
  | Interaction | 80 | | | −32.7 [−56.7, −9.7] | .003 |

  GPT-5.5 shows none: +1.6 on repository tasks, and both harnesses solve every
  contest task.
- **Finishing (Table 6).** Deepagents hit the 20-minute limit in 32 of 160
  Opus runs, against 1 for the vendor harness. 11 of the 32 still passed.
  Over all cells, 22 of 81 did.
- **Time and calls (§4.4).** Median completed run: 392 s vendor, 596 s neutral
  on Opus; 280 s and 420 s on GPT-5.5. Deepagents made about twice the tool
  calls on Opus (90.5 against 44.5) and 1.5× on GPT-5.5 (75 against 51.5).
- **Cost per solved task, neutral ÷ vendor (Table 11).** Opus 1.63
  [1.29, 2.09] at list prices, 1.34 [1.06, 1.71] with the SDK's own figure.
  GPT-5.5 1.18 [1.05, 1.33].
- **Against the bill (Tables 10, 12).** The OpenAI estimate is within 2–4% of
  what was charged. On Anthropic 25–29% is unexplained, and 58 runs left no
  usage record. Placing that spend on one cell or the other moves the Opus
  ratio from 0.68 to 2.29.
- **The accounting error (§5.1, Table 18).** Anthropic's API reports input
  tokens without cache reads. LangChain's figure includes them. One rule for
  both counted them twice. C2 was logged at $3,129 and corrected to $406.

## Does it survive the noise?

- **The average: nothing to survive.** Differences up to about 10 points for
  Opus and 7 for GPT-5.5 remain possible.
- **Harness × vendor: no evidence either way.** The two average contrasts
  differ by 2.5 points, with a rough interval of [−13, +8] (our calculation,
  treating them as independent).
- **Harness × workload: suggestive.** Against it:
  - The split was chosen after seeing the per-family results. How many splits
    were considered "is not recoverable" (§7). The p of .003 does not account
    for that.
  - Neither half is significant by the paper's own p-values.
  - The corrected value went from q = .10 to q = .013 when the author changed
    the family of tests after a review. He discloses this (App. C).
  - It appears in one model of two. The other cannot show it, because contest
    tasks were at 100%.
- **Rerun noise (computed from Table 15).** Repeating the same cell changes the
  outcome on 9–15% of tasks. That is close to the 13% in
  [[literature/papers/liu2026what]]. Swapping the harness flips about 23% of
  run pairs on Opus and 13% on GPT-5.5 (computed from Table 4). So on GPT the
  swap looks like a rerun, and on Opus it may do more.

## Critique / open questions

- **The contest gap may be the clock.** Deepagents ran out of time in a fifth
  of its Opus runs. The paper does not say how many were contest tasks, so a
  slow harness and a weaker one cannot be told apart in the 23.7 points.
- **The abstract omits the p-values that weaken the split.** It gives the two
  intervals that exclude zero, not the .061 and .092 beside them.
- **"We release" is not yet true.** The abstract says the orchestrator, oracle
  and reanalysis code are released. The Data Availability section says they
  are available from the author until a reviewed version appears.
- **Settings differ beyond the harness.** The Codex cell had 4 GB of memory
  against 8. It lists effort `medium`; its counterpart lists none (App. B).
  The Opus vendor cell had an $8 cap, and none is listed for the neutral cell.
- **Selection may matter.** The pool over-samples tasks where the two vendor
  bundles disagreed in a single run. Folding that run in as a third repeat
  moves Opus to −2.9 [−11.7, +5.9].
- **One organisation's code**, private and not rerunnable by others. About 30
  repository tasks need exact internal names, the labels were lost, and the
  effect on either harness is unknown.
- **The tool-output cap test says nothing.** Logs kept only 2,000 characters
  per result, so nobody can tell whether the cap was ever reached (§5.4). The
  author says so.
- **Against [[literature/papers/pan2026harnesstax]].** The two agree that
  success hardly moves on average. They differ on who costs more: there the
  vendor harness is usually dearer than Pi, here it is cheaper than
  deepagents. "Neutral" is not the same as "minimal".

## Trust signals

- **Credibility:** 2. One author at a company, on its own platform and private
  tasks, unreviewed, with no public code or data. The reporting is unusually
  frank: withdrawn claims are listed, test changes disclosed, and the cost
  checked against real bills. A public package would make it 3.

## Follow-up

- **Relevance:** 3. A private-task null on vendor harnesses, for older models. It shifts no conclusion in [[concepts/harness-prescription]] alone.
  The token-accounting result is the part to reuse.
- **For this box (our inference).** Any script here that prices runs from more
  than one SDK should state whether input tokens include cache reads, and be
  checked once against a bill. An experiment that varies a truncation or
  compaction limit must log whether the limit was ever reached.
- **Candidates** (cited, not in the graph):
  - Lewis 2026 (arXiv 2608.26218): shortening old tool results helps a lot in
    a small window and hardly at all in a large one.
