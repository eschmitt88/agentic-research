---
kind: paper
title: "Self-Induced Livelock in LLM Agent Harnesses"
authors: ["Xin Xu", "Yuxiang Liu", "Yang Liu", "Jiayu Lu"]
institutions: ["Carnegie Mellon University", "San Francisco State University"]
year: 2026
venue: "arXiv 2612.29384 (cs.SE), v1 2026-12-17, preprint, 50 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.29384"
code_url: null    # "being prepared for public release", on request until then (Data availability)
citations: null
source: "raw/papers/xu2026selfinduced.pdf"
added: "2026-12-21"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/context-eviction-policy]]"
  - "[[concepts/harness-prescription]]"
  - "[[concepts/lossless-context-offload]]"
  - "[[concepts/budget-as-ceiling]]"
  - "[[concepts/file-as-bus]]"
tags: ["compaction", "livelock", "compaction-loop", "working-set", "compaction-threshold", "retained-tail", "guard-reset", "circuit-breaker", "progress-monitor", "scripted-model", "registered-predictions", "issue-mining", "pi", "hermes", "opencode", "codex-cli", "openclaw", "openhands", "claude-code-issues-only", "gpt-5-mini"]
---

# Self-Induced Livelock in LLM Agent Harnesses

## TL;DR

Compaction can throw out a file the next step needs. Reading it again sets
off another compaction, which throws out a different one. The authors
replaced the model with a script that only re-reads missing files, and got
**all six harnesses they tested** to loop this way. **Every loop used a small
or badly set window** (4K–64K tokens). At 200K or more (65K for Codex) the
same harnesses finished without compacting. With a real model, GPT-5-mini
looped in 11 of 40 runs in one harness, 2 of 40 in another and 0 of 40 in a
third, always below a reference setting and never above it.

**Claude Code was not run.** It appears only in the study of GitHub issues.
The useful part is the rule: fixed prompt + summary + everything the next
step must see at once has to fit under the compaction trigger.

## Claims

- Harnesses can force a loop that even a perfectly cooperative model cannot
  leave (§1, §4).
- The boundary can be predicted from source code plus one calibration run
  (§5.2).
- Safeguards fail because they are missing, are reset by the loop itself, or
  do not look at task progress (§5.1, Table 4).
- A monitor outside the harness can stop loops, but slow progress can look
  the same as a loop (§6, §9).

## Methods

- **Scripted model.** A local server asks for the first missing file, writes
  the result once all files are in one request, and never takes notes or
  guesses. Its summaries have fixed size and no file content (§5). So it is a
  worst case for the harness, not a typical agent.
- **Harnesses.** pi 0.99.1, Hermes (commit bddd22be), opencode 1.18.33, Codex
  CLI 0.159.2, OpenClaw 2026.9.7, OpenHands SDK 1.50.0.
- **Tests of the boundary.** 549 development runs, then 62 predictions
  committed before the runs on new file counts or sizes. One run per point.
- **Real model.** GPT-5-mini compares 3 accounts of about 8,000 tokens each
  (10 in Hermes), at 0.5, 0.8, 1.25 and 2 times a scripted reference setting,
  20 task instances each, in pi, opencode and Hermes (§5.4).
- **Monitor ("governor").** A proxy that stops a session after K = 3
  compactions without new tool output or a new write (§6).
- **Issue study.** 6,011 filtered issues from 20 harnesses, screened by a
  language model (§3).

## Results

### Which harness looped, where, and is that a default?

From Table 3 and App. C. The paper calls these "selected settings" and does
not list the defaults. The last column says what we could establish.

| Harness | Setting that looped | How it ended | Default? |
|---|---|---|---|
| pi | 40K window, 16,384 reserve, 20,000 tail | Livelock: 2,731 compactions in 180 s | **Reserve and tail are pi's defaults** (its docs, below). The 40K window is a choice |
| Hermes | 64K context, one-shot | Livelock: 132.1M input tokens in 240 s | No. 64K is the smallest it accepts (§5.4) |
| opencode | 8K window; also 30K with a provider hard limit | Livelock, 180 s each | No. At 8K the usable space is zero |
| Codex CLI | Compaction limit of 4,000 tokens | Livelock: 1,269 compactions in 180 s | No. Below its own fixed prompt of about 8,500 |
| OpenHands | 16,384 window; also 25K in goal mode | Stopped at its limit of 500 steps (10 × 500 in goal mode) | No. 16,384 is the smallest it accepts |
| OpenClaw | 40K window with a provider hard limit | Stopped at its limit of 32 attempts | No. In a separate sweep the default configuration finished from 56,800 up (App. D) |

- **"Livelock" here means the authors' timer ended it.** The four true loops
  hit 180–240 s limits. The authors argue persistence from hundreds of
  repeated cycles and from the code (§7.2).
- **Hermes depends on how it is started.** The chat command stops at 500
  iterations and the one-shot command does not stop. On its unattended
  platform a guard stopped it after 5 compactions and **reported completion
  with no result** (§5.1, App. C).
- **Files that fit still looped.** In pi the request with all three files is
  25,322 tokens in a 40K window. The largest one ever sent was 17,681 (§5.1).

### Claude Code

- **Not tested**, neither scripted nor with a model. No result can be quoted
  for it.
- **In the issue study** it has 532 of the 2,452 loop-related issues, second
  to OpenClaw's 565. 85 of them are about compaction (Table 5). These are raw
  counts, not rates.
- **It already has the guards the other harnesses lack.** The authors'
  timeline lists a stop after 3 failed compactions (v2.1.76) and a stop when
  the context refills right after compaction three times in a row (v2.1.89)
  (Table 6). The paper does not test whether they work.
- **Its compaction-loop reports mostly fell after changes:** in 5 of the 6
  compaction changes with enough follow-up, e.g. 0.79 to 0.66 per 1,000
  issues after v2.1.89 (Table 6; count is ours).

### The boundary

- **Registered test: 60 of 62 outcomes matched.** All 50 in five harnesses, to
  the exact token. OpenHands got 10 of 12 (§5.2).
- **The rule in pi:** the window must be at least the reply reserve plus the
  context estimate after the last file is read, here 41,687 tokens. Or the
  kept tail must hold all the files: **raising it from 24,079 to 24,080
  tokens ended the loop** at the same 40K window (§4.2, App. D).
- **A session that has compacted once needs more room.** pi finishes fresh
  from 41,687 but a resumed session still loops at 42,082. In Codex, one
  4,000-token summary moves the boundary from 32,879 to 36,994 (§5.3).
- **Records of finished work can crowd out the next step.** With 20
  independent subgoals listed in the summary, pi did 8 and then looped. With
  the list in a progress file it did all 20 (§5.3).

### Real models

| Below / above the reference (40 runs each) | pi | opencode | Hermes |
|---|---|---|---|
| Loops | **11** / 0 | 2 / 0 | 0 / 0 |
| Correct | 21 / 39 | not given by side | 0 / 23 |

(§5.4, App. F.) In pi both differences have p < 0.001.
- **Real models can escape.** 20 of the 21 pi successes below the reference
  never had all three accounts in view at once.
- **Not looping is not success.** Hermes never looped below the reference and
  got none of 40 right.
- **The Codex setting that trapped the script did not trap GPT-6-luna.** At a
  4,000-token limit it compacted after every step and finished 3 of 3. With a
  declared 8,000-token window it looped in 2 of 2.

### Monitor

- On held-out settings it stopped 48 of 48 scripted loops and spared 48 of 48
  controls, forwarding 86.8–99.8% fewer tokens (§6.1).
- **On GPT-5-mini it stopped all ten pi runs at 0.8 of the reference.** In
  separate unguarded runs of the same ten tasks, six succeeded (§6.1).
- It also stopped 4 of 28 compacting control runs in development, all from
  one resumed session. K = 4 fixes that case (App. G).

### Issue study

- Loop-related issues rose from 34.6 to 88.3 per 10,000 between 2025Q1 and
  2026Q3. Compaction loops rose from 2.5 to 18.2 (§3).
- In a 60-issue audit by a language model, precision was 85.0% on a broad
  reading and 61.7% on a strict one.

## What a user can set

From the paper (§7.1, §5.3), as general rules:
1. Leave room under the trigger for the fixed prompt, the summary and all
   inputs of the next step together. Never set a limit below the fixed prompt.
2. Or keep a tail long enough to hold those inputs, if that still fits.
3. Test a resumed session, not only a fresh one.
4. Keep the list of finished work in a file, not in the summary.
5. Check that the result exists. Hermes and OpenClaw can report success
   without one.

Reading files in parts is **not** tested here. The rule treats each part as
another unit that must still be present.

From product documentation, read 2026-12-21, **not from the paper**:
- **pi:** `compaction.reserveTokens` defaults to 16384 and `keepRecentTokens`
  to 20000. The trigger is window minus reserve. `enabled: false` turns
  auto-compaction off. This is the current main branch, not version 0.99.1.
  So a pi user who points it at a model with a window near 40K gets this
  paper's looping configuration without changing anything (our inference).
- **Codex:** `model_auto_compact_token_limit` is unset by default and then
  uses the model's own value.
- **Claude Code:** the window is `autoCompactWindow`, `/autocompact` or
  `CLAUDE_CODE_AUTO_COMPACT_WINDOW`, with a minimum of 100K tokens. Current 1M
  models compact near 400K by default. When the context refills several times
  in a row it stops with "Autocompact is thrashing". The documented fixes are
  to read smaller chunks, use a subagent, or raise the window to 1M.

## Critique / open questions

- **How often this happens to real users is unknown.** The paper says so
  (§7.2). It shows that a configuration *can* trap a script. The one
  real-model grid is a synthetic task with GPT-5-mini, a small model.
- **The abstract picks the harness with the effect.** It gives pi's 11 of 40
  and leaves out opencode's 2 of 40 and Hermes's 0 of 40. The introduction
  gives only pi's as well.
- **"Let all 48 control runs finish" leaves out the bad news.** The controls
  are scripts. On the real model the monitor stopped ten of ten runs where
  about six might have succeeded. The abstract does not mention it.
- **"After each of 46 changes users reported the targeted loop type" sounds
  like the fixes failed.** Any later report counts. The rate fell after 13 of
  the 46 (§3), and 8 of those 13 are Claude Code changes (our count, Tables
  6–10). The authors say the counts cannot show how many loops were prevented.
- **132 million tokens were sent to the authors' own script**, not a paid API.
  It shows speed of waste, not a bill.
- **60 of 62 is a strong test of a narrow thing.** The script always reads
  whole files and the server counts four characters per token. Three of the
  six rules were revised in development. Boundaries moved by two tokens when
  Hermes's prompt carried a different date (§7.2).
- **The real-model reference comes from the script, on an earlier version of
  the task.** Recalibration moved it by under 4% (App. F). The authors have no
  independent timestamp showing it was set before the pilot.
- **Language models did much of the work:** issue screening, audit, coding,
  drivers, and deriving the boundary rules (§3, §5). Between-coder agreement
  on the main axis is κ = 0.72 after one codebook revision.
- **OpenClaw's fix is the cleanest causal result.** Removing the one line that
  reset the counter ended the loop after 3 compactions instead of 32. It is
  one run.

## Trust signals

- **Credibility:** 3. Predictions committed before scoring, exact versions,
  source lines for each cause, and limits stated plainly. Held at 3:
  unreviewed, no code released yet, one small model on one synthetic task,
  and an abstract kinder than the body.

## Follow-up

- **Relevance:** 4. Gives a mechanism and a checkable condition for the harm
  of early compaction that [[literature/papers/pan2026harnesstax]] measured on
  Claude Code (−24 points at 65K, a third of runs ended by its repeated-
  compaction guard). That link is our inference: neither paper tests it.
  [[literature/papers/mason2026missing]] saw the same thrashing in one real
  session, and [[literature/papers/khan2026token]] lists compaction-loop
  bills.
- **What would change this note:** the same script run on Claude Code at its
  100K minimum; loop rates on repository tasks; the released package.
- **For this box (our inference).** `autoCompactWindow` is already 1,000,000
  for every model here, far from any setting in this paper. The risk is with
  local models in small windows, and with long jobs that carry a growing list
  of finished work in the summary. Keep that list in a file. An unattended
  run should be judged by its output file, not by its exit status.
- **Related:** [[literature/papers/park2026when]] on loops that mistake
  stagnation for progress.
- **Candidates** (cited, not in the graph):
  - Bhardwaj et al. 2026 (Bounded Loops, arXiv 2609.27871): how resets defeat
    local limits.
  - Mohammadi et al. 2026 (arXiv 2608.16630): the working set of a coding
    agent on repository tasks.
  - Rafique and Bindschaedler 2026 (ClawVM, arXiv 2604.10352): conditions for
    avoiding re-reads.
