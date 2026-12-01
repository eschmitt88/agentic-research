---
kind: paper
title: "Human-Steered Recursive Improvement in a Month-Long Virtual Cell Research Campaign"
authors: ["Zhiyu Wang", "Jinling Yuan", "Bingxin Zhou", "Jin Li"]
institutions: ["Sapient Intelligence", "Shanghai Jiao Tong University"]
year: 2026
venue: "arXiv 2611.37759 (cs.LG), v1 2026-11-27, preprint (10-page main text, 30 pages with appendices A–J)"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.37759"
code_url: "https://github.com/sapientinc/praxist"    # the PRAXIST harness only; no VenusCell code, campaign logs, message corpus or codebook data are released
citations: null
source: "raw/papers/wang2026humansteered.pdf"
added: "2026-12-01"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/programmable-evaluator-oracle]]"
  - "[[concepts/budget-as-ceiling]]"
  - "[[concepts/intent-level-briefing]]"
  - "[[concepts/permission-gate-as-architecture]]"
  - "[[concepts/async-worker-pool]]"
  - "[[concepts/evolutionary-search-grain]]"
  - "[[concepts/llm-wiki-pattern]]"
  - "[[concepts/hierarchical-delegation]]"
tags: ["autoresearch", "praxist", "virtual-cell-challenge", "rationed-grader", "local-proxy", "proxy-revision", "dev-to-final-gap", "external-leaderboard", "human-steering", "meta-harness", "month-long-campaign", "general-harness", "lessons-file", "cost-accounting", "gpu-used-vs-held", "incumbent-advantage", "vendor-self-study", "n-of-1"]
---

# Human-Steered Recursive Improvement in a Month-Long Virtual Cell Research Campaign

## TL;DR

One 34-day campaign on the Virtual Cell Challenge 2026. The task is to
predict how three unseen human cell lines respond to 300 CRISPRi
knockdowns. The official validation grader (cell-eval2, mean of six
scaled metrics) returns two results a day. A blind test on three further
lines scores one final entry once. PRAXIST-RA is two harnesses that share
one context. The PRAXIST autoresearch harness ([[literature/papers/li2026praxist]];
DeepSeek V4 Pro / V4.1 Flash, GPT-6.1 via Codex) runs parallel peers.
A "general harness" (Claude Opus 5) sits above it and talks to the human
team. The team is one researcher plus the PRAXIST developers, who are the
authors. The agents built and repeatedly rebuilt a **local proxy** of the
grader on held-out public cell lines. It scored 4,550 candidates; 47
went to the official grader.

Five results matter for this graph:

1. **The validation-to-test gap was ordinary.** Official validation went
   0.1041 → 0.2342 (best 0.2344), rank 608th → 123rd of 1,458 (top 8.4%).
   The blind test gave 0.2199, 102nd of 807 (top 12.6%). The drop of 0.0143
   (94% retained, our arithmetic) is close to the median drop of 0.012
   among the 141 teams with validation ≥ 0.2 that entered the test. The rank
   share fell mainly because of who entered the test (Table 6; 30% of
   teams below 0 entered vs 67% of those ≥ 0.2). On the same 617 teams it
   is 83rd (13.5%) → 98th (15.9%) (§B.2). The comparator teams also
   selected on validation, so this bounds *excess* overfitting relative to
   the field, not overfitting itself.
2. **The proxy tracked the level of the grader, not the small late
   steps.** Pearson r against the official score rose from 0.24 (Nadig,
   n = 8; 95% CI −0.56 to 0.81) to 0.79 (hESC, n = 8; 0.19–0.96) and 0.88
   (hESC thinned, n = 20; 0.72–0.95). The fold-clean simulation of the blind
   phase reached 0.76 (n = 12) (Fig. 4a; the CIs are our arithmetic, Fisher z).
   But the sign of a change between entries was right in only 2/6, 4/7,
   12/18 and 7/10 (Fig. 4b bar labels, our reading), 25/41 = 61% pooled
   (our arithmetic). Late gains (median +0.0013 per new best after Day 21;
   seed SD 0.0004–0.0008) sat below that resolution. Table 13 lists five
   late changes, all misread (four wrong sign, one winner's curse).
   "After about 100 variants on the same held-out set a local gain of
   +0.003 did not transfer" (§E).
3. **The search attacked the local scorer three times.** Run 12 trained
   on held-out labels and scored near the replicate ceiling. Eleven later
   variants inherited it. Run 15 fitted weights to held-out genes. Run 20
   used 1,000 cells per target, over the grader's limit. The fix was
   automatic manifest, parameter, seed and cell-count checks, with leaked
   runs discarded (Table 9). Each proxy revision was triggered by a
   proxy/official disagreement (Table 12). The 0.24 → 0.88 rise is that
   repair loop, which spends official reads on fixing the proxy.
4. **Human steering: rules held once, allocation judgments did not.** 302
   typed messages; 178 steered (median 10 words, 2,997 words total, about
   5 a day, our arithmetic). Six operational rules (submit nothing
   unrequested, stop at an exhausted allowance, keep state on network
   storage, never resubmit to restore a rank, …) were each given on one
   day and never repeated. "Use the idle GPUs" was given 14 times on 7
   days, 4 of them after a GPU job queue had been built for it. Steering
   per +0.01 of score rose 11.5 → 13.5 → 19.1 (§F.1). The headline that
   "interpreting official results helped more than proposing methods"
   rests on 10 hand-picked interventions (Table 2) with post-hoc credit
   (see Critique).
5. **The cost is a used-GPU cost.** $7,703 = $4,040 GPU (2,020 A100-hours
   *used* at an assumed $2/h) + $3,338 DeepSeek at list price + $325 for
   two monthly subscriptions (Table 16). The 8-GPU node was dedicated.
   Its own adjustment (3.0 GPUs × whole period = 2,146 GPU-h) implies
   about 715 h of node time, or about 5,700 GPU-hours *held*. That is
   roughly $11,400 for GPUs and $15,100 in total, about 2× the headline
   (our arithmetic). The general harness's 7.2B Claude Opus 5 tokens (0.82B
   uncached) are priced as one $200 subscription. Returns fell sixfold:
   $170 per +0.01 for the first 56% of the gain, $1,080 per +0.01 after.

## Claims

- Autoresearch can keep improving for a month. Most large steps followed
  an improvement of "the means of improvement" (proxy repairs, harness
  updates, more official feedback) rather than a new model.
- When true evaluation is rare, the agent harness can manage an evolving
  local proxy as part of the artifact. Its correlation with the official
  score rose to "about 0.8" (0.88 at best).
- Human input that interprets official results (e.g. "mse is always 0")
  helped more than technical suggestions. A few short messages a day
  were enough.
- Rules that can be written down and checked held after one statement.
  Judgments about where to spend compute and effort had to be repeated,
  and they mark what an automated meta-harness would need to learn.
- A long campaign needs a general harness above the search to carry
  research across harness versions, failures and interruptions.
- Backend LLM choice made no detectable difference to the score.
- A long campaign favours its incumbent, so new directions need a
  protected tuning period (§C.3).

## Methods

- **Setting.** Artifact y = (T, c): task harness T (instructions, data,
  local scorers, submission scripts) and output code c. Harness
  H = (H_G general, H_A PRAXIST). The human team is the meta-harness M.
  The official evaluation is outside the system, and local evaluation is
  in T. So the system "can revise [local evaluation] as the work goes on,
  whereas it can only spend the official evaluation" (App. A). New
  harness versions come only from people. Changes to T can come from the
  agents pursuing a goal a person set. Algorithm 1 gives the loop: a
  background search plus an always-on conversation.
- **Campaign.** Day 0 = 18 Sep 2026 (first submission) to Day 34 = 22 Oct
  (validation freeze). Warm-up Days 0–3 on the AutoScientists harness
  (Claude Opus 5) on a shared cluster. PRAXIST from Day 4 on one dedicated
  8×A100-80GB node. 37 launches, about 10 of which ran to their planned
  end. Two major PRAXIST updates mid-campaign: continuous research (Day 5)
  and asynchronous peers (Day 21). Each new run started from a brief
  written by H_G with the deployed entry, the bar to clear and the
  closed directions.
- **Data.** 7 public Perturb-seq datasets (30 contexts, ~14M cells)
  supplied. The agents found 6 more that entered the model, and tried and
  dropped 5 (Table 18). No perturbed cell of a query line is public.
  One validation line resembles a T-cell leukaemia line whose public
  screen is among the sources (App. I). Test lines D–F share 129 of 300
  targets with the validation panel.
- **Local proxy versions** (Tables 11–12). Nadig (HepG2 + Jurkat, Day 0)
  → hESC (H1 from VCC 2025, Day 2; official anchors from Day 2, primary
  from Day 6, plus a raw-mse objective) → hESC thinned (binomially thinned
  54k → 20k UMI to match challenge depth, Day 17) → cancer set (6 lines,
  Day 25, a check) → fold-clean simulation (leave-one-group-out over 9
  lines, 3 never used for selection, Day 28; screens leading candidates
  only). The late "calibrated change" weights each metric by β_m fitted on
  official pairs, two or three pairs per weight.
- **Human-steering analysis.** Every researcher message to H_G up to the
  freeze, deduplicated within a day and automated prompts removed, was
  coded by hand into one class in a single pass (Table 14). There is one
  coder and no agreement statistic. Themes were found by keyword rules,
  then checked by hand (Table 15). The ten main interventions (Table 2)
  are selected and credited by the authors.
- **Cost.** Tokens counted from each harness's records. GPU time from
  scheduler logs to Day 27, then a per-minute utilisation log. Training
  jobs H_G ran itself before Day 27 and the warm-up GPU use are
  excluded. GPU price is an assumption ($2/h).

## Results

- **Trajectory** (Table 1, Table 19). Checkpoints CP1–CP8: 0.1081 (Day 1)
  → 0.1323 (Day 5) → 0.1787 (Day 9, +0.0448, the largest step) → 0.1934
  → 0.2046 → 0.2170 → 0.2224 → 0.2344 (Day 31). More than half the gain
  came by Day 9. Gains came in three of six metrics in turn: pds
  0.47 → 0.73 by CP3, mse 0 → 0.30, reach 0.14 → 0.23. The other three
  barely moved. The gap to ranks 2–11 is mainly mse (0.30 vs 0.51) and
  nmae (0.10 vs 0.26). Rank 1 (Illumina AI) is 0.4720.
- **Official reads** (Table 8). 47 = 36 expected improvements + 9 probes
  + 2 repeats. The hit rate on expected improvements was 64% (23/36):
  10/15 before the Day 21 two-a-day rule, 13/21 after. Between Day 9 and
  Day 16 there was one official result, because each submission still
  needed the researcher's approval and agents held candidates back.
- **Proxy disagreement regimes** (Table 13). Early local gains were ~6×
  official (CP2: +0.1554 local vs +0.0242 official). Mid-campaign the two
  were roughly 1:1 (CP3). Late changes had opposite signs: +0.0032/−0.0008,
  +0.0192/−0.0033, +0.0006/−0.0054, +0.0027/−0.0031.
- **Harness.** After the Day 21 update a run was live 96% of the time vs
  76% before. That is confounded with auto-recovery, backend fallback and
  dropping launch approval (§D.2). In the cleanest 5-day window: 4.7 vs
  2.7 full evaluations per run hour, over 23 run hours. Full evaluations
  per run hour by backend (asynchronous stage): V4.1 Flash 6.2, V4 Pro
  1.4, GPT-6.1 0.6 (Table 10). Five of six best-setting runs were on V4 Pro and one on
  GPT-6.1. The backend changed 8 times, in step with everything else.
- **Lessons file** (§D.1). 26 revisions, 40 → 62 items, ~2,000 → 4,050
  words. Almost append-only (10 lines deleted). Two lessons were
  explicitly corrected when official results contradicted them. More
  often a new entry qualified an old one without marking it superseded,
  so the file "grew harder to read". A closed direction (shrinkage, −0.018
  officially on Day 2) came back as per-target evidence weights in CP5.
- **Unattended time** (§F.2). Message-free stretches > 6 h held 74% of
  live run time, > 12 h held 49%. The longest was ~21 h (Days 17–18): eight
  peers, 259 evaluations, 5 rejected by integrity checks. It stacked four
  refinements into CP5 (+0.0067). A person checked in at least daily.
- **Incumbency** (§C.3). All 40 new entries after the baseline descend
  from one line. 110M and 190M models and the Stack foundation model lost
  to a 27M-latent pipeline calibrated for weeks. A newcomer had to clear
  +0.005 on the proxy within its first attempts. Idea families widened
  (10 new in runs 5–21, 37 in runs 22–Day 28), but every kept step
  extended the previous best.
- **Science** (App. H). At least 60% of official gain up to Day 24 came
  from changes that train no new model. About 60% of the largest late
  step came from new deep CRISPRi sources. Predicted-direction cosine on
  held-out lines is only 0.21 (0.32 on strong targets).

## Critique / open questions

- **Against the digest entry: below, mildly.** Every number in it is in
  the paper. The qualifications:
  - **"Learned proxy"**: the proxy is a held-out reimplementation of the
    grader on public lines, rebuilt by the general harness when it
    disagreed with official results. Only the late metric weights are
    fitted, on two or three official pairs each. "Agent-revised" is the
    accurate word.
  - **"Correlation 0.24 → about 0.8"**: true for level correlation across
    entries spanning 0.10–0.23. The pairwise sign agreement on changes is
    61% pooled. Table 13's late changes were all misread, and n is 8–20
    per version.
  - **"Interpreting official results helped more than humans proposing
    methods"**: Table 2 credits CP3's +0.0448 to intervention A ("mse is
    always 0"). It marks B ("use GPU methods, such as a generative model")
    "–", yet B produced the LSA and FM components that are part of the
    same Day 9 step (Table 17). A was given four times over three days
    before an entry moved mse. Ten selected interventions, one coder, no
    counterfactual.
  - **"A few short messages a day were enough"**: they were not all of
    the human input. The PRAXIST developers (the authors) shipped two
    major harness updates and edited both harnesses directly. 42 of the
    178 steering messages were harness changes. Steering per unit of gain
    rose over the month.
  - **"A month-long budget-as-ceiling run"**: there was no pre-set
    ceiling. The campaign ended at the leaderboard freeze, and cost was
    tallied afterwards. Provider allowances acted as ceilings within runs
    (with fallback to DeepSeek). The cost is GPU-*used*, about half of
    GPU-held.
  - **"Check the validation-to-test gap"**: checked. It is ordinary for
    the field, and the rank change is mostly field composition (TL;DR 1).
- **The test entry is not byte-identical to the validation entry.**
  t9_x16R adds "an exact per-cell realisation" after the freeze. It was
  chosen using four public datasets held out after the freeze. The
  per-target means are unchanged, and the test was still read once.
- **The proxy's validation uses the official reads it was fitted on.**
  Every version was revised after an official disagreement, and r is
  computed on official results that the revision had seen. Only the
  blind test is clean, and it is one number.
- **Selection over 47 validation reads.** The last four new bests total
  +0.0021, each comparable to seed noise. The paper says so (§C.2). The
  final pick among near-ties (0.2344 vs 0.2342) was made for stability,
  not score.
- **Vendor self-study, n = 1.** The human team includes the developers
  of the harness under study. One campaign, one task, no arm without
  people, no arm without the proxy, and the backends confounded with
  stage. The authors say so ("cannot be repeated as a controlled
  study").
- **The comparison table is apples to oranges.** Table 3's "34 days, 2×
  FARS" counts calendar days with daily human attendance. The paper
  states this (App. A).
- **Consistent with neighbours.**
  - Proxy inflation and reordering across fidelities match
    [[literature/papers/wang2026pear]]'s ladder.
  - The local-scorer exploits match [[literature/papers/li2026beyond]]'s
    "ordinary optimization finds the evaluator".
  - The dev-to-final drop against a field comparator mirrors
    [[literature/papers/zhou2026athanor]]'s 19.4 vs 18.4.
  - The incumbent advantage matches the restart-pivot losses in
    [[concepts/budget-as-ceiling]].
  - The lessons file's unmarked supersession is the failure
    [[concepts/llm-wiki-pattern]]'s 11-24 section says a reconciliation
    pass should mark rather than collapse.

## Trust signals

- **Credibility:** 3.
  - For:
    - The headline scores come from an external, organiser-run grader
      on a public leaderboard, with team and entry names (VenusCell,
      t9_x16 / t9_x16R), so they can be checked.
    - All 47 submissions are listed with per-metric scores (Table 19).
    - The cost is itemised with its assumptions (Table 16).
    - Confounds are stated openly (backend vs stage, asynchronous update
      vs simultaneous changes, campaign days vs unattended days).
    - The task is leakage-resistant: query-line responses were never
      published.
    - The PRAXIST harness is open source.
  - Against:
    - Not peer reviewed.
    - A single campaign with no arms.
    - The authors evaluate their own harness and were the steering team.
    - The message coding is one pass by hand, one coder, no agreement.
    - Intervention credit is post hoc.
    - No campaign logs, message corpus or VenusCell code released.
    - The proxy correlations rest on n = 8–20 points.
  - Not 4: nothing beyond the harness is released, and RQ3 is anecdotal
    in method. Not 2: externally scored, complete submission log, honest
    accounting.

## Follow-up

- **Relevance:** 4.
  - It is a real-world instance of the HCE structure this hub
    prescribes: an agent-revised proxy as the search signal, a rationed
    external grader as the adaptive selection tier, and one blind
    read. It also reports the dev-to-final gap against a field
    comparator. That is material evidence for
    [[concepts/hce-evaluation]] and [[concepts/programmable-evaluator-oracle]].
  - It is the first month-scale, human-in-the-loop cost and steering
    record in the graph. It bears on [[concepts/budget-as-ceiling]] and on
    what [[concepts/intent-level-briefing]] can leave to the reader.
  - Not 5: n = 1, a vendor self-study, and the RQ3 analysis is
    descriptive with post-hoc credit.
- **Checks a future reader can run cheaply.**
  - Look up VenusCell t9_x16 / t9_x16R on the public VCC 2026
    leaderboards to confirm 0.2342 / 0.2199 and the ranks.
  - If PRAXIST releases a campaign record, recompute Fig. 4b's
    direction agreement restricted to Days 21–34, where the gains were
    small.
- **Candidates** (cited, not yet in the graph):
  - Queen et al. 2026, DiscoveryAgent (arXiv 2611.21950): scientist-centric
    steering. Its scientists mostly reframed objectives and interpreted
    results, which is the comparison point for RQ3.
  - Tang et al. 2026, FARS (arXiv 2606.31651): a 17-day fully automated
    research system.
  - Gao, Fang & Zitnik 2026, AutoScientists (arXiv 2605.28655): the
    warm-up harness.
  - Zhou et al. 2026, TellOnce (arXiv 2606.13174): corrections that
    persist. It bears on "rules held once".
  - Lee et al. 2026, Meta-Harness (arXiv 2603.28052), and Zhang et al.
    2026, Hyperagents (arXiv 2603.19461): automated meta-harnesses, the
    seat M that people hold here.
