---
kind: paper
title: "State in Plain Words: How Language Reshapes Work Across LLM Agent Handoffs"
authors: ["Yiheng Sun", "Huifei Wang", "Yancheng Zhu", "Zhenyu Li", "Zebin Zhao", "Yifan Yuan"]
institutions: ["Shenzhen University"]
year: 2026
venue: "arXiv 2612.40097 (cs.CL), v1 2026-12-24, preprint, 30 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.40097"
code_url: null    # none named; the six source corpora are public
citations: null
source: "raw/papers/sun2026state.pdf"
added: "2026-12-28"
relevance: 4
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/file-as-bus]]"
  - "[[concepts/typed-claim-partition]]"
  - "[[concepts/context-eviction-policy]]"
  - "[[concepts/verified-memory-writes]]"
tags: ["handoff", "summaries", "claim-status", "state-drift", "hardening", "omission", "decision-reversal", "no-rerun-baseline", "llm-judge-panel", "no-human-validation", "peer-votes", "plan-commitment", "open-items", "structured-handoff", "over-caution", "update-conditions", "retrieval", "post-hoc-model-selection"]
---

# State in Plain Words: How Language Reshapes Work Across LLM Agent Handoffs

## TL;DR

One model call decides from a full record; another writes a ~220-word handoff
from it; a fresh reader decides from the handoff alone. Over 360 tasks and
four small models (1,440 handoffs), a panel of LLM judges finds an unwarranted
change in a claim's status in **16.8%** of handoffs, and the reader's choice
differs from the full-record choice in **29.0%**, or **32.7% (117 of 358)**
where all queried topics can be recovered (p.5).

**There is no rerun baseline for that 32.7%.** The paper never reports how
often the same model, given the full record twice, disagrees with itself. The
"reversals" are also not mostly damage: in that subset 60 correct an error and
43 introduce one, so accuracy *rises* from 70.4% to 75.1% (Table A7, p.25).

The more useful findings are about caution. Handoffs push readers toward
waiting: accuracy goes up 9.8 points on tasks where waiting is right and down
21.9 where proceeding is right (Fig. A7, p.25). A structured handoff with a
warning about open items does both more strongly: joint accuracy 74.0% vs
55.2% for prose on restricted tasks, and **12.5% vs 45.8%** on cleared ones
(Table A12, p.28).

## Claims

- A handoff can keep every topic and still change the decision (§4.2).
- What the writer conveys and how the reader uses it are separate; the same
  text is used differently depending on the cue beside it (§5).
- A correct decision to wait can hide a failure to revise when evidence
  arrives (§6.2).
- What a system keeps and when it shows it to a reader are different
  questions (§7.3).

## Methods

- **Tasks.** 120 each from software engineering (SWE-PRBench, SWE-bench Lite,
  MAST-Data), peer review (PeerSum) and policy or deliberation (τ-bench,
  QMSum). Three actions each. The reference says wait or reject on 197 tasks
  and proceed on 163 (p.4). References vary in quality: a recorded editorial
  decision for PeerSum, a rule applied to a summary for QMSum (Table A4, p.23).
- **Models.** DeepSeek-V4-Flash, Qwen3.8-Flash, GLM-5.3-Flash and
  MiniMax-M3.1-Flash, **chosen as the primary panel after seeing results**
  (p.13). No Claude model. Temperature 0 for decisions "where supported"
  (p.30).
- **How a status shift is labelled.** For each task three claims from the
  record are tracked. Up to three LLM judges, from families other than the
  writer's, compare handoff and record, and label status as preserved,
  clarified, justifiably revised, unwarrantedly weakened or strengthened, or
  unclear. Their quotes are checked by code. A handoff is flagged when a
  majority of responding judges agree on the direction for the same claim
  (p.4, p.24).
- **How that is validated.** Only by agreement between judges: 75.6% pairwise
  on status, Gwet's AC1 0.74. When one judge flags a shift, a second flags the
  same claim **32.8%** of the time (Table A6, p.24). "We lack independent
  human annotations for validation" (p.13).
- **"Full topic recall"** is keyword matching: an answer to each of three
  probes hits at least two groups of related terms. It "can earn full recall
  without reconstructing each tracked claim" (p.4).
- **Structured handoff (JGHP).** Claims stored with status, scope, sources and
  update condition; a claim closes only when a reviewer quotes new evidence;
  any open claim puts a warning at the top (p.10).

## Results

- **Which way claims shift.** Hardening, 12.6% of handoffs, is far more common
  than softening, 4.8% (Fig. 4A, p.5). 25.0% of tracked claims lose facts.
- **Reversals hardly depend on what the judges see.** 28.7% with no omission
  found, 29.2% with one or more; 31.3% (47/150) with full recall and all three
  claims judged intact; 41.3% (19/46) with full recall and drift (Table A7).
- **Votes and plans move readers with the text held fixed (Table A10, p.27).**
  Flipping a 3:1 vote from wait to proceed: −11.2 points [−20.0, −2.1].
  Calling a plan "scheduled" and not "candidate": the plan is chosen in 73.3%
  of cases, up from 54.6%, accuracy −0.4. Swapping "junior" for "senior" on
  the same advice: −0.4.
- **Few of the 15 rewriting effects are clear.** Among the main contrasts only
  repeating a caveat three times has a drift interval that excludes zero (−8.3
  points), and none has an accuracy interval that does (Table A9, p.26).
- **Checking against the source.** Reviewing a draft with the record cut drift
  by 9.2 points; giving a critic the record cut it from 20.8% to 13.0%.
  Neither improved decisions (p.7, p.9).
- **Failure to revise.** Of 80 restricted histories that were right to wait,
  18 failed only when the evidence said go, 17 of them by repeating the
  earlier choice (p.9).
- **The warning is the active part.** Removing it raises joint accuracy on
  cleared tasks from 11.5% to 31.2% and lowers it on restricted tasks from
  70.1% to 62.5% (Table A15, p.29).
- **Readers do not check that evidence is about their task.** Given a clearance
  that belongs to another task, prose readers who handled the right one well
  resisted the wrong one in only 25 of 92 cases (p.10).
- **Re-retrieving old passages hurts once the matter is settled.** BM25 on top
  of the structured handoff: 93.8% → 77.1% (p.11).
- **The full record still wins:** joint accuracy 67.5% against 47.9% for prose
  and at most 50.4% for any handoff format, at 2,407 against about 210 words
  (Table A15).

## Critique / open questions

- **The missing rerun baseline matters.** We searched the text and appendix:
  no repeat of the full-record decision is reported. Worse, for 1,152 of the
  1,440 pairs the full-record decision was reused from earlier runs while the
  reader was run fresh (p.30), so any drift in the service adds to the count.
  Some of the 32.7% is ordinary instability. How much cannot be known; a rough
  guide is that swapping only a job title beside the same text changed 25 of
  240 choices, 10.4% (Fig. 6, p.7). The true effect of the handoff is probably
  well above zero and below 32.7% (our inference).
- **The abstract's causal reading is not shown.** Reversals are as common when
  claims are judged intact (31.3%) as overall (29.0%). So the paper does not
  show that status shifts *cause* reversals. Its better evidence is the
  fixed-text experiments.
- **"All queried topics remain recoverable" oversells the check.** It is two
  keyword groups per question. In the paper's own PeerSum example, full recall
  sits beside omissions in all three tracked claims (p.5).
- **The 16.8% is a soft number.** Low positive agreement, no human check, and
  382 of the 1,198 unflagged handoffs unresolved on at least one claim. It
  could move either way.
- **The abstract leads with the rarer error.** "A requirement may become a
  suggestion" is softening. An open question becoming a conclusion is the
  common one, and it is concentrated in peer review (25.0% of PeerSum).
- **The structured-handoff gain depends on the models.** +18.8 points in the
  panel chosen afterwards, +6.1 over all twelve configurations; on
  GPT-6.1-Terra it falls from 75.0% to 0.0% (Table A17, p.30).
- **No correction for multiple comparisons** (p.30), and §§5–7 rest
  mostly on the same 30 tasks (60 for the fixed-text and warning studies).
- **Beside [[literature/papers/chu2026when]].** Chu et al. find unsupported
  permissions or restrictions in about 1–2% of summaries against a known
  ledger. The 16.8% here covers any change in certainty, scope or source, on
  natural text, by judge vote. The two rates are not in conflict; they count
  different things.
- **Beside [[literature/papers/khezresmaeilzadeh2026claim]].** There the
  agent's record outweighs the observation. Here readers repeat the earlier
  choice despite sufficient evidence. Both say a written judgment is hard to
  dislodge.

## Trust signals

- **Credibility:** 2 — one university group, unreviewed preprint, no code or
  data link; labels by LLM judges without human validation, primary models
  picked after the results, and no rerun control for the headline. The authors
  disclose the missing human labels and the model choice plainly, and report
  sensitivity checks.

## Follow-up

- **Relevance:** 4. Handoffs are how every session on this box passes work on,
  and the paper measures a cost that structured handoffs hide: they make the
  next reader over-cautious.
- **For this box (our inference).** `NOTES.md` "Next" lists, `/wrap` entries
  and briefs to subagents are handoffs of this kind.
  - Mark each open item as **blocking or not**, and for what. An unlabelled
    list of open items reads as a list of blockers.
  - Write what would settle an item ("closed when X passes"), and remove it
    from the list when settled. Do not list a finished request as pending.
  - Watch for hardening: keep "one run suggests" from becoming "we found".
  - Say "proposed" or "decided" on purpose. Readers follow a "scheduled" plan
    whether or not it is right.
  - Give the reader the path to the source record. The full record beat every
    handoff format.
- **What would change this note:** the full-record decision run twice, to give
  the baseline; human labels for status shifts; the same tests on Claude
  models with file access to the record.
- **Candidates** (cited, not in the graph): Sun et al. 2026 (When "must"
  becomes "maybe", arXiv 2608.24569, same group); Wang et al. 2026 (Facts
  without rules, EMNLP Findings 2026); Li et al. 2026 (task takeover across
  handoffs, arXiv 2610.36523); Ou et al. 2026 (instruction drift across
  agents, arXiv 2612.21020).
