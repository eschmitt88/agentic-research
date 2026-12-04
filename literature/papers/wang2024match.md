---
kind: paper
title: "Match, Compare, or Select? An Investigation of Large Language Models for Entity Matching"
authors: ["Tianshu Wang", "Xiaoyang Chen", "Hongyu Lin", "Xuanang Chen", "Xianpei Han", "Hao Wang", "Zhenyu Zeng", "Le Sun"]
institutions: ["Institute of Software, Chinese Academy of Sciences", "Hangzhou Institute for Advanced Study, University of Chinese Academy of Sciences", "University of Chinese Academy of Sciences", "Alibaba Cloud Intelligence Group"]
year: 2024
venue: "COLING 2025 (per the arXiv comment field, \"Accepted at COLING 2025\"; the v3 PDF itself does not name the venue); arXiv 2405.16884v3 (cs.CL), 2024-12-12"
peer_reviewed: true
url: "https://arxiv.org/abs/2405.16884"
code_url: "https://github.com/tshu-w/ComEM"    # footnote 2 of the PDF; repository not checked
citations: null
source: "raw/papers/wang2024match.pdf"
added: "2026-12-04"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/write-time-structure-commitment]]"
  - "[[concepts/verified-memory-writes]]"
  - "[[concepts/hybrid-model-backends]]"
tags: ["entity-resolution", "entity-matching", "record-linkage", "listwise-selection", "pairwise-matching", "global-consistency", "one-to-one-assumption", "none-of-the-above", "position-bias", "compound-pipeline", "filter-then-select", "cost-per-decision", "blocking", "gpt-4o-mini", "gpt-3.5-turbo", "flan-t5"]
---

# Match, Compare, or Select? An Investigation of Large Language Models for Entity Matching

## TL;DR

Entity matching (EM) is the step of entity resolution that decides which
blocked candidates are the same real-world entity as an anchor record.
Prior LLM methods ask a yes/no question per pair. The paper compares
three prompt strategies: **matching** (pairwise yes/no), **comparing**
(which of two candidates is closer to the anchor, asked twice with the
order swapped) and **selecting** (pick one of the n candidates, or `[0]`
for none). It then builds **ComEM**: a 3B model (Flan-T5-XL) ranks the
10 blocked candidates with the matching strategy, and a stronger model
selects among the top 4. The setting is clean-clean record linkage under
a one-to-one assumption: an anchor matches at most one candidate.

The results that matter for this graph:

1. **Selecting beats pairwise matching, by a lot, on every model tested.**
   Mean F1 over 8 datasets, GPT-3.5 Turbo: matching 64.02 → selecting
   81.60. GPT-4o Mini: 67.80 → 82.26 (Table 4). The paper's headline is
   +16.02 F1 on average. Against 6-shot matching, which puts as many
   records in the prompt as selecting does, the gap is +7.97 (Finding 1).
   On all 8 open models, selecting's mean beats matching's, by +6.54
   (Flan-T5-XXL) to +28.58 (Llama-3.1-8B) (Table 6, our arithmetic).
2. **Selecting is not always the best strategy.** On GPT-4o Mini,
   comparing (84.36) beats selecting (82.26), at about 7× the cost (1.21
   vs 0.17). On Qwen2-7B, comparing (78.34) beats selecting (74.93)
   (Tables 4, 6). Per dataset the ordering flips often. One example:
   Command-R matching on IMDB-TMDB is 91.45, against 85.26 for selecting.
3. **Selecting is also the cheapest single strategy.** It costs less than
   half of matching: 1.71 vs 4.52 on GPT-3.5, 0.17 vs 0.46 on GPT-4o Mini.
   It sends the anchor and instructions once instead of n times (Table 2,
   Finding 3). 6-shot matching costs 32.75 and 3.21.
4. **Filter-then-select adds about 4 F1 and roughly halves the cost of
   selecting alone.** ComEM reaches 85.61 at 0.92 (GPT-3.5) and 86.42 at
   0.09 (GPT-4o Mini). Selecting alone is 81.60 at 1.71 and 82.26 at 0.17
   (Table 4; the cost ratio of about 0.53 is our arithmetic). Both ComEM
   means are above the supervised baselines trained on 5,000 labelled
   pairs (HierGAT 83.34, Ditto 80.69).
5. **Position bias is why the filter helps.** Comparing and selecting F1
   fall as the true match moves down the 10-item list. ComEM flattens
   that curve (Fig. 3, Finding 4; plot only, no tabulated values).

## Claims

- LLM entity matching should use the other candidates as context
  ("record interactions"). Independent pairwise classification ignores
  **global consistency**: reflexivity, symmetry, transitivity, and
  mutual exclusivity under clean-clean ER (App. A).
- Selecting is the most cost-effective single strategy. It enforces
  at-most-one-match per anchor by construction, and seeing sibling
  candidates side by side helps the model work out which attributes
  discriminate (§3.4, Table 1 example).
- Selecting has two weaknesses: position bias and long candidate lists.
  Blocking is tuned for recall, so it produces long lists. A cheap local
  ranker should cut the list before a global selector sees it (§3.4,
  §3.5).
- For that ranker, pairwise matching with calibrated label probabilities
  works better than comparing, even though comparing makes O(n²) calls
  (Finding 6, Fig. 5).
- No single LLM dominates every strategy. Task-tuned Flan models are good
  matchers and comparators, and chat models emit many false positives
  when used as matchers (Finding 5).

## Methods

- **Formulation (§3.1).** The input is an anchor r and n = 10 candidates
  from blocking. The output is the matching candidate or none. This
  covers record linkage, and deduplication with canonicalization, under
  the one-to-one assumption.
- **Strategies (§3.2–3.4, Table 2, prompts in Table 5).**
  - Matching: O(n) calls, 2n input records. The similarity score is
    1 ± p(label), which needs logprobs.
  - Comparing: each pair is asked twice with the order swapped, and the
    score counts wins. Top-k bubble sort costs O(kn) calls and
    3k(2n − k − 1) input records. The final decision applies matching to
    the top-1 candidate (§4.1).
  - Selecting: 1 call with n + 1 records, plus a `[0]` "none" option.
- **ComEM (§3.5, §4.1).** Flan-T5-XL (3B) ranks all candidates with
  calibrated matching scores and keeps the top k = 4. The selector is
  GPT-3.5 Turbo (0613), GPT-4o Mini (0718), or each open model in Table 6.
- **Data (§4.1, Table 3).**
  - Eight clean-clean ER datasets from pyJedAI: Abt-Buy, Amazon-Google,
    DBLP-ACM, DBLP-Scholar, IMDB-TMDB, IMDB-TVDB, TMDB-TVDB and
    Walmart-Amazon (products, software, citations, movies).
  - Sparkly blocking keeps the top 10 per anchor. Recall@10 is
    86.57–99.96%.
  - 400 anchors are sampled per dataset, 300 of them with a match, giving
    4,000 pairs. Supervised and self-supervised baselines get 5,000
    further pairs for training.
- **Models.** Ten LLMs, all 2024-or-earlier releases: GPT-3.5 Turbo,
    GPT-4o Mini, Llama-3.1-8B, Qwen2-7B, Mistral-7B, Mixtral-8x7B,
    Command-R-35B, Flan-T5-XXL, Flan-UL2 and Solar-10.7B.
  - Temperature 0, one run per cell.
  - Matching uses 3 positive and 3 negative retrieved examples in its
    6-shot variant.
- **Metric and cost.** F1. Cost is in dollars of API calls. Open-model
  cost is estimated from run time at A40 cloud prices. The paper does
  not say whether the Cost column is a per-dataset mean or a total.
- **Prompts** were "constructed through a manual process of prompt
  engineering ... testing and comparing multiple variations" (App. B).
  The paper does not say which data that tuning used.

## Results

- **Table 4, mean F1 over 8 datasets, with cost.**

  | Method | GPT-3.5 F1 | Cost | GPT-4o Mini F1 | Cost |
  |---|---|---|---|---|
  | Matching (0-shot) | 64.02 | 4.52 | 67.80 | 0.46 |
  | Matching (6-shot) | 69.99 | 32.75 | 77.94 | 3.21 |
  | Comparing | 66.86 | 11.75 | 84.36 | 1.21 |
  | Selecting | 81.60 | 1.71 | 82.26 | 0.17 |
  | ComEM | 85.61 | 0.92 | 86.42 | 0.09 |

  - Baselines: Ditto 80.69, HierGAT 83.34 (supervised), ZeroER 49.67,
    Sudowoodo 70.32.
  - ComEM is below selecting on some datasets. On IMDB-TVDB with
    GPT-4o Mini it scores 78.07, against 83.61 for selecting.
- **Open models (Table 6, mean F1: matching / comparing / selecting /
  ComEM).**
  - Mistral-7B: 45.91 / 54.82 / 73.80 / 75.94
  - Mixtral-8x7B: 62.39 / 61.80 / 79.09 / 83.29
  - Solar-10.7B: 57.04 / 67.67 / 70.60 / 70.29
  - Flan-T5-XXL: 71.18 / 73.60 / 77.72 / 78.51
  - Flan-UL2: 69.19 / 76.37 / 77.43 / 79.18
  - Command-R-35B: 54.52 / 72.20 / 78.39 / 79.03
  - Llama-3.1-8B: 47.75 / 75.90 / 76.33 / 80.17
  - Qwen2-7B: 62.11 / 78.34 / 74.93 / 81.24

  ComEM beats selecting on 7 of 8; the exception is Solar, at −0.31 (our
  count).
- **Ranking (Fig. 5).** Matching has higher recall@1 than all-pair
  comparing at every Flan-T5 size. The gap is small at 3B and 11B and
  large on smaller models.
- **k ablation (Fig. 6, k = 1–5).** GPT-3.5's F1 varies widely with k.
  GPT-4o Mini's is stable. k = 4 is the reported setting.

## Critique / open questions

- **Against the candidates summary: right on direction, overstated as a
  ranking.**
  - "Selecting beats pairwise yes/no matching" holds for all 10 models
    at the mean.
  - It does not hold for every dataset. Some single cells favour
    matching (Command-R and 6-shot GPT-4o Mini on IMDB-TMDB, Flan-T5-XXL
    on DBLP-ACM).
  - Selecting is also not the best strategy outright. Comparing beats
    it on GPT-4o Mini and on Qwen2-7B.
  - The "compound pipeline is cost-effective" claim holds: about +4 F1
    at about half of selecting's cost.
  - One correction on roles. The "medium" filter is a **3B** Flan-T5-XL
    reading calibrated label probabilities. The "strong" selectors are
    2024's cheap API tier (GPT-3.5 Turbo, GPT-4o Mini), not frontier
    models.
- **Weak evaluation, flagged.**
  - There is one run per cell, with no variance, confidence intervals
    or significance tests.
  - Each dataset has 400 anchors. On the 100 without a match, F1 rests
    on the `[0]` option.
  - The paper does not say what data the prompt variants or k = 4 were
    chosen on. With no validation split described, test-set tuning
    cannot be ruled out.
  - All eight datasets are public. The authors concede possible
    pretraining exposure and argue only that results vary across
    strategies (Limitations).
- **Internal arithmetic does not fully reconcile (ours).**
  - Finding 1 splits the +16.02 into comparing +10.7 over matching and
    selecting +5.32 over comparing. Table 4's means give +9.70 and
    +6.32. The total is right, the split is off by one point.
  - App. C says two of the eight open models do best with comparing.
    Table 6's means show one (Qwen2).
- **Global consistency is enforced only locally (our inference).**
  Selecting enforces at most one match per anchor. Nothing stops two
  anchors from selecting the same candidate, and nothing enforces
  transitivity across anchors. App. A lists both properties as
  motivation. The clustering step §3.2 mentions is not implemented. For
  an agent resolving identity at write time, a cross-record
  reconciliation step is still needed.
- **Scope limits.**
  - The setting is clean-clean, two-source linkage with a fixed blocker
    and n = 10. Dirty ER (many duplicates per entity) and streaming or
    incremental writes are not tested. Neither is resolution over
    LLM-extracted rather than curated records.
  - Records are short structured tuples. Matching against a
    free-text-derived entity mention is untested.
  - Chat models often break the output format. Answers are
    post-processed into labels (App. B, C), but parse failures are not
    counted.
- **Dated numbers.** Every model is a 2024-or-earlier release, and the
  costs are 2024 API prices. The *ordering* (selection over pairwise,
  filter-then-select) is the transferable part. The absolute F1 and
  dollar figures should not be carried forward, and position bias may
  have shrunk in later long-context models (the k ablation already
  shows GPT-4o Mini more stable than GPT-3.5).
- **Fit to agent memory writes (our inference).**
  - Mem0's update step ([[literature/papers/chhikara2025mem0]]) already
    has this paper's shape: retrieve the top-s neighbours, then ask an
    LLM to choose among ADD/UPDATE/DELETE/NOOP. That is a listwise
    select with a "none" option, and this paper is evidence for that
    shape over per-pair yes/no checks.
  - [[concepts/verified-memory-writes]] records that deduplication folds
    false candidates into false beliefs that are already held. Better
    identity resolution does not fix that. It decides *which* entry a
    claim attaches to, not whether the claim is true.

## Trust signals

- **Credibility:** 3.
  - For:
    - Peer reviewed (COLING 2025, per the arXiv comment field).
    - ISCAS / UCAS group with an Alibaba Cloud co-author.
    - Code released (github.com/tshu-w/ComEM).
    - Ten LLMs and eight standard benchmarks, all with a fixed blocker.
    - Prompts published (Table 5).
  - Against:
    - Single runs with no variance.
    - 400 anchors per dataset.
    - The tuning data for prompts and k is not stated.
    - Two small internal inconsistencies between the text and the
      tables.
    - Code not checked. Citation count not established.
  - Not 4: the evaluation design is thin for the strength of the
    claims. Not 2: it is peer reviewed, the code is released, and the
    main effect (selecting ≫ matching) is large and consistent across
    10 models.

## Follow-up

- **Relevance:** 4.
  - It is the direct empirical evidence for the identity-resolution
    half of [[concepts/write-time-structure-commitment]]. When a write
    must decide which existing entity a new record is, show the model
    the retrieved candidates together and ask it to choose one or none.
    Do not ask yes/no per pair.
  - Its filter-then-select cascade is a measured instance of
    [[concepts/hybrid-model-backends]]: a cheap model ranks, a stronger
    model decides.
  - Not 5: this is classic record linkage on public benchmarks with 2024
    models, not an agent building its own store. The concept's schema
    half is not addressed at all.
- **Checks a future reader can run cheaply.**
  - Re-run selecting against 6-shot matching on a current model with 3
    seeds and a held-out split for k. Do this on records an LLM
    extracted itself, not curated benchmark tuples.
  - Add a cross-anchor reconciliation pass (reject two anchors claiming
    one candidate), and measure what it adds over per-anchor selection.
- **Candidates** (cited, not yet in the graph):
  - Peeters, Steiner and Bizer 2025, "Entity Matching using Large
    Language Models" (EDBT 2025). This is the pairwise-matching baseline.
  - Chen, Shen and Zhang 2021, "GNEM: A Generic One-to-Set Neural Entity
    Matching Framework" (WWW 2021). The paper names it as the only prior
    collective, graph-based matcher.
  - Paulsen, Govind and Doan 2023, "Sparkly: A Simple yet Surprisingly
    Strong TF/IDF Blocker for Entity Matching" (PVLDB 16(6)).
