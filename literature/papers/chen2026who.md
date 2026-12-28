---
kind: paper
title: "Who Is Watching Now, LLM or Human? How People Supervise AI Agents Once Approval Is Automated"
authors: ["Zihan Chen", "Di Zhu", "Lei Nico Zheng"]
institutions: ["Stevens Institute of Technology", "University of Massachusetts Boston"]
year: 2026
venue: "arXiv 2612.36092 (cs.HC), v1 2026-12-22, preprint, 27 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.36092"
code_url: null    # no analysis code or codings released; the dataset, SWE-chat (arXiv 2604.20779), is public
citations: null
source: "raw/papers/chen2026who.pdf"
added: "2026-12-28"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/permission-gate-as-architecture]]"
  - "[[concepts/intent-level-briefing]]"
  - "[[concepts/refusal-cost-symmetry]]"
tags: ["claude-code", "auto-mode", "permission-prompts", "approval-fatigue", "human-oversight", "swe-chat", "field-data", "refusals", "specification", "mixed-initiative", "difference-in-differences", "bypass-mode", "content-coding", "unattended-runs"]
---

# Who Is Watching Now, LLM or Human? How People Supervise AI Agents Once Approval Is Automated

## TL;DR

Logs of 88,787 Claude Code tasks (public SWE-chat data, January to September
2026) show what developers do when the agent asks permission. They refuse
rarely: about **3.5% of 12,693 inferred file-edit requests** (p.10). When they
type something with a refusal, it is mostly direction: of 437 texts, **64%
redirect the work and about 5% mention a danger** (p.11–12). Read against the
session, **88% of 280 redirecting texts state a requirement no earlier prompt
had stated**, and 69% choose among options that would have worked (Table 6,
p.14). So a permission prompt is also a place where the task gets specified.

Auto mode's classifier blocks ordinary commands 5.7 times less often than
people refused them (1.7 vs 9.7 per 1,000 calls, p.14). That is a **raw
comparison of two rates**, not a matched one, and the authors say the two "do
not see the same calls". After 47 developers moved to auto mode, tasks with a
refusal fell 2.3 points from 4.0%, and the paper could not find where the lost
requirements went (Table 8, p.16).

## Claims

- A permission request does two jobs: authorize the step, and give the person
  an occasion to say how the work should go (§6.1).
- The second job depends on being asked. The same people almost never
  intervene where the system does not ask (§5.1).
- A classifier can take over the first job, not the second, because the
  requirement was not in the conversation for it to read (p.19).
- Evaluate automated approval on the chances people keep to guide work, as
  well as on hazards caught (§6.4).

## Methods

- **Where the sessions come from.** SWE-chat: sessions that developers
  recorded while working in open-source repositories and chose to share. Only
  Claude Code sessions are kept: 10,322 sessions, 579 repositories, 1,142,417
  tool calls, 22 Jan to 4 Sep 2026. A task runs from one typed prompt to the
  next. 72% of tasks carry a developer identifier (489 people); intervals
  resample 724 developers or repositories (p.5).
- **How a refusal is inferred.** The harness writes a fixed message when a
  person declines a call, **or cancels it while pending; the log cannot tell
  the two apart** (p.7). The paper calls this a "refusal marker". Requests
  themselves are not logged. For file edits only, a request is inferred when
  the result took at least one second (unheld edits take 0.05 s) or carries a
  marker; moving the threshold from 0.5 to 5 s gives 94.8–96.7% approval
  (p.7, p.10). For commands no request count exists, so rates are per
  *issued* call.
- **Classifier blocks.** A second fixed message: 338 blocks in 263 tasks. 137
  calls held because the classifier could not be reached are set aside (p.7).
- **Content coding.** Four codings, each done twice "independently", κ =
  0.80–0.98 on the main codes. An episode shows the first prompt, the five
  most recent, the proposed step, the text, and what the agent did next (p.8).
- **Adoption.** Stacked difference-in-differences around each switcher's first
  auto-mode task, against developers who had not adopted, eight weeks either
  side (p.9).

## Results

- **Refusals per 1,000 issued calls (Table 3, p.11).**

  | Action | Person, default mode | Person, accept-edits | Classifier, auto | Person, auto | Person, bypass (cancels only) |
  |---|---|---|---|---|---|
  | File edit | 13.5 | 0.4 | 0.1 | 0.1 | 0.2 |
  | Ordinary command | 9.7 | 7.1 | 1.7 | 0.9 | 1.7 |
  | Outward-facing | 13.0 | 15.2 | 10.5 | 1.7 | 1.4 |
  | Destructive | 25.1 | 12.2 | 13.0 | 2.3 | 4.1 |

- **Being asked is what matters.** 37 developers or repositories with ≥100
  edits in both modes refused 11.4 per 1,000 held edits and 0.3 per 1,000
  unheld ones (p.10).
- **How the 5.7× is built.** Ratio 0.18 [0.10, 0.27], default-mode people
  against the auto-mode classifier: different developers, months and command
  mixes. The nearest thing to a match: the switchers' own refusals before
  (9.8) against blocks on their work after (2.1), lower for 21 of 27. For
  destructive and outward-facing commands the ratio is 0.69 [0.43, 1.42], so
  no difference is shown (p.14).
- **71% of default-mode refusals carry no text** (668 of 944). New
  specifications are 12% of all refusal markers in that mode (p.13).
- **Danger is rare in the text.** A danger is the main point in 5 of 437
  texts; any mention is 16 or 23 depending on the pass (p.12).
- **Where refusals concentrate.** Staging and committing: 20.5 per 1,000,
  against 6.8 for other ordinary commands (p.12).
- **The agent complies.** Its next relevant action follows the text in 86% of
  episodes and goes against it in 2% (Table 6).
- **After a decline (Table 7, p.15).** The agent issues another call in 4% of
  cases after a bare refusal, 86% after a refusal with text, and 74% after a
  classifier block, there with no new instruction.
- **People also type while approving:** 122 texts, 58% of them directions; one
  developer or repository accounts for 48% (p.8, p.14).
- **Adoption (Table 8).** Refusals −2.3 points (SE 0.6); refusals with text
  −0.8 (0.3), from 51 tasks by 9 switchers to 15 tasks by 4. Interruptions
  −0.1 (0.5), plan feedback 0.0 (0.3), corrections afterwards +1.4 (2.7) on a
  base of 42.4%. Tasks with 30 or more tool calls rise 5.6 points, on a trend
  that began before the switch (p.17).

## Critique / open questions

- **The abstract is accurate, and the 5.7× needs its context.** The
  abstract's wording ("than people declined them") invites reading it as the
  classifier missing things. It is not that: edits skip the classifier, allow
  rules differ, and most human refusals were about preference. Two adjustments
  shrink it (our arithmetic): within switchers it is 9.8 / 2.1 = 4.7×; and
  the human count includes cancellations, which run at 1.7 per 1,000 even
  where nobody is asked, leaving about 8.0 / 1.7 = 4.7×.
- **Who did the coding is not said.** "Coded twice, independently" and
  "coding pass" appear throughout, with no mention of whether the coders were
  authors, hired annotators or a language model. With no human check
  described, κ between passes shows consistency, not validity. The 64%, 88%,
  69% and 86% all rest on it.
- **"Not given before" means not in the prompts shown.** Only the first and
  five most recent prompts are shown; for the 153 episodes with full history
  the figure is 90%. More serious: a requirement in CLAUDE.md or an earlier
  session counts as new (p.21). So 88% is an upper bound on what was truly
  unstated.
- **The refusal texts come from few people.** 280 episodes from 60 developers
  or repositories; the switchers' typed refusals come from 9 people.
- **The null on displacement is weak.** The intervals allow a rise in
  interruptions as large as the fall in typed refusals (p.17), and the
  corrections interval (−3.9 to 6.8) could hide all of it. An exploratory
  split has corrections up 7.3 points (SE 3.6) among frequent refusers (p.18).
- **No outcome is measured.** Nothing says the work got worse in auto mode.
- **Selection.** People who publish their sessions, on open-source code.
- **Beside [[literature/papers/yang2026explicit]].** They fit closely. Yang et
  al. find that checkers miss out-of-scope actions because the scope was never
  stated, and that one scope sentence fixes it. Here is the field evidence
  that people often state such things only when shown the step.
- **Beside [[literature/papers/salle2026benchmarks]].** Same dataset: process
  and scope instructions are what compaction drops most. Those are also what
  developers type at refusals. They are late to arrive and first to be lost.

## Trust signals

- **Credibility:** 3 — university group, unreviewed preprint, no code or
  codings released and coders unidentified; raised by a public dataset, a
  careful adoption design with eleven alternative specifications, and claims
  that stay within the data.

## Follow-up

- **Relevance:** 4. The first field measurement in the graph of what an
  approval prompt carries besides safety, on the harness this box runs.
- **For this box (our inference).** Scheduled chains here run with
  `bypassPermissions`, and the remote-control server with `auto`.
  - **Applies directly:** the bypass column. Nobody is asked, so no
    requirement can surface mid-run, and unattended there is no interruption
    either. What the prompt or skill leaves open, the agent decides.
  - **Does not apply:** the classifier results. In bypass mode there is no
    classifier, so neither its blocks nor its misses describe our cron jobs.
  - **What to do with it:** put the things people type at refusals into the
    brief: preferred approach or tool, what to leave out, and order (tests
    before commit). Commits drew the most refusals, so the commit rules in the
    global CLAUDE.md are worth their space.
  - Have an unattended run list the choices it made among workable options, so
    the person can object afterwards.
  - When a hook blocks a step, say what to do instead. Without text the agent
    either stops or finds its own way round.
- **What would change this note:** the coders identified and a human
  validation of the "not stated earlier" code; CLAUDE.md contents included in
  that check; an experiment that varies preview, pause and reply separately;
  a measure of rework after the switch to auto mode.
- **Candidates** (cited, not in the graph): Ji et al. 2026 (stress test of
  auto mode, arXiv 2604.04978); Remedios et al. 2026 (red-teaming auto mode,
  arXiv 2609.19587); Qu et al. 2026 (Overeager coding agents, arXiv
  2605.18583); Salerno et al. 2026 (permission decisions, arXiv 2610.06047).
