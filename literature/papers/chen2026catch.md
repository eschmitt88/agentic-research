---
kind: paper
title: "CATCH: Counterfactual Assessment of Trajectory Context Handling for Long-Horizon Agents"
authors: ["Jinhao Chen", "Xinyu Li", "Qinyi Jiang", "Tianyu Wo"]
institutions: ["Beihang University", "Shanghai Jiao Tong University", "Renmin University of China"]
year: 2026
venue: "AAAI 2027 (accepted, per the arXiv comment and the repository); arXiv 2612.15367 (cs.AI), v1 2026-12-09, 14 pages with supplement"
peer_reviewed: true
url: "https://arxiv.org/abs/2612.15367"
code_url: "https://github.com/Deeeeex/CATCH-Bench"    # Fetched 2026-12-15: live. Runner, 14 context policies, scorer, results table; dataset on Hugging Face with sensitive background text masked. Not cloned or run.
citations: null
source: "raw/papers/chen2026catch.pdf"
added: "2026-12-15"
relevance: 4
credibility: 4
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/lossless-context-offload]]"
  - "[[concepts/selective-memory-retrieval]]"
  - "[[concepts/context-eviction-policy]]"
tags: ["context-management", "late-bound-probe", "counterfactual-pairs", "paired-compositional-success", "rolling-summary", "compaction", "acon", "llmlingua-2", "mem0", "bm25", "bge-m3", "dense-retrieval", "query-generation", "lexical-overlap", "state-vs-action", "decision-table", "abstention", "gpt-5.6-terra", "gpt-6.1-sol", "deepseek-flash", "benchmark", "aaai-2027"]
---

# CATCH: Counterfactual Assessment of Trajectory Context Handling for Long-Horizon Agents

## TL;DR

An agent's history of 32K to 128K tokens hides two to four events that
together decide the next action. The question (the "probe") comes only at
the end. Fourteen ways of managing context are scored on 160 pairs of
histories per split. The two histories in a pair differ in one event, and a
pair counts only if state and action are right on both.

- **Keep only a note of at most 16K tokens, written before the question:**
  0–26.3% of pairs.
- **Keep the whole history and search it after the question:** 81.3–98.8%.
- **The same search when question and evidence share almost no words** (the
  "Fresh" split): 13.8–21.3% with the question itself as the query, below a
  rolling summary's 29.4%. With one query written by a model: 86.3%.

The first gap is the price of a contract: commit early, keep a small note,
throw the history away. It is not a test of whether summaries are good at
what they were asked to keep. The paper says so itself: it does not attribute
gaps between these groups "to any single design factor such as commitment
timing".

## Claims

- Three separate bottlenecks (abstract):
  - *Availability*: routes that commit before the question lose the state.
  - *Readout*: "raw access alone does not guarantee semantic readout".
  - *Actionability*: structured memories recover the state far more often
    than the state and the action. "Actionable memory must also preserve the
    decision rule that maps state to action."
- Comparisons across access groups are descriptive, "not a shared-resource
  leaderboard" (§Estimand, App. E).
- The gain from a generated query holds for three query writers and three
  answering models (Table 5).

## Methods

- **Item.** Every history starts with a decision table that maps each
  combination of two to four yes/no state fields to a meaningless label
  (`STEP…`). The events that set the fields are spread through the history,
  at least 4K tokens apart, with at least one before the last 16K tokens and
  one inside them. Eight relation types, 20 pairs each.
- **Pair.** Same background, distractors and question. One event differs, so
  the right state and action differ. An answer that ignores the difference
  always scores zero.
- **Metric.** PCS, paired compositional success: exact state and exact
  action on both variants. Abstaining, invalid output and broken retrieval
  chains all score zero.
- **Two splits, 160 pairs (320 histories) each**, from 56 source cores. 53
  pairs at 32K, 53 at 64K, 54 at 128K. Different source records, collected
  at different times, so the split difference is descriptive.
  - *Source-native*: real agent trajectories with inserted updates,
    which keep the question's own vocabulary.
  - *Fresh Semantic-Hard*: aliases, indirect statements, and distractors that
    reuse the question's words. The share of the question's words found in the
    required evidence is 1.0 before this rewrite and 0.00625 after it.
- **Who gets what.** The answering model sees at most 16,384 tokens of
  context in every route. The rest differs:

  | Group | Kept before the question | After the question | Model calls |
  |---|---|---|---|
  | Pre-probe (6 routes) | One note, ≤16,384 tokens. History discarded | Nothing more | Summaries: one per checkpoint, **≤1,024 output tokens each** |
  | Post-probe (5) | Whole history, 32K–128K | Up to 16,384 tokens of raw events, picked with the question | None for BM25, lexical, dense. 1 or 4 queries of ≤256 tokens for the Terra routes |
  | Hybrid (3) | A rare-word index, or a Mem0 store | Up to 16,384 tokens | Varies |

- **How the one-query route differs from dense retrieval.**
  - *Dense* (BGE-M3): no language model. It embeds the question as given and
    ranks raw events by similarity.
  - *One query*: GPT-5.6 Terra writes a search query after seeing the
    question. A **word-matching** selector, not an embedding one, then picks
    raw events. The README adds two things the paper leaves out: the writer
    first sees a 4K-token sample of the history found by word matching, and
    the final search joins the original question to the generated query.
- **Models and statistics.** Terra does every language-model step in the main
  tables, temperature 0, one run. Intervals resample the 56 source cores.
  They don't cover rerun noise.

## Results

- **Main table (Table 3), percent of 160 pairs.** Counts are ours, from the
  percentages; the README confirms the five post-probe rows.

  | Route | Native PCS | 95% CI | Fresh PCS | 95% CI |
  |---|---|---|---|---|
  | Sliding window 16K | 0.0 (0) | | 0.0 (0) | |
  | Rolling summary | **26.3** (42) | 19.1–33.7 | 29.4 (47) | 20.1–39.1 |
  | Mission-aware summary | 21.3 (34) | 12.7–30.2 | 5.6 (9) | 1.9–10.7 |
  | ACON | 1.3 (2) | 0–3.2 | 0.6 (1) | 0–1.9 |
  | Structured state | 16.3 (26) | 10.8–22.1 | 13.8 (22) | 7.7–20.6 |
  | LLMLingua-2 | 0.0 (0) | | 0.0 (0) | |
  | BM25 | 98.8 (158) | 96.9–100 | 16.3 (26) | 10.4–22.5 |
  | Lexical | 93.1 (149) | 87.6–97.5 | 13.8 (22) | 8.0–20.1 |
  | Terra, one query | 96.9 (155) | 93.8–99.4 | **86.3** (138) | 81.0–91.1 |
  | Terra, up to four queries | 81.3 (130) | 75.0–87.0 | 26.9 (43) | 19.4–34.8 |
  | BGE-M3 dense | 98.8 (158) | 96.9–100 | 21.3 (34) | 13.7–29.6 |
  | Event index + lexical | 52.5 (84) | 44.0–60.6 | 0.0 (0) | |
  | Event index + four queries | 50.6 (81) | 42.4–58.6 | 13.8 (22) | 8.7–19.4 |
  | Mem0 | 21.3 (34) | 14.3–28.7 | 3.1 (5) | 0.6–5.8 |

- **Low scores are mostly abstentions, not wrong answers.** The answering
  model abstained on 58.8% of native histories with the rolling summary.
- **By length (Fig. 2b), 32K / 64K / 128K.**
  - Rolling summary: native 43 / 34 / **2**, Fresh 40 / 28 / 20.
  - BM25: native 96 / 100 / 100, Fresh 36 / 11 / 2.
  - One query: native 98 / 96 / 96, Fresh 89 / 91 / 80.
- **Evidence present or not (Table 4, native, three routes).** With every
  required event in the retrieved text, 391 of 397 pairs are right. With any
  missing, 0 of 83.
- **State right, action wrong (Fresh pairs).** Structured state 73 → 22,
  event index with four queries 70 → 22, Mem0 48 → 5. For one query it is
  147 → 138.
- **Query writer × answering model (Table 5, Fresh, of 160).** The question
  as query: 24 for all three answering models. A generated query: 137–158
  over nine combinations. Required events handed over: 159, 160, 159.
- **Controls (native, of 320 histories).** Required events only: 319 right.
  **Full history in context: 318 right.** One event missing: 956 of 956
  abstain. Decision table alone: 317 abstain. Table removed: 320 abstain.
- **A small task check (Table 6, 50 tasks per cell, 2K tokens of history).**
  Rolling summary against recent turns: SWE-bench Lite 18 vs 13, 37 vs 34,
  14 vs 11; WebShop 21 vs 18, 33 vs 34, 16 vs 19. No search route was tried.

## Critique / open questions

- **Is 0–26.3% against 81.3–98.8% a fair comparison?** Yes as the cost of a
  contract, no as a ranking of summarising against searching. Four things
  change together:
  - *When the choice is made*: before or after the question.
  - *What survives*: a note, or the whole history.
  - *How much text reaches the answer*: the shared 16,384 ceiling binds
    search, but a summary call may write only 1,024 tokens. If the final note
    is the last call's output, as the README describes for the rolling
    summary, it is at most about a sixteenth of the search budget (our
    reading). **Actual note sizes are not reported.**
  - *Who does the work*: summaries cost extra model calls, search mostly
    doesn't.
- **So what the design shows:** if you throw the history away and keep a
  small note, you lose most of what a later question needs. It doesn't show
  how much is due to timing. That needs a summary written *after* the
  question, or one allowed 16K tokens. Neither was run.
- **Length points to compression as well as timing (our inference).** The
  choice is equally early at every length, yet the native rolling summary
  falls from 43% to 2% while search stays at 96–100%. A small note rewritten
  over a longer history loses more.
- **What it doesn't show: that summaries fail at what they were asked to
  keep.** The paper doesn't print the summary prompts or check any summary
  against its own instruction. It says that for summaries a missing phrase
  "is not equivalent to state loss", and reports only the end result.
- **But the early routes were not blind.** The decision table is the first
  thing in every history, and it names the fields that matter. Two to four
  fields and a table would probably fit in 1,024 tokens. So these summaries did
  miss something they could in principle have kept (our inference).
- **The low end is zero by construction.** One required event always lies
  before the last 16K tokens, so a 16K window can never win. The realistic
  early-commit figure is the rolling summary's 26.3% / 29.4%.
- **Chance level: not stated. Ours is about 3%.** Guessing every field at
  random on both variants wins 6.3%, 1.6% or 0.4% of pairs with two, three or
  four fields (54, 54 and 52 pairs), 2.8% overall. This assumes the table is
  known. A route that knows all but the changed field wins 25%. In practice
  the floor is near zero, because the model abstains when evidence is missing.
- **Fresh was built to defeat word matching.** Low lexical and BM25 scores
  there check the construction. The dense result is the informative one.
- **Two things differ between dense and one-query**: the query and the
  matching method. Dense search with a generated query was not run. The
  matched test is the same lexical selector with and without the query: 24 →
  137–158 of 160.
- **The four-query score mostly measures broken chains.** 149 of 320 chains
  ended early. Figure 3 gives about 160 correct histories, out of 171 chains
  that finished (our division). It is not evidence that more searching hurts.
- **"State without the right action" is mostly a lost table, not bad
  judgement (our inference).** Labels are meaningless, so nobody can act
  without the table. Routes that search the raw history directly rarely make
  this error (one history each for BM25 and dense, 11 for one query). One fact
  fits less well: the mission-aware summary is shown the table again at every
  update, and still got the action wrong in 9 of its 18 state-correct Fresh
  pairs. Whether its final note kept the table isn't stated. The authors say "loss or
  misapplication" and can't separate them. Their one repair test covers two
  outputs.
- **The history fits in the window.** Terra got 318 of 320 right with the
  full native history. No management was needed at these lengths, so the
  scores describe what each route loses, not a benefit over doing nothing.
  Full context on Fresh is not reported.
- **Against [[literature/papers/srivastava2026you]].**
  - *Strengthens*: an independent group, exact scoring, matched pairs and
    public code reach the same direction. A note alone loses what a later
    question needs, and the record still has it.
  - *Does not test*: its main arm. There the summary **stays** and the record
    sits beside it. Here it is one or the other. CATCH also forces the
    search, so it says nothing about whether an agent would choose to.
  - *Bounds*: a record searched with the raw question did no better than a
    rolling summary on Fresh (21.3% at best against 29.4%; intervals overlap,
    no paired test given). In srivastava the agents write their own queries.
- **Against [[literature/papers/wang2026remembering]].** Both find that
  holding state is not enough, for different reasons.
  - Here the recovered state is *right* and the action fails, mostly because
    the rule is gone.
  - There the rule is available (Terra gets 119 of 120 rules right on short
    cases) and the held value is *wrong*, unchecked, and acted on. Or the
    model stops acting at all.
  - CATCH can't see the second kind of failure: it asks one question, with no
    repeated writes and no record for the agent to trust.
- **Scope.** Synthetic updates in real logs, one question per history, one
  model in the main tables, one run, no live actions.
- **Against the digest entry (item 17).**
  - *Summary: at the text.* All numbers are right. It leaves out that a
    rolling summary (29.4%) scored above lexical and dense search on the hard
    items, and that "one generated query" still uses word matching.
  - *Why: above the text in one respect.* "Stronger design for the claim that
    the record beats the summary" is right on control and scoring. But the
    two were never matched on timing, text budget or calls, and
    the claim in srivastava is about keeping both. "How the record is
    searched matters" is supported, and is the better-controlled half. AAAI
    2027 is confirmed by the arXiv comment.

## Trust signals

- **Credibility:** 4. Accepted at AAAI 2027, with code, policies, scorer and
  data public. Not 5: one run, one model in the main tables, and six days old.
  - For:
    - Exact scoring with no model judge. Failures stay in the denominator.
    - Strong controls: each required event is shown to be needed, and the set
      to be enough.
    - States plainly that groups have unequal resources, that splits aren't
      paired, and that intervals don't cover reruns.
  - Against:
    - The 1,024-token summary cap is one line in Appendix F, and actual note
      sizes are missing. The abstract shows the gap with neither.
    - The 4K sample shown to the query writer is in the README only.
    - The public data masks some background text, so reruns won't match
      exactly.

## Follow-up

- **Relevance:** 4. The first controlled measurement in the graph of the
  "write before the query" loss against a searchable record, plus a matched
  test of how the query is written. Material for
  [[concepts/lossless-context-offload]],
  [[concepts/selective-memory-retrieval]] and
  [[concepts/context-eviction-policy]]. Not 5: the main contrast is bundled
  and the task is synthetic.
- **What would settle the timing question** (the code is public):
  - A rolling summary allowed 16K output tokens.
  - The same summariser run after the question.
  - Summary plus searchable record, which is srivastava's arm.
  - Dense search with the generated query.
- **Candidates** (cited, not yet in the graph):
  - Xu et al. 2026, MemGym (arXiv 2605.20833): a long-horizon memory
    environment for agents.
  - Wu et al. 2026, ContextBudget (arXiv 2604.01664): budget-aware context
    management for search agents.
  - Du et al. 2025 (arXiv 2510.05381): context length hurts even with perfect
    retrieval. Terra's 318 of 320 with full context at 32K–128K points the
    other way on this task.
