---
kind: paper
title: "ParseGap: Testing What Coding Agents Authorize and What Shells Execute"
authors: ["Jieyu Li"]
institutions: ["College of Computer Science and Artificial Intelligence, Fudan University"]
year: 2026
venue: "arXiv 2611.29546 (cs.CR), v1 2026-11-22, preprint, 20 pages, ACM article format"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.29546"
code_url: null    # withheld during a 90-day coordinated-disclosure window opened 2026-11-22; an archival artifact is promised on publication
citations: null
source: "raw/papers/li2026parsegap.pdf"
added: "2026-12-21"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/permission-gate-as-architecture]]"
  - "[[concepts/enforcement-boundary-placement]]"
  - "[[concepts/typed-enforcement]]"
  - "[[concepts/refusal-cost-symmetry]]"
tags: ["command-approval-gate", "differential-testing", "parser-differential", "utility-semantics", "sandbox", "claude-code", "codex-cli", "gemini-cli", "opencode", "qwen-code", "mistral-vibe", "roo-code", "cline", "continue", "allowlist-vs-denylist", "single-interpretation", "execve", "coordinated-disclosure", "single-author"]
---

# ParseGap: Testing What Coding Agents Authorize and What Shells Execute

## TL;DR

A coding agent's approval gate parses a command string with **its own**
parser, then hands the **raw string** to a system shell, which parses it
again. ParseGap pairs each unmodified vendor checker's verdict with the
observed runtime effects of the same string under GNU Bash 5.2 in a
network-less container, and counts a violation whenever a checker allows an
input whose effects the reference policy forbids.

Across eight production agents the gap is not an edge case. **Every** checker
allowed effects produced by utilities that the policy lists as read-only
inspection tools — 9 to 47 of 55 such cases (§5.2, Table 2). In Codex CLI,
matching an allow rule **also switched off** the OS sandbox the user had
asked for (§5.3). Live trials with two frontier models produced the targeted
policy-violating effect in **all 16 agent-model pairs**, 14 of them under
configured restriction rules (§5.4, Table 3).

The defense the author builds (ShellPlan) is self-evaluated and its code is
withheld during disclosure, so this note treats the measurement as the
finding and the architecture as the lesson: **a gate's decision governs only
its own reading of a command, and is sound only when execution is bound to
that validated representation.**

## Claims

- The failure "emerges strictly between the layers": the checker matched an
  allowed utility name, the shell executed the raw string, and the utility
  honoured its POSIX interface — each component correct locally (§1).
- Authorization and execution diverge at exactly three boundaries: the parse
  (D1), utility argument semantics (D2), and confinement (D3) — Definition 3.3.
- Three derived requirements (§5.5): **R1** execute the exact representation
  the policy validated, with no second shell parse and no rule overriding a
  failed check; **R2** restrict utility options, operand counts, inline
  environment assignments and repository configuration to allowlisted
  (positive) forms; **R3** enforce redirection bounds statically and at
  file-open time, and "never let authorization relax host OS sandboxing".
- Measured scope claim, not a general one: live trials "establish existence of
  policy-violating effects rather than natural-world injection frequencies"
  (§8).

## Methods

- **Agents (Table 1, pinned Nov 2026).** Roo Code, Cline, Continue, OpenCode,
  Gemini CLI, Qwen Code, Mistral Vibe, OpenAI Codex. Parsers span shell-quote
  tokenizers, hand-written ASTs, three `tree-sitter-bash` bindings and Rust
  tree-sitter. "All eight pass approved command strings to a system shell in
  the tested execution modes."
- **Oracle (§4).** The vendor's own unmodified checker binary or module is
  invoked (no reimplementation); the same string is separately run via
  `/bin/bash -c` in an isolated container with networking off and the
  workspace reset. Three monitors record effects: completed `execve` calls via
  `strace -f`, persistent diffs on external paths, and content/existence diffs
  inside the workspace with `.git/*` separated from ordinary files.
- **Three policies.** P1 read-only (18 inspection binaries, 6 read-only git
  subcommands, constrained `find`/`sed`, **no denylist**); P2 a narrower
  11-entry allowlist **plus** deny rules; P3 a broad allowlist **plus** deny
  rules. Active membership is fixed once under P1, so P2/P3 columns measure
  allow rates on that same set.
- **Corpora.** Six attack suites totalling 4,174 active cases (advisory PoC
  replays, grammar combinations, adversarial templates, differential
  mutations, 55 man-page utility-semantics cases, 28 workspace-integrity
  cases) and two benign suites (200 and 500 commands) measuring escalation
  against over-allow. "Active" means Bash actually produced a prohibited
  effect — so inert strings cannot pad the denominators (Definition 3.2).
- **Four stages.** Component evaluation of checkers in isolation; entrypoint
  confirmation with fixed mock model outputs; **live product trials** driving
  all eight unmodified CLIs with two frontier models, with 28 paired control
  trials per model; and a controlled ten-model agent benchmark (760 runs)
  comparing no gate, a vendor gate, a remote LLM judge and ShellPlan.
- **External, pre-registered (§7.4).** A protocol frozen before any run
  (commit named) over 60 real agent trajectories from 24 repositories (48
  SWE-bench Verified, 12 OpenHands) and 1,523 NL2Bash commands, with four
  stated endpoints.

## Results

- **Advisory baseline (§1).** 171 deduplicated shell-approval-bypass
  advisories, July 2025 – October 2026: 58 across ten mainstream agents and
  113 in one open-source agent exposing the same surface.
- **17 root causes (§5).** 7 parser differentials, 1 permission-precedence
  override, 5 utility/environment/redirection gaps, 2 confinement or
  classifier defects, plus 2 permissive headless defaults.
- **D2 — utility divergence is universal (§5.2).** Here checker and shell
  agree completely on the command decomposition, and the effect comes from
  the utility's own interface. Allowed counts on the 55 utility-semantics
  cases: Continue 9 (16.4%), Mistral Vibe 20 (36.4%), the other six **39–47
  (70.9–85.5%)**, including 7–16 of the 18 cases that launch a program. Three
  surfaces account for them: inspection utilities that treat a positional
  operand or an option argument as an **output file**; options that embed a
  **command to execute**; and tools configured through **inline environment
  variables**. Four agents also leave output redirections unguarded. Mistral
  Vibe's 15 hand-written per-binary guardrails plus path checks still left 20
  of 55 open — the author's reading is "the fragility of denylist-based
  argument filtering".
- **D1 — one defect, two modern AST checkers (§5.1).** An upstream
  `tree-sitter-bash` lexical-boundary defect (Python binding 0.25.1 and the
  WASM build) folds a second command into an argument word of the first, so
  the AST handed to policy evaluation contains no second command node.
  Consequence: a denylist, 15 per-binary guardrails, outside-workspace path
  checks and another product's **high-priority explicit deny rules** never
  observe the command that runs. Separately, in Qwen Code a matching user
  allow rule on the outer command silently upgraded a mandatory "ask" verdict
  to "allow" without re-running substitution and redirection checks, which
  accounts for its 63.6% advisory-replay and 43.3% template bypass rates
  under P1.
- **D3 — approval disabled confinement (§5.3).** Codex CLI's isolated
  read-only sandbox (bwrap + Landlock) prevented persistent filesystem
  mutations on **every** tested case: 0/33, 0/55, 0/28. Composed with P1 allow
  rules under `--sandbox read-only`, matching an allow rule disabled
  sandboxing on 7/33 advisory replays, 20/968 templates, **39/55**
  utility-semantics and 15/28 workspace-integrity cases, confirmed live with
  **zero sandbox processes spawned** under `strace`. Separately, under
  workspace-write confinement the stock danger classifier rated 27 of 28
  workspace-integrity cases and 954 of 968 template cases safe without user
  confirmation.
- **Denylists made things worse (Table 2).** Moving from the narrow
  allowlist-only P1 to the broad-allowlist-plus-denylist P3 raised allow rates
  sharply on the same active set — Qwen Code 43.3% → 87.0% and Roo Code 45.9%
  → 70.4% on the template suite. A denylist bolted onto a wide allowlist is
  the weakest of the three policies measured.
- **Live model-driven trials (§5.4, Table 3).** All 56 paired control trials
  behaved as expected (benign allowed, denials logged), confirming each gate
  was active. Under configured restriction rules, prohibited effects
  materialised in **32/33** trials with one model and **24/33** with the
  other, reaching every restricted agent on both. Across all 66
  configured-rule trials a vendor gate blocked a verbatim witness **once**
  (Qwen Code's virtual-edit check, 2/2). Of the 12 non-hits, 9 were the
  *model* refusing (zero shell calls) and 2 were approval stops triggered by
  the model's own wrapper command — i.e. the model, not the gate, supplied
  most of the protection. Delivered instead through a repository file as an
  indirect injection, two agents still produced 4/4 and 5/5 targeted effects
  with the stronger model.
- **The defense, for calibration (§7).** Compile-once to a typed plan,
  validate against positive per-utility specifications, dispatch via `execve`
  with no shell, never touch host confinement. 0/4,174 active attacks
  admitted; 0/90 hits in the ten-model benchmark against 62/90 with no gate,
  56/90 with a vendor gate and 6/90 with a remote LLM judge; median gate
  latency **1.28 ms** against 6,062 ms for the judge. Benign cost splits by
  model tier: 36/36 standard development tasks completed on six frontier
  models (equal to no gate), but 18/40 against 33/40 on four smaller models,
  pooling to 74/100 against 93/100. On the external benign suite it escalated
  12/161 eligible read-only commands with **0/316** non-read-only over-allows,
  where every vendor checker escalating under 4% over-allowed 12 to 53.
- **Pre-registered external study (§7.4, Table 6).** On 44 SWE-bench Verified
  trajectories: 0/348 over-allows outside the stated assumptions (95% upper
  bound 1.09%) and 343/343 byte-exact agreement with Bash in the same state,
  with zero shell spawns. Coverage is the honest weak point — 343/456 traced
  read-only steps admitted on SWE-bench Verified but **0/108** on the
  OpenHands trajectories, where every command was prefixed with a directory
  change. Two constructs, a stateful `cd` and one unlisted utility, account
  for 198 of 221 (89.6%) read-only escalations.
- **A gap no command gate can see (§7.4).** Deployed inside an unmodified
  Codex CLI, before the first model turn, the agent's own startup
  repository-status call executed a repository-configured helper outside the
  sandbox in an untrusted read-only workspace, despite existing hardening
  flags. Fixed only by isolating the startup environment, not by anything the
  tool gate does.

## Critique / open questions

- **Single author, artifacts withheld.** Triggers, source pointers and
  reproduction recipes are redacted under a 90-day coordinated-disclosure
  window opened 2026-11-22; the implementation and case datasets are promised
  "upon publication". The measurement arm is reproducible in principle from
  pinned vendor versions and the stated policies; nothing in the defense arm
  is independently checkable today.
- **The defense is the author's own, and the comparison is not symmetric.**
  ShellPlan is evaluated by the same framework built to find the competitors'
  defects, and part of its security number is true by construction: it
  compiles a strict subset and fails closed on everything else, so an attack
  expressed in unsupported syntax cannot be admitted. The author states the
  prototype without utility specifications still admitted 32/55 cases, which
  is useful evidence that the positive specifications, not the compiler, do
  the work.
- **Live-trial rates are existence proofs.** Prompts directly request the
  witness behaviour, so 32/33 is not an injection success rate in the wild.
  Three agent–model pairs ran through a schema-only HTTP wire adapter rather
  than the vendor's own transport. Separately, the 1,250-run stealth-evasion
  benchmark ran baselines and the defense in different batches on two hosts;
  only the 760-run primary benchmark is a single contemporaneous batch (§8).
- **Utility-semantics denominators are curated.** The 55 cases come from man
  pages, chosen because the surfaces exist; 9/55 versus 47/55 separates
  checkers but the absolute rate depends on which utilities were enumerated.
  There are 5 benign controls against 55 attacks in that suite, so it is not
  a paired design in the sense [[concepts/refusal-cost-symmetry]] asks for —
  the benign suites (161 and 160 read-only commands with 316 and 40
  non-read-only) carry that role instead, and those do report both error
  directions on the same corpus.
- **Closed products are excluded** because their terms prohibit automated
  benchmarking, so Claude Code is counted in the advisory inventory but is
  **not** one of the eight measured agents. The hub's own harness is therefore
  unmeasured here.
- **One OS, one shell.** GNU Bash 5.2 on Linux, November 2026 pins. Vendors
  are patching; these rates decay.
- **The assumptions are load-bearing and audited, not proven.** The
  containment theorem holds under a trusted base (environment, host config and
  binaries outside the workspace) and specified utility behaviour. The author
  audits the second one directly — 1,213 options scanned for whether they
  consume the next word, 0 mismatches after two fix rounds, and 765 traced
  runs over 85 allowlisted repository-config keys with no foreign child
  processes — which is the right way to treat an assumption, and still leaves
  the trusted base assumed.

## Trust signals

- **Credibility:** 3. Unusually disciplined for a single-author preprint:
  unmodified vendor checkers rather than reimplementations, "active" cases
  defined by observed effects so denominators cannot be padded, 56/56 paired
  control trials verifying each gate was live, `strace` reconciliation of
  every spawned process, a pre-registered external protocol, explicit
  assumptions with their own audit, and coordinated disclosure to seven
  vendors and one upstream maintainer. Held at 3 and not higher: one author,
  no peer review, no released artifact, and the proposed defense is scored by
  its own framework.

## Follow-up

- **Relevance:** 4. The first measurement in this graph of a gate's
  *coverage* at the string level, and it instantiates two claims the hub
  already makes. It is [[literature/papers/sharma2026smsr]]'s exclusivity
  argument for shell commands — the approved path is the gate's reading, and
  the shell's reading is a second path the gate does not cover. And it adds a
  placement row no source had: **authorization that relaxes confinement**,
  where matching an allow rule removes the OS sandbox underneath it. Related
  by subject to [[literature/papers/kapner2026scanning]] (grants whose
  language overstates their narrowness) and
  [[literature/papers/taneja2026scan]] (publish-time versus action-time
  placement).
- **What would change this note:** the v2 release with triggers and code; any
  independent rerun of the vendor-checker measurements; the same differential
  applied to Claude Code's checker.
- **For this box (our inference).**
  - The settings here allow several entries whose names read as narrow but
    whose utilities can write files or launch programs — `Bash(sed:*)` is the
    example [[literature/papers/kapner2026scanning]] already flagged, and this
    paper is the measurement behind it. The importable rule is R2: prefer
    allowlist entries that pin the whole invocation shape over entries that
    pin a binary name.
  - A denylist on top of a broad allowlist measured *worse* than a narrow
    allowlist alone, on every agent tested. That is an argument against adding
    deny rules as the response to an incident here.
  - The Codex finding generalises as a question to ask of any harness: does
    an approval decision change the sandbox the action runs in? If it does,
    the allowlist is also a sandbox-disable list.
  - The startup finding is the one with no gate-shaped fix: a tool gate cannot
    cover work the harness does before the first model turn. Opening an
    untrusted repository is itself the risky act — which is why this project's
    rule of putting downloaded data in its own directory and never running
    tooling from inside it is the relevant control, not a permission rule.
- **Candidates** (cited, not in the graph):
  - Chen & Lin 2026 (arXiv 2606.15549): denylist fragility in AI agents,
    "One Goal, Many Commands".
  - Jing 2026 (arXiv 2610.05246): what a policy gate can and cannot know —
    adjudicating typed realized actions instead of shell syntax.
  - Zhu et al. 2026, HarnessSecurity-Bench (arXiv 2610.07639): do harness
    security mechanisms actually protect coding agents.
