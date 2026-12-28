---
kind: paper
title: "When Does the Harness Matter for LLM-Driven Discovery?"
authors: ["Furong Jia", "Xinheng Ding", "Chengrui Qu", "Monica Agrawal", "Akash Srivastava"]
institutions: ["Duke University", "University of Minnesota", "California Institute of Technology", "Red Hat (Harness Engineering)"]    # first author's work done while interning at IBM/RedHat
year: 2026
venue: "arXiv 2612.36303 (cs.AI), v1 2026-12-22, preprint, 26 pages (10 main text, appendices A–D)"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.36303"
code_url: null    # "will release our harness adapters, task evaluators, and cost-accounting infrastructure" (p.2); nothing linked yet
citations: null
source: "raw/papers/jia2026when.pdf"
added: "2026-12-28"
relevance: 5
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/harness-prescription]]"
  - "[[concepts/budget-as-ceiling]]"
  - "[[concepts/evolutionary-expansion]]"
  - "[[concepts/evolutionary-search-grain]]"
tags: ["harness-comparison", "llm-driven-discovery", "program-search", "autoresearch", "greedy-refinement", "claude-code", "agent-run-loop", "fixed-pipeline", "best-of-n", "tree-search", "evolutionary-search", "openevolve", "shinkaevolve", "adaevolve", "gepa", "aide", "ai-scientist-v2", "autoscientists", "budget-unit", "api-cost", "candidate-count", "model-harness-interaction", "rank-reversal", "run-to-run-variation", "circle-packing", "nanogpt", "trimul", "opus-4.6", "sonnet-4.5"]
---

# When Does the Harness Matter for LLM-Driven Discovery?

## TL;DR

Eleven search harnesses on five program-optimization tasks, with Claude Opus
4.6 and Sonnet 4.5, to $60 of API cost per run (286 runs; three per cell, one
on nanoGPT). The best-supported result is **who should run the loop**. The
same greedy keep-if-better loop was run once as fixed code (FML) and once by a
Claude Code session (CLI). With Opus the agent-run version wins on all five
tasks; with Sonnet, on one by best of three and none by mean (p.8, p.24). In
our ranking by mean score the session goes from **first of eleven with Opus
to tenth with Sonnet**.

The abstract's other two numbers need a baseline the paper does not give.
Switching the model reverses 41% of harness pairs, but from its per-run
tables, **two single runs under the same model already reverse 30%**, against
44% for single runs across models. And "switching the budget unit changes
the top harness in half the settings" compares $60 with the first 18–49
candidates. With the count set per pair, 10% of pairs flip, not 26%.

## Claims

- Search harnesses beat independent sampling in 78 of 100 combinations, and
  choosing a harness often matters more than upgrading the model (§4.1).
- Harnesses with the same search strategy can rank far apart (§4.1).
- The budget unit changes rankings because cost per candidate differs by
  over an order of magnitude (§4.2).
- One model's ranking says little about another's (§4.3).
- Delegating the loop pays only with the stronger model (§4.4).
- Similar scores often come from different programs (§4.5).

## Methods

- **Harnesses (Table 2, p.5).** Best-of-N; greedy (FML, CLI); tree search
  (AIDE, AI Scientist v2); evolutionary (SCS, OpenEvolve, ShinkaEvolve,
  AdaEvolve, GEPA); agent-directed (AutoScientists). Authors' or default
  settings, no tuning. Several are adaptations: AIDE, AI Scientist v2 and FML
  come from FML-bench's code, GEPA from SkyDiscover (p.16–17).
- **Tasks.** Circle packing (n = 26), Heilbronn (13 points), the second
  autocorrelation bound (C2), a GPU kernel (TriMul latency) and
  autoresearch's five-minute nanoGPT training (validation BPB).
- **Two budget units, one set of runs.** API cost to $60, compute excluded;
  or the first K candidates, K being the smallest count any run reached
  within $60: 18 to 49 (p.19). Nothing was re-run under a candidate cap.
- **Reporting.** Best of three runs; means in Table 4. Every candidate gets
  one evaluation. All 286 per-run scores are printed (Tables 11–12).

## Results

- **Search against sampling.** 78 of 100. Of the 22 losses, 8 are on C2 and 7
  on circle packing with Sonnet (p.6). By mean of three, Heilbronn with
  Sonnet falls from ten of ten to seven (Table 4, p.18).
- **Candidates for $60 (Table 10, p.24).** 769 for Best-of-N, 0.7% of them
  improving; 39 for AutoScientists, 17.8% improving.
- **Budget unit.** Leader changes in 5 of 10 settings (7 by means). Pairs
  flipped: 143 of 550 with the shared K, **57 of 550** with K per pair
  (p.6). GEPA against AutoScientists on TriMul with Sonnet: 10,585 against
  6,257 µs at 35 candidates, but those cost $3.78 and $59.42. At $60 GEPA is
  first at 1,761 µs.
- **Budget size.** $20 to $60 flips 68 of 550. On the mathematical tasks the
  $20 leader always still leads. On the GPU tasks it never does (p.7).
- **Model.** 112 of 275 pairs flip (13, 24, 25, 31 and 19 of 55 by task).
  Of 29 pairs clearly separated under both models (every run of one beats
  every run of the other), 8 reverse (p.7, p.19).
- **Who runs the loop (Table 13, p.26; best of three).**

  | Task | Opus: FML / CLI | Sonnet: FML / CLI |
  |---|---|---|
  | Circle packing ↑ | 2.6338 / **2.6360** | 2.5102 / **2.5160** |
  | Heilbronn ↑ | 0.03075 / **0.03094** | **0.02928** / 0.02900 |
  | C2 ↑ | 0.8794 / **0.9367** | **0.9252** / 0.9211 |
  | TriMul, µs ↓ | 1667 / **1290** | **2761** / 6614 |
  | nanoGPT, BPB ↓ (one run) | 0.9884 / **0.9819** | **0.9855** / 0.9936 |

  On C2 the session made a median 6.48 model calls per candidate with Opus
  and 2.13 with Sonnet; FML about 1.8 with both (p.24). With Sonnet it
  stopped improving on the mathematical tasks after $20.
- **Large improvements** came from an older parent in 22 of 72 cases for
  OpenEvolve and 15 of 64 for ShinkaEvolve, 0 of 61 for FML (p.22).
- **nanoGPT gains are mostly tuning.** Hyperparameter edits are in 83% of
  improvements and account for 92% of the gain (67.5–96.7% depending on
  ambiguous labels; p.23).

## Critique / open questions

- **Run noise is reported but not set against the headline.** The paper
  compares 41% with 50%, the rate for unrelated rankings. The other end of the
  scale is missing. From Tables 11–12 (our count, four replicated tasks):

  | Rankings compared, one run per harness | Pairs flipped |
  |---|---|
  | Two seeds, same model | 30% |
  | One seed each, different models | 44% |
  | Best of three, different models (theirs) | 42% |

  So changing the model does reorder harnesses, but for single runs two
  thirds of that flip rate is there without changing it. The same-model rate
  for best of three would be lower and cannot be computed from three runs.
  The authors' own noise check, 8 reversals among 29 well-separated pairs, is
  the figure to quote. About one would arise by chance (our arithmetic).
- **The proven reversals are mostly one effect.** Seven of the 8 pairs contain
  CLI or AutoScientists, the two agent-run harnesses, and 4 of the 8 are on
  TriMul (our count). The paper does not say so. It supports §4.4, not a
  general "rankings do not transfer".
- **"On all five tasks" is thinner than it reads.** Among the eight
  replicated CLI–FML comparisons, the runs separate completely in one: C2
  with Opus. The other seven overlap, and nanoGPT is one run. The consistent
  direction is the evidence, not any single task.
- **FML against CLI is not only who runs the loop.** Editing and context
  management differ too (p.16). CLI is Anthropic's own tool with Anthropic's
  models. Opus 4.6 is also a newer version than Sonnet 4.5.
- **"Choosing a harness matters more than upgrading the model" means having
  any search at all.** The gain is measured from Best-of-N, the weakest
  baseline. Between two randomly chosen *search* harnesses the median gap is
  below the median model change on Heilbronn (0.0007 against 0.0016) and
  circle packing, level or lower on C2, and above it only on TriMul (our
  count). The model change is also not always a gain: on C2 Sonnet is ahead
  for nine of eleven harnesses.
- **The budget-unit result mixes unit with horizon.** K stops every harness
  where the most expensive one stopped, so the cheap ones are read at a
  few dollars. The per-pair count is the fairer test, and its 10% is no larger
  than the 12% from tripling the dollars. The cost gap itself (20×) is firm.
- **Ties decide some leaders.** Six Opus results on circle packing differ by
  less than the checker's tolerance (p.18), and for every replicated setting
  the leader changes with the run index (p.23).
- **Scores are selection scores.** One evaluation per candidate, best kept, no
  re-measurement on noisy GPU tasks, nanoGPT scored on the shard that steers
  the search. A harness with 700 candidates collects more luck than one with
  40. The authors say small GPU gaps need care (p.24).
- **Against the digest entry (item 2).** Its numbers are right. "Head-to-head
  evidence" is right for who runs the loop, weaker for the budget unit.

## Trust signals

- **Credibility:** 3. Duke, Minnesota, Caltech and Red Hat; unreviewed; code
  promised, not released. For: shared evaluators and cost ledger, every
  per-run score printed (which is what allowed the checks above), means beside
  best-of-three, no harness of the authors' own in the race. Against: three
  runs at most, one vendor, adapted versions of several harnesses.

## Follow-up

- **Relevance:** 5. It is the first evidence in the hub with a Claude model on
  whether a session or fixed code should run a research loop, which
  [[concepts/harness-prescription]] lists as untested, and the task set
  includes autoresearch's own.
- **For this box (our inference).**
  - Supports a session-run `/iterate` on Opus. The cron fallback to Sonnet is
    the case where that hurt. Sonnet 4.5 and Opus 4.6 are old, so the crossover
    may have moved.
  - The plain greedy session beat the four archive systems (OpenEvolve,
    ShinkaEvolve, AdaEvolve, GEPA) on mean score in 18 of 20 comparisons with
    Opus and 6 of 20 with Sonnet (our count).
  - Before claiming one configuration beats another, compute the flip rate
    between seeds of the same configuration.
- **Compare:**
  - [[literature/papers/tran2026economics]]: same finding on the cost unit
    with five seeds; it finds archive systems no better than greedy at equal
    tokens and calls circle packing saturated.
  - [[literature/papers/brilliantov2026how]]: a self-directed session beats
    outer-loop policies with strong models and loses with the weakest. Same
    shape, different tasks.
  - [[literature/papers/zou2026fmlbench]]: source of FML, AIDE and AI
    Scientist v2 as run here.
  - [[literature/papers/jalaian2026measure]]: autoresearch's re-run floor on
    an H100 is 0.0001–0.0003 bpb on a quiet node. So most nanoGPT gaps here
    are not timing noise, but CLI over GEPA with Opus (0.0003) could be.
    Search noise needs more seeds.
- **What would change this note:** more seeds, a current model pair, FML and
  CLI sharing one editor, or runs stopped by candidate count.
- **Candidates** (cited, not in the graph): Gupta et al. 2026 (no universally
  superior harness, arXiv 2607.18235); Gideoni et al. 2026 (simple baselines
  against code evolution, arXiv 2602.16805); Gao et al. 2026 (AutoScientists,
  arXiv 2605.28655).
