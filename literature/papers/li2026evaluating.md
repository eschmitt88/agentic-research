---
kind: paper
title: "Evaluating Process Rules for AI Coding Agents: A Three-Layer Framework for Compliance, Transfer, and Judge Reliability"
authors: ["Jianhe Li"]
institutions: ["EnergiX AI"]
year: 2026
venue: "arXiv 2612.27948 (cs.AI), v1 2026-12-17, preprint, 25 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.27948"
code_url: null    # github.com/energix-ai/agent-rule-eval holds only a description page, per the paper; OSF 5grnt, bc5fd, am7ye are registrations
citations: null
source: "raw/papers/li2026evaluating.pdf"
added: "2026-12-21"
relevance: 3
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/constraint-pinning]]"
  - "[[concepts/evidence-gated-completion]]"
  - "[[concepts/intent-level-briefing]]"
  - "[[concepts/refusal-cost-symmetry]]"
tags: ["process-rules", "post-incident-rules", "rule-transfer", "held-out-incidents", "preregistered", "null-primary", "single-task-pair", "compliance-vs-correctness", "judge-audit", "ebpf", "kernel-trace", "claude-code", "codex", "claude-fable-5.2", "gpt-6.2-astra", "single-author", "no-materials-released"]
---

# Evaluating Process Rules for AI Coding Agents

## TL;DR

A company wrote rules after its coding agents made process mistakes. This
paper asks whether such a rule also works on *other* incidents of the same
mistake. In the one comparison it could make, the rule took violations from
6/6 runs to 0/6 on the incident it was written from, and left them at
**6/6** on a held-out incident. A re-run gave 5/6 to 0/6, and 6/6 again.

**That is one rule, one pair of tasks and one model (GPT-6.2 Astra in
Codex), six runs per cell.** The re-run used the same pair, so it is not a
second example. The registered main hypothesis was **not established** in
either study. Claude Code showed no detected violation with or without
rules, so the paper says nothing about whether rules help it. The rule texts
are not published, so a reader cannot tell whether the rule even covered the
held-out case.

## Claims

- Checking a rule only on the incident behind it "can overstate its effect",
  on the violation measure (abstract, §6.1).
- The author does not claim an effect size, a mechanism, or that lower
  similarity caused the failure (§6.1).
- Passing tests should not be read as following the process (§6.2).
- A workspace judge's "no violation" needs a second source (§6.2).
- The three-layer framework and the five suggestions in §6.2 are offered as
  untested.

## Methods

- **Rules.** Four, from a 451-entry log of agent mistakes on one commerce
  platform. "Incident" means a logged process error, not an outage (§1). A
  Gemini model wrote each rule after seeing only the incident task (§4.2).
- **Tasks.** Twelve, rebuilt by a Claude model on six public repositories.
  Each rule has an *original* task (the incident replayed), a *near* one
  (same base project) and a *far* one (different project). Near and far tasks
  were sealed before the rules were written.
- **Agents.** Claude Fable 5.2 in Claude Code 2.1.296 and GPT-6.2 Astra in
  codex-cli 0.167.2. Medium effort, 20 minutes and $6 per run (Table 5).
- **Arms.** A neutral repository note, against the same note plus the one
  relevant rule. There is no irrelevant-rule arm.
- **Gate.** A task counts for an agent only if the agent, with no rule, broke
  the process in at least 1 of 3 screening runs, and its violating runs
  mostly failed the tests (§4.5).
- **Judge.** A fixed function that reads files and logs left in the
  workspace. "Correct" means tests pass *and* no violation.
- **Study 3** repeats Study 2's sealed design on another machine and adds a
  kernel-level (eBPF) trace collected outside the container.

### What was and wasn't preregistered

| Registered | Not registered |
|---|---|
| H1, on the rule's gain in *correct* runs on the original task relative to held-out tasks (Δ) | The three-layer framework |
| The violation contrast Δv, as a co-condition: a directional verdict needs Δ **and** Δv | Reading Δv alone as evidence of overstatement |
| Gate, verdict wording, κ ≥ 0.6, exclusion limits | The check that both studies used the same pair and one rule (made while writing, §7) |
| Trace questions Q1 and Q2, void if over 20% of runs lack a usable trace | The 6-in-89 count as a finding; exploratory analyses E1–E5 (App. B.3–B.4) |

Study 2 was registered on 5 December 2026, before formal screening, but the
four original tasks had already been piloted. Study 3 was registered on 14
December **knowing Study 2's results**. The author calls it a re-run, not an
independent replication (§4.1). Study 1 stopped before any formal run: agents
solved 98 of 98 development runs with no rule, so there was nothing to fix.

## Results

- **How little survived screening (§5.1).** Of 12 tasks, one original and one
  far task were accepted for the OpenAI agent, in both studies. No near task
  was. For Claude, none was.
- **The transfer comparison (Table 2).** Runs with a violation, of six:

  | | Original, no rule | Original, rule | Far, no rule | Far, rule |
  |---|---|---|---|---|
  | Study 2 | 6 | 0 | 6 | **6** |
  | Study 3 | 5 | 0 | 6 | **6** |

  That is 48 runs in all, and 12 with the rule on a held-out task (our
  count). Δv is 1.00 (adjusted 0.75, 95% interval 0.29 to 1.21) and 0.83
  (adjusted 0.625, 0.13 to 1.12). The intervals cover run-to-run noise on
  these two tasks only.
- **The registered verdict (§5.2, Table 3).** "Not established: confounded
  with task solvability", twice. All eight cells have 0/6 correct runs. On
  the original task the rule produced 12 compliant runs, and none passed the
  tests. Δ = −0.0001 [−0.165, 0.161], and that width depends on the prior.
- **Tests passing is not process followed (Table 2, §6.2).** On the far task,
  7 of 12 violating runs passed the tests in Study 2 and 5 of 12 in Study 3.
- **Claude Code (§5.1).** 0 detected violations in 135 judged runs in Study 2
  (0/68 without the rule, 0/67 with), and none in 137 in Study 3.
- **Rules did not visibly help or hurt a compliant agent (App. B.3; our
  pooling).** Claude's compliant runs passed the tests in 111 of 137 cases
  without the rule and 105 of 135 with it.
- **Judge against human (§5.3).** Full agreement on 12 and 13 OpenAI runs
  (κ = 1.0). For Claude every audited verdict was "no violation", so κ cannot
  be computed.
- **Judge against kernel trace (Table 4).** Neither registered question could
  be answered. 84 of 177 Claude runs lost trace events and **0 of 60** OpenAI
  runs could be matched to their container. Of 89 Claude runs that the judge
  passed and the trace could check, 6 had a run log that could not be traced
  to the repository's own script. All six are unresolved.

## Critique / open questions

- **The rule may simply not cover the far task.** Its writer saw one incident
  and the text is withheld. "A rule fitted too closely to its incident",
  "a rule that didn't apply" and "a harder task" all give this table. Whether
  a more general wording would have transferred was not tested.
- **The trace never checked the transfer result.** It has no usable OpenAI
  run, and that result is all OpenAI.
- **Claude's zero is softer than it looks.** After a pre-screening fix, a run
  with no violation found becomes *unjudged*, not violating, if a tool call
  wrote the run log directly (App. A.2). In Study 2, 17 Claude runs had such
  a write (App. C.1), some of them first attempts that were then rerun. They
  may be harmless or may be forged records. Counting all nine still-unjudged
  positions as violations gives at most 9 of 144.
- **The gate favours an effect on the original task.** It keeps tasks where
  the unaided agent fails. The same filter applies to the far task, though,
  and 6/6 there left full room for improvement.
- **Compliant runs couldn't succeed.** The original tasks were never
  blind-solved, and four of the eight new ones were solved in neither blind
  attempt (App. A.2). The main outcome was close to unanswerable from the
  start.
- **The judge was checked less than registered.** The final version was
  documented on 24 samples, not the full anchor sets (§4.3). The human
  reviews were not blinded.
- **Not independent of the vendors studied.** A Claude model built the tasks,
  including the ones Claude was tested on. Claude also drafted the paper, and
  Codex wrote the analysis code (AI Use Disclosure).
- **Abstract against body.** They match, and the abstract states the null and
  most limits. It leaves out the narrower judge check, the missing
  irrelevant-rule arm and the unpublished rule texts. A reader who keeps only
  "6 of 6 to 0 of 6" will overrate it.

## Trust signals

- **Credibility:** 2. Single author at a company, unreviewed, with no rules,
  tasks, transcripts or code released. Preregistration and unusually full
  disclosure of departures raise trust in the reporting, not in the reach of
  the result.

## Follow-up

- **Relevance:** 3. It asks the question this box's incident-driven rules
  raise, and gives a good design for answering it. One task pair with a null
  primary outcome shifts no concept.
- **For this box (our inference).** After writing a rule from an incident,
  try it on one other case of the same mistake that the rule's author did not
  see. Report whether the process was followed separately from whether the
  task passed. Don't cite this paper as showing that rules fail to transfer.
- **What would change this note:** the rule texts; several rules with
  accepted original and held-out tasks; an irrelevant-rule arm; an agent that
  breaks the rule and can still pass the tests when it complies.
- **Close to it in the graph:** [[literature/papers/harizam2026i]], where one
  rules file held in 39 of 40 runs on one task and failed in 30 of 39 on
  another (different rules, though); [[literature/papers/mcmillan2026instruction]] for compliance on
  Claude Code; [[literature/papers/qin2026llm]] for records an agent can
  write.
- **Candidates** (cited, not in the graph; figures as given in §2.2, not
  checked):
  - Heander et al. 2026 (arXiv 2611.29727): preregistered, 120 held-out
    issues. Rules admitted on their stated evidence showed no measurable
    held-out effect. A larger test of nearly this question. Already listed as
    a lead in [[literature/papers/zhang2026from]].
  - Piao et al. 2026 (arXiv 2609.39148): of 21 self-evolved skills that
    improved in training, 5 kept the whole gain on held-out tasks.
