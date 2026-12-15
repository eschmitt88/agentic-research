---
kind: paper
title: "Do AI Agent Teams Earn Their Keep? What Recursive Collective Intelligence Can Take Over from Human Oversight"
authors: ["Zihan Chen", "Di Zhu", "Lei Nico Zheng"]
institutions: ["Stevens Institute of Technology", "University of Massachusetts Boston"]
year: 2026
venue: "arXiv 2612.09314 (cs.HC), v1 2026-12-06, working paper (23 pages with appendix)"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.09314"
code_url: null    # No analysis code, audit codes or episode table named. The underlying dataset, SWE-chat (Baumann et al., arXiv 2604.20779), is public.
citations: null
source: "raw/papers/chen2026do.pdf"
added: "2026-12-15"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/hierarchical-delegation]]"
  - "[[concepts/pass-at-k]]"
  - "[[concepts/agent-native-memory]]"
tags: ["field-study", "observational", "claude-code", "subagents", "delegation", "human-oversight", "swe-chat", "next-message-verdict", "llm-labels", "label-noise", "equal-budget-ladder", "retry-curve", "ask-again", "detection-vs-direction", "instruction-files", "claude-md", "auto-memory", "recursive-collective-intelligence", "selection-on-observables"]
---

# Do AI Agent Teams Earn Their Keep? What Recursive Collective Intelligence Can Take Over from Human Oversight

## TL;DR

A field study of Claude Code. The authors take 45,471 episodes (one
developer prompt plus all the agent's work until the next one) from 463
developers, and read the developer's next message as the verdict. Episodes
where the agent used subagents draw 1.8 points fewer failure reports than
comparable solo ones, on a mean of 8.8%. Corrections do not detectably fall.
A solo agent allowed a second try, with the developer's complaint in hand,
ends without a failure or rejection 97.0% of the time. One delegated try does
so 93.1% of the time.

Three limits decide how much to take from it.

1. **The verdict is a noisy label.** It comes from a 9B model that was right
   on 67% of 98 human-labelled prompts. The paper does not say so; we found it
   in the dataset's own paper.
2. **The "ask again" result compares two scored tries with one.** It is
   observed, but the paper never reports a delegated start that is also asked
   again. The claim that the costs are equal is an estimate.
3. **The result on notes is about files Claude Code loads by itself**
   (`CLAUDE.md`, memory, skills), from the first edit an agent made to them. It
   rules out a large average benefit. It does not test handoff notes.

## Claims

- Delegated episodes draw "about a fifth fewer failure reports than comparable
  solo episodes" (abstract).
- Corrections "do not detectably fall, even when subagents' briefs carry more
  of the developer's words".
- "A lone agent that the developer asks again resolves more tasks at the
  estimated cost of one delegated attempt."
- "Notes that agents write for later sessions do not lift those sessions."
- The reading: teams take over part of *detection* (finding that work is
  broken), not *direction* (saying what the person wanted). Agents cannot check
  against criteria the person has not stated (Proposition 1).
- The right yardstick for a team is "the person's option to ask again".

## Methods

- **Data.** SWE-chat: sessions that developers chose to log to public
  repositories, January to September 2026. Only the Claude Code sessions are
  used. The main sample needs a labelled next prompt and an identified
  developer, which takes 63,137 episodes down to 45,471. 6,040 (13.3%) contain
  a hand-off to a subagent.
- **Who delegates.** The agent decides, not the person. The opening prompt asks
  for subagents in 4.5% of delegated episodes. So the selection problem is what
  the *agent* chooses to hand off.
- **The verdict.** Each next prompt already carries a label from the dataset:
  failure report, correction, rejection or no pushback. A language model
  assigned it. Other outcomes:
  - a keyword match on the next prompt, with no model involved;
  - whether the episode's last test run or last tool call failed.
- **Label audit.** 311 hand-backs were recoded from a written codebook, with
  words that reveal delegation masked. A second coding covered 99 of them. The
  paper does not say who or what the coders were.
- **Making the two groups comparable.** There is no randomization. The paper
  uses:
  - a regression with effects for developer, month, request intent, label of the
    episode's own prompt, position in session, permission mode and model, plus
    prompt length;
  - the same within one session;
  - a "decision point" comparison: each first hand-off against every episode
    still working alone at the same tool call, with similar history;
  - a sensitivity check on unobserved selection (Oster).
- **The ladder**, from [[literature/papers/he2026recursive]]. Rung 1: beat one
  solo attempt. Rung 2: beat solo episodes in the same budget bin. Rung 3: beat
  a solo agent that is asked again.
- **Notes.** A repository (for memory files, a developer within a repository)
  counts as treated from the first session *after* an agent's first recorded
  edit to a file that later sessions load. Those files are instruction files,
  memory files, skills, commands and subagent definitions. Edits to README files
  and `docs/` pages, which are not loaded, are the control.

## Results

- **Rung 1 (Table 2).** Failure reports, in percentage points:

  | Comparison | Delegated minus solo | s.e. |
  |---|---|---|
  | Developer effects only | −2.93 | 0.40 |
  | Full controls | −1.79 | 0.34 |
  | Within session | −1.39 | 0.38 |
  | Decision point | −1.4 | 0.3 |
  | Decision point, within session | −1.0 | 0.3 |
  | Keyword outcome, no model labels (mean 6.4%) | −1.1 | 0.3 |

  Last test run failed: +0.3 (s.e. 0.8). Last tool call failed: −0.3 (0.2).
- **Detection, not direction (5.3).** Relative to their means, failure reports
  change by −20% (95% CI −27.7 to −12.6) and corrections by +1% (−2.9 to +5.0).
- **Rung 2 (Table 3).** The gap is 1.7 to 2.4 points within bins of time, steps
  or tokens. Solo episodes that spent more did no better.
- **Rung 3 (5.5).** 40,227 task starts, 5,571 delegated. Solo starts are
  reweighted to the delegated mix of intent, position and own-prompt label.

  | Resolved | Delegated, 1 try | Solo, 1 try | Solo, up to 2 tries |
  |---|---|---|---|
  | No failure report or rejection | 93.1% | 91.0% | 97.0% |
  | No pushback at all | 48.2% | 45.8% | 64.4% |

  Delegated minus solo with two tries: −3.9 (−4.7 to −3.2) and −16.2 (−18.0 to
  −14.2). Counting second tries only when they stayed solo gives −3.6 and −14.5.
- **Cost of a delegated episode**, as a multiple of a comparable solo one: 4.4×
  time, 6.3× steps, 2.2× tokens (a lower bound), 2.0× for the lead agent alone.
  The break-even is 1.36×.
- **What the team saves.** 0.0185 failure reports per task (s.e. 0.0055), one
  per 54 tasks. Over all pushback the saving vanishes (−0.012 messages, s.e.
  0.040).
- **Where it pays.** Nothing in a session's first two episodes (−0.1, s.e.
  0.6), then 2.5 points more from the third on (s.e. 0.7). No detectable
  difference by kind of hand-off, codebase size or how full the context is.
- **Notes (Table 5).** Change after an agent's first edit. The 95% intervals are
  ours (estimate ± 1.96 s.e.):

  | First agent edit of | Failure reports (points) | 95% CI |
  |---|---|---|
  | `CLAUDE.md` | +1.5 | 0.1 to 2.9 |
  | Memory files | 0.0 | −1.0 to 1.0 |
  | Skills, subagent definitions | +0.1 | −1.7 to 1.9 |
  | Any loaded file | +0.8 | −0.4 to 2.0 |
  | Documentation, not loaded (control) | +0.8 | −0.8 to 2.4 |
  | Shared file, no request detected | +2.3 | 0.5 to 4.1 |
  | Shared file, developer asked | +1.0 | −0.8 to 2.8 |

  - The last two differ by 1.3 (s.e. 1.3), so they are not told apart.
  - After a first memory edit, episodes run 14.8 log points longer (s.e. 6.3).
  - After a first `CLAUDE.md` edit, a session's first episode sends fewer scouts
    (−4.9 points, s.e. 2.1). It does not read less (+11.8 log points, s.e. 6.1).

## Critique / open questions

- **The labeller is weak, and the paper does not say how weak.** It says only
  that the dataset's authors "validated their labels against human coding". We
  opened the SWE-chat paper (arXiv 2604.20779, App. F, Table 8 and Fig. 33):
  - The pushback labels come from Qwen-3.5-9B, picked over a better model for
    cost. Accuracy over the four classes is 0.67, against gold labels by two of
    the dataset's authors.
  - In its 98-prompt confusion matrix, 18 of 20 predicted failure reports were
    right, and 18 of 27 real ones were found. Only 18 of 36 predicted
    corrections were right. It found none of 4 rejections.
  - It reads the whole earlier transcript, so it is not blind to delegation.
  - That is the published version. The release used here is newer and may have
    been relabelled.
- **The audit agrees that labels are noisy and cannot confirm the gap.**
  - κ = 0.84 is agreement between the two *codings*, not between label and coder.
  - About 69% of labelled failure reports were coded as failures. Implied
    failure rates are 17.3% solo and 12.6% delegated, against labelled 9.2% and
    6.3%. So the label finds roughly 35% of coded failures (ours).
  - The audit's own gap is −4.7 points with an interval of −12.7 to +3.5.
  - Most of that gap, about 4 points, comes from one cell pair: corrections coded
    as failures, 21% against 12% (ours, from the rounded table). At about 40
    items per cell, that is a handful of messages.
- **"Direction does not fall" rests on the noisiest label.** Only 51% of
  labelled corrections were coded as redirections, and 36–39% were coded as
  *accepting* the work. Noise like that pulls a real effect toward zero. In
  absolute terms the interval is about −1.3 to +2.2 points (ours, on a mean near
  44%). The fall in failure reports was 1.8. The claim holds for relative
  change, not for number of messages.
- **Comparability is good on history and weak on difficulty.**
  - Controls cut the gap from 2.9 to 1.8, then to 1.0 in the strictest version.
    None of them directly measures how hard or how checkable the request is.
  - The verdict is missing more often after delegation (17.6% against 13.2%).
    The authors' trimming scenario runs from −3.5 to +1.8, which includes zero.
    With adjusted trimming it is −3.2 to −0.6.
  - Failing tests and tool errors do not move. The gain is in what developers
    say.
- **The ask-again comparison is partly built in.** A second scored try can only
  add to the first.
  - The solo arm goes from 91.0% to 97.0%, so a retry rescues two thirds of
    failures. If delegated failures were rescued at that rate, two delegated
    tries would reach about 97.7% (ours). The paper does not report that arm.
  - What is shown is narrower and still useful: *starting solo and asking again
    if needed* beats *delegating once and stopping*.
- **Observed or modelled?** Both tries are real, logged attempts, with solo
  starts reweighted. The cost equality is modelled. Regression ratios say a
  delegated attempt costs at least two average solo attempts in time, steps and
  tokens, and the paper assumes a second try costs the same as a first. The
  elapsed-time caps are measured: within 30 minutes, 70.1% against 89.7%.
  - This errs in the team's favour on machine cost. Only 9% of solo starts need
    a second try, so the solo policy averages about 1.09 attempts (ours).
  - It errs against the team on human cost. The second try needs a person to
    read, judge and write. The paper leaves that unpriced and says so.
- **The notes result is confounded and is about one kind of note.**
  - The event is the first edit *recorded from an agent*, not the creation of
    the file. "Before" can include a human-written or older `CLAUDE.md`.
  - Documentation that is not loaded shows the same +0.8. So the rise looks like
    projects ageing, or whatever makes people edit files.
  - Nobody checked what a note said or whether a later session used it.
  - The estimates do rule out a large average benefit: at most about 1 point of
    8.8 for memory files and 0.4 for any loaded file.
  - The +2.3 for unrequested notes is one of many comparisons, uncorrected, and
    does not differ from requested ones.
- **The theory came partly after the data.** The authors say the split between
  detection and direction was formed after the first results, and that
  Proposition 1 "makes no prediction of its own".
- **Against the digest entry (item 20).**
  - Summary: at the text. All numbers are right. "Notes written for later
    sessions" needs its scope: files Claude Code loads at startup, after the
    first agent edit, on average.
  - Why: the text is below it. "Equal-cost comparison" is an estimated average
    cost, with one scored try against two. "Bears on handoff files" overreaches,
    because handoff files were not in the measured set. "Observational, with
    inferred verdicts; working paper" is right.

## Trust signals

- **Credibility:** 3. Two university groups, no code released and no peer
  review, but a public dataset, a careful design and openly stated limits.
  - For:
    - Several routes to the rung 1 result, including one with no
      model labels.
    - The audit masks delegation, and its wide interval is reported.
    - The authors state which ideas came after the data.
  - Against:
    - The label model and its 0.67 accuracy are not disclosed.
    - The coders are not described. In the same authors' earlier census,
      [[literature/papers/chen2026auditing]], a first pass assisted by a
      language model overstated the result until humans recoded it.
    - The abstract states the notes and ask-again findings without their scope.

## Follow-up

- **Relevance:** 4. The first field data in the graph on native subagents in
  Claude Code, the harness this box runs. It gives
  [[concepts/hierarchical-delegation]] a size for the everyday gain, and adds a
  human-in-the-loop baseline to [[concepts/pass-at-k]]. Not 5: observational,
  noisy verdicts, coding and not research.
- **Checks to run if artifacts appear.**
  - Delegated starts allowed two tries.
  - Rung 1 with labels from a stronger model.
  - The notes test split by file creation against later edits.
- **Candidates** (cited, not yet in the graph):
  - Baumann et al. 2026, "SWE-chat" (arXiv 2604.20779, COLM 2026). Three notes
    now rest on its labels or sessions.
  - Gloaguen et al. 2026, "Evaluating AGENTS.md" (arXiv 2602.11988). Cited here
    for "context files do not generally raise task success and add more than a
    fifth to inference cost". Several notes already list it as a candidate.
  - Tang et al. 2026, developer–agent misalignment in 20,574 sessions (EMNLP
    2026).
