---
kind: paper
title: "How Much Effort Does an AI Code Reviewer Need? Evidence from Claude 5.5 Models on Plausible-but-Wrong Patches"
authors: ["Zax Shen", "Hanling Zhang", "Zixu Wang"]
institutions: ["Trust My Bot", "Independent Researcher"]
year: 2026
venue: "arXiv 2611.33639 (cs.AI), v1 2026-11-25, preprint (18 pages with references; the supplement with Tables S1–S26 is a separate file in the artifact repo, not in the PDF)"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.33639"
code_url: "https://github.com/trustmybot/research-artifacts/tree/cr-effort-claude-5.5-v1.2/papers/cr-effort-claude-5.5"    # named in the paper (MIT code, CC BY 4.0 data), not opened at ingest; transcripts private
citations: null
source: "raw/papers/shen2026how.pdf"
added: "2026-12-01"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/hybrid-model-backends]]"
  - "[[concepts/evidence-gated-completion]]"
  - "[[concepts/programmable-evaluator-oracle]]"
  - "[[concepts/refusal-cost-symmetry]]"
tags: ["code-review", "review-gate", "llm-as-judge", "reasoning-effort", "claude-code", "claude-5.5", "preregistered", "non-inferiority", "swe-bench-verified", "swe-abs", "strengthened-tests", "label-strictness", "contamination", "fix-recall", "seen-but-accepted", "shallow-pass", "cost-per-catch", "agent-authored-manuscript"]
---

# How Much Effort Does an AI Code Reviewer Need? Evidence from Claude 5.5 Models on Plausible-but-Wrong Patches

## TL;DR

A Claude Code reviewer (CLI 2.1.311, non-interactive, no internet, tools
to read and run code) judges 90 agent-written Django patches from
SWE-bench Verified. All 90 pass the Verified tests. By SWE-ABS
strengthened tests, after a post hoc label recheck, 55 are wrong and 35
correct. Each patch is reviewed once by Opus, Sonnet and Haiku 5.5 at
`--effort` low, medium and high: 810 reviews for about $51 in API spend.
Only effort and model vary. The Opus study was preregistered on OSF
before the first review. The Sonnet and Haiku studies are exploratory.

Five results matter for this graph:

1. **Low effort is the one clearly wrong setting, and the setting that
   suffices depends on the model.** For Opus, false success (wrong
   patches accepted) fell from 37/55 (.67) at low to 26 (.47) at medium
   and 25 (.45) at high (Table 3). High beat low, 13 discordant patches
   against 1 (exact McNemar p = .0009, preregistered H1). Medium was
   non-inferior to high: difference .018, 95% CI [−.065, .108],
   preregistered H2 (Table 4). Opus's gain came between low and medium.
   Sonnet and Haiku gained more between medium and high: 6 and 7 extra
   catches against Opus's 1. Medium was not shown non-inferior for
   either (H2 upper limits .234 and .269).
2. **No setting was a strong gate on these labels, and the paper's own
   coding makes that floor soft.** False success ran .45–.78 and false
   alarm .06–.20 across the nine settings. Opus's false alarm was 2/35
   at every effort, so effort bought catches at no false-alarm cost
   for Opus. A post hoc Opus coder
   judged that the issue requires the tested behaviour for only 6 of
   the 55 wrong patches, does not for 32, and is unclear for 14
   (Table 6). Opus at high accepted 1 of the 6 "required" patches and
   17 of the 32 "not required" (Table 6). Without the 32, neither H1
   nor H2 holds for any model (§4.6).
3. **Most failures were deciding, not finding.** Of 290 accepted reviews
   of wrong patches, 111 named the tested defect in their feedback and
   64 more named it in part (§4.9). Taken together, 175/290 (60%) at
   least partly described the defect and passed the patch anyway (our
   arithmetic). Only 106 raised no concern. Effort moved patches from
   "accepted" to "rejected and named" in every model (Figure 7).
4. **Low-effort passes were often unearned.** Every review with zero
   thinking tokens returned pass. Opus skipped thinking in 18 of 90
   low-effort reviews and accepted 12 correct and 6 wrong patches that
   way. It ran no shell test in 23 low-effort reviews, against 3 at
   medium and 1 at high (Figure 1). False alarms stay low at low effort
   partly because a pass is the default output.
5. **The cheap setting is a small model at high effort, not a large one
   at low.** Haiku at high cost $0.0078 per review, 8% of Opus at medium
   ($0.0946), at a Youden's J difference of −.094 [−.285, .094]. Opus at
   low ($0.0441) was beaten on both cost and agreement by Haiku at high
   (§4.8). Haiku at high gave 4 false alarms against Opus's 2 and 2
   malformed verdicts. All cross-model comparisons are exploratory, from
   a run three days later on a newer harness version.

The entry's numbers (.45 vs .67, ≥45% accepted) are exact. It omits the
primary preregistered result (medium = high for Opus, at 20% lower cost,
which missed the preregistered 30% "material saving"). It also omits
that the ≥45% floor rests largely on tests the issue may not require.

## Claims

- High effort accepts fewer plausible-but-wrong patches than low in all
  three Claude 5.5 models: confirmatory for Opus, exploratory for the
  others.
- For Opus, medium matches high within 15 points. For Sonnet and Haiku
  it does not, so the vendor default (medium for Opus and Haiku, high
  for Sonnet) is right for an Opus gate and too low for a Haiku gate.
- Gains from effort level off at different points per model and do not
  scale with model strength. Haiku gained more catches low→high (15)
  than Opus (12).
- Memory of the upstream fix did not make Opus a better reviewer.
  Reviews flagged as drawing on memory accepted more wrong patches.
- No setting is a strong gate. A review gate of this kind complements
  tests and does not replace them.
- Strengthened benchmark labels need a human check of each failing test
  against the issue before they can serve as reviewer ground truth.

## Methods

- **Patches and labels.** SWE-bench Verified, Django only. Public agent
  submissions; labels from the SWE-ABS verdict file. Wrong means passes
  Verified and fails SWE-ABS; correct means passes both on an instance
  SWE-ABS strengthened. Seeded draw, one patch per instance, no agent
  above 10% of a stratum: 60 wrong + 30 correct, 68 issues. Every patch
  ran both suites three times locally before review.
- **Label correction (deviation, Table 2 row 7).** After data collection,
  seven written rules were applied by LLM agents. Each author checked 30
  patches and the first author ruled on every change. Eleven labels
  changed: 8 wrong→correct (the failing test checks a helper name,
  message text or similar detail, or is broken) and 3 correct→wrong.
  Corrected labels (55/35) are primary. Original-label results are
  reported for every model and change no hypothesis decision.
- **Reviewer.** Claude Code 2.1.311, `--effort` low/medium/high, clean
  config. Docker network whose only route is an allowlist proxy to the
  model API. Input: verbatim issue text (hints withheld) in a TOON brief,
  plus the repo at base commit with the patch as one anonymized commit.
  Tools: read, shell, write, so it can write and run its own tests.
  Scoring tests, official fix, labels and source-agent messages withheld
  by preflight checks. One generic prompt: fail only for an unmet
  requirement or a functional defect that matters. Strictly decoded
  pass/fail verdict; malformed counts as no acceptance. $4 cap and 60-min
  timeout per review; none reached.
- **Design.** Within-patch, paired; Opus effort order randomized per
  patch (seed 20261102). H1: one-sided exact McNemar. H2: Tango interval
  on paired difference, margin .15. H3: medium/high geometric-mean cost
  ratio < .70 (BCa bootstrap, Wilcoxon). Holm within each model at
  one-sided α = .025, plus a guardrail (medium rejects ≤ 4 correct
  patches high accepts) and a ceiling (≤ 6 false alarms).
- **Exploratory.** Issue-requirement coding (one Opus 5.5 coder, post
  hoc); memory coding (Opus 5.5 coders blind to effort, κ = .77 on 60);
  a recall probe (Opus writes the fix from the issue alone, two runs);
  RQ6 findings coding (Opus and Sonnet 5.5 coders, Opus adjudicator,
  written after results were known). No person validated any of these
  codes.
- **Spend.** $23.30 / $8.77 / $1.23 for the 270 analyzed reviews of
  Opus / Sonnet / Haiku; $50.69 total including pilots, recall tests,
  repeats and failed attempts (Table 1). GCP compute excluded.

## Results

- **Table 3, false success / false alarm / balanced agreement / mean
  cost per review:**

| Model | Effort | FS (of 55) | FA (of 35) | Bal. agr. | $/review |
|---|---|---|---|---|---|
| Opus | low | 37 (.67) | 2 | .635 | 0.0441 |
| Opus | medium | 26 (.47) | 2 | .735 | 0.0946 |
| Opus | high | 25 (.45) | 2 | .744 | 0.1202 |
| Sonnet | low | 36 (.65) | 2 | .644 | 0.0232 |
| Sonnet | medium | 33 (.60) | 3 | .657 | 0.0272 |
| Sonnet | high | 27 (.49) | 3 | .712 | 0.0470 |
| Haiku | low | 43 (.78) | 2 | .581 | 0.0023 |
| Haiku | medium | 35 (.64) | 7 | .582 | 0.0037 |
| Haiku | high | 28 (.51) | 4 | .688 | 0.0078 |

- **Hypotheses (Table 4).** Opus: H1 yes, H2 yes, H3 no (ratio .798
  [.750, .849]). Sonnet: H1 no at the exact threshold (p = .0176 vs
  .0125; yes with mid-p), H2 no, H3 yes (.614). Haiku: H1 yes (16 vs 1),
  H2 no, H3 yes (.487); guardrail (5) and ceiling (7) breached.
- **Cost per extra catch (§4.4).** Opus low→medium $0.41 per extra
  wrong patch caught; medium→high $2.30 for one catch. Every Haiku step
  cost under a cent per review.
- **What the gate does to the stream (§4.4).** At the 16.7% wrong share
  of passing Django patches in SWE-ABS, 83.3% of merged patches are
  correct with no reviewer, 90.9% with Opus at medium and 91.2% at high.
  Opus at high stops 30 of 55 wrong patches (55%) and 2 of 35 correct
  ones (our arithmetic).
- **Robustness (Table 5, §4.5).** Original labels: Opus false success
  .72 / .55 / .55, balanced agreement .592 / .658 / .642, so medium,
  not high, agreed most. Zero of 20 repeated Opus reviews at high
  flipped (Wilson upper bound .161). If 20% of the wrong labels were
  correct, Opus false success would be .61 / .36 / .33.
- **Strict tests (Table 6, §4.6).** Without the 32 "not required"
  patches (23 left), high−low is −.217 for Opus [−.437, .010], exact
  p = .063. H2 upper limits are .236 / .291 / .282.
- **Fix recall (§4.7, Figure 6, Opus only).** The recall probe
  reproduced 67.0% of the official fixes' novel lines, all of them for
  38 of 67 issues; a second run gave 73.5% and regrouped 9. Memory-flagged
  reviews accepted 34/48 wrong patches (.71) against 54/117 (.46)
  unflagged. Fully recalled issues: false success .79 / .64 / .57;
  partially recalled .54 / .27 / .31.
- **Seen but accepted (Table 7, §4.9).** 146 of 205 rejections of wrong
  patches named the tested defect, 23 in part, 36 something else. The
  named share of all 55 wrong patches rose with effort in every model
  (Opus .22 → .40). Opus at high accepted 25 wrong patches, and 14 of
  those reviews named the defect (our arithmetic: 56%). Of 27 false
  alarms, 18 flagged a real defect the official fix shares.
- **Patch dominates setting.** An exploratory side note in the artifact
  repo finds that which patch is reviewed explains far more of the
  catches than model and effort (η² = .56 vs .05). This comes from a
  separate note, not the paper's analysis.

## Critique / open questions

- **Only three of five effort levels.** Opus 5.5 has xhigh and max.
  [[literature/papers/weston2026sciresearcheval]] found most of Opus's
  gain between high and xhigh. "Levelled off by medium" holds only
  inside low–high. Whether xhigh makes Opus a strong gate is untested.
- **Effort delivery is unverified per review.** The CLI does not report
  the effort applied. Delivery rests on one pre-run request capture and
  the token differences.
- **Labels carry the headline.** Labels were corrected after verdicts
  were known (moved both ways, rules fixed first, decisions unchanged).
  But the strictness split that decides whether "no strong gate" is a
  reviewer fact or a label fact is one post hoc coder, the model under
  test, with no human check. The paper says so itself.
- **Same-family coders throughout.** Memory flags, issue-requirement
  codes, reference behaviours, findings codes and adjudication are all
  Claude 5.5. Coder A guessed the reviewer model at chance (.30 vs .33),
  which helps blinding, not accuracy.
- **Cross-model rows are confounded with time and harness.** Sonnet and
  Haiku ran three days later on a newer harness branch, not interleaved
  with Opus. Their run-to-run noise is unmeasured.
- **Prompt held fixed.** One generic "fail only if it matters" prompt.
  The seen-but-accepted result suggests the acceptance criterion, not
  diligence, binds most of the residual error. No arm varied it, so
  effort-vs-brief cannot be compared here; the series' later studies
  vary author notes, reviewer skills and voting.
- **External validity.** One repo, one language, pre-2024 issues the
  model largely remembers. Private code removes recall; the paper
  expects absolute rates to differ there.
- **Competing interest and authorship.** The first author builds the
  harness whose review gate motivated the study. Claude Opus 5.5, a
  model under test, wrote the analysis code, computed every statistic
  and drafted the manuscript; the authors reviewed it.

## Trust signals

- **Credibility:** 3 — small vendor group with a disclosed interest,
  arXiv preprint, no citations yet. Against that: OSF preregistration
  timestamped before the first review, all 19 deviations listed with
  effects, seeded and released analysis code and per-review data under
  MIT/CC BY, decisions checked under original labels, malformed-as-accept
  and swap-back. Exploratory codes have no human validation, and the
  cross-model rows are unregistered.

## Follow-up

- **Relevance:** 4 — material new evidence for
  [[concepts/hybrid-model-backends]] (effort as a per-role parameter)
  on the exact harness and model family this box runs, in a reviewer
  role. It is preregistered and gives a cost per catch. Also evidence
  for [[concepts/evidence-gated-completion]] (unearned passes;
  noticing without acting, after [[literature/papers/zhang2026are]] and
  [[literature/papers/fei2026how]]) and
  [[concepts/programmable-evaluator-oracle]] (a gate measured against
  strengthened tests inherits their over-specification; the reverse
  direction of [[literature/papers/aggarwal2026spectest]]). Not 5:
  code review on Django, not an ML-research loop.
- **On the 2026-11-24 effort lead (budget.yaml roles name a model and
  no effort).**
  - It strengthens the clarifying form for reviewer and gate roles.
    Effort low→medium cut Opus's false success by 11 of 55 patches at
    no false-alarm cost. The sufficient level differs by model (Opus
    medium; Sonnet and Haiku high). A role that names "opus" but not an
    effort, or that is later moved to Haiku, is under-specified.
  - It weakens the stronger form ("effort moves more than the brief")
    for gate roles. Above medium, Opus bought 1 catch in 55 for 27%
    more cost. The residual error is mostly a criterion error (60% of
    wrong acceptances at least partly described the defect). The brief
    was never varied, and xhigh/max were never run. Weston's large
    effect was on a deliberation task and above high.
  - On Claude Code defaults (Opus and Haiku medium, Sonnet high, per
    the vendor docs the paper cites), an unstated "opus" reviewer
    already sits at the level this paper found sufficient.
- **For `/elevate` (narrow).** Recording effort per role passes a modest
  gate on two papers now. A rule "gates never run at low effort" is
  supported for Claude Code on code review, with one preregistered model.
  No rule about raising effort above medium for Opus gates is supported.
- **Candidates** (cited, not yet in the graph):
  - Yu et al. 2026, "SWE-ABS: Adversarial benchmark strengthening"
    (ICML 2026). The label source; 18.6% of passing patches rejected.
  - Liang et al. 2025, "The SWE-bench illusion" (arXiv 2506.12286).
    Memorization of SWE-bench fixes.
  - Jin & Chen 2026, "Are LLMs reliable code reviewers? Systematic
    overcorrection in requirement conformance judgement" (arXiv
    2603.00539).
  - Huang et al. 2025, "LLM-as-a-judge for scalable test coverage
    evaluation" (arXiv 2512.01232). Effort effect on judges varies by
    family.
  - Jain et al. 2025, "Beyond consensus: mitigating the agreeableness
    bias in LLM judge evaluations" (arXiv 2510.11822).
  - The later studies in this series (author's note, reviewer skills,
    voting), when they appear.
