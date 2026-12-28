---
kind: paper
title: "Skill Lock-In: Silent Retirement Failures in Self-Evolving LLM Skill Libraries"
authors: ["Xing Zhang", "Guanghui Wang", "Yanwei Cui", "Ziyuan Li", "Wei Qiu", "Fangwei Han", "Bing Zhu", "Peiyang He"]
institutions: ["AWS Forward Deployed Engineering", "HSBC Holdings Plc., HSBC Technology Center, China"]
year: 2026
venue: "arXiv 2612.38463 (cs.AI), v1 2026-12-23, preprint, 21 pages (9 main text, appendices A–C)"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.38463"
code_url: null    # reproducibility statement (p.10): "supplementary material includes the experimental implementation"; the PDF gives no link
citations: null
source: "raw/papers/zhang2026skill.pdf"
added: "2026-12-28"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/skill-library-lifecycle]]"
  - "[[concepts/pass-at-k]]"
  - "[[concepts/evidence-gated-completion]]"
tags: ["skill-library", "skill-retirement", "skill-admission", "lock-in", "success-count", "exposure-dilution", "routing-displacement", "optimistic-judge", "llm-judge", "false-pass", "simulated-feedback", "planted-canaries", "no-skill-reference", "randomized-audit", "anytime-valid", "confidence-sequence", "probation", "exposure-floor", "racing", "null-result", "mbpp-plus", "ifbench", "opus-4.7"]
---

# Skill Lock-In: Silent Retirement Failures in Self-Evolving LLM Skill Libraries

## TL;DR

A harmful skill can stay in a growing library because it is rarely used, a
lenient judge passes its failures, or newer skills take its place in routing
before enough evidence arrives. PAWL withholds a skill at random on 15% of
its routed tasks, compares each use with a per-task no-skill success rate,
and retires when an anytime-valid upper bound falls below zero.

**Almost everything decisive rests on simulated feedback or planted skills.**
"16 of 18 against 2" is three hand-written instructions that break the
required function interface, over six seeds, with 45% of failing labels
flipped to pass at random. At 70% flipped it is 8 of 18 against 0. "15 of 18
helpful admitted, none of 18 harmful" is six and six skills from the authors'
earlier runs, screened, re-planted over three seeds, under simulated
feedback; with the default probation it was 3 of 18. Live judges were tested
for retiring planted harm only: 6 of 6 against 2 of 6, and 4 of 6 against 0
of 6. No result comes from a library in real use.

Two things the abstract leaves out. **Held-out accuracy did not improve**: all
four intervals for PAWL span zero. And the randomized withholding does not
carry the result: with a reference built only from those audits, harmful
retirements in replay fall from 66 to 24 of 98.

## Claims

- A success count averaged over all tasks cannot retire a rarely used skill:
  with exposure below the cutoff, no score reaches it (§3).
- Zero is a safe threshold under a judge that is lenient equally with and
  without the skill. A tolerance such as −0.15 lets through more true harm the
  weaker the judge's signal (Propositions 1–2).
- Optimistic feedback mainly raises the evidence cost; routing can stop the
  evidence altogether (Finding 1).
- Admission needs the bound, not the point estimate (Finding 2).

## Methods

- **Loop.** A solver (mainly Opus 4.7) works through training tasks, a router
  picks one skill or none, up to two new skills per round are written from
  failures. 60 to 200 rounds, 1,000 in one study.
- **Statistic.** Reported pass or fail minus the task's estimated no-skill
  rate, in an empirical-Bernstein confidence sequence, with 0.05 split over
  200 skills. References start from clean executable labels (p.14).
- **States.** Shadow (probation, 60 attempts by default), active, retired,
  expired. Retire when the upper bound is below 0; admit when the lower bound
  reaches −0.15.
- **Comparators.** The authors' own earlier success-count rule, a
  point-estimate version, an adapted held-out gate, append-only, no skills.
- **What is planted (p.15).** Primary MBPP+ harms: rename the function, pack
  arguments into a tuple, move the function into a class. Screened effects
  −0.53, −0.31 and −0.69.

## Results

- **Which evidence is what (our tabulation).**

  | Result | Skills | Feedback | PAWL vs count |
  |---|---|---|---|
  | Retire, clean labels | 3 planted × 3 seeds | executable | 7/9 vs 6/9 |
  | Retire, symmetric noise 0.30 | same | simulated | 3/9 vs 3/9 |
  | Retire, false pass 0.45 | 3 planted × 6 seeds | simulated | 16/18 vs 2/18 |
  | Retire, false pass 0.70 | same | simulated | 8/18 vs 0/18 |
  | Retire, IFBench false pass 0.70 | 3 planted × 3 seeds | simulated | 0/9 vs 0/9 |
  | Retire, three other solvers | 6 plants each | executable | 17/18 vs 8/18 |
  | Retire, Opus judge, named harm | 6 plants | **live** | 6/6 vs 2/6 |
  | Retire, Opus judge, omitted harm | 6 plants | **live** | 5/6, count not run |
  | Retire, GLM-5 judge | 6 plants | **live** | 4/6 vs 0/6 |

- **Admission (Table 8, p.20; expanded probation).**

  | Suite, feedback | Helpful admitted: PAWL / point rule | Harmful admitted: PAWL / point rule |
  |---|---|---|
  | MBPP+, clean | 18/18 / 18/18 | 0/18 / 4/18 |
  | MBPP+, false pass 0.70 | 15/18 / 18/18 | 0/18 / 13/18 |
  | IFBench, clean | 8/18 / 14/18 | 0/9 / 0/9 |
  | IFBench, false pass 0.70 | 3/18 / 14/18 | 0/9 / 4/9 |

- **Dividing by use is not enough (Table 1, p.7).** Replayed at false pass
  0.70, the normalized count catches 0 of 31 harmful sequences, PAWL 14.
- **A fixed-size paired test catches more** among sequences that reach the
  budget: 15 of 86 against 2 at 20 uses, 14 of 62 against 3 at 60, 17 of 33
  against 4 at 180. PAWL's earlier retirements are excluded.
- **Cost of evidence.** Median attempts to retire: 48 on clean labels, 138 at
  false pass 0.45, 332 at 0.70 (p.6).
- **Live judges are lenient on average and hard on the skill arm (p.8,
  p.20).** The Opus judge passes 0.87 where the tests pass 0.59. Yet the
  judged effect of a harmful skill is 0.10 to 0.18 *more negative* than the
  executable one. Equal leniency predicts 0.24 to 0.47 less negative.
- **Held-out effect of a PAWL library (Table 9, p.21).** MBPP+ +0.0005
  [−0.0034, +0.0049]; IFBench +0.0044 [−0.0211, +0.0300]; BIRD +0.0011
  [−0.0206, +0.0239]; HumanEval+ +0.0116 [−0.0020, +0.0293]. Libraries end
  with 1 to 6 active skills. Append-only on BIRD loses 2.6 points
  [−5.2, −0.1].

## Critique / open questions

- **The simulated judge is not how the live judges behaved.** The simulation
  flips failures to passes equally with and without the skill. The live judges
  penalized the skill arm. That helps retire harm and endangers good skills,
  the opposite of the failure the simulation shows. The 0.70 rate is realistic
  as an average (0.87 against 0.59 implies about 0.68, our arithmetic), not as
  a mechanism.
- **"Live" is not free of tests.** Skill writing and the critic still see
  executable error traces, unanswered judge calls fall back to test labels,
  and references start from clean labels (p.5, p.14).
- **The planted harms are easy to see.** They break a named interface field
  the judge is given. The set where the harm is not named has no count-rule
  run.
- **The statistical guarantee is narrower than it sounds.** The bound covers
  the gap to an *estimated* reference, not the skill's effect; the paper says
  so (p.5). The version with a real causal guarantee, randomized two-arm
  weighting, retires 1 of 98 (Table 6, p.19).
- **Is the retired skill harmful?** For planted harm, mostly yes: 21 of 23
  with the Opus judge have executable intervals below zero. For skills the
  loop wrote itself, 4 of 29 do; 17 intervals include zero and 8 cannot be
  computed (p.19). In the 1,000-round run it retired 12 of 18 near-neutral
  skills.
- **The baseline is a rule the authors had already shown to fail** under
  optimistic feedback. With clean labels the two are level on MBPP+ (7 against
  6 of 9), and PAWL retires more controls there (4 of 36 against 0).
- **Small design counts.** Three harms and six skills per class, repeated over
  seeds. The intervals describe seeds, not new kinds of harm (p.17).
- **No headroom.** MBPP+ solves 0.997 without skills. The authors claim
  neither improvement nor equivalence.
- **Against the digest entry (item 4).** Correct as far as it goes. Add: three
  designs, simulated labels, no held-out gain.

## Trust signals

- **Credibility:** 3. AWS and HSBC; unreviewed; code said to be in
  supplementary material, not linked. For: the limits,
  the null utility result, the failed variants and the conditional nature of
  the replays are all in the text, with counts for each cell. Against: the
  abstract does not mention the null utility result or the default-probation
  3 of 18, and the main baseline is their own.

## Follow-up

- **Relevance:** 4. It fills the retirement half of
  [[concepts/skill-library-lifecycle]] with a tested rule and its price. Not
  5: nothing from live use, and coding puzzles rather than research work.
- **For this box (our inference).**
  - Useful without the machinery: never retire on a raw success rate; compare
    with the same tasks done without the skill, and use zero as the line.
  - The price rules out a per-skill verdict here. It takes 48 uses with clean
    labels and hundreds with a lenient judge. Few skills on this box are used
    that often on gradable tasks.
  - Check exposure first. A skill nobody routes to cannot be judged.
  - Expiry ("no evidence") and retirement ("harmful") should be separate
    ledger states.
- **Compare:**
  - [[literature/papers/chettupalli2026certifying]]: prices admission at tens
    to hundreds of paired variants, the same order as here. It also finds a
    stored comparator breaks every sequential gate it tried, which is the
    risk in PAWL's reused no-skill reference.
  - [[literature/papers/wang2026beyond]]: retires on the unaided level instead,
    which finds absorbed skills. PAWL finds harmful ones. Neither replaces the
    other.
  - [[literature/papers/meng2026assay]]: also measures only where the edit
    fires, by branching, at lower cost and with no error control.
- **What would change this note:** the count of synthesized skills that a live
  judge kept and tests show to be harmful, in a library nobody planted.
- **Candidates** (cited, not in the graph): Zhang et al. 2026, the same
  group's three earlier papers (The blind curator, arXiv 2607.07436; Library
  Drift, 2605.19576; Ratchet, 2605.22148).
