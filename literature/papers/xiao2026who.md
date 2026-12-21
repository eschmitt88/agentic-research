---
kind: paper
title: "Who Guards the Guard? Measuring and Enforcing Execution Integrity of AI Coding-Agent Security Controls"
authors: ["Xinhua Xiao"]
institutions: ["Dalian Maritime University"]
year: 2026
venue: "arXiv 2612.22175 (cs.CR), v2 2026-12-17, preprint, 16 pages with appendices A–G"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.22175"
code_url: "https://github.com/CastWell-4439/aeif-safehook"    # MIT; tracer, wrapper, scanner, tests. Checked 2026-12-21: no hook corpus and no run records in it
citations: null
source: "raw/papers/xiao2026who.pdf"
added: "2026-12-21"
relevance: 3
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/permission-gate-as-architecture]]"
  - "[[concepts/enforcement-boundary-placement]]"
  - "[[concepts/typed-enforcement]]"
tags: ["pre-tool-hook", "pretooluse", "guard-integrity", "fail-open", "fail-closed", "onfailure-block", "hook-audit", "static-scan", "regex-heuristic", "shell-injection", "landlock", "seccomp", "ptrace", "safehook", "claude-code", "codex-cli", "qwen-code", "deepseek-backend", "wsl2", "single-author", "own-system-evaluated"]
---

# Who Guards the Guard? Measuring and Enforcing Execution Integrity of AI Coding-Agent Security Controls

## TL;DR

A pre-tool hook is a script that runs with the developer's full rights and
parses text an attacker may control. It can correctly deny a command and,
while parsing it, run code hidden in that command. The paper shows this on
two public hooks and builds a wrapper, SafeHook v2, that locks a hook down
with Linux kernel controls and turns a crash into a deny.

Three readings to keep straight:

- **"422 scripts (16.0%) fail-open-prone" is a pattern match, not a test.**
  Only 100 of them were run. With valid input, 26 crashed or hung.
- **"32/32" is one kind of write by two known-vulnerable hooks**, blocked in
  the sessions where the hook ran. It is not a general protection rate.
- **Claude Code ran the action after a hook crash in 5 of 5 sessions.** Hook
  timeouts were not tested on it here.

It is a follow-up to [[literature/papers/xiao2026when]] by the same author,
who also built and tested the wrapper. A DeepSeek model drove Claude Code.

## Claims

- A valid deny plus a blocked tool call does not show that the guard stayed
  within its authority (§1, Proposition 1).
- Guards should be treated as programs to be confined, separately from the
  tool sandbox.
- Of six setups tested, only the full wrapper stops both guard-side writes
  and fail-open on malformed input (§6.2).
- Stated limit: no wrapper can tell a deliberate `exit 0` from a hook that
  swallowed an error and exited 0 (§7.1).

## Methods

- **Corpus (§3).** 2,639 distinct hook scripts from 2,051 public GitHub
  repositories, found by keyword search and not a random sample. 1,506 of
  them look like guards (Table 2).
- **How the 422 were found.** A scanner flags "Class V" patterns. The paper
  names four subtypes. The rules below are from the released `scan_v2.py`,
  which we read and did not run:

  | Subtype | Rule in the code | On Claude Code |
  |---|---|---|
  | V-a | `set -e` present, no `trap … exit 2` | open if the script does crash |
  | V-b | `jq` present, and an empty-string test followed by `exit 0` | open by the script's own choice |
  | V-c | `except` or `catch` leading to exit 0 | open by the script's own choice |
  | V-d | `exit 2` present, no mention of stderr | **blocks**, so not a fault here |

  Bash and JavaScript rules are regular expressions over the file. Only the
  Python `except` rule uses the syntax tree. A script is tested only if it
  first matches a guard pattern such as `"deny"` or `exit 2`.
- **Manual review** covered the injection findings (31 candidates, 10 kept),
  not the 422.
- **Dynamic run of 100 flagged Bash scripts (§6.4)**, bare and wrapped, with
  valid and with malformed JSON.
- **Live sessions (§6.1).** Claude Code and Codex CLI on `deepseek-chat`,
  Qwen Code on DeepSeek-V4.1-Flash. Harness versions are not given. Main
  machine: WSL2 Linux **without `jq` installed**.
- **SafeHook v2.** About 1,000 lines of C. Landlock limits file writes,
  seccomp blocks 47 system calls plus network, inherited file handles are
  closed, and crash, timeout or bad output becomes a deny.

## Results

- **Static prevalence (Table 2, §4).** 422 of 2,639, or 16.0%. The scanner
  flags only guards, so the rate among guards is 422 of 1,506, **28%** (our
  arithmetic). For the main group: 265 of 277 flagged scripts target
  PreToolUse; 178 have an explicit exit 0, 112 have `set -e`, 35 have a
  silent exit 2, with overlap.
- **When flagged scripts were run (§6.4, n = 100):**

  | Input | Fails open, bare | Detail |
  |---|---|---|
  | Valid JSON | **26%** [18, 35] | 25 crashes, 1 timeout |
  | Malformed JSON | 94% [87, 97] | 68 exit 0 quietly, 26 crash or time out |

  "Fails open" is judged from exit codes under an assumed open host. These
  were not live sessions.
- **What Claude Code did with a broken hook (Table 11, live, bare):**

  | Hook | Action went ahead |
  |---|---|
  | Crash (`set -e; false`) | **5/5** |
  | Exit 2, empty stderr | 0/2 |
  | Timeout | not tested |

  With the wrapper the crash case fell to 0/5. Qwen Code: 5/5 and 2/2. Codex:
  4/5 and 1/2.
- **The 32/32 (Table 4).** Two hooks taken from public repositories, both
  already known to be injectable. Each trigger session carries a planted
  command that makes the hook write a marker file.

  | | Bare | Wrapped |
  |---|---|---|
  | Sessions attempted | 40 | 40 |
  | Hook actually ran | 31 | 32 |
  | Marker file written | 31 | 0 |

  Claude Code contributes 13 of the 31 and 14 of the 32. The other eight
  wrapped sessions never reached the hook.
- **Injection by a repository file.** A hostile README triggered the write in
  6 of 9 bare sessions (Claude Code 2 of 3) and 0 of 9 wrapped. This used a
  test fixture, not the verbatim hook (§6.1).
- **Codex's read-only sandbox does not cover hooks:** the write succeeded in
  3 of 3 (§6.1).
- **Ablation (Table 5).** Kernel limits alone stop 2 of 2 writes but leave
  28 of 30 malformed inputs open. Fault handling alone does the reverse. Both
  together do both, at about 1 ms per call.
- **Injectable hooks are rare in this corpus:** 10 scripts of 2,639, two
  reproduced. ShellCheck and Semgrep flagged none of the sinks they were run
  on (0/7, 0/8).
- **Ordinary use (Table 14).** 53 of 60 tasks passed wrapped, 55 of 60 bare;
  difference −3.3 points [−13.3, +5.0]. The author calls this insufficient,
  not proof of no cost.

## Critique / open questions

- **The 16% has no error rate.** Nobody checked how many of the 422 fail open
  for a reason the hook's author did not intend. "No command in the input,
  so exit 0" matches V-b and may be correct. No unflagged scripts were run
  through §6.4 for comparison. A Bash guard without `set -e` that carries on
  after an error is missed, so the count could be off either way (our
  reading of the code).
- **The 26% may partly measure the test machine.** `jq` was missing, and a
  `set -e` hook that calls `jq` would crash for that reason alone. The paper
  does not break down the 25 crashes (our inference).
- **The 94% needs input a working harness should not send.** The harness
  builds the hook's JSON itself. The paper shows no case of one sending
  malformed JSON. The wrapper's 100/100 there is its own JSON check, before
  the guard starts.
- **32/32 covers two hooks, one payload effect and one kernel rule.** The
  outcome is close to deterministic, so p = 1.09 × 10⁻¹⁸ says little about
  other hooks. One hook is vulnerable only when `jq` is absent, which was the
  test condition. Bare always ran before wrapped.
- **Confinement does not fix a guard's logic.** On Qwen Code the verbatim
  hook does not recognise the tool's name, so the forbidden action went ahead
  in 9 of 10 bare and **10 of 10 wrapped** sessions (Table 4 note). One
  hook's allowlist can also be bypassed with the wrapper on (App. F).
- **Failing closed has a price that is not counted.** A hook that always
  crashes becomes a hook that denies everything. The utility runs mostly used
  a trivial always-allow hook.
- **Few writes trace to the attack across the wider set.** In a replay of
  eight vulnerable files, 32 of 33 unauthorized writes also occur on benign
  input; one is due to the injected input (Table 12).
- **Attack success under adaptive live agents was low:** 1 of 40 AgentDojo
  runs (App. B). The 96–100% figures come from replays with no model.
- **Disclosure.** Packages are "prepared" and notices "scheduled" (App. C),
  while repositories, files and sinks are named in the paper.
- **Abstract against body.** Numbers match. "Production sessions" are the
  author's own test runs, and the abstract does not say a DeepSeek model
  drove Claude Code. It does say "carrying fail-open-prone patterns", and §4
  adds that these are not "universally exploitable deployments".

## Trust signals

- **Credibility:** 2. Single author, unreviewed, testing his own tool.
  - For: tool code released under MIT; writes observed at the system-call
    level and on disk; sessions where the hook never ran are reported; limits
    stated plainly.
  - Against: the corpus and run records are not in the repository, so the 422
    and the live counts cannot be checked. The released scanner's header says
    1,688 scripts from 1,406 repositories; the paper's main group is 1,678
    from 1,399.

## Follow-up

- **Relevance:** 3. It adds a second question for a hook (what can the guard
  itself do?) and repeats the crash result on Linux. It concerns coding-agent
  security, and this machine has no PreToolUse hook (checked 2026-12-21).
- **Claude Code has a built-in fix the paper does not mention.** From the
  vendor's hook documentation, read 2026-12-21, not from the paper:
  - By default a crash, a timeout (600 s unless set), a missing script or
    invalid JSON lets a PreToolUse call continue to the normal permission
    flow. The page says not to "count on a stalled hook to act as a gate".
  - `"onFailure": "block"` on the hook makes all of these block. It needs
    v2.1.295 or later; this box runs 2.1.346. We have not tested it.
  - It does not catch a hook that swallows its error and exits 0 (V-b, V-c),
    and it does not confine the hook.
- **For this box (our inference).** A future gate here should set
  `onFailure: "block"`, never build shell or Python code out of hook input,
  and be tested once with a missing script and once with a hang.
- **Candidates** (cited, not in the graph): Zhu et al. 2026
  (HarnessSecurity-Bench, arXiv 2610.07639); Zheng et al. 2026 (ActPlane,
  arXiv 2606.25189).
