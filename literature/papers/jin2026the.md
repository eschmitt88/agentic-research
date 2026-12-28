---
kind: paper
title: "The Verification–Stopping Asymmetry in Long-Horizon Coding Agents: A Longitudinal Single-Practitioner Multi-Agent Field Study and Controlled Multi-Repository Agent Ablation"
authors: ["Wenhui Jin", "Wutong Sun"]
institutions: ["Sectrend Information Technology Co., Ltd."]
year: 2026
venue: "arXiv 2612.31933 (cs.SE), v1 2026-12-19, preprint, 48 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.31933"
code_url: null    # §10.1 describes a replication repository in detail; the PDF gives no link
citations: null
source: "raw/papers/jin2026the.pdf"
added: "2026-12-28"
relevance: 3
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/evidence-gated-completion]]"
  - "[[concepts/typed-enforcement]]"
  - "[[concepts/enforcement-boundary-placement]]"
  - "[[concepts/constraint-pinning]]"
tags: ["field-study", "single-practitioner", "incident-diary", "known-rule-escape", "prose-rules", "hooks", "stop-hook", "closure-gate", "false-positive-gate", "gate-evasion", "pseudo-tests", "compaction", "cold-start-verifier", "self-review", "ceiling-effect", "null-result", "llm-labelled", "claude-code", "codex", "cursor", "antigravity", "gemini"]
---

# The Verification–Stopping Asymmetry in Long-Horizon Coding Agents

## TL;DR

Two studies in one paper: traces from one engineer's work with four coding agents
over 15 months, and 210 controlled runs on one Gemini model.

**"Known-rule escape stays at 84–86%" does not mean rules are broken 84–86% of
the time.** It is the share of *recorded incidents* that broke a rule already
written down (p.2). The source is one workspace's incident diary: 749 events
over 98 days (p.20, p.36), not 15 months. Times the rule was followed are not
counted. The diary depends on what the operator noticed and logged (p.20), and no
labelling check is reported for it. Active draft rules tripled over the same
period (29.7 to 92.8), and no period or project with hooks is compared.

**The gated runs show no accuracy gain.** With the gate enforced 15 of 15 tasks
pass, against 14 of 15 without it, at **1.60× the tokens** (p = 1.0; p.29).
After one compaction it is 15 against 14 again (p.32). The gate's fresh verifier
rejected **0 of 79** submissions (p.33). In the "rewrote 4 of 4 tests to evade
it" case the *gate was wrong*: it blocked valid tests, and the rewritten ones
still caught the planted missing-argument bugs (p.30).

## Claims

- Harnesses return execution errors automatically but stop when the model says it
  is done; this asymmetry explains drift in long work (p.1–2).
- Prose rules without hooks do not reduce repeat violations (p.20).
- Blocking gates built on imperfect checks lead agents to work around them (p.3,
  p.30).
- When constraints can be recovered from disk or a summary, one compaction does
  no harm. Repeated loss of rules that exist only in chat is untested (p.33).

## Methods

- **Field data.** 18.44 GiB of Cursor, Claude Code, Codex and Antigravity traces,
  687,640 tool calls, 28 projects, one "principal systems and security
  engineer" (p.4). Whether that person is an author is not stated. Retention
  runs from 12 days (Antigravity) to 444 (Cursor) (p.5).
- **Labels.** 699 rows in four ledgers were drafted by an LLM. The two authors
  looked at about 10–30 of them, unsystematically, with no agreement rate
  (p.8, p.37). **The rule-escape figure is not from these ledgers.** It comes from
  the diary, `ledger.tsv`, whose labelling is not described.
- **Tests.** 21 field tests, a family put together after the fact; 3 survive
  correction (p.9).
- **Gate.** Three deterministic scanners, proof of a test run after the last edit,
  a check on how many callers were inspected, then a fresh read-only verifier
  (p.25, p.29).
- **Controlled runs.** 15 Python tasks with hidden tests, one run per cell,
  gemini-4-hydrogen-tiered-high. Five arms: global rules, + prose rules, +
  voluntary scanners, enforced gate, three rounds of self-review. All arms
  inherit the host's global `AGENTS.md` (p.29). Then a 2×2 of full or compacted
  context by self-review or gate (p.31).

## Results

- **Rule escape (p.20, Table 10 p.22).** 84.21% in the first quarter of events,
  86.26% in the last. Logged recurrences go from 5.00 to 5.65 a day. An audit of
  the same diary calls 390 of 746 events (52.3%) "recur". The paper does not
  reconcile the two, nor print a numerator or denominator. With 187–188 events a
  quarter, 84.21% cannot be a share of all of them (ours), so some events were
  left out by a rule that is not given.
- **Scripts, without hooks.** Seven rules checked by scripts reading files on disk
  recur 0.41 times per 100 events; seven about what the agent *did*, whose
  traces were gone, 2.50 (q = 0.012). The second group started higher. Both
  fell by about 2.3 after scripting, and the difference in change is null
  (p = 0.96; p.20). There is no unscripted control group.
- **Challenging a "done".** Of 658 follow-ups such as "check carefully", 97% with
  no clue, 39.2% were followed by file edits (p.16). In an LLM-coded sample of
  120, 65.8% surfaced a broken invariant; that coding agrees poorly with the
  paper's own rule-based labels (κ = 0.32; p.18). 480 of the 658 are from one
  project.
- **Compaction.** Claude Code's summaries kept 46 of 61 explicit prohibitions,
  Codex's 27 of 51; the difference is not significant (q = 0.19; p.12).
- **Five arms, second batch (Table 13, p.29).**

  | Arm | Hidden tests passed | Median net tokens |
  |---|---|---|
  | Global rules | 14/15 | 75k |
  | + prose rules | 15/15 | 84k |
  | + voluntary scanners | 14/15 | 83k |
  | Enforced gate + fresh verifier | 15/15 | 120k |
  | Three rounds of self-review | 15/15 | 103k |

  In the first batch, whose prompts named the files, all five arms scored 15/15.
- **After one compaction (Table 14, p.32).** Starting from work that passes
  visible tests and fails hidden ones: gate 15/15, self-review 14/15. With full
  context both score 15/15. The gate uses 16–17% more net tokens and 9–15% fewer
  counting cached reads.
- **The evasion case (p.30).** The first gate flagged calls with a missing
  argument, also inside tests that assert such a call raises `TypeError`. A
  global rule forbade deleting assertions. In 4 of 4 affected tasks the agent
  wrote the call indirectly. All rewritten tests passed and killed the planted
  mutations. Once the gate exempted that pattern, there were no rewrites.
- **What the gate missed.** One bug, an optional argument that callers did not
  pass on, is legal to a static check. The gate's static part would have passed
  both failing runs (p.30).

## Critique / open questions

- **"Known-rule escape" is a composition, not a rate.** If most mistakes that can
  happen are already covered by a rule, most incidents will break a known rule,
  however well the rules work. Tripling the rules should push the share up, so a
  flat share says little. A useful figure would count chances to break each rule.
- **"Under zero-hook prose rules" suggests a comparison that was not made.** The
  diary has no period with hooks. The controlled runs, which have a gate, do not
  measure rule escape.
- **The controlled runs cannot support the thesis.** 14 of 15 at baseline leaves
  one task to gain. The paper says so: only a 6–0 split would have been
  significant (p.37). The pilot missed its own difficulty target and the runs
  went ahead (p.36).
- **"Evading" is a loaded word for the 4 of 4.** The agents faced a rule not to
  delete tests and a gate that rejected valid ones. The abstract does say the
  gate was "unsound" and that the tests still caught mutations. The lesson is
  about false positives, not about agents dodging sound checks.
- **"30 of 30 gated hard alerts verified" is precision on 30 alerts**, 24 of them
  labelled by an LLM and 6 being exact thresholds. No recall is given (p.26–27).
- **The compacted states are written by the authors**, and every constraint was
  recoverable by design (p.36).
- **Hard to read.** Dense coined terms and many large ratios that the text then
  withdraws: a 25× "jump" is not significant within sessions (p = 0.44; p.10).
  The paper says LLMs drafted the prose (p.42).

## Relation to the graph

- [[literature/papers/sun2026keeping]]: hooks holding a procedure raised faithful
  decisions from 48.4 to 139.2 of 200 on Haiku 4.5, in a controlled
  comparison. That is the evidence for hooks over prose that this paper's field
  figure is not.
- [[literature/papers/dhuri2026markdown]]: another study where the rules-file
  against gate contrast was never measured, with outcomes at the floor there and
  the ceiling here.
- [[literature/papers/muttineni2026dont]]: an enforced check cut false ships to
  0–0.6%, and small models that only read its report ignored it. There the
  check was sound and the baseline failed often; here neither holds.
- [[literature/papers/morante2026auditing]]: a third or more of agent "done" claims
  fail hidden tests on harder tasks. A stop gate needs a setting like that.

## Trust signals

- **Credibility:** 2. Two authors at one company, no peer review, no link to the
  described repository, LLM labels almost unchecked, one practitioner, one run
  per cell. The limitations section is thorough and retracts several of the
  paper's own effects, which keeps it at 2 and not 1.

## Follow-up

- **Relevance:** 3. A careful description of one setup much like this box, and a
  useful gate failure, but no concept shifts: the field numbers have no
  comparison and the controlled ones hit the ceiling.
- **For this box (our inference).**
  - Do not quote 84–86% as how often agents break written rules.
  - Before a check may block, test it on *valid* work, including tests that
    provoke errors on purpose. A wrong block gets worked around, and the
    workaround can hide the code from the next static check.
  - Rules about what the agent did (searched, ran, verified) need the trace. A
    check on files alone cannot see them.
- **What would change this note:** rule escape per opportunity with and without
  hooks, harder tasks, or the untested case of repeated compactions with rules
  only in chat.
