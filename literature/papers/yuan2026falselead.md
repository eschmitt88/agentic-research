---
kind: paper
title: "FalseLead: Auditing Research Records for Reliable AI Self-Improvement"
authors: ["Xingdi Yuan", "Chang Su", "Zigeng Xu", "Raphael Tang", "Hyunwoo Lee", "Adam Vawda", "Emine Yilmaz", "Zhengyan Shi", "Yao Lu"]
institutions: ["Scalable Worlds", "University of Pennsylvania", "The Chinese University of Hong Kong (Shenzhen)", "University College London"]
year: 2026
venue: "arXiv 2612.23467 (cs.AI), v1 2026-12-14, technical report, 27 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.23467"
code_url: "https://github.com/Scalable-Worlds/falselead"    # Resolves (2026-12-21): 33 tasks, answer keys, judge prompt, grader. No audit outputs seen. Evaluation-only licence on the data.
citations: null
source: "raw/papers/yuan2026falselead.pdf"
added: "2026-12-21"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/verified-memory-writes]]"
  - "[[concepts/citation-anchoring]]"
  - "[[concepts/typed-claim-partition]]"
  - "[[concepts/hce-evaluation]]"
tags: ["record-audit", "lab-notebook", "experiment-log", "error-detection", "recall", "precision", "llm-built-reference", "llm-judge", "planted-errors", "natural-errors", "team-corrections", "repeated-runs", "coverage", "reasoning-effort", "claude-code", "codex", "qoder", "opus-5.5", "haiku-5.5", "gpt-6-sol", "gpt-6-astra", "fable-5.2", "qwen4", "harbor", "aws-trainium", "language-model-training", "benchmark"]
---

# FalseLead: Auditing Research Records for Reliable AI Self-Improvement

## TL;DR

A team kept a database of experiment notes while training a small language
model for a competition, with AI agents running and writing up the work. The
benchmark cuts it into 33 time windows. An agent reads one window plus all
earlier notes and reports up to 25 claims that would mislead a reader. The
best of six systems, Opus 5.5 in Claude Code, finds **38.9% of the known
problems per run**. Three runs together find 53.7%. All 18 runs of the six
systems find 84.6%.

What an auditor reports is mostly right. The judge calls 90% of Opus's
findings valid and 0.5% wrong, with most of the rest undecidable. So on this
evidence **an audit's hits can mostly be trusted and its silence cannot.**

The main caution is the answer key. Models found 59% of the problems, models
decided which ones count, and a model judged the reports. "No domain expert
has yet audited the reference set" (App. B.4). The key is also incomplete, so
recall is measured against known errors and not all errors.

## Claims

- Current models "still miss many errors in a single audit" (abstract).
- Opus misses nearly two thirds of the errors the team later corrected, though
  the record already held enough evidence for each (abstract, §6).
- Different runs and models find different errors. This "could provide
  supervision for training more thorough auditors" (abstract). Not tested.
- For an agent improving its own code, "a claim on which the next experiment
  depends still merits a direct check, even if the audit left it
  unchallenged" (§6).

## Methods

- **Record.** One team's notebook from the AWS Trainium Frontier competition,
  September to October 2026. Each window has 140–265 rows of mostly free text.
  The auditor sees no code, logs or later edits. Team members are co-authors
  (stated in the release's PROVENANCE.md, not in the paper).
- **Three classes (§2.1).** *Contradicted*: shown false by the record.
  *Unsupported*: a decision that goes beyond the evidence. *Not tested*: the
  run could not answer the question it claimed to.
- **Where the 834 problems come from (Table 2).**

  | Source | Count | Share |
  |---|---|---|
  | GPT-6 Astra, reading the notes | 391 | 47% |
  | The team's own later corrections | 187 | 22% |
  | Planted by Opus 5.5, one phrase changed | 153 | 18% |
  | Opus 5.5, noticed while planting | 103 | 12% |

- **How a problem was admitted (App. B.3).** Opus writes an argument from the
  files. Astra tries three times to refute it. It enters if at least two
  attempts fail. 834 of 896 candidates got in. This applied to every source,
  the team's corrections included.
- **Checks on admission (Table 5).** False accusations that the notes
  themselves answer: 1 of 99 admitted. A second look by Astra without the
  arguments agreed with 75 of 75 admitted problems. It also called **11 of 15
  rejected ones real**. Admitted problems sent through again: 86 of 93 passed.
- **Scoring.** Opus 5.5 is the judge. Recall is the share of known problems
  found, averaged over three runs and then over tasks. A valid finding outside
  the key gets no recall credit. Intervals resample tasks.
- **Prompt.** Check every row, and "a false accusation costs as much as a
  missed problem" (App. H).

## Results

- **Main comparison (Table 3; valid share from Table 11).**

  | System | Recall per run | Three runs together | Precision | Valid share |
  |---|---|---|---|---|
  | Claude Opus 5.5 | 38.9 | 53.7 | 99.4 | 90 |
  | Claude Haiku 5.5 | 30.3 | 48.9 | 87.1 | 66 |
  | GPT-6 Sol | 27.6 | 44.6 | 94.8 | 75 |
  | Qwen3.8-Flash (xhigh effort) | 25.8 | 44.9 | 90.0 | 72 |
  | Qwen4-Max | 23.5 | 40.0 | 97.1 | 87 |
  | GPT-6 Luna | 8.5 | 17.8 | 81.6 | 60 |

  Precision leaves out findings the judge could not settle, found already
  corrected, or matched to a rejected candidate. Valid share divides by all
  findings and is the safer number.
- **Recall by source of the error (Fig. 5).**

  | System | Planted | Found by Opus | Corrected by team | Found by Astra |
  |---|---|---|---|---|
  | Opus 5.5 | 51 | 49 | **37** | 28 |
  | Haiku 5.5 | 42 | 38 | 29 | 21 |
  | GPT-6 Sol | 20 | 15 | 31 | 28 |

- **More runs or more effort both help Opus (Table 16).** Low, medium, high,
  xhigh and max effort give 22.0, 35.6, 38.9, 43.7 and 50.8. A max run takes 28
  minutes. Three runs at high give 53.7 in about 57 minutes in all (our sum).
  Settings other than high had one run per task. Haiku gains nothing from high
  to max.
- **"Check every row" is cheap and works (Table 15).** The added note raised
  recall by 7.8 points for Haiku, 7.7 for Sol and 2.3 for Opus, at similar
  precision.
- **Arithmetic checks find nothing (App. G.2).** A script that recomputes
  stated two-number sums raised 3 flags, all false, and hit no known problem.
  "Most reference problems concern a discrepancy with another row, a run or a
  setting."
- **Larger models, one run per task (§4.1, §4.3).** Fable 5.2 reaches 41.4
  and Astra 62.3. Astra found 391 of the problems itself. On the other 443 it
  scores 50.2, against 48.2 for Fable and 47.5 for Opus.
- **A second judge changes recall little and validity more (Table 8, Table
  9).** With Astra judging, recall moves by at most 0.3 points. On valid,
  invalid or neither, the judges agree 83% of the time (κ = 0.49). Sol's
  valid share is 75% by one judge and 89% by the other.
- **Cost (App. A).** An Opus audit costs $4–5 and grading about $1.5.

## What gets missed

- **The paper gives no recall by error class**, although it labels every
  problem. It also reports no severity. So it does not say whether auditors
  miss wrong numbers, overreaching conclusions or tests that tested nothing.
- **What it does show is by source.** Opus finds half of the planted errors
  and just over a third of those that mattered enough for the team to
  correct.
- **Planted errors are a different mix (our count from the released keys,
  where id prefixes match the four source counts).** Unsupported conclusions
  are 14% of planted problems and 43% of natural ones. Not-tested problems are
  25% and 6%. Class and source move together, so the lower recall on natural
  errors may partly be a class effect.
- **Out of reach by design.** Errors that need code or logs, and errors no one
  has found.

## Critique / open questions

- **The key is model-made from end to end.** Opus proposes or argues every
  item, Astra vetoes, and Opus judges its own reports. The Astra re-score
  answers only the last of these. The checks show few false accusations get
  in. They do not show that a person would agree.
- **The key favours models like its makers.** Haiku leads Sol by about 22
  points on Opus's problems and trails by 6.6 on Astra's. The ranking below
  Opus depends on the mix of sources. The authors say so.
- **The team's 187 corrections are the best anchor, with limits.** Real people
  or agents later acted on them. But they were located automatically by
  "correction language", argued by Opus and filtered by Astra, which removed
  26 of 213.
- **The key is incomplete, so true recall is probably lower.** The judge
  accepted 947 valid Opus findings outside the key, more than the 854 that
  matched it (repeats across runs included). Most rejected candidates in the
  blind check looked real too. The number of distinct extra problems is not
  given.
- **84.6% is not something a user gets.** It pools 18 reports per task from
  six systems. That is about 264 findings per task, of which 15 were wrong and
  37 undecidable (our arithmetic from Table 11, duplicates included). No merged
  report was built or scored.
- **False alarms on a clean record are unknown.** Every window has at least
  nine known problems. No task asks what an auditor says when nothing is
  wrong.
- **"Enough evidence to identify each one" is a model's verdict** for the
  team-corrected errors too, not a human one.
- **The 25-finding limit binds** on 19 of 33 tasks. Dividing by at most 25
  gives Opus 42.9 instead of 38.9 (Table 6).
- **The title's claim is untested.** Nothing shows that an audit improves the
  next experiment. The authors propose that test (§6).
- **One team, one project.** Neighbouring windows share mistakes. The network
  ban was only a prompt instruction when the runs were made (§3.1).
- **How common errors are.** The 681 natural problems sit in 6,932 rows and
  name 1,048 of them, about 15% (our count from the release). This is one
  fast-moving notebook with windows picked for heavy analysis, so it is not a
  general rate.

## Trust signals

- **Credibility:** 3. Real records, tasks and answer keys public, two judges,
  intervals by task, and unusually open limits. Our recount of the keys gives
  the paper's totals. Held at 3: unreviewed, no human check of the reference
  set, and co-authors come from the team whose notes are used.

## Follow-up

- **Relevance:** 4. The closest measurement so far of what this hub and its
  downstream projects rely on: an agent reading back an ML experiment log and
  finding what is wrong in it. Not 5: it measures detection only, on one
  notebook, against a model-built key.
- **For this box (our inference).**
  - An audit of `NOTES.md`, experiment diagnostics or concept files is worth
    acting on when it flags something. A clean audit is not evidence that the
    file is right.
  - Before a costly run that rests on one recorded claim, check that claim at
    its source.
  - Two or three independent audits, or one at max effort, find clearly more
    than one at high. Ask for every row to be checked.
  - Do not judge an audit prompt only on errors planted by a model.
- **What would change this note:** people checking a sample of the key; recall
  by class and severity; a clean-window control; an arm where the team or an
  agent acts on the audit.
- **Related in the graph:** [[literature/papers/sun2026scipivot]] freezes
  project records before a human correction and asks models to choose between
  two given plans. Here the auditor must find the problem unprompted.
- **Candidates** (cited, not in the graph):
  - Luo, Kasirzadeh and Shah 2026 (PNAS, "The more you automate, the less you
    see"), where auditors found more failures with logs and code in view.
  - Zhuang et al. 2026 (arXiv 2608.05235), on auditable experiment records for
    industrial research agents.
