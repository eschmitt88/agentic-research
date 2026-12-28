---
kind: paper
title: "The Goodhart mirage: how frontier benchmarks distort rankings and inflate optimization gains"
authors: ["Fidian Team", "Ahmad Beirami", "Mert Cemri", "Hubert Chen", "I-Ju Lin", "Ali Parandeh", "Reza Pourabolghasem", "Mike Watts"]
institutions: ["Fidian (company; sells an agent verifier)"]
year: 2026
venue: "arXiv 2612.39507 (cs.AI), v1 2026-12-23, technical report, 73 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.39507"
code_url: null    # none named; verdicts, Oracle prompts and patches are not linked in the PDF
citations: null
source: "raw/papers/beirami2026the.pdf"
added: "2026-12-28"
relevance: 4
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/programmable-evaluator-oracle]]"
  - "[[concepts/pass-at-k]]"
  - "[[concepts/hce-evaluation]]"
tags: ["verifier-precision", "verifier-recall", "benchmark-audit", "reference-oracle", "oracle-validation", "llm-judge", "human-calibration", "partial-verification", "best-of-n", "goodhart", "rank-reversal", "false-saturation", "test-patching", "swe-bench-pro", "deepswe", "terminal-bench", "harvey-lab", "livecodebench", "vendor-study", "conflict-of-interest"]
---

# The Goodhart mirage: how frontier benchmarks distort rankings and inflate optimization gains

## TL;DR

A company re-graded about 50,000 agent runs on 20 benchmarks with its own
"Oracle" and compared the official graders with it. Averaged over
benchmarks, official graders reject 31% of runs the Oracle calls valid, and
20% of the runs they pass are ones the Oracle calls broken (p.2). Picking
the best of 32 attempts by the official grader lifts one weak model on
DeepSWE 1.1 from 68% to 97% officially and from 12% to 15% by the Oracle
(Fig. 15, p.22).

**Every one of these numbers is agreement with an AI-led review by the
authors, not with an independent truth.** On the Oracle:

- The models inside it are never named.
- "Roughly 94% accuracy" does not follow from the figures given. The 71% of
  runs where Oracle and grader agree would need about 97% accuracy; the paper
  gives no measurement for them and says shared errors there could go unseen.
- Where the two disagree, by the paper's own rates about one verdict in
  eight is the Oracle's mistake (our arithmetic). Each such mistake counts
  against the official grader.
- The authors' company sells a competing verifier. The paper does not say so.

The large effects survive that error. The decimals, and the smaller ranking
claims, should not be reused as measured facts.

## How the Oracle was built

- **Paper (§2.2, p.6).** "An agentic verification workflow with
  human-in-the-loop expert review", run inside each recorded container with
  the workspace, the trace **and the official grader's scripts and rubrics**.
  It gives verdicts for these runs only; it is not a reusable grader.
- **Companion post** (fidian.ai, 2026-12-06, read 2026-12-28; not in the
  PDF). Verifier agents inspect the sandbox. Only "whenever they disagree with
  the Official Verifier" do several judge models review the case, without
  seeing which verdict came from which grader, "calibrated against human
  expert judgments".
- **Not stated in the paper:** which models, how many agents or rounds, the
  prompts, what "expert" means for law or biology, how many cases people
  overturned.

## How it was validated

| Stratum | Share of runs | Accuracy given | Basis |
|---|---|---|---|
| Both pass / both fail | 44% / 27% | none | "correlated errors … could remain undetected without random-sample human reviews" (p.27) |
| Disagree, high confidence | 23% | ≈ 90% | "hundreds of human-reviewed calibration cases", by Fidian engineers |
| Disagree, low confidence | 6% | ≈ 74% | "several hundred of these hardest cases", same reviewers |

- No exact counts, intervals, reviewer agreement or per-benchmark accuracy.
- **The 94%.** If agreements were all correct the total would be 96%. To get
  94%, agreements must be about 97% correct; no source is given.
- **The error is directional.** The paper says residual error is not
  "systematic directional bias" (p.6). But 0.23 × 10% + 0.06 × 26% ≈ 3.9% of
  runs, 13% of all disagreements, are Oracle errors that inflate the official
  grader's faults. Errors on agreed runs are not looked for.
- **What that does to the pooled corpus (our estimate from Figure 4).**
  Precision 68% becomes about 72%, recall 85% about 87%.

**Outside support, in order of strength (our ranking):**

1. *Named defects* anyone can rerun: LiveCodeBench's harness crashes on
   `sys.stdin.buffer`, dropping two models it scores 100% to 11th and 12th
   (p.12). 200 examples in Appendix D.
2. *Human reference patches* (App. E, p.60), reviewed "without relying on our
   Oracle at all": 38 of 198 flagged, 21 confirmed as bugs against upstream
   history; 12 of 145 unflagged ones later needed a fix.
3. *Test patches* by the same team on 84 tasks. On fresh runs they remove 50%
   and 34% of the disagreements with the Oracle (Table 32). Useful, but the
   authors wrote them after seeing those disagreements, and most remain.

## Results, read as "against this Oracle"

- **Macro averages.** 79.8% precision, 68.7% recall, equal weight per
  benchmark. From 98.2 / 89.7 (LiveCodeBench) to 39.5 / 29.5 (Harvey LAB).
  Seven of 20 clear 80% on both (Table 4, p.36).
- **The average depends on the weighting.** Pooled over all runs, graders
  reject 15% of valid work (8 of 52 points), not 31%, and 32% of passes are
  false, not 20% (our arithmetic from Figure 4; extra best-of-n runs weigh in).
- **Order depends on uneven errors, not average error.** Official score =
  true score × recall / precision, per model; an identity. MaxxBench at 37%
  precision reverses no pair. 39 significant reversals in total: 25 on Harvey
  LAB, 10 on LiveCodeBench, **4 on the other 18 benchmarks**.
- **SWE-bench Pro** looks saturated at 91–97.5% officially; the Oracle spreads
  the same models over 72.5–94%.
- **Selecting with the official grader (Table 33, five models, best of 5).**

  | Benchmark | One try | Best of 5 by grader | At least one of 5 valid |
  |---|---|---|---|
  | DeepSWE 1.1 | 36.7% | 40.5% | 62.9% |
  | Harvey LAB | 30.3% | 33.9% | 53.2% |
  | Terminal-Bench 4.1 | 59.4% | 68.2% | 78.3% |

- **Best of 32** was run for two models. The 68% → 97% case is the weaker one
  on the benchmark with 54% precision. On Terminal-Bench 4.1 the same model
  reaches 42% by the Oracle from 26.4% (Table 33's one-try figure).
- **Patching tests.** On fresh runs 50% and 66% of the disagreements remain,
  8% and 16% of agreeing runs break, and best-of-5 gains under 1 point.

## Critique / open questions

- **Agreement-triggered review is a known bias.** Only disagreements get a
  second look, so the Oracle's agents are corrected when they differ from the
  grader and never when they share its blind spot.
- **Is the Oracle fair across model families? Not shown.** It ranks GPT-6.2
  models first on 16 of 20 benchmarks, against 3 officially (Table 36). If
  GPT models do the judging, some of this could be affinity. If not, saying so
  would settle it.
- **"Human expert review" is Fidian engineers** for calibration. The Harvey
  LAB disagreements were checked against statutes; by whom is not said.
- **The conflict of interest is not declared.** The day after the companion
  post, Fidian launched Collina, a verifier it scores against this same
  Oracle. The paper points to "companion work" without naming a product.
- **Selection on the hidden tests is not normal use.** Best-of-n here lets the
  official grader choose. It describes training on a benchmark or searching
  against it, not a deployed agent.
- **Why the best-of-32 result is robust anyway.** Granting the Oracle a 26%
  error rate on every official pass it fails would lift 15% to about 36%,
  still far below 97% (our bound). Selected runs could be harder to judge than
  average, and that was not measured.
- **Single effort level, one harness per model**; rankings are of pairs.

## Trust signals

- **Credibility:** 2. For: scale, a candid limitations section, checkable
  defects, a control in the reference-patch study, an author with
  published work on best-of-n. Against: unreviewed, no code, data or Oracle recipe, unnamed judge
  models, an accuracy figure that does not add up, and an undeclared product
  that benefits from the conclusion.

## Follow-up

- **Relevance:** 4. It puts numbers on what [[concepts/programmable-evaluator-oracle]]
  argues, and shows test-time selection stopping at the grader's precision on
  agent tasks.
- **For this box (our inference).**
  - Selecting among attempts with an imperfect check raises the check's score,
    not the work. Estimate precision on passes before spending on more tries.
  - To audit a grader, sample from agreements as well as disagreements. This
    paper shows what is lost otherwise.
  - Quote it as "a vendor's AI-led re-grading found", with the named defects.
- **Compare:**
  - [[literature/papers/iyengar2026sample]]: the same ceiling (best-of-n stops
    at the verifier's precision) derived and tested on public data. The better citation for the mechanism.
  - [[literature/papers/aggarwal2026spectest]]: flags unfair SWE-bench tests
    with a frozen prompt, targets fixed in advance and a held-out split: 89%
    of known-bad tasks found, 4% false flags. It finds 23% of Verified tasks
    overspecified; here the grader rejects 6.4% of valid runs there. One
    counts tasks and the other runs, so they do not conflict.
  - [[literature/papers/morante2026auditing]]: judge models rank failures
    usefully (0.66–0.83) but are overconfident, a reason to want this Oracle's
    calibration data.
- **What would change this note:** the judge models' names, human review of a
  random sample of agreed runs, per-benchmark Oracle accuracy, released
  verdicts.
- **Candidates** (cited, not in the graph): Stroebl et al. 2024 (The limits of
  inference scaling through resampling, arXiv 2411.17501).
