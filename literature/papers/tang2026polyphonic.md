---
kind: paper
title: "Polyphonic Agents: Scaling Multi-Agent Automated Discovery with Directive Divergence and Selective Convergence"
authors: ["Yihong Tang", "Guilong Li", "Chunwei Yang", "Fengjie Liang", "Junlin He", "Ao Qu", "Weipeng Deng", "Dingyi Zhuang", "Zihan Wang", "Chuanyang Jin", "Haolun Wu", "Tong Nie", "Sicong Jiang", "Yu Tang", "Bang Liu", "Lijun Sun", "Issam H. Laradji", "Spandana Gella"]
institutions: ["McGill University", "Mila - Quebec AI Institute", "ServiceNow AI Research", "The Hong Kong Polytechnic University", "City University of Hong Kong", "MIT", "The University of Hong Kong", "Johns Hopkins University", "Stanford University", "Université de Montréal", "University of British Columbia"]
year: 2026
venue: "arXiv 2612.30761 (cs.AI), v1 2026-12-18, preprint, 23 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.30761"
code_url: "https://github.com/ServiceNow/Polyphonic-Agents"    # named on the title page; not opened for this note
citations: null
source: "raw/papers/tang2026polyphonic.pdf"
added: "2026-12-21"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/evolutionary-expansion]]"
  - "[[concepts/evolutionary-search-grain]]"
  - "[[concepts/budget-as-ceiling]]"
  - "[[concepts/shared-substrate-contagion]]"
  - "[[concepts/harness-prescription]]"
tags: ["multi-agent-search", "island-migration", "assigned-directions", "program-search", "compute-matching", "token-budget", "fork-and-flush", "coral", "swarmresearch", "evox", "frontiercs", "frontieror", "kernel-take-home", "polyomino-packing", "width-vs-depth", "two-seeds", "own-system-evaluated", "gpt-6-luna", "gpt-6.1-sol", "claude-sonnet-5.5"]
---

# Polyphonic Agents: Scaling Multi-Agent Automated Discovery with Directive Divergence and Selective Convergence

## TL;DR

Nine parallel search tracks each get a different written strategy, work in
separate workspaces, and swap best programs on a fixed schedule. An LLM
decides whether each track ignores, combines or adopts what arrives. At equal
total tokens this had the best mean on 7 of 8 program-search tasks and on a
kernel-optimisation task with two models. The headline gains of 1.9–17.6% are
over three published systems. **Against the best of all other arms, including
the authors' own single agent, the median gain is 2.4%** (our arithmetic from
Table 1), with "at least two runs" per cell and large spreads.

The useful finding is about exchange. Swapping programs between tracks gained
10.7% on average when tracks had assigned directions and 1.4% when they did
not. The second useful finding is negative: adding agents to CORAL or using
Fork-and-Flush did not reliably beat one agent at the same tokens.

## Claims

- Existing multi-agent methods "do not consistently outperform their
  single-agent counterparts" (§3.2).
- Simple single-agent designs that get more evaluations "match or outperform
  complex search designs on most tasks" at a fixed token budget (§3.1).
- Sharing without directions converges early, and keeping only the top branch
  discards useful partial work (§3.2).
- "Distinct directions are needed for migration to yield large gains" (§5.2).
- A small-budget run can show whether a task benefits from more tracks, and
  too many tracks costs less than too few (§5.5).

## Methods

- **Agent Stave.** A harness that wraps each method's released code, counts
  every agent's tokens against one budget, and can fork a run from its log. On
  two tasks, wrapped CORAL, SwarmResearch and EvoX scored within 3.3% of their
  native runs (Table 3).
- **Monophonic Agent.** The authors' single agent and the worker inside every
  track. Each round is a fresh model call that sees the task, one parent with
  feedback, and short summaries of earlier candidates. The parent comes from
  the top scorers. It spends about 0.2M tokens per candidate against CORAL's
  2M (App. A.3).
- **Polyphonic Agents.** Nine tracks in three groups. Directions are written
  once, before any score exists, and never change. Tracks swap within a group
  every tenth of the budget and across groups at a quarter, half and three
  quarters.
- **Budget matching.** Same model, same shared token total and same 24-hour
  cap for every arm; orchestrator tokens are counted. 200M tokens on the eight
  tasks (gpt-6-luna); 500M (luna) and 1B (gpt-6.1-sol) on the kernel task.
- **Tasks.** Four FrontierCS problems, four FrontierOR problems, and
  Anthropic's kernel take-home. All are CPU programs with automatic scorers.
  No ML training and no held-out split is described for them.
- **Seeds.** "At least two runs" per cell, mean ± standard deviation. The
  count per cell is not given. No tests or intervals.

## Results

- **Equal-token scores (Table 1).** The last column is our arithmetic.

  | Task | Polyphonic | Monophonic (1 agent) | Fork-and-Flush | vs best published | vs best other arm |
  |---|---|---|---|---|---|
  | cs0 | 0.860 ± 0.008 | 0.837 ± 0.004 | 0.853 ± 0.000 | +4.0% | +0.8% |
  | cs45 | 0.462 ± 0.001 | **0.464 ± 0.001** | 0.455 ± 0.003 | +1.9% | −0.4% |
  | cs46 | 0.098 ± 0.001 | 0.095 ± 0.002 | 0.082 ± 0.002 | +15.0% | +3.2% |
  | cs167 | 0.567 ± 0.003 | 0.536 ± 0.046 | 0.558 ± 0.022 | +5.8% | +1.6% |
  | martin | 0.883 ± 0.125 | 0.744 ± 0.221 | 0.831 ± 0.267 | +17.6% | +6.3% |
  | wang | 0.920 ± 0.004 | 0.881 ± 0.071 | 0.914 ± 0.006 | +2.6% | +0.7% |
  | wu | 1.130 ± 0.032 | 0.957 ± 0.200 | 1.080 ± 0.002 | +16.1% | +4.6% |
  | roberti | 1.367 ± 0.012 | 1.269 ± 0.162 | 1.274 ± 0.138 | +8.3% | +7.3% |

  "Published" is EvoX, CORAL and SwarmResearch. Over the single agent the mean
  gain is 7.5% and the median 5.1% (ours).
- **Kernel task (Table 2; cycles, lower is better).** With gpt-6.1-sol at 1B
  tokens: 906.0 ± 2.8, against Fork-and-Flush 954.0 ± 2.8, the single agent
  963.5 ± 29.0 and CORAL 966.0 ± 2.8. With luna at 500M: 1,264 ± 110 against
  1,367 ± 37 and 1,416 ± 86.
- **Single agent against published systems.** It matches or beats the best of
  them on six of nine tasks and is within 2% on the rest (§3.1).
- **Adding agents (§3.2, Table 1).** Three CORAL agents against one: −39% to
  +31%, better on 3 of 8 tasks (our count). Fork-and-Flush against the single
  agent: −14% to +13%, better on 6 of 8 but worse on cs46 and cs45.
- **Directions and exchange (Fig. 5b).** Gain from migration, per task: with
  directions −0.5% to +32.8% (mean 10.7%, median 7.1%); without, −5.2% to
  +6.5% (mean 1.4%). Our median.
- **Against plain parallel runs (§5.2).** Independent single agents, same
  number of tracks, score 6.1% lower on average. No per-task values.
- **Who decides what to import (Fig. 5c, App. F).** Taking every migrant by
  score loses 2.6–24.1% (mean 10.9%, ours). A fixed rule that *combines* the
  top migrant when it scores higher loses only 3.0%, with cs46 (6.3%) and wu
  (11.5%) the named drops.
- **What orchestrators do (§5.4).** Over 761 migrants: combine 58%, ignore
  38%, adopt 4%, for 2.1% of the budget. A round combining a first-time
  migrant sets a new best 25% of the time, against 21% for an ordinary round.
- **Diversity (§5.3).** 3.2 distinct approaches per four-track run with
  directions, 2.2 without, on five tasks. No change on cs45 and cs167. After
  migration starts, all four tracks build on one program within a median of 13
  rounds.
- **Width against depth (Fig. 7a, b).** At equal evaluations, four tracks × 25
  rounds against one × 100: 0.657 vs 0.467 on martin, 0.442 vs 0.449 on cs45.
- **Width alone, no migration (Fig. 7c, read from the plot).** At the end,
  four tracks lead one by about 30% on wang and 9–10% on martin and cs46, are
  within 3% on three tasks, and trail on wu and roberti.

## Critique / open questions

- **The headline comparison leaves out the strongest rivals.** "vs. best
  existing" skips Fork-and-Flush, itself a published method, because the
  authors class it as a control. It also skips their own single agent. Both
  often beat the three named systems.
- **Two runs cannot carry these gaps.** The lead over Fork-and-Flush exceeds
  the sum of the two standard deviations on 3 of 8 tasks (cs45, cs46, wu). The
  lead over the single agent does so only on cs0. The gpt-6.1-sol kernel
  result does clear both. Our rough check, not a test.
- **What the directions ablation isolates.** Fig. 5b compares *gains from
  migration*, not final scores. Combining the paper's averages (6.1%, 10.7%,
  1.4%) suggests that directions **without** exchange score about 4% below
  undirected independent tracks, and that directions add about 5% to the final
  score once exchange is on. So part of the 10.7% recovers a lower starting
  point. This is our estimate from averages of ratios. The four final scores
  are not tabulated, and they should be.
- **What the convergence ablation isolates.** The score rule removes two
  things: the combine step and the LLM's judgment. The follow-up variant
  separates them. Most of the loss comes from dropping the combine step. The
  LLM's judgment is worth about 3%, on two runs per task (four on martin).
- **The gains do not repeat across the paper's own settings.** Migration with
  directions gives wu +32.8%, roberti +18.2% and martin +9.2% with nine tracks
  (Fig. 5b), but +2.2%, −1.0% and +51.0% with four tracks starting at round 25
  (Fig. 14). The settings differ, but noise is the simpler reading.
- **A mismatch on martin.** §5.4 cites Fig. 5b for "0.648 to 0.672" without
  directions, which is +3.7%. Fig. 5b shows −1.0%. The +51.0% "across runs"
  equals the ratio in the single run of Fig. 6 (0.89 / 0.59), and cs46's
  +12.5% matches its one case-study run (0.0900 / 0.0801). The mechanism
  figures may rest on about one run per task.
- **Token-matched is not the same as budget-used.** On the kernel task EvoX
  hit the 24-hour cap after about 10–12M tokens (App. D.2), roughly 1% of the
  1B budget with sol and 2% of 500M with luna. Its row is not a matched
  comparison. Whether any other arm hit the cap is not reported. A
  time cap favours nine parallel tracks over one serial agent.
- **Fork-and-Flush loses half its mechanism here.** Its flush clears the chat
  history. The Monophonic worker starts every round with a fresh call, so
  there is little to flush (our inference). This tests forking with
  winner-take-all, not the method in
  [[literature/papers/cai2026forkandflush]].
- **The 99.1% packing score is not a method comparison.** It uses Sonnet 5.5
  with 500M tokens against repository scores for other models, with no single
  agent or rival run at that model and budget. With luna at equal tokens the
  method scored 86.0% against 83.7% for one agent.
- **The "small-budget test" is retrospective.** Early advantage persisted on
  six of eight tasks, counting ties within 3%. No new task was predicted. The
  width rule (up to 16 tracks × 25 rounds) was fitted by resampling on the
  same four tasks it is judged on.
- **Evaluations and score.** The rank correlation of 0.35 is across methods
  and tasks, so it cannot separate "more evaluations help" from "the methods
  with more evaluations are better". The module ablation is one task, cs45,
  where most tracks succeed anyway.
- **Labels by the model family.** Approach counts and "follows its direction"
  were judged by Opus 5.5 with no human check.

## Trust signals

- **Credibility:** 3. ServiceNow, Mila and MIT among others; shared token
  budgets, rivals run from their own code, code link named, and two CORAL
  authors on the paper. Held at 3: unreviewed, own system wins, about two runs
  per cell, no intervals, and internal mismatches in the ablations.

## Follow-up

- **Relevance:** 4. New equal-token evidence on whether a population pays, and
  a direct test of assigned directions crossed with exchange. It does not overturn [[literature/papers/tran2026economics]] or
  [[literature/papers/brilliantov2026how]], which found one incumbent hard to
  beat: the gain here over one agent is about 5% at n ≈ 2.
- **Fits with** [[literature/papers/deng2026autoalphabench]] (assigned
  directions helped 9 of 9 models) and [[literature/papers/ren2026coral]]
  (mechanism-level directions, not ablated).
- **What would change this note:** a table of final scores for directions ×
  migration at five or more seeds; tokens actually used per arm; ML-training
  tasks with noisy scores, where "best migrant" may be a lucky one.
- **For this box (our inference).** If a chain runs parallel branches, give
  each a different written strategy *and* a scheduled exchange. Pass the other
  branch's program as a reference to merge, not as a replacement. One of these
  without the other has little support here.
- **Candidates** (cited, no note in the graph): Virk et al. 2026
  (SwarmResearch, arXiv 2607.02807); Tan et al. 2026 (Scaling discovery
  requires forgetting, arXiv 2610.20563); Park et al. 2026 (test-time
  communication, arXiv 2609.21032).
