---
kind: paper
title: "What Do Additional Agents Buy? A Controlled Comparison of Single- & Multi-Agent Systems"
authors: ["Max Ruiz Luyten", "Rahul Duggal", "Tomas Pfister", "Mihaela van der Schaar", "Jinsung Yoon"]
institutions: ["University of Cambridge", "Google Cloud AI Research"]
year: 2026
venue: "arXiv 2612.28759 (cs.AI), v1 2026-12-17, preprint, 32 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.28759"
code_url: null    # none named; App. H says only that the benchmarks and evaluators are public
citations: null
source: "raw/papers/luyten2026what.pdf"
added: "2026-12-21"
relevance: 5
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/hierarchical-delegation]]"
  - "[[concepts/harness-prescription]]"
  - "[[concepts/async-worker-pool]]"
  - "[[concepts/context-eviction-policy]]"
tags: ["multi-agent", "single-agent", "matched-optimization", "single-context-conversion", "context-isolation", "test-time-compute", "early-stopping", "continuation-loop", "best-of-n", "model-strength", "gepa", "autosaddler", "aflow", "flowbank", "hyperagent", "a-mapreduce", "scientistone", "browsecomp-plus", "swe-bench-lite", "widesearch", "adrs", "skydiscover", "sonnet-5", "gemini-3.8-flash", "sonnet-4.6", "qwen3-235b", "own-harness-evaluated"]
---

# What Do Additional Agents Buy? A Controlled Comparison of Single- & Multi-Agent Systems

## TL;DR

The authors tune a single-agent system (SAS, one context) and a multi-agent
system (MAS, two or more separate contexts) with similar effort, then
compare them. On Sonnet 5 and Gemini 3.8 Flash, no MAS beat the **best** SAS
by a margin that survives correction. On document search, separate contexts
did help Sonnet 4.6 (+5.4 to +6.8 points at a 4× budget) and Qwen3-235B
(+15.8).

The paper's most useful lesson is about baselines. Against the untuned
starting agent, a tuned MAS led by 5.8 points (SWE-bench Lite, Gemini). Once
the single agent was tuned too, the MAS trailed by 3.0. Three cautions:
- **"Equal test-time compute" means equal caps, not equal spend.**
- **The single agent that closes the last gap is not a bare session.** It
  has a host-side loop that makes it audit its answer and keep searching.
- **The authors built most of the winning single agents.**

## Claims

- With the newer models, optimized MAS do not beat optimized SAS (§3).
- An optimizer free to build either "usually returns a SAS" (§3.2).
- Outside BrowseComp-Plus, running a MAS's own program in one context
  matches or beats the MAS on every model (§4.1).
- On BrowseComp-Plus, separate contexts work as "an implicit mechanism to
  spend more test-time compute" (§4.1).
- A SAS also matches or beats three published MAS (§5).
- Default: optimize a SAS first, and add agents only when a controlled
  comparison supports it (§7).

## Methods

**What counts as one agent.** One context, any number of turns, compaction
allowed. Running several independent attempts plus a selector counts as MAS.

**Who did the optimizing.** Four different arrangements:

| Comparison | Who tuned the SAS | Who tuned the MAS |
|---|---|---|
| Optimizer survey (§3) | GEPA, AutoSaddler, code-editing GEPA | AFlow, FlowBank, code-editing GEPA |
| Hand-designed (§3.2) | The authors | The authors, similar budget |
| WideSearch (§5.2) | The authors, 5 rounds on Sonnet 5 | The authors, 5 rounds per model |
| HyperAgent, ScientistOne (§5.1, 5.3) | The authors | Nobody here. Run as ported |

- Sonnet 5 proposes the edits in the automated searches.
- The optimization budget is counted in **task evaluations**, not tokens or
  dollars: 520 on BBEH and AutomationBench, 96 on BrowseComp-Plus (App. A.1).
- Hand tuning used two candidates per side on BrowseComp-Plus, and 211 SAS
  against 198 MAS runs on SWE-bench (App. C.5).

**What equal compute means.** Both sides get the same per-task caps on model
calls, tool calls, output tokens, dollars and time, shared by all contexts of
a MAS (App. A.3, E.1). At 4× on BrowseComp-Plus the cap is 246 model calls.
Realized use is reported, not matched.

**Same workflow, one context.** A controller plays each subagent's turns in
sequence inside one continuing context, keeping prompts and tools (App. D).

**Statistics.** Paired by task, 95% cluster bootstrap, Holm correction within
each family of contrasts. WideSearch is not Holm-corrected. ADRS and
SkyDiscover intervals only describe spread over 4–5 problems (App. B, F.3).

## Results

**Optimized against optimized (Table 2; MAS minus SAS, points).**
\* = significant after Holm, read from the table's colours.

| | Sonnet 5 | Gemini 3.8 Flash | Sonnet 4.6 |
|---|---|---|---|
| AutomationBench, automated | −4.3 | **+8.8\*** | −5.8\* |
| BBEH, automated | −4.0\* | −4.0\* | −1.1 |
| BrowseComp-Plus, automated | +1.3 | no MAS returned | +4.1\* |
| BrowseComp-Plus, by hand | −1.7 | −2.7\* | −1.8 |
| SWE-bench Lite, by hand | −1.7 | −3.0 | −1.5 |

Qwen3-235B on SWE-bench: −1.2, n.s.

**The same program in one context (Table 3).** Outside BrowseComp-Plus, no
MAS beats its one-context version. On BrowseComp-Plus separate contexts win:
+2.9\* and +7.0\* on Sonnet 5, +3.6\* and +4.5\* on Sonnet 4.6. Gemini shows
no gap (−0.5).

**Why Sonnet 5 lost in one context (App. D).** It cut its later phases short:
9.7, 4.3 and 3.2 model calls, against about 13 per separate researcher.
Researchers run one after another in separate contexts still beat one context
by +5.8 [+0.8, +11.3]. So the fresh context does the work, not concurrency.

**Extra budget on BrowseComp-Plus (Tables 4, 14).** The SAS is a
"continuation agent": draft, audit for unverified constraints, search again,
up to six rounds, compacting near 140,000 tokens.

| 4× cap | Sonnet 5 | Gemini 3.8 Flash | Sonnet 4.6 | Qwen3-235B |
|---|---|---|---|---|
| Continuation agent: accuracy | 85.3 | 90.5 | 77.2 | 21.7 |
| its model calls, cost | 49, $3.10 | 34, $0.76 | 40, $6.14 | 128, $1.65 |
| Communicating MAS, minus it | +1.6 | −0.3 | +5.4\* | +15.8\* |
| its model calls, cost | 79, $4.14 | 67, $1.25 | 70, $9.91 | 174, $2.02 |
| Four attempts + selector, minus it | +1.6 | −1.1 | +6.8\* | +5.0 |

At the 1× cap, splitting the budget hurts: MAS −11.1\* on Sonnet 5 and
−10.1\* on Sonnet 4.6. Qwen gains even there (+14.2\*).

**With outside feedback the older-model gain goes away.** On SWE-bench Lite,
with failing tests to work against, no MAS beats continuation on Sonnet 5 or
4.6 (Table 16).

**Published MAS (Tables 5, 18, 20).**
- HyperAgent (Sonnet 4.6): 60.0% at $1.29 against 66.2% at $0.87.
- A-MapReduce on WideSearch, after the authors tuned it: 3.3 to 6.9 Row F1
  points below their notebook agent. The Gemini gap (−3.3) includes zero.
- ScientistOne's discovery stage, at equal dollars (Gemini 3.1 Pro): 22.8
  against 28.7 on four systems problems, 60.8 against 78.4 on five
  SkyDiscover problems.
- Inside ScientistOne's own scaffold, five parallel branches beat one solver
  context by +5.0 [+2.5, +7.4]. The authors' single agent scores above both.

**Cost and time (Table 22, App. G).** The SAS is usually cheaper because
83–96% of a Claude SAS's input is cached. There are exceptions. On SWE-bench at
2× and 4×, continuation costs 1.1–1.6× the MAS. What parallel subagents buy
is tail latency: 0.68–0.88× at the 90th percentile on the two newer models.

**Cheap workers under a strong coordinator (Table 17).** Sonnet 5 with Haiku
4.5 researchers scored 66.8% at $1.51. Sonnet 5 alone scored 79.6% at $1.25.

## Critique / open questions

- **"No MAS outperforms the same workflow in one context, provided the SAS
  uses the same compute" is not what was shown.** With matched per-phase caps
  one context still trails on Sonnet 5: +4.6 for the MAS [−0.8, +10.0], a wide
  interval from a test whose size is not given (App. D). The gap closes when the SAS gets a *different* controller,
  the continuation loop, and a larger budget. That is a good design lesson,
  but it is not the claimed isolation.
- **A larger test set weakens the new-versus-old split.** On 509 queries, the
  Sonnet 5 MAS leads continuation by **+3.0 [+0.2, +5.7]** at 4×, close to
  Sonnet 4.6's +4.3 [+1.4, +7.3] (Table 15). Neither survives Holm. The text
  says only that the extended set "reproduces the main" findings. What still
  separates the models there is four attempts: +6.3\* on Sonnet 4.6, +2.5
  n.s. on Sonnet 5.
- **"Early stopping" is not special to Sonnet 4.6** (our reading of Table
  14). Every frontier SAS stopped far below the 246-call cap, and Gemini
  stopped soonest with the best score. No arm forces Sonnet 4.6 to keep going
  in one context. The authors did build such a loop, for ScientistOne's solver
  (App. F.3).
- **"Usually returns a SAS" mostly means "kept the seed".** The controlled
  searches start from the strongest SAS and replace it only on a validation
  win. MAS-permitted search changed the seed in 5 of 24 and 8 of 28 runs. On
  BBEH, MAS edits were kept about as often as SAS edits: 17 of 136 against 37
  of 253 (Table 11). On BrowseComp-Plus only 23 of 416 candidates were MAS.
  Started from the plain agent, MAS-required and SAS-only searches tie on the
  newer models (Table 12). "SAS candidates score best" is thin.
- **One MAS did beat the selected SAS on a newer model** (+8.8\*). The "best
  SAS" claim survives because the MAS's own workflow, run in one context,
  scored 55.5% against 56.0%. That SAS was derived from the MAS, not found by
  a SAS optimizer.
- **The BBEH win is one prompt rule.** Without the adjective-order family the
  gap on Sonnet 5 is −0.6 [−1.4, +0.2] (Table 10). The authors say so.
- **"Match" is often "not detected".** The SWE-bench intervals resample 12
  repositories. There is no equivalence test.
- **The published-MAS wins are the weakest part.** Ported A-MapReduce failed
  54 of 140 runs on Gemini and 65 on Sonnet 4.6. HyperAgent got no tuning
  while the SAS did. ScientistOne shares two authors with this paper (Yoon,
  Pfister), so it is not an outside opponent. Its loss comes with 8 of 25
  invalid SkyDiscover runs against 1.
- **The Claude Code check tests nothing about subagents.** It spawned them in
  0 of 300 runs (App. C.5).
- **Qwen ran systems tuned for frontier models**, on 120 queries, without
  thinking. 3 to 14 of its SAS runs failed per arm.
- **Not covered:** Opus-class models, tasks that outgrow a compacting
  context, and mixed-model teams beyond the one pairing.

## Trust signals

- **Credibility:** 3. Cambridge and Google Cloud. Paired tests, correction,
  disjoint splits, and most awkward results are printed in the appendix. Held
  at 3: unreviewed, no code named, the authors' own agents win the headline
  comparisons, and the abstract is firmer than Tables 11 and 15.

## Follow-up

- **Relevance:** 5. The most direct test the hub has of what
  [[concepts/hierarchical-delegation]] calls the split's value, context
  isolation. It holds the workflow fixed and changes only the contexts. It
  includes one research-agent opponent (ScientistOne) and Claude Sonnet 5.
- **Fits with:** [[literature/papers/lyu2026when]] (no lead at equal cost),
  [[literature/papers/he2026recursive]] (grade a team against its own budget),
  [[literature/papers/chen2026what]] (one context never dominated), and
  [[literature/papers/brilliantov2026how]] (one long session level or ahead on
  strong models, behind on the weakest).
- **Tension with** [[literature/papers/yoon2026arcticswarm]], which credits
  isolation for gains on BrowseComp-Plus with a 27B model. Both fit if
  isolation helps weaker models on open-ended search.
- **For this box (our inference).** Before fanning out an open-ended search,
  try one session with an explicit "audit what is unverified, then search
  again" loop. Fan out for wall-clock, or when the session keeps stopping
  early.
- **What would change this note:** a rerun with Opus, a forced-continuation
  arm on Sonnet 4.6, or arms matched on realized spend.
- **Candidates** (cited, not in the graph):
  - Xu et al. 2026 (OneFlow, arXiv 2601.12307): MAS workflows run in one
    context, the method reused in §4.1.
  - Meng et al. 2026 (ScientistOne, arXiv 2605.26340): the four-stage research
    pipeline tested in §5.3.
