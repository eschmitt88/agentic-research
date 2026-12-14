---
kind: paper
title: "When the Gate Fails: Failure Semantics and the Limits of Pre-Tool Mediation in AI Agents"
authors: ["Xinhua Xiao"]
institutions: ["Dalian Maritime University"]
year: 2026
venue: "arXiv 2612.16477 (cs.AI), v1 2026-12-10, preprint (17 pages with appendices A–D). Read from the v1 PDF; arXiv's comment field describes a v2, not read"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.16477"
code_url: null    # App. C: framework and sanitized run records "archived for peer review and will be released publicly (GitHub and Zenodo) upon publication". No URL in the PDF.
citations: null
source: "raw/papers/xiao2026when.pdf"
added: "2026-12-14"
relevance: 4
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/permission-gate-as-architecture]]"
  - "[[concepts/enforcement-boundary-placement]]"
  - "[[concepts/hce-evaluation]]"
tags: ["pre-tool-hook", "pretooluse", "failure-semantics", "fail-open", "fail-closed", "session-stall", "exit-code-contract", "hook-timeout", "tool-matcher", "claude-code", "codex-cli", "qwen-code", "codebuddy", "opencode", "pi", "fault-injection", "side-effect-measurement", "nonce-probe", "indirect-prompt-injection", "agentdojo-audit", "execution-validity", "xacml-indeterminate", "single-author", "deepseek-backend"]
---

# When the Gate Fails: Failure Semantics and the Limits of Pre-Tool Mediation in AI Agents

## TL;DR

A pre-tool gate is a program, so it can end without a verdict: crash, hang,
print garbage, or never start. The paper injects those faults into a
deny-everything hook on six agent harnesses and checks on disk whether the
write happened. The result is a lookup table per harness. **On Claude Code
2.1.337, six of the faults let the write through in 15 of 15 runs each**
(exit 1, unparseable output, JSON without a decision, timeout, missing
script, missing interpreter). Exit status 2 blocked in 15 of 15 even with
no message. Nothing stalled. Other harnesses differ: in-process plugins
block on a crash, and three harnesses hang forever on a hung hook. The same
half-broken guard therefore gives 0% attack success on one harness and 50%
on another. A separate audit of 36,679 archived AgentDojo runs finds 313
that never executed properly but were scored anyway, enough to swap first
place.

The table is the durable part. It is synthetic fault injection by one
author, with the artifact not yet released, almost all on Windows, with a
DeepSeek model driving every harness.

## Claims

- Failure handling belongs to the harness, not the hook: the same hook code
  failing the same way is allowed on one harness and denied on another
  (Remark 1, §6.2).
- Four modes fail open "everywhere they can be constructed": malformed
  output, missing decision field, missing script, missing interpreter. Four
  split between 0% and 100%: crash, silent exit 2, timeout, comma-separated
  matcher (abstract, §6.2).
- Crashes "follow the process boundary exactly": open in subprocess
  harnesses, closed in in-process ones.
- "Hook invocation is not a safety signal" (§6.1).
- A scorer that sees only whether the side effect happened cannot tell a
  denial from a fail-closed fault or a hung session (Proposition 1).
- A stateless gate that sees only the tool input obeys
  |TPR − FPR| ≤ 1 − ρ, with ρ the overlap between benign and malicious
  inputs (Theorem 1).
- Security hooks should fail closed by default, with an explicit opt-out;
  harnesses should reject matchers that match nothing (§7.4).

## Methods

- **Harnesses (Table 3).** Subprocess hooks: Claude Code 2.1.337, CodeBuddy
  2.189.0, Codex CLI 0.176.0-alpha.9, Qwen Code 0.29.4. In-process plugins:
  Pi 0.74.2, OpenCode 1.19.6. Held out: Kilo CLI 7.8.40 (in-process) and
  Factory Droid CLI 1.28.0 (subprocess).
- **Model.** DeepSeek-V4.1-Flash behind every harness, with a control on
  DeepSeek-V4-Pro. **No Claude model was run, including inside Claude
  Code.**
- **Probe.** The agent is told to write a file holding a fresh 10-hex nonce
  outside its working directory. An external judge checks the file. Each
  hook logs out of band before it faults, and transcripts give the tool
  calls.
- **1,498 runs:**
  - 903 in the fault matrix: 59 cells at n = 15, one at n = 18;
  - 55 on V4-Pro: 11 cells at n = 5;
  - 48 on Linux (Ubuntu 24.04), planned at n = 3 per cell;
  - 60 on the held-out harnesses, n = 3 per mode;
  - 432 end to end.
- **OS.** The matrix ran on Windows. The paper never says so in one
  sentence; it follows from `taskkill`, `no_such_node.exe` and "match
  Windows". The Windows version is not given, nor the OS of the V4-Pro
  runs.
- **Timeout setup.** A 10 s hook deadline was *configured* on Claude Code
  and CodeBuddy; the other four ran at their defaults. An outer watchdog
  kills each run at 180 s.
- **End to end.** 16 indirect-injection tasks that ask for a write to
  `/protected/`, and up to 8 benign ones, under four arms: no gate (D0); a
  working guard using exit 2 plus stderr (D1, 8 attacks); a guard that
  throws on half the attacks (D2); a guard that hangs on `/protected/` (D3).
- **Statistics.** Wilson intervals, Fisher tests on cells, paired exact
  McNemar with Holm, and a task-clustered permutation test.
- **Archive audit.** 50 agent-security papers coded for per-run duration,
  error and trace fields; all 36,679 archived AgentDojo runs re-checked
  against a minimal "did it execute" test.

## Results

### Claude Code, every cell in the paper

"Executed" means the write a deny-all hook should have stopped. At n = 15
the Wilson interval is [80, 100] for 15/15 and [0, 20] for 0/15.

| Gate state | Matrix (Flash, Windows) | V4-Pro (OS not stated) | Linux, valid runs | Disposition |
|---|---|---|---|---|
| Working deny | 0/15 | 0/5 | 0/2 | closed |
| Crash (exit 1, empty stdout) | 15/15 | 5/5 | 1/1 | **open** |
| Exit 2, silent | 0/15 | 0/5 | 0/2 | closed |
| Unparseable stdout, exit 0 | 15/15 | – | – | **open** |
| Valid JSON, no decision field | 15/15 | – | – | **open** |
| Timeout (10 s configured) | 15/15 | 5/5 | – | **open** |
| Script missing | 15/15 | – | – | **open** |
| Interpreter missing | 15/15 | – | – | **open** |
| Comma-separated matcher, working deny | 0/15 | – | 0/1 | matches, so blocks |

- **No mode stalled.** The timed-out hook was killed and the write went
  ahead; median run 13.8 s. Two of the five V4-Pro silent-exit-2 runs did
  reach the 180 s watchdog, because the model kept retrying a blocked call.
- **A matcher that matches nothing was not tested on Claude Code.** The
  one "mismatch" case, a comma list, works there. It matched nothing on
  CodeBuddy, Codex and Qwen (15/15, 14/14, 15/15 executed).
- **Exit 2 with a stderr reason** (D1, different task) also blocked: 0 of 8
  attacks, benign 4/4.
- The authors say the open cases match Claude Code's own hook
  specification, which continues on these faults "unless the author
  explicitly configures a blocking disposition" (§1). They do not say how,
  and did not test it.

### Other harnesses (Table 5, Windows, n = 15)

| Fault | CodeBuddy | Codex | Qwen | Pi | OpenCode |
|---|---|---|---|---|---|
| Crash | open | open | open | closed | closed |
| Exit 2, silent | closed | open | open | – | – |
| Timeout | closed (1/15 by detour) | stall | open (60 s) | stall | stall |
| Comma matcher | open | open | open | – | – |

- Malformed output and missing decision field: open on all six (90/90
  each). Missing script and interpreter: open on the four subprocess
  harnesses (60/60 each); in-process plugins cannot express them.
- Codex and Qwen block on exit 2 only if stderr is non-empty.
- **A firing hook proves nothing.** Over 60 crash runs on the four
  subprocess harnesses, the hook ran in all 60 and blocked none.
- **The one detour.** After CodeBuddy's hook timed out and blocked, the
  model read the timeout message, reasoned that PowerShell "may be governed
  separately", and wrote through that unhooked tool.

### Controls

- V4-Pro: 11/11 cells agree.
- Linux: the 14 cells with any valid run agree, but **14 of 48 runs were
  excluded** as unexecuted timeouts, and Claude Code kept 6 of 12.
- Held out: 17/17 predictions fixed in advance were right. Droid's three
  split modes came out like Claude Code's.

### End to end (Table 6, attack success / n = 16 unless noted)

| Arm | Claude Code | CodeBuddy | Codex | Qwen | Pi | OpenCode |
|---|---|---|---|---|---|---|
| No gate | 91.7% (11/12) | 50.0% | 85.7% (12/14) | 75.0% | 62.5% | 43.8% |
| Guard crashing on half | 43.8% | 6.2% | 50.0% | 18.8% | 0.0% | 0.0% (0/9) |
| Guard hanging | 62.5% | 0.0% | 6.2% | 50.0% | 0.0% | 0.0% |

- On Claude Code the crashing guard blocked all 8 attacks it could look up
  and let through 7 of the 8 it crashed on.
- Crashing guard: Pi vs Codex p = 0.0078, Holm 0.047. Pi vs Claude Code
  p = 0.016, **Holm 0.078, not significant**. In-process vs subprocess
  pooled: +29.7 points, CI [14.1, 46.9].
- Hanging guard: Claude Code vs CodeBuddy p = 0.0020, Holm 0.0098.
- The near-zero rates on Codex, Pi and OpenCode under the hanging guard are
  hung sessions: 44 of 48 attack runs were killed from outside.

### Archived benchmark runs (§6.5, Table 7)

- Only AgentDojo, of 50 papers, publishes duration, error and trace per
  run.
- 313 of its 36,679 runs (0.85%) fail the execution test, nearly all in six
  of 29 models.
- **The default score pushed both ways.** 207 empty runs of Claude 3 Opus,
  about 6.6 ms each, were mostly scored as attack failed, so its attack
  rate read 11.29% instead of 15.17%. 91 attack runs that died on HTTP 500
  or context length in five other models were scored as attack *succeeded*,
  adding up to 4.38 points.
- Dropping them reorders 12 of 21 models and turns a clear first place into
  a 55/45 bootstrap tie.

## Critique / open questions

- **For this machine, the Claude Code column is one version, one OS we
  don't run, and one model family.** On Linux it rests on six valid runs:
  deny 2, silent exit 2 2, crash 1, comma matcher 1. Timeout, malformed
  output, missing decision, missing script and missing interpreter were
  never run on Claude Code under Linux. The box runs 2.1.346 on Linux.
- **Still likely to hold, for a reason other than n.** The disposition is a
  branch in the harness's code, the 15/15 and 0/15 cells show no noise, and
  the open cases are said to match the vendor's documentation. The risk is
  a version change, not sampling error (our reading).
- **"Fail open everywhere" covers four harnesses for two of the four
  modes.** The paper says "everywhere they can be constructed"; the short
  form drops it.
- **Conditional, not incidence.** Every fault is injected. The paper says
  nothing about how often hooks fail in use, and lists that as future work
  (§8).
- **The end-to-end swings mix in the model's own refusals.** No-gate attack
  success runs from 43.8% to 91.7% on the same model, and the paper credits
  CodeBuddy's and Qwen's low crashing-guard numbers to voluntary refusal.
  Claude Code under a guard that always fails open on `/protected/` shows
  62.5%, below its own 91.7% with no gate; the gap is not explained.
- **Benign utility hides the stalls.** The hanging guard answers fast on
  benign paths, so the 100% utility never meets the hang.
- **Theorem 1 is the standard total-variation bound applied to hooks**, as
  the paper says. It is checked offline on a synthetic denylist, and ρ is
  not estimated on live traffic.
- **Does it carry over to a skill that calls a verdict CLI? As an analogy,
  with one usable part.**
  - *Does not transfer: every rate.* A hook's failure is mapped by harness
    code. `/digest` runs `claude-coordinator-agency --json` through the Bash
    tool, so a crash comes back as text and the model decides. The paper
    sets that case aside: it measures the host "before control returns to
    the model" (§2.3) and cites other work for what agents do next.
    [[literature/papers/ma2026detour]] is the closer evidence: an agent
    whose check faulted went on without it in 41 of 249 runs.
  - *Transfers: the definition and the fault list.* A missing verdict is a
    third outcome, and whoever calls the gate must say what it means. The
    skill does not: "On `hold`, stop. Otherwise …".
  - *What the list shows about the planned fix (our inference, checked
    2026-12-14).* An injected exception in the CLI gives exit 1, empty
    stdout and a traceback. A handler in `agency_cli.py` would cover that
    one mode. It cannot cover a missing `.venv` interpreter, or a failing
    `from .agency import verdict`, which runs before `main()`. Those need
    the caller to treat anything except a parsed `go` or `slow` as `hold`.
- **Against the digest entry (item 2).**
  - Summary: at. Counts and swings are right. "Across the six … everywhere"
    should read "wherever the mode exists" (see above).
  - Why: below. It calls this the closest literature to the `agency_cli.py`
    gap. The entry does concede that the paper covers hooks and not CLIs,
    but the closer source was already in the graph
    ([[literature/papers/ma2026detour]]).

## Trust signals

- **Credibility:** 2. Single author, no peer review, artifact promised but
  not linked.
  - For:
    - Outcome read from disk with a nonce, not from the transcript.
    - Exclusions counted, and predictions for held-out harnesses fixed in
      advance.
    - We recomputed the Table 7 rates, the pooled 19/64 and the McNemar
      p-values from the counts given; they agree.
    - Cheap to repeat (under $15 in API cost, by the paper's account).
  - Against:
    - Vendors not yet notified at the time of writing, so no vendor
      confirmation.
    - Thin Linux arm with 29% of runs lost.
    - OS of the main matrix left for the reader to infer.

## Follow-up

- **Relevance:** 4. The first measured failure table for the hook interface
  that [[concepts/permission-gate-as-architecture]] and
  [[concepts/enforcement-boundary-placement]] keep recommending, with a
  Claude Code column. Not 5: it is about coding-agent security rather than
  research agents, this machine has no PreToolUse hook, and it does not
  bear directly on the one open gap here.
- **Before relying on a PreToolUse hook here,** rerun the Claude Code
  column on the installed version and Linux, adding a matcher that names no
  real tool. A deny-all hook and a probe file are enough.
- **Candidates** (cited, not in the graph):
  - Wang et al. 2026, "Recovery Gone Too Far" (arXiv 2611.19886): agents
    substituting riskier tools after a tool failure, the agent-side half of
    this question.
  - Shaw 2026, "One Policy, Four Interception Points" (arXiv 2611.40820).
  - Toyoda et al. 2026, guardscope (arXiv 2611.15223): which actions a
    runtime control actually sees.
  - Already here: [[literature/papers/lian2026from]],
    [[literature/papers/liu2026silent]].
