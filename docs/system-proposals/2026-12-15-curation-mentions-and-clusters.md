---
kind: system-proposal
slug: curation-mentions-and-clusters
added: "2026-12-15"
target: "claude/skills/curate/SKILL.md, claude/skills/digest/SKILL.md"
change_type: edit
adds_surface_area: false    # parts (a) and (b); part (c) adds one tracked script in agentic-research
evidence_citekeys: []
evidence_strength: "box-local: the 12-07 digest and 12-08 curate transcripts, 31 archived digests, and a replay of the 12-07 filter on a fresh harvest of that week. No literature claimed"
status: accepted            # proposed | accepted | rejected | superseded
recommendation: adopt
accepted_on: "2026-12-16"
applied_commit: "claude-system@198bf07"
provenance: user-directed (Eric, 2026-12-15), not /elevate-gated. Three parts in one file at his request. Each can be accepted or rejected alone.
---

# Curation: never decline on a mention, decide a cut cluster once, and track the digest filter

Accepted by Eric on 2026-12-16, all three parts, and applied the same day. See
[What was applied](#what-was-applied-2026-12-16) for where it differs from the text below.

**Three decisions for Eric:**

- **(a)** A paper that is only named gets its abstract read, or is carried as
  "not assessed". Recommend **yes**.
- **(b)** When every paper in a theme the digest called large is declined, the
  theme gets one explicit decision. Recommend **yes**.
- **(c)** Put the digest's keyword filter in a tracked script, with a lane for
  harness studies. Recommend **yes**, as the smallest of the three fixes.

## What happened

The 12-07 digest called harness studies the week's second-largest topic. None
made the ranked 20, and `/curate` then declined all three it was shown. The
transcripts show where the information was lost:

1. **The filter let them through.** Freehand passed with exactly the three
   terms required, Model or Scaffold? with five, HarnessTax with seven.
2. **The digest fetched all three abstracts.** Freehand's, with its result that
   the ranking reverses on weaker models, was on screen at 07:02:59.
3. **The write-up dropped it.** The near-miss line gave HarnessTax a finding,
   Model or Scaffold? half a line, and Freehand only its title.
4. **`/curate` judged the line.** It checked the three for duplicates and did
   not open an abstract. It then declined Freehand for having "no finding of
   its own in the entry", which describes the entry and not the paper.

So the main leak is the handoff between the two skills. The filter is a
smaller one.

## (a) No decline on a mention

In `curate/SKILL.md` step 2, after the **decline** bullet, add:

```markdown
   - **not assessed**: a paper the file only names, as a pairing or in the
     method note, with no finding of its own. Read its abstract and dispose
     of it as its own item, or record `not assessed` and list it under
     "Next" in `NOTES.md`. Never decline on a mention.
```

In `digest/SKILL.md` step 4, add:

```markdown
   Every paper the file names gets its own line with its own finding; a paper
   is never only another's pairing.
```

`NOTES.md` is the carrier because `/digest` already reads its tail. No new file
or state is needed.

## (b) One decision for a cluster

In `curate/SKILL.md`, at the end of step 2, add:

```markdown
   **Cluster check.** If the file calls a theme one of the week's largest
   and you are declining every paper in it, decide the theme once: ingest
   its strongest paper, or record `cluster declined: <theme>` with a reason
   that holds for the theme and not only for each paper.
```

Each 12-08 decline looked reasonable alone: one product-specific, one without
a research setting, one with no finding. Together they dropped a theme, and no
line in the record says so. The check costs nothing in a normal week, because
it applies only when the digest flagged the theme and every paper in it is cut.

## (c) The filter and the fronts

**Where the filter lives.** Nowhere tracked. No skill or file in either repo
contains it. Each weekly session rebuilds it from the last digest's one-line
description ("an agent or harness term, at least three research-loop terms, no
domain-application term in the title"). I recovered the 12-07 version from that
session's transcript. That is also why it could not be adjusted in this repo.

**Does it drop harness papers?** Some, and it is not the main cause.

| Test | Result |
|---|---|
| Week of 12-07, titles with "harness" or "scaffold" | 37. 28 pass, 5 fall to the domain list, 4 to the three-term rule |
| Of those, studies of what a harness contributes | 6. The filter cut 1; the digest ranked 0 of 6 |
| The one it cut | 2612.00693, which audits whether leaderboards can show a model-specific harness advantage |
| Harness studies cited by the three papers, posted since bulk harvesting began (09-07) | 12. In the graph: 4. Never listed in any digest: 8 |
| Those 8 against today's filter | 6 pass, 2 fail |

The "research-loop" terms include *benchmark*, *evaluat*, *tool*, *context* and
*budget*, so most harness papers pass. The eight never listed include arXiv
2609.40303, *How Much of a Harness Does a Strong Agent Need for Autonomous ML
Engineering?*, which was core scope even under the old line. It passes the
filter. Transcripts from that week no longer exist, so I cannot say where it
was lost.

**Do the fronts drop them?** This looks like the larger effect. When a harness
paper reaches the ranked 20 it is nearly always ingested: 24 of 28 since
09-21. Most of those are about harnesses that evolve themselves, which matches
an existing front. General comparisons had no front, because fronts come from
`concepts/` and no concept covered them. The 12-07 front list has eight fronts
and harness design is not among them, although its own method note calls the
theme second-largest. `concepts/harness-prescription.md` now supplies the
front, so this part is fixed without touching a skill.

**The change.** One script in this repo, `scripts/digest_filter.py`, holding
the 12-07 filter plus one lane: a title with *harness* or *scaffold* skips the
three-term rule. That would have added 4 titles to the 12-07 run's 605. In
`digest/SKILL.md` step 3, add:

```markdown
   A bulk arXiv harvest uses the project's tracked filter,
   `scripts/digest_filter.py`, if it has one. The method note lists what the
   filter dropped on any theme the project tracks.
```

This also closes the open NOTES item about the harvest script living only in
`/tmp`.

## Simplicity assessment

| Part | Words added | Offset in the same file |
|---|---|---|
| (a) | 50 in curate, 20 in digest | cut from curate: "Never drop an item silently; a decline with a reason is a reviewable decision." (−14; the paragraph below it already asks for "a recorded disposition for every item") |
| (b) | 48 in curate | none found |
| (c) | 28 in digest, plus one script of about 40 lines | none found |

Net if all three are accepted: **+84 words in curate** (335 now) and **+48 in digest**
(446 now). That is a large relative increase for two short skills. If it is too
much, (a) alone prevents the specific failure.

Alternatives considered:
- **Make `/curate` read every near-miss abstract.** Simpler to state, but about
  14 extra reads a week for items the digest has already read.
- **Reserve ranked places for each flagged theme.** Rejected: a quota puts weak
  papers in the 20.
- **A lint check for declines that cite only the entry.** Rejected: it would
  match wording, and I found one such decline in the whole archive.

## Risks & what could make this wrong

- **One incident.** Freehand is the only decline I found that says it rests on
  a mention. Model or Scaffold? is close. Parts (a) and (b) are cheap insurance
  and not a fix for a frequent fault.
- **The reference-list test is hand-picked.** I chose the harness studies from
  three related papers' bibliographies. It shows that papers were missed, not a
  miss rate.
- **The replay is not exact.** A fresh harvest up to 12-04 gave 3,819 records
  and 634 hits, where the digest reported 3,655 and 605, because arXiv's index
  had filled in since.
- **"One of the week's largest" is the digest's own phrase.** If it stops
  naming themes, (b) never fires.
- **More harness papers will pass.** The topic runs to dozens of titles a week,
  mostly method papers. The scope line asks for findings on what to prescribe,
  and the usual credibility bar still applies.

## Recommendation

**Adopt all three.** If only one, take (a).

## What was applied (2026-12-16)

Skills: claude-system@198bf07, +88 words in curate (335 → 423) and +59 in digest (452 → 511). Filter:
`scripts/digest_filter.py`, with `tests/test_digest_filter.py` (`make test`).

**Two changes from the proposal.**

- **The file stays open instead of `NOTES.md` carrying the paper.** `/digest` drops anything outside its window
  and any ID already in the repo, so a paper carried only in `NOTES.md` would never come back. The nightly
  `/curate` already picks up open files.
- **The filter skips a paper only if it has its own entry here.** Until now any mention counted, so a paper that
  another note merely cites looked already read. This changes no hit in either week below.

The script also does the arXiv harvest, so a digest no longer rebuilds either half.

**Filter replay** against the title lists in the two digest sessions' transcripts:

| | 12-07 | 12-14 |
|---|---|---|
| Hits the digest saw | 605 | 513 |
| Reproduced from a fresh harvest | 602 | 511 |
| Not reproduced, all revised on arXiv since | 3 | 2 |
| New hits, nearly all indexed after the digest ran | 27 | 16 |
| Added by the harness lane | 2 | 1 |

The lane adds 2612.00693 (the leaderboard audit named above) and 2612.06385 (*HARNESS-SHIFT*) on 12-07, and
2612.14434 (*SATO*, a scheduling harness) on 12-14. The proposal said 4 for 12-07. That was wrong: the other two
have a domain term in the title, which the lane does not waive.

**Dry run on the 12-07 material.** One run per cell, by subagents on throwaway copies of the repo as it stood
before the 12-08 curate:

| | Old skill text | New skill text |
|---|---|---|
| Abstracts readable | Freehand ingested; no theme decision | Freehand ingested; harness theme decided and recorded |
| No network | five papers declined on a mention, Model or Scaffold? among them; Freehand "undecided", so file left open; HarnessTax declined; no theme decision | all seven mention-only papers `not assessed`, file left open; HarnessTax ingested as the theme's strongest |

The digest write-up under the new text gave Freehand its own line, including the reversal on weaker models.

Limits: with abstracts readable the old text rescued Freehand too, so wording is not the only thing that decides
this. The subagents also loaded today's `CLAUDE.md`, where harness design is already in scope, which favours the
harness papers in both columns.
