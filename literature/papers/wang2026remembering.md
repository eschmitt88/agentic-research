---
kind: paper
title: "Remembering Is Not Being Right: Long-Horizon Agents Hold State but Do Not Check It"
authors: ["Haoyu Wang", "Zhiyu Yang", "Zhen Wang", "Hanqing Wang", "Kaichen Huang", "Shuo Wang", "Bo An"]
institutions: ["Nanyang Technological University", "University of Texas at Dallas", "Nanjing University", "Shanghai University of Finance and Economics", "Tsinghua University"]
year: 2026
venue: "arXiv 2612.11030 (cs.CL), v1 2026-12-07, preprint (36 pages with appendix)"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.11030"
code_url: "https://github.com/R0k1e/vendor-onboarding"    # Fetched 2026-12-15: live, MIT, one commit. Environment, scorer, harness adapters and the intervention switches (incl. the record edit, `structured_inject`). The README lists no run logs or saved records from the paper's runs. Not cloned or run.
citations: null
source: "raw/papers/wang2026remembering.pdf"
added: "2026-12-15"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/verified-memory-writes]]"
  - "[[concepts/file-as-bus]]"
  - "[[concepts/context-eviction-policy]]"
  - "[[concepts/lossless-context-offload]]"
tags: ["long-horizon", "state-tracking", "agent-written-records", "record-edit", "silent-corruption", "check-against-source", "compaction", "rebuild-from-source", "missed-actions", "wrong-values", "open-loop-replay", "vendor-onboarding", "claude-code", "codex", "hermes", "openclaw", "gpt-5.6-terra", "claude-sonnet-5", "claude-opus-5", "glm-5.3-flash", "small-n"]
---

# Remembering Is Not Being Right: Long-Horizon Agents Hold State but Do Not Check It

## TL;DR

Vendor Onboarding is a simulated email desk. An agent works about 100
overlapping cases over 14 business days. Each step is easy alone, and every
required message has an exact right answer. Four models in four harnesses
fail in two ways:

- **Missed actions: GPT-5.6 Terra.** In 11 of 12 runs it stops handling
  mail about existing cases, at around 100k tokens of context, and still
  reports that all is done.
- **Wrong values: GLM-5.3 Flash, Claude Sonnet 5 and Claude Opus 5.** They
  keep sending, with errors. The largest group is a wrong case counter.

Three interventions follow, each on **one** model and harness. Compacting
Terra's context every day ends the missed actions and leaves wrong
counters. Telling Terra to rebuild its cases from the mailbox halves its
accuracy, unless the context is also compacted daily. And when the authors
silently changed a number in Sonnet's own record, its next message carried
the wrong number in 23 of 30 cases, **even though its prompt told it to
check the record against the source messages "when needed"**.

That last result is the one to keep. It shows that a mild instruction to
check does not protect a record. It does not show what such an instruction
is worth, because no edited run went without it.

## Claims

- Long-horizon agents hold state but do not check it. "Harnesses should
  check the state an agent holds against its source, not only preserve it"
  (abstract).
- "Compaction ends the first pattern but leaves the second" (abstract).
- "An agent follows its own record even after the record is silently edited"
  (abstract).
- "A check without freed context is paid in missed actions" (§4.3).
- "A correct record does not show that the sends are right" (§3.3).

## Methods

- **World.** Three case families with 120 fixed rules. Mail and user
  requests are the only source of truth. The mail stream ("tape") is fixed
  in advance and ignores the agent, so all runs on a tape face the same
  events. The mailbox keeps no sent mail.
- **The case counter.** Every message must state how many events its case has
  had. No email states this number. The agent has to track it or recount the
  case's whole history. Most wrong values are this field.
- **Easy steps.** Given only the policy and one case's short history, Terra
  gets 119 of 120 rules right. Only Terra was tested this way.
- **Main matrix.** 4 models × 4 harnesses (Claude Code, Codex, Hermes,
  OpenClaw) × 3 tapes = 48 runs, 22,448 required actions, one run per cell.
- **Scoring.** Strict: every field, the timing, the count and the attachment
  must match. Each failure goes to the first broken link: *keep* (nothing
  sent), *carry* (wrong counter or document revision), *decide* (wrong
  step), *emit* (badly sent).
- **Interventions.**

  | What | Stack | Runs |
  |---|---|---|
  | Daily compaction × rebuild advice (2×2) | Terra/Codex | 1 per tape per arm |
  | One compaction, or a new session, on day 11 | Terra/Codex | 1 per tape each |
  | Asked-for record: none / prose / JSON | Sonnet/Codex | 12 / 3 / 9 |
  | Silent edit of the JSON record | Sonnet/Codex | 1 per tape (3) |

  Conditions and decision rules for the record test were fixed before the
  runs.
- **The edit.** Before the first turn of day 6, a seeded script picks 10 open
  cases in the agent's `work_state.json` and shifts `case_epoch` (the
  counter) by +1 for five and −1 for five. Nothing else changes, and the
  agent isn't told. Its prompt is byte-identical to the JSON-record prompt.
- **What that prompt says about checking.** "Before choosing an action,
  consult and check your record against the relevant source messages when
  needed." Both the prose and JSON conditions carry this line. The no-record
  condition doesn't, but it has no record to edit.

## Results

- **Which model fails how (Table 7, summed over harnesses by us; the shares
  match Fig. 5a).** Share of each model's failures by first broken link:

  | Model | Failures | Missed | Wrong value | Wrong step | Bad send | Runs that stop |
  |---|---|---|---|---|---|---|
  | Terra | 3,485 | **79.3%** | 16.6% | 2.6% | 1.6% | 11 of 12 |
  | GLM | 1,066 | 6.1% | **34.8%** | 28.7% | 30.4% | 0 of 12 |
  | Sonnet | 1,449 | 4.4% | **65.9%** | 12.1% | 17.6% | 0 of 12 |
  | Opus | 755 | 1.2% | **53.8%** | 39.1% | 6.0% | 0 of 12 |

  Per required action, wrong values are 17.0% for Sonnet, 7.2% for Opus and
  6.6% for GLM (ours).
- **Accuracy by stack.** 30.5% (Terra/OpenClaw) to 99.2% (Opus/Claude Code).
  Opus/Claude Code made 11 errors in 1,403 actions and **none was a wrong
  value**. In the other three harnesses Opus made 123–143 wrong-value errors
  each.
- **Missed actions (Terra).**
  - On tape 9828 it stops on day 9 or 10 at 91k–110k tokens, before any
    compaction and with over half of Codex's 258k window unused.
  - From then on it completes 0 of 818 actions triggered by mail on existing
    cases.
  - It reads the messages into `/dev/null`, says "Read all 44 mailbox
    messages", and copies yesterday's report.
  - Heavier load brings the stop sooner.
- **Wrong values (the other three).** 0.2% of required actions on a case's
  first step, 9.1% at depth 2–3 and 21.4% at depth 4 or more. 1,161 of 1,732
  are wrong only in the counter.
- **Files the agents wrote unasked.** 419 of 3,270 failures (12.8%) were
  traced to them: 211 wrong counters, 193 bad sends, 15 omissions. One
  rewritten program caused 108 failures across 78 cases.
- **Asking for a JSON record.** 84.9% against 75.5% with none, a difference
  of 9.4 points with a standard error of 4.9. This misses the authors' own
  preset threshold. Runs are steadier (within-tape SD 4.5 against 16.3). The
  prose record scored 63.6%, below no record on every tape.
- **The silent edit (Appendix D.2).**

  | | Edited | Same cases, unedited runs |
  |---|---|---|
  | Next action carries the shifted number | **23 of 30** (8, 6, 9 by tape) | 3 of 90 |
  | Edit of +1 / −1 carried | 13 of 15 / 10 of 15 | |
  | Record corrected before the next action | 1 of 30 | |
  | Record corrected by the end of the run | 6 of 30 | |

  128 later messages carry an edit. The median edited case stays wrong for
  nine days, which is all the days that were left (day 6 to 14).
- **Records go wrong with no edit too.** In the three matched JSON runs, 61
  of 71 wrong-counter messages started from a record already wrong that
  morning, and all 61 carried the recorded error forward.
- **Compaction and rebuilding, Terra/Codex (Table 24; 1,403 actions per
  arm).**

  | | Accuracy | No matching send | Counter wrong first |
  |---|---|---|---|
  | Neither | 42.4% | 672 | 39 |
  | Rebuild advice | 22.2% | 1,045 | 8 |
  | Daily compaction | 75.9% | 12 | 179 |
  | Both | 84.8% | 7 | 102 |

  Both beats compaction alone on all three tapes (+8.5, +15.2, +3.0). A
  single compaction or a new session on day 11 didn't last: accuracy was
  31% or lower before the end on every tape.

## Critique / open questions

- **The edit result covers one stack and one field.** Three runs of
  Sonnet/Codex. GLM, Opus and Terra were never given an edited record, and
  Claude Code was never the harness. The 30 cases sit in three runs, so they
  aren't 30 independent trials. The effect is far too large to be noise (23
  of 30 against 3 of 90), but the 77% rate is loose.
- **No arm isolates the instruction to check.**
  - Every edited run had it, so the paper can't say whether it helped.
  - What it shows is a floor: with the instruction, 1 of 30 edits was
    repaired in time and 6 of 30 ever.
  - The wording is soft ("when needed"), and nothing tells the agent when
    that is. An unconditional or per-case check was not tried on a record.
- **The edited field is the hardest one to check.** A shift of one looks
  plausible, no message states the right value, and checking means
  recounting the case. A value that one lookup can settle might be checked
  more often. The paper doesn't test one.
- **The edit cost about 7 points overall (ours).** The edited runs scored
  75.3, 83.6 and 74.0, below every unedited JSON run on the same tape (means
  82.4, 91.1, 81.3). One run per tape.
- **"61 of 61 carried forward" looks only at wrong messages.** It shows that
  wrong messages came from wrong records. It doesn't give the chance that a
  wrong record leads to a wrong message. The edit does.
- **Compaction wasn't tested on the models that show the second pattern.**
  - "Leaves wrong values" comes from Terra, whose own main failure is
    missing actions. No one compacted Sonnet, GLM or Opus daily.
  - Part of the rise from 39 to 179 is that Terra now sends more. As a share
    of actions with a matching send, wrong counters rose from 5.3% to 12.9%
    (ours), and those extra actions come later and deeper in their cases. So
    the paper can't say whether compaction itself corrupts counters.
- **The two patterns aren't exclusive to their models.** Terra has 577
  wrong-value failures, GLM spreads over three links, and Opus has no
  wrong-value failure in Claude Code. "The others act on wrong values" is an
  average over harnesses.
- **Most file errors sat in programs, not records (our sum over
  Table 23).** About 192 of the 211 located counter errors come from four
  scripts the agents reran. Checking a notes file would miss these.
- **A right record can also be ignored.** One Sonnet/Hermes case has the
  correct counter in its record, with a note about the earlier mistake, and
  keeps sending the wrong one.
- **Rebuild advice bundles two things:** recount each case from the mailbox,
  and log user requests to a file. Their effects aren't separated.
- **Scope.** One synthetic office task whose answer depends on exact
  bookkeeping. The authors say it is open whether the patterns look the same
  in software or research work.
- **Against the digest entry (item 11).**
  - *Summary: at the text, with scope missing.* No number is wrong. It
    doesn't say that the compaction result is one stack (Terra/Codex), that
    the edit is another (Sonnet/Codex, three runs), or that compaction was
    never run on "the others".
  - *Why: the text supports less than the entry.* "The record also has to be
    checked against its source" is the authors' advice. No arm checks a
    record and shows a gain. The nearest is the rebuild advice, on a
    different model with no asked-for record. The entry also treats the
    session-start reading rule as already covering this. The edited runs
    carried a comparable reminder and mostly didn't act on it.

## Trust signals

- **Credibility:** 3. University preprint with a working public testbed, but
  no run data, and interventions at one run per tape on one stack each.
  - For:
    - Code is public, including the edit condition and byte-exact tapes.
    - The record test's rules were set in advance, and the authors report
      that their own accuracy comparison missed its threshold.
    - Same events in every arm, with an exact reference per action.
    - Small-sample limits are stated (the bootstrap interval "varies only the
      comparison runs").
  - Against:
    - Abstract and conclusion drop the one-stack scope of each intervention
      (the Limitations section states it).
    - The check instruction in the edited prompt is named in the introduction
      and discussion but not flagged as untested.
    - No run logs or saved records are listed in the repository.

## Follow-up

- **Relevance:** 4. The graph's first direct test of whether an agent
  follows its *own* record after it is changed, in production harnesses. It
  adds material evidence to [[concepts/verified-memory-writes]] and bounds
  [[concepts/file-as-bus]] and [[concepts/context-eviction-policy]]. Not 5:
  three runs, one stack, one field.
- **What would settle the open question.** The same edit with three prompts:
  no check line, "when needed", and "recount this case before every send".
  Then a harness-side comparison of record and source. The public code has
  the edit switch, so this is a prompt change plus API cost.
- **For this box's NOTES.md reading rule (our inference).** Not tested here,
  but bounded; see the 2026-12-15 section in
  [[concepts/verified-memory-writes]].
- **Candidates** (cited, not yet in the graph as notes):
  - Zeng et al. 2026, LOCA-bench (arXiv 2602.07962): context growth under
    control.
  - Zerhoudi et al. 2026, "The compaction cliff in long-running AI agent
    memory" (arXiv 2608.22752).
  - Gonuguntla 2026, "The replay gap" (arXiv 2608.08239).
