---
kind: paper
title: "Onus: Guilty Until Proven Better — Self-Improving Tool-Using Agents Without Verifiers"
authors: ["Yousef A. Radwan", "Ahmad Yehia", "Aly O. Abdelkareem", "Abdelrahman Mohamed", "Hesham Omran", "Mohamed Elhoseiny", "Abduallah Mohamed"]
institutions: ["King Abdullah University of Science and Technology", "The University of Texas at Austin", "AIDAChip"]
year: 2026
venue: "arXiv 2612.21080 (cs.AI), v1 2026-12-13, preprint, 20 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.21080"
code_url: "https://github.com/AIDAChip-Inc/Onus"    # method code and AnalogCoder records; the platform run data are not released
citations: null
source: "raw/papers/radwan2026onus.pdf"
added: "2026-12-21"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/skill-library-lifecycle]]"
  - "[[concepts/pass-at-k]]"
  - "[[concepts/evidence-gated-completion]]"
  - "[[concepts/hce-evaluation]]"
tags: ["acceptance-rule", "self-improvement", "harness-evolution", "skill-edits", "paired-evaluation", "permutation-test", "minimum-sample-size", "false-accept-rate", "resampling-null", "negative-controls", "llm-jury", "pre-registration", "rrsi", "analogcoder", "chip-design", "claude-opus-5.5", "own-system-evaluated"]
---

# Onus: Guilty Until Proven Better — Self-Improving Tool-Using Agents Without Verifiers

## TL;DR

A rule for keeping changes to an agent's prompts, skills, tools and code.
LLM judges may propose a change. It is kept only if its test flips, a paired
run of old against new shows a gain, and control cases hold. "Gain" needs
both a bootstrap interval above zero and a sign-flip permutation test at
one-sided p < 0.025. On null comparisons **resampled** from recorded runs,
the statistical part accepted noise in 0.07% of cases (0.81% for the best of
eight candidates), against 30% (58%) for keeping the best score.

The price is that it confirms almost nothing at the sample sizes teams use:
**1 of 12** reported gains. Nine of the 12 had fewer than six differing
pairs, where the test cannot pass at any effect size. A simpler rule, a noise
band adapted from [[literature/papers/xia2026rrsi]], accepted **less** noise
and kept 8 of the 12. The body says so; the abstract does not.

What to reuse is the arithmetic (at least six differing pairs, all one way),
not the claim that this rule is the best one.

## Claims

- A reward nobody can verify may choose what to try, never what to keep
  (§I, §III-C).
- No published method they know of combines judge-only proposals, a
  registered paired test on cases built from the failure, and a measured
  false-accept rate (§I).
- Bootstrap intervals alone are not conservative at these sample sizes
  (§VI-B).
- They make no held-out claim (abstract, §VII).

## Methods

- **The rule (§III-C, §IV-D).** Keep a change if (a) its test fails before
  and passes after, and CI is green; (b) the paired gain on target cases has
  a one-sided bootstrap bound above zero and passes a sign-flip permutation
  test over (case, repetition) pairs; (c) at least one control is registered
  and all hold. A review jury can veto, not approve.
- **The field data (§V-B).** 126 paired experiments on 78 changes to one
  company's chip-design agents, median 3 cases × 3 repetitions. They were
  run during development, **before this rule existed**, under differing
  criteria; none used a permutation test. Per-run data exist for 33. The
  other 93 are numbers LLM agents extracted from review text.
- **The uniform re-analysis (§V-C)** applies the rule afterwards to those 33.
  Its control check is looser than the method's: only a drop of more than
  20 points counts.
- **How the false-accept rates were computed (§V-D, App. D).** By simulation
  on recorded outcomes. Not observed in use, and not on synthetic data.
  - 30 of the 33 experiments have at least two repetitions on a target case.
  - Both arms are drawn from the **old package's runs only**, so any "gain"
    is noise. An incumbent and k candidates are resampled at the
    experiment's own size, and the rule is applied to the best candidate.
    400 resamples per experiment and k.
  - A second null splits the old package's repetitions in half: 100 splits
    per experiment, 3,000 in all, no control check.
  - It assumes repetitions are exchangeable, no drift, and independent
    candidates.
- **Public benchmark (§VI-D).** One registered run on 19 AnalogCoder tasks
  with bare Claude Opus 5.5 in Claude Code, using p < 0.05 in the search.

## Results

- **False accepts (Table IV) and gains kept (Table XIV).**

  | Rule | Best of 1 | Best of 4 | Best of 8 | Split-half | Reported gains kept |
  |---|---|---|---|---|---|
  | Keep the best score | 30% | 51% | 58% | 30% | 12/12 |
  | Bootstrap interval only | 1.7% | 4.5% | 6.7% | 12% | 8/12 (with controls) |
  | Onus | 0.07% | 0.45% | 0.81% | 0.20% | **1/12** |
  | RRSI noise band, adapted | **0.01%** | **0.04%** | **0.07%** | 0.20% | **8/12** |

- **Why 11 of 12 fail (§VI-A c).** "Sample size under the pair-level
  sign-flip test, not effect size": 9 of the 12 have fewer than six
  differing pairs. The other 11 read "not proven", not false.
- **Pooled by agent role (Table III).** One of 6 suites shows a proven gain:
  layout, +34 points [+11, +63] on four target cases that the changes were
  written for. With each change as the unit, **none** does (layout p =
  0.0625 on five changes; the minimum possible is 0.031).
- **Controls.** No suite shows a proven loss. Individually, 4 of 49 control
  comparisons fell by more than 20 points (§VI-B c).
- **Practice was looser than the method (§VI-C).** Registration provably
  preceded the run in 11 of 126 experiments. 100 record an amendment, 38 a
  checker defect. Judge calibration is stated for 7 of 95 jury-scored ones.
- **AnalogCoder (Tables V, VI).** Two proposals, both rejected. In round 2
  the agent followed the new rule in 35 of 35 runs, and headroom passes went
  from 7/20 to 5/20. The final comparison was then two identical harnesses:
  78.9% against 82.1%, p = 0.27.

## What the "fewer than six differing pairs" rule rests on

It is arithmetic, not a finding. An exact sign-flip test on k pairs that all
favour the change has p = 1/2^k. Five pairs give 0.031 and six give 0.016,
so 0.025 needs six. Ties add nothing. Four things follow (our arithmetic
unless anchored):

- **It depends on the threshold.** At one-sided 0.05 five pairs are enough.
  The abstract says "at any effect size" without naming the level.
- **Six is a floor with no slack.** For win/loss outcomes, one pair against
  needs 8 wins of 9 (p = 0.020); 7 of 8 gives 0.035.
- **Differing pairs, not pairs run.** If the change alters the outcome in a
  third of pairs, six differing pairs need about 18 runs per arm.
- **Repeats of one case count as pairs here.** The worked example passes on
  two cases × 4 repetitions, 7 differing pairs, p = 0.008 (Table VII). That
  shows the change helps those two cases. By case, n is 2 and nothing could
  pass. The authors say two cases "say little about other cases" (App. A).

## Critique / open questions

- **The abstract omits the rival that did better.** RRSI's band has a lower
  noise rate at every k, ties on split-half, and keeps 8 gains to 1. §VI-B b
  and §VII state it plainly.
- **The low rate is partly inability to accept anything.** §VII says 7 raw
  experiments measure the gain on fewer than six pairs. If those are among
  the 30, as the counts imply, the rule accepts nothing there, noise or not.
  Split-half has half the repetitions, so more cells are stuck. The 0.07% is
  about 8 accepts in 12,000 draws (our arithmetic), against a nominal 2.5%.
  It should not be quoted without the 1 of 12.
- **The comparison flatters RRSI too.** Its band is zero in 9 of 30
  experiments, where every old run agreed. The authors note any gain would
  be accepted there. Our addition: resampling identical runs can never
  produce a false gain, so the null cannot show that weakness. Its band is
  also estimated from the same runs the null is drawn from, and it has no
  control check.
- **"Kept" gains are not true gains.** The real effects are unknown, so 1/12
  and 8/12 are not power. The 12 are also reported wins, selected as such.
- **The rule did not decide what shipped.** 70 of 78 changes landed. Last
  rounds read "proven gain" for 35 and "no change" for 20, so at least 15
  landed on "not proven" or "failed" (our subtraction). In 19 of 23 rounds
  where a control moved, the change landed, 10 after a further round. The
  abstract's "a change stays only if" describes the design, not this record.
- **It also accepted an experiment its own team marked failed** (Table II, 1
  of 13). The text does not discuss it.
- **Best-of-k is uncorrected and repeats are not counted.** The rate rises
  about twelvefold from k = 1 to 8. 34 changes had several rounds, which the
  simulation does not model.
- **Judges sit on both sides.** 95 of 126 experiments were scored at least
  partly by an LLM panel from the vendors that propose. The study measures
  noise, not judges liking a change that only sounds better (§VII).
- **The full method is untested.** Jury value, A/A and sham-harm checks, and
  fail-first cases were not evaluated (Table I). The one end-to-end run
  accepted nothing.
- **Fit with earlier work.** [[literature/papers/hu2026winners]] found no
  stricter rule, McNemar included, beat greedy over whole loops. This paper
  tests single decisions and calls itself consistent with that.

## Trust signals

- **Credibility:** 3. Unusually candid limits, code released under
  Apache 2.0, and a clearly described null. Held at 3: unreviewed, the
  authors evaluate their own method on their own company's product, and the
  field data behind every headline number are private.

## Follow-up

- **Relevance:** 4. Direct evidence for how to accept edits to skills,
  prompts and rules, and a sample-size floor for
  [[concepts/skill-library-lifecycle]] and [[concepts/pass-at-k]]. The
  setting is chip design, not ML research, and the rule itself is not shown
  to be the best choice.
- **For this box (our inference).**
  - Before testing a skill edit, ask whether the planned runs could yield six
    differing pairs. If not, call the result a pilot whatever it shows.
  - Report the rule's chance of accepting a real gain beside its
    false-accept rate. A gate that cannot say yes also never errs.
  - Running the old version against itself on recorded runs costs no model
    calls and shows how noisy "keep the better score" is here.
- **Candidates** (cited, not in the graph): Hamm and Zhang 2026 (TAME, arXiv
  2611.40416), one acceptance model for self-improvement loops; Wahi 2026
  (arXiv 2609.02246), deterministic checks over an advisory LLM judge.
