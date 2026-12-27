---
kind: system-proposal
slug: hce-ungraded-default-direction
added: "2026-12-27"
target: "claude/rules/evaluation.md"
change_type: edit
adds_surface_area: false
evidence_citekeys: [liu2026silent, houlamy2026who, zheng2026benchshield, xiao2026when]
evidence_strength: "4 independent attestations, 3 of them for the upward direction; one code-released (liu2026silent); credibility ~3.0 (4/3/3/2)"
status: proposed            # proposed | accepted | rejected | superseded
recommendation: adopt
---

# HCE §4: an ungraded item does not always sit at the floor

This corrects one sentence of `hce-score-coverage-count` (accepted 12-04).
The rule it added stands.

## The change

In `claude/rules/evaluation.md` §4, the `n_scored` bullet. Current:

> an item the pipeline never graded (timeout, API error, an episode that
> never reached the grader) is missing, not zero. It sits at the floor,
> where the do-nothing check is blind. Don't rank arms with unequal
> coverage until the gap is explained.

Proposed:

> an item the pipeline never graded (timeout, API error, an episode that
> never reached the grader) is missing, not zero. Its stored default can
> read as a failure, a pass or, for a loss, a perfect score. Don't rank
> arms with unequal coverage until the gap is explained.

## Why (logical case)

"It sits at the floor" is true only when the stored default is zero and
higher is better. For a loss, zero is the best possible score. Some graders
store a pass when they crash.

The error matters because of the sentence that follows it. A reader told
that missing items can only lower a score can "explain" a coverage gap as
harmless to the winning arm, and then rank. That is the case where the gap
may have produced the win.

**On this box.** `chemrage-research` (`evaluation_mode: hce`) is the project
that uses this bullet most, and it reports log loss.
`2026-12-23-confident-misses/final_metrics.json` has 122,045 of 125,801
matches scored, with the reason given. It handled them correctly, by leaving
them out. Had they been stored as zero, the first model's log loss would have
read 0.564 instead of 0.581. That shift (0.017) is larger than the spread
between the best and worst model in the file (0.010; our arithmetic). No
wrong number has been found. The rule describes the wrong direction for the
project relying on it.

## Why (reputable evidence)

- **`houlamy2026who`** (cred 3, code promised, not released). On one DeepSWE
  task, tests crashed and the native grader counted them as passed: 5 of the
  18 disagreements in its grader comparison.
- **`zheng2026benchshield`** (cred 3, no code). Fail-open evaluation is one
  of its seven vector classes, the primary one in 8 of 419 reward-hacking
  episodes. Isolating the verifier does not remove it. These are exploits by
  an agent, not accidents.
- **`xiao2026when`** (cred 2, no code). In archived AgentDojo runs, 91 that
  died on an API error or context length were scored "attack succeeded",
  adding up to 4.38 points. Another 207 empty runs were mostly scored the
  other way.
- **`liu2026silent`** (cred 4, code). The source of the original bullet.
  Ungraded episodes were stored as failures. It supports "a stored default
  reorders arms", in the downward direction only.

Gate 1 passes narrowly. The upward direction rests on three groups without
released code, averaging 2.7. The code-released source covers the mechanism
but not that direction. The loss case needs no source: it is arithmetic.

## Simplicity assessment

One sentence replaced. No new field, step or check.

**Net word change: +6** (869 → 875, measured on a scratch copy). The cut is
"where the do-nothing check is blind". The preflight bullet just above
already says "a passing check only rules out rewarding nothing".

Smaller form considered: delete the sentence (−11 words). That removes the
error, but "missing, not zero" alone does not say why a gap can favour an
arm. It is the fallback if you want no growth.

## Risks & what could make this wrong

- **Small practical effect.** The instructions do not change: write the
  counts, give reasons, don't rank on unequal coverage. A careful reader
  already does the right thing, as `chemrage-research` did.
- **The dropped clause had a use.** It told the reader why the preflight does
  not cover this. The preflight bullet's caveat is more general and may not
  be connected to missing items.
- **It doesn't loosen the holdout.** It widens what counts as a suspicious
  gap, and permits nothing new.

## Recommendation

**Adopt.** It is a factual correction at almost no cost, in a rule that is
now in use.
