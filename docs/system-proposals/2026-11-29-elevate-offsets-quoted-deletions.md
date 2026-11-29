---
kind: system-proposal
slug: elevate-offsets-quoted-deletions
added: "2026-11-29"
target: "claude/skills/elevate/SKILL.md"
change_type: edit
adds_surface_area: false
evidence_citekeys: [guo2026how, xie2026do]
evidence_strength: "code-released (guo2026how; xie2026do adjacent); credibility ~3"
status: proposed            # proposed | accepted | rejected | superseded
recommendation: adopt
---

# /elevate text budget: an offset is a quoted cut, not a shortening

## The change

`skills/elevate/SKILL.md`, Gate 2, the "Text has a budget too" bullet.

Current:

> If the change is positive, name what could be cut or shortened in the
> same file to offset it, or say why nothing can.

Proposed:

> If the change is positive, quote what could be cut in the same file to
> offset it, or say why nothing can.

Two words change: "name" becomes "quote", and "or shortened" is dropped.
Nothing else in the file changes. The disclosure-not-hard-offset rule the
user set on 11-15 (claude-system@88b2253) still holds: an offset can
still be "nothing can", as before.

## Why (logical case)

The text budget's offsets are the one place where `/elevate` asks a model
to choose cuts to the instruction corpus, cycle after cycle, with no task
run behind them. A *quoted deletion* lets the reviewer see exactly what
goes and judge whether it was load-bearing. A *shortening* is a model
rewording of a sentence the reviewer then has to diff mentally. A
shortening is also the step where concrete detail (a path, a threshold, a
qualifier) is most easily smoothed away without anyone noticing.
"Shortened" invites the riskier form for no gain. A reviewer who wants a
rewording can still write one when applying the change.

The practice already matches. The only live offsets (11-22
`hce-score-coverage-count`) are quoted deletions with per-cut word counts.
The edit puts in writing the form the proposals already use, so it costs
nothing to follow.

## Why (reputable evidence)

- **`guo2026how`** (cred 3, code released). This is the direct source.
  - A model that re-emits a text loses outside-prior items (content it
    would not write from the topic alone) at about twice the rate of the
    rest, from the first round: 49.5% vs 23.0% on SkillsBench.
  - Rewording accounts for 29% and about 18% of the lost 0/10 items
    (Table 12, our arithmetic).
  - In the deletion test (App. B.6), deleting within-prior items costs
    nothing (+0.6) and deleting outside-prior items costs 4.6.
  - So *deleting* text the reader would supply itself is safe, and that
    is the case Gate 2's "removing … can pass on a modest evidence base"
    assumes. Model *rewording* is the unsafe case.
  - The note's own recommendation for this gate: "A text-budget offset
    should be a quoted deletion, not a rewording, so the reviewer sees
    exactly what goes" (`literature/papers/guo2026how.md`, "For
    `/elevate`'s evidence gate").
- **`xie2026do`** (cred 3, code released). Adjacent support only. When
  one model relays another's text, the relay drops qualifiers, measured
  across 8 models; Opus drops both stated limitations at a rate of 0.20.
  The absolute rate depends on the annotator (0.14–0.83). That is the
  same mechanism, paraphrase losing specifics, in a different setting. It
  is not about trimming.

## Simplicity assessment

- **Net word change: −2** (24 → 22 words in the sentence).
- No new step, knob or file. It is a clarification, so Gate 2's
  modest-evidence clause applies.
- It removes an option ("shortened") rather than adding a requirement.
  Quoting an offset was already the natural way to "name" one.

## Risks & what could make this wrong

- **The deletion evidence is thin.** B.6 is two GPT models, one run each.
  Its effect (−5.2 for outside-prior deletion) is about one
  full-evaluation SD. The rewording-loss rate is better measured (6
  models, 3 judges), but it comes from an unguided "identify problems and
  improve" rewriter. The box's trim had a keep list, a human and
  behaviour tests, so the paper does not test it.
- **"Outside the prior" is confounded with "specific".** The lost items
  are disproportionately commands, paths and thresholds. This does not
  weaken the proposal: under either mechanism, rewording loses the
  concrete details, and a quoted cut shows them to the reviewer. It does
  mean the paper's "prior" story should not be cited for more than that.
- **It may suppress good consolidation.** Merging two near-duplicate
  sentences into one is a rewording, and it can be the best offset. The
  proposer can still quote both sentences as the cut and show the merged
  replacement in "The change". The reviewer then sees both sides. If this
  feels like friction in practice, that is evidence against the edit.
- **Marginal value.** Proposals already quote their offsets, so the edit
  may change nothing. It guards against drift, not against an observed
  failure. The cost is −2 words, so a no-op outcome is acceptable.
- **Self-reference.** `/elevate` is proposing a change to its own gate.
  The change tightens the form of what the human reviews and does not
  loosen any gate, but the reviewer should weigh it with that in mind.

## Recommendation

Adopt as written. It is a two-word clarification with a negative word
count, and it matches current practice. If it is rejected, the reason
probably belongs in `guo2026how`'s note as a limit on its
gate-recommendation section.
