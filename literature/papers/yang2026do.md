---
kind: paper
title: "Do LLMs Have Research Taste? An Analysis Using BóLèBench"
authors: ["Minglai Yang", "Rethvick Sriram Yugendra Babu", "Haris Riaz", "Kelvin Luu", "Renxiong Wang", "Kejian Shi", "Corey Hu", "Razvan-Gabriel Dumitru", "Sunjie Hou", "Jingxuan Fan", "Utkarsh Tyagi", "Reza Sanayei", "Mian Zhang", "Tong Zhao", "Daniel Yue Zhang", "Ying Liu"]
institutions: ["Scale AI", "University of Arizona", "Microsoft", "University of Texas at Dallas"]
year: 2026
venue: "arXiv 2612.35887 (cs.AI), v1 2026-12-21, preprint, 33 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.35887"
code_url: null    # says item banks, predictions and scripts are released; no link in the text
citations: null
source: "raw/papers/yang2026do.pdf"
added: "2026-12-28"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/evolutionary-expansion]]"
  - "[[concepts/programmable-evaluator-oracle]]"
  - "[[concepts/hybrid-model-backends]]"
  - "[[concepts/pass-at-k]]"
tags: ["research-taste", "outcome-prediction", "pre-execution-screening", "pairwise-selection", "best-of-k", "selection-replay", "boldness-heuristic", "subset-headline", "llm-judge", "shared-errors", "correlated-errors", "ai4ai-bench", "rsi-exam", "arxiv-tasks", "human-baseline", "single-execution-labels", "self-preference", "position-bias", "claude-opus-5", "claude-fable-5.1", "gpt-5.6-sol", "kimi-k3"]
---

# Do LLMs Have Research Taste? An Analysis Using BóLèBench

## TL;DR

A judge reads two descriptions of attempts at the same ML task, with the
results removed, and says which scored higher. Both were run, so the answer is
known. Sixteen judges, 4,059 pairs. The best, Claude Fable 5.1, is right
**70.3%** of the time on attempts by agents. Asked to name the best of ten, it
is right **36.0%** [25.5, 47.0] against 10% by chance (Table 5, p.19).

**"Pick the bolder" does not cover all pairs.** The 77.9% is on 1,127 of the
1,842 pairs from one source, AI4AI: those where two LLM raters gave clearly
different boldness scores. It says nothing about 333 ties and 382 pairs with
missing ratings. Over all 1,842, guessing on the rest, the rule scores
**67.1%, below four judges** (Opus 5 leads with 70.4%; Table 12, p.32).

**Selection is worth more than pairwise accuracy suggests.** In a replay on
recorded attempts, choosing one of ten by Opus 5's pairwise picks recovers
about three quarters of what a perfect chooser would gain (p.9).

## Claims

- Judges' accuracy on pairs comes mostly from a preference for bolder attempts
  (Takeaway 1).
- The strongest judges depart from that preference on the right pairs, but too
  rarely to beat always following it (abstract, §I.4).
- Overall accuracy hides specific failures, above all when early evidence
  points the wrong way (Takeaway 2).
- Judges from different model families make the same mistakes (§4).
- Accuracy on pairs does not by itself give selection value, and larger pools
  need a policy tested against random and perfect choice (Takeaway 4).

## Methods

- **Sources (p.5, p.9).** 1,842 pairs from AI4AI-Bench (10 tasks, 271
  attempts), 1,897 from tasks built on 35 arXiv papers (398 attempts by 15
  models), 221 from RSI-Exam and 99 from paper ablations. The ablation pairs
  failed a leak check and are left out of the headline.
- **What is compared.** Complete attempts by different systems from one
  starting state under matched budgets. Near-ties are dropped: 48% of raw
  AI4AI pairs (p.29).
- **Descriptions** are written after the run and stripped of results. On AI4AI
  they are the agents' own reports. An average 8.9% of the text could only be
  known by running. Removing it changed no judge significantly (Table 8).
- **Boldness (p.28, p.31).** Opus 5 and GPT-5.6 Sol each rate one attempt at a
  time from 1 to 5, without the outcome. A pair counts as different when the
  averages differ by at least 0.5. On clear pairs the consensus of two human
  raters matched the label in 29 of 32.
- **Labels** come from one run per attempt.
- **Selection replay (p.18).** 2,000 draws of k recorded attempts per AI4AI
  task. The judge's pairwise picks decide the winner. Nothing is run live.
- **Intervals** resample tasks, so AI4AI results rest on 10 clusters.

## Results

- **Pairwise accuracy (Table 6, p.20; Table 12, p.32).** Chance is 50%.

  | | All 4,059 | AI4AI, all 1,842 | Boldness differs, 1,127 | Boldness tied, 333 |
  |---|---|---|---|---|
  | Claude Fable 5.1 | 70.8 | 69.5 | 70.9 | 62.0 |
  | Claude Opus 5 | 69.5 | 70.4 | 71.3 | 63.1 |
  | Kimi K3 | 69.2 | 68.3 | 71.7 | 63.5 |
  | Claude Sonnet 5 | 66.5 | 67.8 | 71.9 | 60.7 |
  | GPT-5.6 Sol | 66.6 | 62.0 | 63.7 | 60.1 |
  | Kimi K2.6 | 57.3 | 55.2 | 58.3 | 50.6 |
  | Pick the bolder | – | 67.1 (guessing if no gap) | 77.9 [66.3, 84.2] | cannot choose |

  No two neighbours on the 16-judge board differ significantly. The first two
  each separate from rank 6 down (p.30).
- **By size of the true gap (Table 10).** Fable 5.1 scores 59.8% on the
  closest third of pairs and 86.7% on the widest.
- **Going against boldness (p.28).** When a judge picks the less bold attempt
  it is right 21–39% of the time. The bolder one loses in 22% of clear pairs.
- **Interim evidence (Table 2).** Notes from the agent's exploration raise
  every judge, GPT-5.6 Sol from 67.3 to 79.7. When those notes favour the
  loser, 14 of 15 judges fall to 23–45% (p.7).
- **Choosing one of k (Table 4, mean sealed score).**

  | Policy | k = 2 | k = 5 | k = 10 | k = 20 |
  |---|---|---|---|---|
  | Perfect | 0.224 | 0.280 | 0.311 | 0.334 |
  | Opus 5 | 0.213 | 0.258 | 0.279 | 0.289 |
  | GPT-5.6 Terra | 0.200 | 0.222 | 0.228 | 0.201 |
  | Kimi K2.6 | 0.187 | 0.186 | 0.171 | 0.149 |
  | Random | 0.179 | 0.179 | 0.180 | 0.181 |

  Most mid-ranked judges peak near ten candidates and then get worse.
- **Best of ten in one prompt (Table 5).** 603 pools over 36 tasks. The top
  judge recovers 53% of the possible gain. Picking the longest description is
  right 21.3% of the time.
- **Idea only (Table 3).** With constants and names masked, accuracy on arXiv
  tasks goes from 64.9 to 64.4 across ten judges.
- **Asking for reasons** changes accuracy by −0.9 points on average (p.16).
- **Shared errors (p.7, p.29).** Eight judges all miss 4.5% of pairs, about 40
  times what is expected if errors are independent within task and gap size.
- **Kinds of change (Fig. 8, p.21).** Update-rule changes beat the expert
  baseline in 32 of 32 attempts, hyperparameter changes in 35%.
- **People (p.26).** Ten researchers averaged 63.6% on 20 pairs each, 45–85%.

## Critique / open questions

- **The abstract's boldness claim is accurate but easy to over-read.** It says
  "with a clear boldness gap" and leaves out that this is 61% of one source,
  that the rule cannot choose on the rest, and that four judges beat it over
  the whole source.
- **"Outperforms every judge" is a ranking of point estimates.** Opus 5 trails
  by 6.7 points [−14.6, +1.7], and only six of the nine original judges are
  significantly below the rule (p.31).
- **The rule is not free of LLM judgment.** Its scores come from two of the
  sixteen judges. A fair reading: rating each attempt alone for boldness beat
  asking the same models to compare two.
- **It may not travel.** AI4AI asks for new training algorithms, so timid
  changes lose there by design of the task. The other three sources have no
  boldness ratings (p.12). The paper does not say whether the rule was chosen
  before the results were seen.
- **"Judges add little beyond boldness" holds on average.** On ties the best
  still reach 60–64%, and the four strongest depart from the rule more often
  where it fails (Table 9).
- **The low scores on pairs where the bolder one lost are partly by
  construction,** as the authors say (p.23).
- **Shared bias is not shown.** The authors' own difficulty model reproduces
  the count of shared misses (97 predicted, 90 seen). They say the two
  explanations cannot be told apart. The abstract does not mention the
  40-fold figure, but the introduction and conclusion do.
- **This is a choice among finished attempts by several agents,** not among
  one agent's next ideas. Executor skill is part of what is predicted. All
  sixteen judges under-pick Opus 5's attempts and over-pick Sonnet 5's.
- **No costs, and no judge in a live loop.**
- **Beside [[literature/papers/pandit2026premortem]].**
  - *Agree:* text read before the result carries a real but modest signal.
    Its best judge picks the better of two sibling ideas 73.6% of the time,
    close to the 70.3% here.
  - *Agree:* a crude rule beats the judges on a chosen set and fails outside
    it. There, "pick the later-planned" scores 72.2% on unrelated pairs and
    52.8% on siblings.
  - *Differ:* PreMortem charges for judging. Ranking ideas was a tie with
    random choice, and ranking full plans cost more than twice as much per
    gain. Here selection looks valuable because the candidates already exist.
  - *Differ:* its proposers are one agent family making small code changes,
    with 7–18 minute measurements. These are whole attempts, where a wasted
    run costs more. Neither paper tests that case with costs.
- **Beside [[literature/papers/kanke2026rtaste]].** An agent's ranking of its
  own five ideas was near the order written, its first choice being the most
  valued 38% of the time against 20%. Judging others' attempts looks easier.

## Trust signals

- **Credibility:** 3 — Scale AI with three partners, executed ground truth,
  sound controls and unusually frank appendices. Held at 3: unreviewed, no
  release link in the text, one run per label, and the main analysis rests on
  ten tasks.

## Follow-up

- **Relevance:** 4 — the largest set here on choosing research attempts before
  seeing results, for [[concepts/evolutionary-expansion]].
- **For this box (our inference).**
  - Use a strong judge to cut a pool, not to name the winner. With a mid-tier
    judge, keep the pool under about ten.
  - Compare any judge with a cheap rule first: rate each idea alone, or
    prefer algorithm changes over parameter tweaks.
  - Interim evidence helps more than a longer description, but it misleads
    judges badly when it is wrong.
  - Don't count agreement across model families as independent support.
- **What would change this note:** boldness ratings on the arXiv tasks, or a
  judge choosing in a live run with compute counted.
- **Candidates** (cited, not in the graph): Foster et al. 2026 (AI Research
  Preference Models, arXiv 2608.13940); Zheng et al. 2026 (Can We Predict
  Before Executing ML Agents, arXiv 2601.05930); Tian et al. 2026 (ForeSci,
  arXiv 2606.00644); Baig et al. 2026 (TASTE, Anthropic Alignment Science).
