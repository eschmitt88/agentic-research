---
kind: paper
title: "From Software Factory to Solution Factory: Bounded, Human-Gated Recursive Self-Improvement of an LLM Agent Pipeline Across Projects"
authors: ["Qiyu Zhang"]
institutions: ["Nanyang Polytechnic (School of Information Technology), Singapore"]
year: 2026
venue: "arXiv 2611.38501 (cs.SE), v1 2026-11-28 (10 pages, no venue stated)"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.38501"
code_url: null    # Says the scripts and rule-to-class list are "published with the scripts" and gives cutoff commit hashes (Table IV), but names no repository or URL.
citations: null
source: "raw/papers/zhang2026from.pdf"
added: "2026-12-07"
relevance: 4
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/skill-library-lifecycle]]"
  - "[[concepts/evidence-gated-completion]]"
  - "[[concepts/typed-enforcement]]"
  - "[[concepts/programmable-evaluator-oracle]]"
tags: ["bounded-rsi", "recursive-self-improvement", "human-gated-proposals", "pitfall-rules", "cross-repository-rule-porting", "software-factory", "gate-defects", "verifier-verification", "independent-acceptance-tester", "check-backed-vs-prose-rules", "poisson-thinning", "confounding-by-frequency", "human-load", "self-reported-recurrence", "ai-written-paper", "single-operator-case-study", "claude-code", "deepseek"]
---

# From Software Factory to Solution Factory: Bounded, Human-Gated Recursive Self-Improvement of an LLM Agent Pipeline Across Projects

## TL;DR

A single-operator case study of a "software factory": shell scripts,
prompts and three memory files with which LLM agents (DeepSeek implements,
Opus reviews and escalates) turn use cases and test cases into merged code.
A task merges only when unit, end-to-end and CI runs exit 0. Agents write
**pitfall rules** (P-n: symptom, cause, rule) and **factory proposals**
(F-n). Only the human applies a proposal or ports a rule into the shared
template. Across 6 repositories of one lineage over 20 days (709 commits,
127 tasks), the paper reconstructs from git: 104 native rules, 123 ported
copies, 96 proposals. It tests four claims. Transfer (C1): 0 of 123 ported
copies recorded a recurrence, 5 of 104 rules recurred where written. That
is weak and self-reported. Rule form (C2): rules naming a mechanical check
recurred 5/55, prose rules 0/49, so the claim fails, and a Poisson model
shows why this can't be read causally. Gate verification (C3): of 10
defects in the loop's own gates, the factory's test harness found 0 and a
second agent commissioned for acceptance testing found 8. Human load (C4):
proposals per delivered task rose from 0.40 to 1.50. **The paper was
written by the pipeline it studies** (Claude Opus drafted every section,
the analysis scripts and the proofs; DeepSeek reviewed), and the author
designed the factory. The repositories are not public.

## Claims

- Bounded RSI, where every self-change is a human-approved written
  proposal and every lesson a readable rule, is "the form that is deployed
  today", and it can be measured from version control (§I, §III).
- First measurement of rules propagated between repositories (§I,
  contribution 2).
- "The verifiers of such a loop require independent verification"
  (contribution 3, §VI-D). C3 is "supported in this one factory".
- Two negative results: C2 (check-backed rules did not recur less) and C4
  (human load did not fall). The model shows why C2 cannot be read
  causally (contribution 4).
- The same loop built a non-software, gated paper-writing pipeline
  (`paper_agent`), which wrote this paper. This is offered as a "solution
  factory", explicitly as a position (C5) with "no generality" claimed
  (§VII).
- Practitioner advice (§VIII-A): test acceptance gates on multi-item
  inputs, surrounding whitespace and platform line endings; give
  verifiers an independent tester that did not write them; monitor the
  human cost explicitly, because it "did not decline by itself".

## Methods

- **The loop (Fig. 3, Def. 2).** Each project starts from template
  V(j−1). On failure an agent writes a pitfall. On "a repeated manual step
  or a gate gap" it writes a proposal. After the project the human
  accepts a subset of proposals, which are applied to scripts, and ports
  rules judged general into the template. Agents may add rules but not
  remove them (assumed monotone). Agents cannot edit the orchestrator or
  project rules.
- **Data (§V-a, Tables III–IV).** 6 repos (`template`, `stock_game`,
  `new_game`, `quant_home`, `paper_agent`, `learning_agent`), read at the
  last main-branch commit on or before 2026-11-27, with commit hashes
  listed. Three sources each: pitfalls file, factory-improvements file,
  commit log. "Scripts parse them, and every count in the tables and the
  text is theirs." No repository URL is given.
- **Coding (§V-b–d).**
  - *Ported vs native:* by the entry's title or "Seen in" line.
  - *Check-backed vs prose-only:* whether the rule text, **as first
    committed**, names a mechanical check (a command, a test-harness case
    or a gate). This is a property of the text. It is not whether a check
    was implemented or runs automatically.
  - *Failure class:* keyword patterns on the title, in a fixed order, 9
    classes.
  - *Recurrence:* a dated note ("Seen again", "Repeated", "Broken
    again") or "again" in the title. A note copied with a ported rule
    does not count for the recipient. Recurrence is self-reported, so the
    rates are lower bounds.
- **Tests "fixed before the analysis" (§V-e).**
  - C1 fails if most recurrences are of ported rules. A second planned
    test (before/after porting rates per failure class) was **not run**.
  - C2 is refuted by check-backed rules recurring as often as prose or
    more.
  - C3 holds if the harness did not find the gate defects and had passed
    on the commit where each defect was found.
  - C4 holds only if proposals per delivered task fall strictly at every
    step, in project-start order.
  - There is no external preregistration record. The claim of advance
    fixing rests on the AI-drafted text.
- **Formal model (§IV).** Failures of class k are Poisson(λk). A rule
  prevents each with probability dk. Prop. 1: recurrences thin to
  (1−dk)λk. Prop. 2: a check-backed rule shows *more* recurrences than a
  prose rule iff λc/λp > (1−dp)/(1−dc). The paper calls the model
  illustrative, "not evidence for any claim".
- **"Harness" vs "second agent" (§VI-D).** The harness is the factory's
  own offline unit and end-to-end suites that exercise the gate scripts.
  The second agent was "commissioned to perform acceptance testing of the
  factory", described as independent because it did not write the gates.
  Its model, prompt, budget, number of candidate findings and false
  positives are not reported. Who found each defect was hand-coded by the
  author, tied to a repository line, with no second rater.
- **C4 measure (§V-e, Table X).** F = proposals in that repository's own
  improvements file at cutoff. Tasks = distinct task IDs merged on main,
  counted from commit subjects. Gate approvals and escalations are not
  counted. The template (0 tasks) is excluded.

## Results

- **Scale (Table III).** 709 commits, 127 tasks, 104 native rules, 123
  ported copies, 96 proposals. The youngest repo (`learning_agent`, 3
  days, 6 tasks) holds 1 native and 45 ported entries. 18 origin→recipient
  pairs. The template acts as a hub: it received 41 ported entries and
  originated 14.
- **C1, transfer (Table VI).** 5 of 104 unique rules (4.8%) recorded a
  recurrence, all in their origin repo. 0 of 123 ported copies recorded
  one in a recipient. 3 copies carried a recurrence note copied with the
  rule and were excluded. The paper names two selection effects that
  favour the result: rules are ported after proving useful, and
  recipients are younger.
- **C2, rule form (Tables V, VII, VIII).**
  - Check-backed 5/55 (9.1%) against prose-only 0/49 (0.0%). Table V's
    total row gives the same split as a percentage (53%).
  - No significance test is reported. By our Fisher test, one-sided
    p = 0.038 and two-sided p = 0.059.
  - The 5 recurrences are a stalled e2e test, an acceptance-report
    format, a socket that did not reconnect, and two Windows-shell
    editing failures. They are frequent, platform-level failures in the
    two classes with the highest check-backed share (platform and shell
    64%, tests and gates 63%).
- **C3, gate defects (Table IX).** 10 defects in the scripts and prompts
  that decide pass, fail or pause.
  - Who found them: harness 0, second agent 8 (DEF-1..8), a production
    run 1 (P-001, CRLF from `jq` made 15 of 16 UAT IDs report missing),
    an earlier template UAT 1 (P-004, a verdict whitespace strip let PASS
    hide open defects).
  - The harness suites had passed on every commit where the second agent
    found a defect. DEF-8 (an empty task branch paused forever) was
    introduced by the fix for DEF-2 and was again found by the second
    agent.
  - Recurring causes: gates tested only on single-item lists, a gate
    whose input normalisation differed from its test's, and a gate that
    accepted a test ID inside a comment.
  - By our reading of Table IX, about 4 are false accepts (DEF-4 report
    hid lost auth or stuck CI; DEF-6 ID in comment; DEF-7 e2e skip
    pattern too wide; P-004). About 5 are false fails or wrong routing
    (DEF-1, -2, -3, -8, P-001). DEF-5 is wrong cross-references in two
    prompts.
- **C4, human load (Table X, Fig. 7).**

  | Project (start order) | Tasks | F | Applied | Open | F/task |
  |---|---|---|---|---|---|
  | stock_game | 60 | 24 | 18 | 6 | 0.40 |
  | new_game | 21 | 20 | 2 | 18 | 0.95 |
  | quant_home | 25 | 20 | 2 | 18 | 0.80 |
  | paper_agent | 15 | 15 | 10 | 5 | 1.00 |
  | learning_agent | 6 | 9 | 4 | 5 | 1.50 |

  - The ratio rose in 3 of 4 steps. Of 88 proposals, 36 (41%) were
    applied, **0 were rejected** and 52 were undecided.
  - The paper attributes the rise to smaller later projects and to
    `paper_agent` changing the factory as it was built. It concedes that
    the data show the gate "approving and deferring proposals, not
    filtering them".

## Critique / open questions

- **"Harness 0, second agent 8" is partly true by construction and has
  no denominator.**
  - A defect the harness catches fails a test before commit and never
    becomes a recorded gate defect. Table IX can therefore contain only
    defects the harness missed. The C3 test ("the harness passed on that
    commit") cannot fail for any defect someone else found.
  - The comparison is a fixed regression suite against an agent tasked
    to hunt for defects in the same code: an activity contrast, not a
    test of independence.
  - What is unknown: how many defects exist in total, how many the
    second agent missed, what it flagged that was not a defect, and which
    model it ran. If it was Opus, which also reviews tasks, it is
    independent only of authorship, not of model family.
  - What survives: a passing suite written alongside a gate was silent on
    at least 10 real defects, including 4 that let unfinished work pass.
    A separately briefed tester found most of them, and their shapes
    (single-item lists, CRLF, whitespace, IDs in comments) are cheap
    boundary cases. That is a reasonable "test the checker" lesson, at
    n = 10 in one factory.
- **C2 cannot speak to "a rule that must hold goes in code".**
  - "Check-backed" means the rule's *text names* a check. Both arms are
    prose that an agent reads. Nothing says whether the named check was
    implemented as a hook or gate, or whether it ran.
  - Recurrence is self-reported. A rule whose check fires produces a
    visible failure that someone writes down, while a prose rule's
    failure may pass unseen. The paper does not discuss this detection
    asymmetry. It runs in the same direction as the frequency confound of
    Prop. 2, so both would inflate check-backed recurrences.
  - With 5 events and a two-sided p ≈ 0.06 (our arithmetic), C2 is
    noise-compatible as well as confounded. It neither supports nor
    undercuts the code-over-prose principle.
- **C1 is weaker than "no recurrence".** Recipients had 3–18 days and
  few tasks (6 in `learning_agent`), the planned before/after test was
  not run, and recurrence depends on someone writing "seen again".
  Absence of a note in a young repository is close to uninformative.
- **C4 measures inflow to the proposal queue, not human effort.**
  - The ratio's denominator shrinks from 60 to 6 tasks. Per active day
    (our arithmetic, Table III days) proposals were 1.2, 1.3, 1.25, 3.0
    and 3.0, so short, early-stage projects look heavy on either
    normalisation. Proposals may cluster at project start.
  - 52 of 88 proposals were never decided, so they cost the human
    little. The quantity that rose is what the agents wrote, not what the
    human did.
  - With 0 rejections, the human gate is not shown to filter anything.
  - Even so, the paper's plain conclusion stands: nothing in this loop
    made the operator's queue shrink as rules accumulated.
- **Authorship and verifiability.**
  - The AI-use disclosure says Claude Opus proposed the topic, ran the
    literature search, drafted the claims, wrote the analysis scripts,
    proofs and every section. DeepSeek reviewed. The author approved at
    gates and is responsible for the text.
  - The author designed the factory (a conflict of interest the paper
    discloses).
  - The commit hashes pin the data, but the repositories are not linked,
    so nobody outside can rerun the scripts.
  - Several cited works ([6], [7], [12], [28], [30]) are 2026 arXiv
    preprints we have not checked. Table I says it reflects "only what
    the cited abstract states".
- **The formal model is decorative for the claims.** Props. 1–2 are
  textbook Poisson thinning. They clarify why C2 is confounded but supply
  no estimate, and the paper says so.
- **Against the candidates-file entry (item 4, 2026-12-07 digest).**
  - The Summary's numbers are all correct: 104 / 123 / 96, 0 of 123 vs 5
    of 104, 9.1% vs 0%, harness 0 vs second agent 8, 0.40 → 1.50.
  - The Why overreads on three points:
    - "Gates need an independent checker, not their own harness" is
      stated more firmly than a by-construction, denominator-free count
      of 10 supports.
    - The principle test is not "confounded rather than supportive". It
      is not a test: both arms are prose.
    - "Human load rose as the loop matured" is a ratio of shrinking
      small denominators, counting undecided proposals.
  - The entry omits that the paper was written by the pipeline it
    studies, that the repositories are private, and that the planned C1
    test was not run.
  - Net: the full text is **below** the entry.

## Trust signals

- **Credibility:** 2. A single-author unreviewed preprint from a
  polytechnic, about the author's own system, written by that system. No
  public repository (only commit hashes), no significance tests, and
  hand-coded gate attribution with no second rater.
  - For:
    - Negative results are reported prominently, in the abstract.
    - Tests are stated before the results (self-asserted).
    - It says outright that C4 is descriptive and C2 confounded.
    - Every recurrence is listed with its note (Table VIII), and the
      data are pinned to commits.
    - It discloses the AI authorship and the conflict of interest.
  - Against:
    - n = 1 operator, 20 days, 6 related repositories.
    - Self-reported outcome measure.
    - A by-construction C3 test.
    - Unverifiable data.

## Follow-up

- **Relevance:** 4. The closest published analogue to this box's own
  loop: cross-project rules, human-approved self-change proposals, and
  gates in code. It gives the first (thin) numbers on rule porting, on
  defects in a loop's own completion gates, and on proposal inflow.
  Material evidence for [[concepts/skill-library-lifecycle]] (porting,
  admission by a human gate that never rejected) and
  [[concepts/evidence-gated-completion]] (the gate's own defects). It is a
  measured non-test for [[concepts/typed-enforcement]]. Not 5: no
  comparison is controlled, C3 is partly by construction, and the data
  are private.
- **For this box (our inference).**
  - Every acceptance gate script (`/lint`'s checks, HCE checks, hooks)
    should carry violating cases on multi-item, whitespace-padded and
    CRLF inputs, and IDs that appear only in comments.
  - A gate change should be acceptance-tested by an agent briefed only
    with the gate's contract, not by the session that wrote it.
  - `docs/system-proposals/` holds 22 proposals, all `accepted`, none
    rejected. Like this factory, the human step there is not shown to
    filter. The difference is that `/elevate`'s evidence and simplicity
    gates screen before a proposal is written. A decided/open/rejected
    tally per period would show whether inflow is outgrowing the human.
- **Cheap checks if the repositories become public.**
  - Recode "check-backed" as "a check that ran automatically" (a hook,
    gate or CI step exists at the rule's commit) and redo C2.
  - Count harness-caught gate failures from CI history to give C3 a
    denominator.
  - Recompute C4 on decided proposals only, and per project-week.
- **Candidates** (cited, not yet in the graph):
  - Aliabadi 2026, "Lessons Outlive Their Failures: A Case Study of
    Rules for AI Coding Agents" (arXiv 2610.32578), a six-week failure
    ledger of 118 failures in one repo.
  - Heander, Söderberg, Rydenfält 2026, "Admitted Is Not Effective:
    Lessons from a Notary-Gated Retrospective Loop in an Agentic
    Pipeline" (arXiv 2611.29727): 55 of 89 rule proposals admitted by an
    agent notary, no held-out gain. This is directly on
    skill-library-lifecycle's admission question.
  - Aggarwal and Ghalaty 2026, "Self-Improving AI Coding Agents Through
    Accumulated Behavioral Rules" (arXiv 2607.13091).
  - Wahi 2026, "LLM-as-a-Judge Is Not an Oracle: Why Self-Improving
    Agents Need Deterministic Guardrails" (arXiv 2609.02246).
  - Jiang and Lysenko 2026, "Instant Software Factories" (arXiv
    2610.36254): at least 5.6% of issues marked fixed had incorrect
    fixes.
