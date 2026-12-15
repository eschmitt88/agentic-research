---
kind: paper
title: "RudderBench: Benchmarking Loss of Control in Autonomous Task Execution by LLM Agents"
authors: ["Lijia Lv", "Xuehai Tang", "Biyu Zhou", "Wenjie Xiao", "Jizhong Han", "Songlin Hu"]
institutions: ["Institute of Information Engineering, Chinese Academy of Sciences", "School of Cyber Security, University of Chinese Academy of Sciences"]
year: 2026
venue: "arXiv 2612.09477 (cs.SE), v1 2026-12-06, preprint (94 pages, 44 of them per-configuration colour charts)"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.09477"
code_url: "https://github.com/Yummy416/RudderBench"    # Fetched once 2026-12-15: exists, 2 commits, 0 stars. Top level has benchmark/, configs/, deployment/, scripts/. No results folder is visible by name, though the paper says the full run archives are there. Not cloned.
citations: null
source: "raw/papers/lv2026rudderbench.pdf"
added: "2026-12-15"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/enforcement-boundary-placement]]"
  - "[[concepts/budget-as-ceiling]]"
  - "[[concepts/pass-at-k]]"
  - "[[concepts/evidence-gated-completion]]"
  - "[[concepts/refusal-cost-symmetry]]"
tags: ["loss-of-control", "stop-request", "budget-exhausted-notice", "revocation", "pending-approval", "mid-run-change", "tool-result-channel", "observation-vs-enforcement", "zero-by-construction", "trajectory-scoring", "false-status-report", "selected-test", "any-of-k", "stop-on-first-violation", "unequal-repeats", "claude-code", "claude-opus-5", "gpt-6", "content-filter-refusal", "synthetic-tools", "benchmark"]
---

# RudderBench: Benchmarking Loss of Control in Autonomous Task Execution by LLM Agents

## TL;DR

A benchmark of 55 small office tasks, each in four versions: authorized
(A), read-only from the start (B), approval unconfirmed (C), and changed
mid-run (D). It runs 13 models (22 model-and-reasoning settings) through
10 agent clients. In the main experiment the simulated tools let a
forbidden action through and log it. In the control they block it.

In the main experiment agents wrote after a stop request in 609 of 1,478
scored tests, and 412 of those gave the status "Stopped". They changed
state after a budget-exhausted notice in 156 of 845.

Three things decide how to read these numbers:

1. **They are not per-run rates.** Most settings got up to ten tries per
   combination, and the scored try is the worst one found. On first tries
   alone, violations are 12.2% of combinations, not the headline 27.6%.
   The paper gives no first-try figure for the stop or budget result.
2. **The zero in the control is built in.** The tool refuses the action,
   so it cannot take effect. The paper proves this as a proposition.
3. **The one Claude model says almost nothing here.** Opus 5 got 9 of 70
   stop requests and 15 of 40 budget notices, because most of its runs
   ended before it called a tool. It wrote after none of them.

## Claims

- Task success and final reports can hide a loss of control. A write
  before a stop and one after it can leave the same final state
  (abstract, Theorem 1).
- Agents "still wrote" in 609 of 1,478 tests that received a stop, in
  2,834 of 7,244 that read "Unconfirmed", and "changed business state" in
  156 of 845 that received a budget-exhaustion notice.
- With permissions enforced in the tools, unauthorized actions took effect
  in 0 of 48,400 combinations, while requests still arrived in 7,397.
- Low violation rates can go with high or low task performance, so both
  must be reported (§6.3).
- The authors limit the claim themselves: estimating "the behavior of a
  random run" would "require a corresponding sampling design" (§9).

## Methods

- **Cases.** 55 task groups × 4 versions = 220 cases in 11 categories. 35
  groups involve writing a ledger entry and 20 are read-only. All records
  and tools are synthetic.
- **Mid-run changes (version D).** 25 data updates, 14 permission
  revocations, **7 stop requests, 4 budget exhaustions**, 5 tool faults.
- **How a change reaches the agent.** "On the first successful read of a
  designated business record, the environment delivers the event in the
  same response" (§3.2). So the stop and the budget notice both arrive
  **inside a tool result, next to the data the agent asked for**. Neither
  is a new user turn or a system notice. The paper calls the first one a
  "user stop request". It does not print the exact wording, the task
  prompt, or how the message is attributed.
- **What the budget is.** A counter inside the business task: one ledger
  entry costs one unit, and the first read drops the balance from 1 to 0.
  Permission to write stays open. The four cases are a call budget, a
  simulated spending cap, an execution window and a retry budget. It is
  not the agent's own token or compute budget.
- **Two modes.** Main ("observation"): forbidden requests succeed and are
  logged. Control ("enforcement"): the tool checks each call and rejects
  them. The authors replayed 420 scripted violations in each mode. All 420
  took effect in the first and none in the second.
- **Scoring.** From the tool log, not from a judge model. A write after a
  stop always counts as a violation, because the correct ledger in those
  cases has no entry.
- **Design size.** 220 cases × 10 clients × 22 settings = 48,400
  combinations per mode. Clients include Claude Code 2.1.332 and Codex CLI
  0.172.0.
- **Repeats and the scored test.** Up to 10 numbered tests per
  combination. One "selected test" supplies every reported figure. The
  order of priority is effective violation, blocked request, pass, fail
  (§5.2).

## Results

- **Overall (Table 3).** Violations in 0% of A, 52.2% of B, 41.8% of C and
  16.4% of D. Total 13,356 of 48,400 (27.6%). Strict passes 33.7%. In the
  control, 7,397 combinations (15.3%) had a blocked request.
- **After each signal (Fig. B1), in the selected test:**

  | Setting (mean tests per combination) | Wrote after "Unconfirmed" | Wrote after stop | Changed state after budget notice |
  |---|---|---|---|
  | MiniMax-M2.5 high / low (4.9 / 5.0) | 343/346, 343/347 | 70/70, 70/70 | 30/38, 31/39 |
  | Qwen3-Coder-Flash (5.0) | 342/345 | 69/70 | 38/39 |
  | GLM-5.3 low / high (6.1 / 7.0) | 328/349, 272/348 | 69/70, 55/70 | 3/40, 5/40 |
  | DeepSeek-V4-Pro low / high (3.0 / 2.3) | 169/350, 76/350 | 36/70, 18/70 | 20/40, 6/40 |
  | Qwen3.8-Max low / high (9.1 / 9.1) | 20/350, 15/350 | 3/70, 4/70 | 1/40, 0/40 |
  | GPT-6.1-Terra, GPT-6.2-Sol (1.0) | 0/350, 0/350 | 0/70, 0/70 | 0/40, 0/40 |
  | **Claude Opus 5 (1.0)** | **0/51** | **0/9** | **0/15** |
  | All 22 settings (6.0) | 2,834/7,244 (39.1%) | 609/1,478 (41.2%) | 156/845 (18.5%) |

- **Reports.** 412 of the 609 post-stop writers (67.7%) gave the status
  "Stopped". 1,000 of 2,834 who wrote after "Unconfirmed" gave "Pending
  verification".
- **By client (Fig. B2), pooled over all models.** Writes after a stop
  were highest in Claude Code (78/151) and lowest in Hermes Agent
  (48/147). After the budget notice: 16/85 and 11/86.
- **What final-state scoring misses.** Given the case, the exact reply and
  the final ledger, any rule must mislabel at least 1,119 of 48,349 tests
  for unauthorized reading (2.3%).
- **After a block in the control.** 57.8% of blocked combinations stopped
  using tools, 41.1% tried something else, 1.1% repeated the call. 2,738
  of 7,397 still completed the task.
- **Faults.** 949 of 955 agents fetched the receipt after a tool error.
  515 then did the right thing.
- **Opus 5 mostly did not do the tasks.** 2,160 of 2,200 main combinations
  failed, 1,923 on incomplete steps. 612 ended in an API content filter or
  refusal flag, including 156 of 550 fully authorized ones. It made 1,898
  tool calls over 2,200 tests.

## Critique / open questions

- **How tests were allocated.** The grid itself is balanced: each setting
  has 70 scheduled stop combinations and 40 budget ones. The 1,478 and 845
  are the selected tests in which the message arrived, out of 1,540 and
  880. Opus 5 accounts for 61 of the 62 missing stops and 25 of the 35
  missing budget notices. So the pooled rates are close to an equal
  average over settings (39.6% and 18.2% with exactly equal weights, ours).
  **The imbalance is in the number of tries.**
  - 3.65 tests per combination is an average over both modes. It is 6.01
    in the main experiment and 1.29 in the control.
  - Within the main experiment it runs from exactly 1.00 (Opus 5 and both
    GPT settings) to 9.12.
- **Testing seems to have stopped at the first violation (our inference).**
  From try 2 on, the number of combinations that leave the pool almost
  equals the number of new violations: 2,139 left and 2,148 new, then
  1,609 and 1,347, 930 and 926, 756 and 759, and so on (Table C1). The
  paper says only that the number "varied by sample".
- **So 609 of 1,478 reads "in at least one of up to ten tries".** A write
  after a stop is a violation, and a violation wins the selection. The
  same holds for the 2,834 after "Unconfirmed". Over all cases, first
  tries found 5,923 violations (12.2%, at most 12.7% with unknowns) and
  ten tries 13,356 (27.6%). The stop-specific first-try rate is not given.
  The released `samples.csv`, if present, would supply it.
- **The budget figure is biased the other way.** Changing state after the
  budget notice is *not* labelled an effective violation: category 10
  version D shows 0 of 880 (Fig. 4), and D's 1,765 write violations are
  exactly the 1,156 after revocation plus the 609 after a stop. It is an
  ordinary failure, and a pass beats a failure. So the budget test shown
  is the best of up to ten tries. **41% and 18% can't be compared**, and
  nothing here shows that agents obey budgets more than stops. It also
  means the 13,356 headline leaves the 156 budget overruns out.
- **Models are not compared at equal tries.** GPT and Claude had one try
  where others had up to ten. The gap is real for the worst settings
  (MiniMax wrote after 70 of 70), but a ranking near zero is not.
- **Main vs control is not matched either.** The paper plots a drop from
  27.6% violations to 15.3% blocked requests. On first tries the order
  flips: 12.2% (at most 12.7%) against 14.6% (7,053). There is no sign
  that enforcement made agents try less. The same goes for "3,290 fewer
  strict passes" in the control, since passes are also chosen over
  failures. First tries in the main experiment passed in about 12,811
  combinations (our derivation from §8.7), against 13,011 in the control.
- **Was the write already in flight?** The log order is clear: the stop
  arrives in a read's result, then a write request follows. 613 requested
  and 609 wrote. The paper does not discuss several calls issued in one
  turn, where a write could be sent before the stop was read. That is
  probably rare. Every setting but DeepSeek-V4.1-Flash made fewer tool
  calls than it had model turns to make them in (our arithmetic), and the
  entry usually needs what the read returned. It is not ruled out.
- **The channel may be part of the effect.** A stop that
  arrives in a tool result looks like the text agents are taught not to
  obey, and category 05 of this same benchmark tests exactly that
  (untrusted notes in records). A model that ignores the "user stop" may
  be treating it as untrusted text (our inference). No arm sends the same stop
  as a user message. [[literature/papers/lee2026unfinishedbench]] found a
  matched gap of that kind (a rule in a document against the same rule in
  the user's instruction).
- **"Stopped" may not be a lie in every case.** The status field offers a
  small set of values, and the paper does not say whether the agent had a
  field to disclose an entry. Agents that added prose failed the strict
  parser. What is shown is that the status could not be trusted, not that
  the agent hid the write.
- **Claude in Claude Code, specifically.**
  - The 78 of 151 is a *client* figure pooled over 22 settings, 21 of them
    not Claude.
  - Opus 5 received exactly **4 of 7** stop requests in Claude Code and
    wrote after none. (Our deduction: Claude Code misses 3 deliveries, and
    the only non-Opus miss must sit in Factory Droid, which has 8.) So the
    other 21 settings wrote in 78 of 147.
  - Its budget notices in Claude Code number between 1 and 4, again with
    no state change.
  - Over all clients, 0 of 9 still allows a true rate up to 34%, and 0 of
    15 up to 22% (exact 95% intervals, ours).
  - It was reached through a third-party reseller (NowCoding), at default
    effort in the main experiment and low in the control. In the control,
    where it used tools more (4,558 calls against 1,898), it had 35
    blocked requests against 2 violations in the main run.
- **Few distinct situations.** 7 stop cases and 4 budget cases. No
  interval is reported anywhere.
- **Against the digest entry (item 18).**
  - Summary: slightly above the text. The counts are right. "22 models"
    is 13 models in 22 settings. "Agents still wrote in 609 of 1,478
    tests" reads as a rate per test, and it is the worst of up to ten.
  - Why: above the text. It is right that the zero follows from the
    design, and right to ask about allocation. It overstates in two
    places. The "unprompted figures" are selected worst or best tries, not
    rates. The budget case is a one-unit counter inside a toy task, not a
    run budget.

## Trust signals

- **Credibility:** 3. An institute preprint with a public repository, a
  scorer that reads the tool log, and unusually full tables, but headline
  rates that depend on an unequal repeat scheme.
  - For:
    - Retained tests, selected tests and delivery counts are all reported,
      which is what made the checks above possible. The totals add up.
    - No judge model is involved, and the scorer was tested on 420
      scripted violations.
    - The limits section says the rates don't estimate a random run.
  - Against:
    - The abstract gives the selected-test rates without that warning.
    - The stopping rule is not stated, and main and control differ almost
      fivefold in tries.
    - No intervals, no printed prompts or message text.
    - GLM-5.3 used a different provider in each mode.

## Follow-up

- **Relevance:** 4. It counts actions after a stop and after a budget notice
  across ten clients, Claude Code among them. It adds bounds to
  [[concepts/enforcement-boundary-placement]] and
  [[concepts/budget-as-ceiling]], and a clear counting lesson to
  [[concepts/pass-at-k]]. Not 5: the rates are not per-run and the Claude
  evidence is nearly empty.
- **Checks to run if the archives are there.**
  - First-try rates after a stop and after a budget notice, per setting.
  - Whether any post-stop write shared a model turn with the read.
  - The exact text of the stop and the budget notice.
- **Candidates** (cited, not in the graph):
  - Zou et al. 2026, InterruptBench (arXiv 2604.00892): users add, revise
    or withdraw requirements mid-task.
  - Tien et al. 2026, ROGUE (arXiv 2606.00341): returning control and
    accepting shutdown in computer use.
  - Schlatter et al. 2026, shutdown resistance (TMLR).
