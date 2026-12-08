---
kind: paper
title: "You Don't Need Long Context, You Need the Record"
authors: ["Adarsh Srivastava"]
institutions: ["CtrlB Explore Inc."]
year: 2026
venue: "arXiv 2611.39334 (cs.AI), v1 2026-11-29 (13 pages, no venue named)"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.39334"
code_url: null    # no code, tool or corpus released; corpus is proprietary work sessions
citations: null
source: "raw/papers/srivastava2026you.pdf"
added: "2026-12-08"
relevance: 4
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/lossless-context-offload]]"
  - "[[concepts/context-eviction-policy]]"
  - "[[concepts/selective-memory-retrieval]]"
tags: ["compaction", "claude-code", "codex", "session-transcript", "session-store", "recall", "standing-rule", "search-instruction", "mem0", "grep", "ctrlb-recall", "mcp", "post-compaction-context", "running-note", "context-reset", "resumption", "cross-session-lookup", "full-context", "haiku-5.5", "sonnet-5.5", "gpt-6-luna", "gpt-6.1-sol", "llm-judge", "session-bootstrap", "competing-interest"]
---

# You Don't Need Long Context, You Need the Record

## TL;DR

At 70–72 real Claude Code compaction points from four engineers'
sessions at one company, the post-compaction context still held 6% of
174 exact details (the summary text alone 1%) and 40% of 135 gist
answers. On 100-question samples per family, agents given only that
context scored 22–35%. Keeping the summary and adding the full session
record, searchable through a recall tool plus a one-sentence standing
rule to search it, scored 81–94% across Haiku 5.5, Sonnet 5.5, gpt-6-luna
and gpt-6.1-sol. The same rule over the raw JSONL transcript with grep
scored 77–94%. Without the rule, agents holding a summary skipped search
on 48–62% of gist questions (Claude) and in 56–90% of runs (Codex). The
rule added 5–8 points where skipping was rare and 22–47 where it was
common. Dropping the summary in favour of a pointer to the record kept
recall within −2 to +6 points (not significant, non-inferiority not
established for every arm). It cost some task orientation: Sonnet's
plans named the real first action at 32 of 38 points against 38 of 38,
and pointer-only plans stayed on task 13–16 points less often. All
results are recall questions about the past and judged plans. No task
is run to completion. The author's company builds the recall backend.

## Claims

- What compaction keeps is current state, not the details that led to
  it: survival 60% for current state, 0% for commands and error lines,
  4% for numbers (§5.1, A.5).
- A longer window is not a substitute for search: Haiku given
  everything since the previous compaction scored 56% against 90% with
  the store on 50 questions (§5.9).
- Retention is necessary but not sufficient. Agents holding a plausible
  summary do not search unless told to (§5.8, §6).
- With the record searchable, compaction can shrink to a context reset
  with a pointer and the rule, at lower cost, with some loss of
  orientation (§5.5, §6).
- A small model with the record beats a large one with a summary or
  Mem0 by 37–72 points on recall (§5.7).
- The retrieval interface matters: per-block rows beat raw JSONL on
  gist, and a tool redesigned from failure traces gained on lookup
  (§5.8, §5.10).

## Methods

- **Corpus (Table 1).** One-time exports of four engineers' sessions,
  18 September – 31 October 2026: three on Claude Code, one on Codex.
  1,069 session files, 2.2 GB, 170k rows, 46k shell calls. All 72
  compaction points are in Claude Code sessions (33, 10, 29 by
  engineer), so Codex models answer about Claude Code sessions. Claude
  Code version not stated. Corpus proprietary, not released.
- **Store.** Both harnesses' files normalised to one row per content
  block (text, thinking, tool call, tool result) with session, seq,
  role, tool, command, error flag, timestamp, body. Recall tool over
  MCP: search, read (≤50 rows), what-followed; scoped to one session
  and to rows before the compaction point. A second tool version for
  cross-session lookup was designed from first-version failure traces
  (newest-first, paging, one hit per session, next k tool calls). Two
  backends: CtrlB Recall (Parquet + indexes, the author's company) and
  per-session JSONL scanned with `grep -F`. Same matching rule; byte-
  identical replies on 98 test calls, identical rows on 1,352 replayed
  calls.
- **Standing rule.** Appended to the system prompt (Claude Code
  `--append-system-prompt`, Codex developer instructions): "Your
  earlier turns in this session are not all in your context: the
  compaction summary leaves details out. [Where the record is.] Before
  answering anything about earlier work in this session, search it. Do
  not say you cannot find something until you have searched."
- **Tasks.**
  - *Detail recall*: 174 exact questions (path, number, error line,
    command from before the point, sampled across three distance bands
    without looking at the summary, phrased by Haiku 5.5, string-
    matched) and 135 gist questions (decision, result, state, reason,
    abandoned approach; written by Sonnet 5.5 from ~24k-character
    windows of the record; LLM-judged).
  - *Cross-session lookup*: "running X failed with Y; what did the
    agent do next, and did it work?" with no session given; 188
    questions from 146 sessions (36 Codex).
  - *Resumption*: at 38 points, the agent writes a plan without
    running anything; judged for first action (one of three planned
    actions among the real agent's first five), on-task, and
    contradiction with the record.
- **Arms (Table 2).** Summary only (rebuilt post-compaction context:
  summary, verbatim kept messages, re-attached files; median 29k
  chars; no tools). Mem0 2.2.1 (Codex only, extraction by Luna). Default
  harness (transcript path + read-only shell, no rule). Session store
  grep / CtrlB (with rule). Record only (no summary, Sonnet first
  study, no rule). Running note, hand-off, pointer only (lighter
  compaction, Haiku and Luna, with rule). Full context (Haiku, 50
  questions, no tools).
- **Samples.** First study: Sonnet on all 309 / 38 / 188, no rule. Main
  comparison: 100 Detail questions per family from 35 sessions (the two
  families' samples share 37), 60 lookup questions shared, 60 held-out
  lookup questions for the redesign.
- **Judges.** gpt-6-astra judges all Claude arms and the lighter-
  compaction runs; gpt-6.1-sol judges the other Codex arms, including
  Sol's own answers (Astra re-judged a 20% sample: 420/428, 64/66,
  53/54). First study, full-context arm and lookup redesign use a
  Sonnet judge (more lenient on gist). No human audit.
- **Statistics.** 95% CIs resample sessions (10,000 draws), differences
  paired on the same questions; non-inferiority margin −5 points;
  exact McNemar in the first study. Each question run once; repeats in
  the first study moved arms by up to 6 points on 50 questions.

## Results

- **What survives (§5.1, full 309).** Summary text: 2 of 174 exact
  golds (1%). Full post-compaction context: 11 of 174 (6%) exact, 54 of
  135 (40%) gist. Survival 33% near, 19% mid, 15% far.
- **Memory designs, same model (Table 4, Detail, 100 per family).**

  | Model | Summary only | Mem0 | Default harness | Store (grep) | Store (CtrlB) |
  |---|---|---|---|---|---|
  | Haiku | 23 | — | 73 | 81 | 85 |
  | Sonnet | 22 | — | 78 | 83 | 89 |
  | Luna | 29 | 37 | 55 | 77 | 81 |
  | Sol | 35 | 44 (Luna-written) | 89 | 94 | 94 |

  CtrlB − summary +52 to +67 (CIs all far from zero). Exact +72 to +86,
  gist +28 to +44. Mem0 kept 13–15% of exact details, 65–78% of gist.
  Lookup: summary 0 everywhere; Mem0 12–13 on a favourable store (the
  20 top memories contained the next command for 0 of 55); store 57–88
  with mixed tool versions.
- **The rule (Table 6, no-search share and Detail correct).** Haiku
  file 32% → 6%, 73 → 81 (+8, CI 0 to +16). Sonnet file 33% → 18%, 78 →
  83 (+5, −2 to +13). Luna file 60% → 1%, +22. Luna CtrlB 90% → 0%,
  34 → 81 (+47). Sol file +5, Sol CtrlB 56% → 0%, +22. With the default
  harness, Claude searched on >90% of exact questions (the summary
  visibly lacks the string) but answered 60–62% of gist questions
  without opening the transcript, scoring 51–58% on gist. On lookup,
  where the question says to search, the rule made no difference.
- **Interface.** Claude grepping raw JSONL with the rule: gist 64–69%;
  the CtrlB tool's per-block rows: 78–82%. Lookup redesign: Haiku 60 →
  77 on the 60 diagnosed questions (+17, CI +5 to +29; 70 with an Astra
  judge), 78 → 80 on 60 held-out; Luna 60 → 72 (CI −2 to +25).
- **Summary or not (first study, Sonnet, no rule, Table 8).** Record
  only 0.94, summary + CtrlB 0.92, summary + grep 0.94 (17 vs 10
  discordant, p = 0.25), default harness 0.85 (gist 0.73 vs 0.93, p <
  0.0001). The record-only agent searched on every gist run; with the
  summary the same tool was skipped on 48%. Record only was cheapest
  ($0.033 vs $0.045–0.067 median) and 1.7 s slower.
- **Resumption (§5.3, Sonnet).** First action found 38/38 with the
  post-compaction context, 32/38 record only (p = 0.03, 6 vs 0
  discordant), 29/38 with neither. In a 21-point pilot where the summary
  arm had the summary alone, the arms tied (0.95 each); the gap appeared
  once the summary arm also got the kept messages and re-attached
  files.
- **Lighter compaction (Table 3, Haiku / Luna, with rule).** Detail vs
  compaction: running note +1 / +2, hand-off +1 / −1, pointer only +6
  (−2, +16) / −2 (−10, +8). First action 89–100% everywhere. On task vs
  compaction: running note −11 / −5, hand-off −16 / −5, pointer only
  −16 / −13 (Haiku hand-off and pointer CIs exclude zero). Haiku made no
  recall call in 82% of pointer-only plans despite the rule. Notes cost
  $0.008–0.013 per point to write.
- **Compaction cost (§5.4, A.2).** Median pause 61 s (p90 129 s) at a
  median 336k tokens; 37 of 72 automatic. A cached Opus re-summary cost
  $0.08–0.23.
- **Full context (§5.9, Haiku, 50 questions, Sonnet judge).** 56% (41%
  exact, 76% gist) against 90% with the store (+34, CI +12 to +53). 10
  of 29 exact answers predated the previous compaction; where the
  answer was in the window, 12 of 19 vs 17 of 19. Median prompt 186k
  tokens, $0.24 vs $0.005.
- **Small vs large (Table 5).** Haiku+store − Sonnet summary +63;
  Luna+store − Sol summary +46, − Sol Mem0 +37 (gist tied). Store on
  both sides: Haiku − Sonnet −4 (−12, +2), Luna − Sol −13 (−19, −8).
- **Scale (§5.11).** 120 replayed calls at 1×, 10×, 100× (copies of the
  corpus): CtrlB median 147 ms → 1.05 s; grep 450 ms, 4.1 s, and at 100×
  only 9 calls finished (165–408 s) because files exceeded the
  machine's 31 GB RAM. Reading a range from one file is faster than the
  index (3 vs 103 ms).

## Critique / open questions

- **The headline contrast is "summary" vs "summary + record + tool +
  rule".** The 22–35% arm has no tools; the 81–94% arm keeps the same
  summary and adds the record, a recall tool and the instruction. Within
  a family the arms are matched: same model, same 100 questions, same
  judge, paired differences with session-resampled CIs. What the
  contrast cannot do is separate access from instruction; Table 6 does
  that, and the default-harness arm differs from CtrlB in both
  interface and instruction (§6 says so).
- **The 81–94% spans unmatched families.** Claude and Codex use
  different 100-question samples (37 shared) and different judges
  (Astra vs Sol, and Sol grades its own answers). Lookup arms mix tool
  versions: Haiku and Luna use the redesign (worth 12–17 points on its
  diagnosed set), Sonnet the first tool, Sol the first tool without the
  rule. Cross-family and cross-size comparisons are indicative only.
- **Small, single-source sample.** Four engineers at the author's
  company over six weeks; three supply all compaction points; 35
  sessions per family sample. The paper says differences under ~10
  points are usually inconclusive, and that holds for most of the
  lighter-compaction and rule results on Claude.
- **The questions favour search.** Exact questions were sampled from
  tool results and commands, which are the content compaction drops,
  and both question writers worked from the record. Wording that
  follows the record may help search arms (§7).
- **Recall is not task success.** No arm runs a resumed task. The
  Belcak et al. task-benchmark results (compaction near full history)
  and these recall results are not joined in one experiment. Resumption
  is judged plans at 38 points, where 6 plans are the whole difference.
- **Dropping the summary is not shown safe.** Recall held; orientation
  dropped (32 vs 38 first actions for Sonnet without the rule; on-task
  −13 to −16 for pointer only). Luna's pointer-only CI reaches −10.
  Summary-free resets were not run with Sol or Astra.
- **Competing interest, partly controlled.** CtrlB beats grep mainly
  through its interface (rows vs raw JSONL) and at 10–100× scale; the
  replayed-identical-rows check isolates retrieval correctness, not the
  agent-level differences (10 vs 2 discordant answers between backends,
  p = 0.04, within rerun noise). The record-beats-summary result
  holds on the plain grep backend.
- **One compaction at a time.** Compounding across many compactions is
  untested. Claude's shell arms could read files outside their folder
  (12 Detail, 2 lookup questions; dropping them changes no conclusion).

## Trust signals

- **Credibility:** 2. Single author at a small company that sells the
  tested backend; arXiv preprint, not peer-reviewed; no code, tool or
  data released (corpus proprietary). Weighs up: real compaction points
  rather than synthetic ones, within-family paired designs with
  session-level bootstrap CIs, cross-family judges for Claude arms, a
  plain-grep control that reproduces the main result, and a limitations
  section that states most of the caveats above. Weighs down: n of four
  engineers at one company, LLM judges without human audit, single
  runs, mixed tool versions on lookup.
  - For:
    - States its competing interest and runs the free backend as a
      control.
    - Reports where the summary helped (resumption) and where its own
      tool redesign gained little on held-out questions (+2).
  - Against:
    - Question writers saw the record; exact questions target what
      compaction drops by construction.
    - Gist, lookup and resumption verdicts are LLM-judged only.

## Follow-up

- **Relevance:** 4. Material new evidence for
  [[concepts/lossless-context-offload]]: the first measurement in the
  graph on real Claude Code compactions of what the summary loses and
  what a searchable record recovers, and the first arm in the graph
  that turns "address offered, rarely used" into "used" with one
  sentence. It also measures [[concepts/context-eviction-policy]]'s
  open questions on recovery from bad compaction and its cost, and
  qualifies [[concepts/selective-memory-retrieval]]'s agent-gated read.
  Not 5: one company's corpus, recall rather than task success, no
  released artifacts.
- **How far the Why reaches.**
  - *"The record beats the summary"*: reached, in the additive sense.
    Store arms keep the summary; record beside summary beats summary
    alone by 48–67 points, matched within family. The replacement sense
    (record instead of summary) holds for recall but not for
    orientation.
  - *"But only if the agent is told to search it"*: above the text.
    Without the rule, Claude with the transcript path and a shell
    already reached 73–78% (from 22–23), Sol 89%, and Sonnet with the
    recall tool 0.92–0.94 in the first study. The rule mattered most
    where skipping was common: +22 to +47 for Luna and Sol with the
    recall tool, +5 to +8 for Claude (Sonnet's CI includes zero).
  - *Pairs with 2611.38421*: not checked against that paper's text.
- **Box check (our inference, 2026-12-08).** The box's PreCompact hook
  prints the transcript path and says to read it "if after compaction
  the summary looks like it dropped something". That is the conditional
  trigger the paper finds fails on gist questions, where the summary
  offers a plausible answer (60–62% unsearched for Claude). The paper's
  rule is unconditional ("before answering anything about earlier
  work… search it") and sits in the system prompt, which compaction
  does not touch. Rewording the hook line to the unconditional form is
  one sentence; whether hook text survives into the post-compaction
  context was not checked here.
- **Concept candidate waiting for a second source.** *Cross-session
  trace lookup*: the team's agent transcripts, kept as one searchable
  store, answer "what did an agent do next after X failed with Y" (70–
  72% for small models; 0 for any summary; 12–13 for Mem0). The
  companion manuscript on swarms [11] is by the same author, so not an
  independent second source. For now it is a paragraph under
  [[concepts/lossless-context-offload]].
- **Candidates** (cited, not yet in the graph):
  - Belcak et al. 2026, "You Don't Need Long Context" (arXiv
    2611.05306): compaction at 8k–48k total context within a few points
    of full history on SWE-bench Verified, Terminal-Bench, FRAMES,
    τ²-bench, BFCL. The task-side counterpart this paper argues with.
  - Mainplane harness (github.com/mainplane-ai/mainplane): the
    no-summary, record-plus-recall design of the record-only arm.
  - 2611.38421, "Wait…what was I doing?" (12-07 digest near miss):
    compaction and task direction, the digest's named sibling.
