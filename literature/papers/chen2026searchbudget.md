---
kind: paper
title: "Search-Budget Parity Auditing for AutoResearch in Recommender Systems"
authors: ["Zhimei Chen", "Mu Chen"]
institutions: ["Independent Researcher", "Mohamed bin Zayed University of Artificial Intelligence"]
year: 2026
venue: "arXiv 2612.31572 (cs.CL), v1 2026-12-18; WSDM 2027 AutoR2 oral presentation; 7 pages"
peer_reviewed: false    # workshop-style venue at WSDM; review process not described
url: "https://arxiv.org/abs/2612.31572"
code_url: null    # "code and raw results will be made publicly available" (p.1)
citations: null
source: "raw/papers/chen2026searchbudget.pdf"
added: "2026-12-28"
relevance: 3
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/budget-as-ceiling]]"
  - "[[concepts/programmable-evaluator-oracle]]"
tags: ["autoresearch", "baseline-tuning", "search-budget", "budget-parity", "trial-ledger", "expected-best-of-n", "random-search", "placebo-comparison", "recommender-systems", "scripted-searcher", "no-agent", "movielens-1m", "gowalla"]
---

# Search-Budget Parity Auditing for AutoResearch in Recommender Systems

## TL;DR

An autoresearch loop scores its own method many times on validation data and
runs each baseline once at its defaults. The reported gain then contains the
search effort. **No LLM agent is run here:** a scripted keep-if-better
hill-climber stands in for the agent. Letting four closed-form recommenders
compete against *their own defaults* gives gains of **2.48–3.20 NDCG@10 points
(10–14%) after 20 trials on MovieLens-1M**, with no new method at all (Table
1, p.4). Scoring the baseline at the same trial budget brings these to within
0.17 points of zero, and 4 of 12 cross-family claims stay positive.

On the second dataset, Gowalla, the picture is much milder: placebo gains of
0.02–1.54 points, and **all 7 positive cross-family claims survive the audit**
(p.4). The abstract does not give that second figure.

## Claims

- A gain can be leak-free, correctly measured and honestly reported, and still
  be bought by search; checks for leakage, metrics and post-hoc selection do
  not see this (p.1).
- The trial count per arm lives in the run's trace, not the report, so a
  harness should log it (§3.2).
- The costly part of the audit, a pool of random configurations per baseline,
  is built once per benchmark and reused for every run (§3.3).

## Methods

- **Decomposition (Eq. 3, p.3).** Claimed gain = audited gain + tuning deficit
  + reporting gap. The tuning deficit is what the baseline would gain from
  the method's number of trials.
- **Reference curve.** Expected test score of the validation-best of *n*
  configurations: the default plus *n* − 1 random draws from a fixed pool (149
  per family on MovieLens-1M, 99 on Gowalla).
- **Parity gate.** The alternative: accept a report only if every baseline
  received at least as many trials as the method, by actually searching it.
- **The scripted searcher.** Starts at the default, perturbs one hyperparameter
  per trial, keeps the change if validation NDCG@10 improves. 12 episodes of
  30 trials per family on MovieLens-1M, 8 of 20 on Gowalla; baseline runs once.
- **Models.** ItemKNN, RP3β, PureSVD, EASE. All closed-form and
  deterministic, so the reporting gap is zero throughout and never tested.

## Results

- **Placebo gains at 20 trials vs 1 (Table 1, points).**

  | Family | MovieLens claimed | audited | Gowalla claimed | audited |
  |---|---|---|---|---|
  | ItemKNN | +3.20 | +0.04 | +1.54 | +0.01 |
  | RP3β | +2.99 | −0.07 | +0.99 | **+0.46 [0.27, 0.62]** |
  | PureSVD | +2.86 | −0.17 [−0.66, 0.23] | +0.30 | +0.06 |
  | EASE | +2.48 | −0.07 | +0.02 | −0.00 |

  On MovieLens-1M every episode's claimed gain is significant over test users.
- **Significance testing does not help.** A paired test over users passes a
  gain that is pure search in 100% of MovieLens episodes (Table 1).
- **Cross-family claims, MovieLens-1M.** 12 of 12 positive before; after the
  audit 4 positive, 3 contain zero, 5 *negative*: the "improvement" is the
  weaker family at equal budget. Gowalla: 7 of 12 positive before, the same 7
  after, with a median 12% of the gain due to tuning (p.4).
- **Budget.** The mean placebo gain on MovieLens-1M grows from 0.30 points at
  2 trials to 2.88 at 20 (p.4).
- **The audit can err both ways.** At 5 trials it over-corrects (audited gain
  −0.62 on MovieLens-1M), because random draws improve faster than local
  search. For RP3β on Gowalla it under-corrects and removes only 54%, because
  local search beats random draws there (p.4).
- **Estimate vs actual search.** Audited and gated gains have the same sign in
  11 of 12 pairs on each dataset. The one Gowalla miss is a claim of 0.71
  points, audited at +0.18 and gated at −0.28 (p.4).

## Critique / open questions

- **It shows what unequal search *can* do, not what agents do.** The authors
  say so (p.3, p.4). No agent trace is audited, so nothing here says how
  unequal real autoresearch loops are, or whether agents already tune their
  baselines. Agents also change code, not only hyperparameters.
- **The size of the effect is set by the defaults.** RP3β starts at β = 0 and
  ItemKNN at no shrinkage, so each starts with a main control switched off (our
  reading). On Gowalla, where EASE's default is near its optimum, there is
  nothing to inflate (p.4).
- **MovieLens-1M carries the abstract.** 1,008 test users and 523 validation
  users. The larger dataset keeps all its positive claims.
- **Intervals cover searcher seeds only.** Test set, pools and defaults are
  held fixed (p.4), so ±0.1 is not uncertainty about a new dataset. "Within
  0.17 of zero" is not shown to be equivalence, as the authors note.
- **Provenance.** Everything was re-run on 30 November 2026 because the
  original outputs were lost. The Gowalla split did not reproduce (11,584
  users against 11,577), cause unknown. The step that anchors the curve at
  the default was added after a first version gave two identical default runs
  a nonzero gain (p.4). All disclosed.
- **Old point, new place.** Dodge et al. (2019) supplied the curve and several
  recommender papers the weak-baseline finding, both cited. What is new is
  turning it into a check on an autonomous loop's log.
- **Beside [[literature/papers/he2026beneath]].** Complementary failures of the
  same loop. There, 38–49% of the in-loop gain transfers to audit benchmarks: a
  holdout catches it. Here the holdout gain is real, and the comparison is
  what is unfair, so a holdout cannot catch it.
- **Beside [[literature/papers/dumitrescu2026simplicity]].** The same question
  in the wild: there the *baseline* optimizer got 2.5–7.8× more rollouts than
  the proposed one, so the asymmetry can also run the other way.

## Trust signals

- **Credibility:** 2 — two authors, one independent, workshop presentation,
  code only promised, two small datasets; the disclosure of re-runs and
  failures is better than usual, and the mechanism is well established
  elsewhere.

## Follow-up

- **Relevance:** 3. A named, checkable reporting rule for autoresearch claims,
  with the mechanism isolated cleanly. No agent and no new kind of evidence,
  so it adds a condition to [[concepts/hce-evaluation]] and does not shift it.
- **For this box (our inference).**
  - Log the number of validation-scored configurations per arm, and print both
    next to any claimed gain.
  - Prefer the gate to the estimate when a baseline is cheap to run: give it
    the same searcher and the same trials. The estimate can miss in either
    direction.
  - Include a placebo arm: the loop's searcher applied to the baseline itself.
    If that "wins", the harness is measuring search.
  - A significance test over test items does not protect against this.
- **What would change this note:** the audit applied to real agent traces; the
  same study with stochastic neural models; code release.
- **Candidates** (cited, not in the graph): Tian et al. 2026 (AutoRSE, arXiv
  2610.37228: agent gains came largely from tuning and ensembling); Rodrigues
  et al. 2026 (LLM tuning advisor's lead is the default configuration, arXiv
  2606.21641); Ferreira et al. 2026 (LLMs vs classical HPO on autoresearch,
  arXiv 2603.24647); Luo et al. 2025 (hidden pitfalls of AI scientist systems,
  arXiv 2509.08713).
