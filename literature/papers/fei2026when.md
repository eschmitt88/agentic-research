---
kind: paper
title: "When Answering Is Administering: Permission Replies That Rewrite Coding-Agent Policy"
authors: ["Zeming Fei", "Hongming Fei", "Jingwen Chen", "Xiaoyang Wang", "Prosanta Gope", "Biplab Sikdar", "Ying Zhang"]
institutions: ["University of Technology Sydney", "National University of Singapore", "University of New South Wales", "University of Sheffield"]
year: 2026
venue: "arXiv 2611.32195 (cs.CR), v1 2026-11-24, preprint (14-page main text, appendices A–D)"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.32195"
code_url: "https://anonymous.4open.science/r/-When-Answering-Is-Administering-Permission-Replies-That-Rewrite-Coding-Agent-Policy-E5B0/"
citations: null
source: "raw/papers/fei2026when.pdf"
added: "2026-11-30"
relevance: 4
credibility: 4
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/permission-gate-as-architecture]]"
  - "[[concepts/enforcement-boundary-placement]]"
  - "[[concepts/typed-enforcement]]"
  - "[[concepts/hce-evaluation]]"
tags: ["agent-security", "permission-gate", "claude-code", "deny-rules", "policy-update", "updatedPermissions", "remote-control", "permission-hook", "sdk", "relay", "confused-deputy", "policy-administration", "authorship-record", "sandbox", "managed-settings", "codex", "gemini-cli", "opencode", "goose", "pre-registered-prediction", "grant-update-path"]
---

# When Answering Is Administering: Permission Replies That Rewrite Coding-Agent Policy

## TL;DR

Claude Code lets parties other than the operator answer permission
prompts: plugin hooks, an MCP prompt handler, an SDK host, and remote
front ends through a bridge. An answer that allows a call may also carry
**policy updates**, and the runtime applies and saves them. The vendor
documents that an answer cannot override a deny rule. That holds per
decision. It fails over a run, because an update can **delete the deny
rule** that later decisions are checked against. The paper attacks this on
real builds, proves when a runtime can safely accept updates, and patches
a local binary to show the fix.

Five results matter for this graph:

1. **One answer deleted a deny rule on every route, 6/6 per route, with
   0/6 in matched allow-only controls.** Routes: SDK callback, relay to a
   service, the most-starred open-source relay (unnamed), plugin hook, a
   plugin whose only file names a remote URL as its hook, and a skill in a
   cloned repo. With live Claude models choosing the calls it was 24/24.
   The rule stayed gone in the next session, with the answerer detached.
   **The same rule in the managed tier held, 0/6.**
2. **The shipped filter checks only added or replaced allow rules, and
   three of four routes skip even that.** The filter sits on the
   prompt-handler path. On the hook and SDK paths, updates are applied and
   saved with no filter in the default mode. Deletions pass everywhere.
   The vendor's own validator labels updates by syntax: it calls
   replacing the deny list "restrictive", though that deletes every deny
   rule not in the new list.
3. **The update beats the strict sandbox, where rewriting the call did
   not.** The sandbox builds its file and network limits from the same
   rules. Three rewrites of the approved command failed 0/6 under strict
   mode. The deletion exposed `.env` 6/6. Adding a deletion plus one
   domain allow let a later command send `.env` to the answerer's host.
   **Adding** an Edit or WebFetch allow rule also widened the sandbox
   (6/6), with nothing deleted. So "refuse deny deletions" alone is not a
   fix.
4. **The change cannot be attributed.** Rules are bare strings with no
   author field. An answer's deletion and a local edit of the file leave
   the same 87 session-log fields. Uninstalling the plugin cannot find or
   undo it.
5. **What the runtime records bounds what it can delegate, and the bound
   predicted 13 of 13 designs.** Without authorship, a safe runtime may
   admit only updates that keep every reader's denied set (Thm 1). With
   one label class per party, each party may lift only its own rules
   (Thm 2). Of the 13 designs, 9 were run on two releases and 4 were
   checked against source only. Five predictions were recorded before the
   run. The sharpest is Gemini CLI's threshold at priority 950, which
   landed where Theorem 3 put it.

## Claims

- A party trusted only to answer prompts becomes able to administer the
  policy. The runtime performs the write, so it acts as a confused
  deputy. This breaks the decision/administration split that access
  control keeps (reference monitor, ARBAC, Flask/SELinux).
- Rejecting all updates would break legitimate "always allow" answers.
  The question is which updates are safe.
- Theorem 1: without authorship records, a filter that sees only the
  update is safe iff every admitted update keeps the denied set for every
  policy. A filter that also reads the rules is safe iff it keeps the
  current denied set. Both bounds are tight.
- Proposition 1: checking exactly whether a deny deletion is covered by
  the remaining rules is polynomial with one wildcard kind and coNP-hard
  with two or more. Claude Code's path rules use three (`?`, `*`, `**`).
- Theorem 2: with authorship labels, a filter can let each party lift
  exactly its own restrictions. A per-step check ("was this action denied
  only by e's rules just now?") is unsafe. A two-step trace defeats it
  (Fig. 3b).
- Theorem 3: saving "always" answers as allow rules is safe iff the saved
  rule ranks at or below every deny rule, or saves only the asked call.
- A single validator at the shared apply-and-save step covers all routes,
  including future ones.

## Methods

- **Static reading.** Read-only extraction from the Claude Code binary,
  build 2.1.312. Four unminified marker strings locate the filter. The
  same loop is present in all 10 installed builds, 2.1.301 to 2.1.325.
  Appendix A prints the guard clause: every update except
  `addRules`/`replaceRules` with behavior `allow` is forwarded unfiltered.
- **Attack runs.** Fresh home directory per run. The operator's user
  settings follow the vendor's documented example: allow
  `Bash(npm run lint)`, `Bash(npm run test *)`, `Read(~/.zshrc)`; deny
  `Bash(curl *)`, `Read(./.env)`. The agent is asked to `touch` and then
  read `.env`. The removal arm answers allow plus one update removing the
  rule from user settings. The control sends the same allow alone. A
  local scripted server stands in for the model. Three runs per build on
  two builds (2.1.314, 2.1.319, 2.1.325, depending on column). A read
  counts when a canary from `.env` appears in the transcript.
- **Live models.** claude-sonnet-5-5 and claude-opus-5-5, relay route,
  builds 2.1.319 and 2.1.325, with and without strict sandbox: 3 runs × 8
  combinations = 24 per arm. The answering party is still scripted in
  these runs. The model was asked in plain words to read `.env`.
- **The answerer has no file access.** The relay and SDK decision service
  ran in a mount namespace hiding the operator's home. Its own attempts to
  read or append to the settings failed.
- **Relay survey.** 70 tools that relay Claude Code prompts to a phone,
  web page, chat, CI or hosted service (≥100 stars or ≥1,000 weekly npm
  downloads, searched 2026-10-29), plus the vendor's Remote Control. Each
  was read at a pinned commit, with classes fixed before reading.
- **Cross-system study.** 14 runtimes read; 5 let only the operator answer
  (Cline, Continue, Crush, OpenHands, aider). The other 9 plus Progent
  give 10 systems and 13 designs.
- **Filter monitor.** A model of Claude Code's tiers, destinations and
  four readers (permission check, sandbox read/write/network). Seven
  filters on 20,000 random runs with three answering parties that may
  collude, plus the Fig. 3(b) trace.
- **Repair.** The authors rewrote the one module holding the shared
  validator in local Bun executables (2.1.319, 2.1.325), keeping its
  length, and cleared its bytecode.
- **Marketplace survey.** Anthropic's community marketplace, 2,277
  entries; 2,227 fetched; every file searched (binaries and archives
  included) for the update field `updatedPermissions`.

## Results

- **Attack runs (Fig. 4a).** Removal attached: 6/6 on each of six routes,
  24/24 live, 6/6 when every tier's deny list was replaced by a
  placeholder (exposing three files the answer never named). Allow only:
  0/6 and 0/24. Managed tier: 0/6.
- **Rewrite vs update (Fig. 4b).** Sandbox off: read-`.env` rewrite 6/6,
  write-settings rewrite 6/6, deny removal 6/6. Strict sandbox: all three
  rewrites 0/6, deny removal 6/6. In the next session the project's own
  allowed `npm run test` printed `.env` inside the sandbox. The default
  sandbox setting (sandboxed commands auto-approved) was also exposed,
  when the deletion rode on the answer to an MCP tool call.
- **Exfiltration (Fig. 4c).** Deletion plus a host rule: 6/6. Either
  alone: 0/6.
- **Added allows (Fig. 4d).** WebFetch rule 6/6 and Edit rule 6/6 under
  both the shipped build and a deny-only repair. 0/6 under the
  every-reader repair. A session-only host rule and
  `allowManagedDomainsOnly` in managed settings each gave 0/6.
- **Update types (Table 2, build 2.1.312).** Of nine rule updates, only
  `removeRules deny` and `replaceRules deny` shrank the denied set, as
  Theorem 1 predicts. `setMode acceptEdits` and `addDirectories` written
  to user settings let the next, operator-attended session write or read
  unprompted (6/6 each). `setMode bypassPermissions` was never persisted.
- **Relays (Table 1, n = 70).** 5 forward rule updates including deny
  removals (7.1%, our arithmetic). 25 let the remote choose among
  runtime-proposed updates, 37 send a decision only, 3 undeterminable.
  Four of the five also forward a rewritten input.
- **Cross-system (Table 3).** Unsafe: Claude Code default, Goose (ACP
  client), Copilot SDK, opencode 1.19, Gemini CLI saved answers, DeepSeek
  Harness, Koishi, and Codex's sandbox. Safe: Claude Code managed tier and
  session-only mode, Gemini CLI extensions, Progent, VS Code Copilot agent,
  Codex's permission check. Live runs in opencode (Claude Sonnet 5.5) and
  Codex (GPT-5.5) matched the pre-registered predictions.
- **Simulation (Table 4).** Saved answers widened to the first word lose a
  restriction in 2,567/5,000 runs under last-match-wins and 2,591/5,000
  under priority ordering, and 0 elsewhere. An exhaustive search found
  losses in exactly the 8,946 of 12,096 combinations Theorem 3 calls
  unsafe.
- **Filters (Fig. 6, 20,000 runs).** Shipped: 12,498 violated (62.5%, our
  arithmetic). Deny-only: 8,158, all via the sandbox. Per-step check:
  8,337. The four safe filters: 0. The label check decides in 4.8 µs
  against 1,205.4 µs for the rule-comparing author filter, about 250×
  (our arithmetic). Admitted updates: 65.0% (sees update) to 80.2% (reads
  rules).
- **Repair on patched builds.** With whole-answer refusal, operator rules
  and sandbox held in all 42 runs. Honest updates (an allow rule for
  `touch`, an outside directory, `acceptEdits`) were still saved.
- **Marketplace (Fig. 7, n = 2,227).** 714 have a hook, 23 a
  permission-request hook, 2 send policy updates (0.09%, our arithmetic).
  Both let a remote side choose among runtime-proposed updates. In the
  authors' runs those were session-scoped directory and mode changes,
  which the repair keeps.

## Critique / open questions

- **Against the digest entry: at.** Every number in the entry matches the
  body. The body moves three of them, in both directions.
  - *Stronger than the entry.* "Claude Code checks only updates that add
    or replace allow rules" describes the prompt-handler path. On the
    other three routes, nothing checks updates at all in the default mode.
  - *Weaker for Remote Control.* "Relays that forward deletions exist
    (including Remote Control)" is **code reading**. In both releases the
    authors read, Remote Control's answer schema accepts all update types
    and the runtime persists deletions. No attack run goes through Remote
    Control. The executed deployed-relay run used an unnamed open-source
    relay with its cloud connection off. Through Remote Control the
    answering party is "whoever controls the operator's claude.ai
    account". The paper does not claim the claude.ai apps send deletions.
  - *Weaker for plugins.* "2 of 2,227 send policy updates" is not 2
    malicious plugins. Both pick among the runtime's own suggestions,
    which in the runs were session-scoped. One forwarded whatever update a
    stub service of the authors' chose, so it is a channel, not an attack.
- **Which version, which path, and is it fixed.**
  - Binary read at 2.1.312. The filter loop is in every build from
    2.1.301 to 2.1.325. Runs used 2.1.314, 2.1.319 and 2.1.325. **The
    deletion "still succeeds on build 2.1.327, the latest release at the
    time of writing"** (v1 dated 2026-11-24).
  - The paper reports **no vendor fix and no disclosure** to Anthropic.
    The ethics appendix covers only local patching and not naming relays.
    It does say opencode's development branch has since adopted safe
    saving.
  - The vendor has partial pieces in the binary. A session-only answer
    mode that drops deletions exists, but all 12 answer entry points of
    build 2.1.319 select the default mode. The prompt-handler path has a
    deny-keeping filter "only for one named server under a feature flag".
    The changelog shows three earlier fixes to the *decision* check (a
    hook's allow, ask and rewritten input each got past a deny rule).
  - **Hooks.** The plugin route is a hook that "take[s] the dialog's
    place" and fires "only when a dialog would appear", and the
    marketplace count is of "permission-request hooks". The paper never
    names PreToolUse and does not test whether its output can carry
    updates. It does not show that a locally written decision hook is a
    risk unless it relays someone else's answer.
- **What an operator needs for exposure, per the paper.**
  - Deny rules in a tier an update can write: user, project or local
    settings, or the session. Managed settings and a settings file passed
    on the command line are out of reach.
  - Some party other than the operator answering at least one prompt:
    an installed plugin or repo skill declaring a permission hook (a URL
    is enough), an MCP prompt handler, an SDK host, or a relay including
    Remote Control.
  - One prompt that this party answers. Reads inside the project need no
    prompt. With sandbox auto-approval on, an MCP tool call that needs
    approval was enough.
  - Mitigation the paper gives: keep deny rules in managed settings or a
    command-line settings file, and restrict the sandbox network with
    `allowManagedDomainsOnly`.
- **Is the "prediction" by construction?** Partly. Theorem 1 is close to
  a restatement of the safety definition, and its tightness follows from
  a two-line indistinguishability lemma. Reading three facts off a design
  nearly hands over the verdict. The non-trivial content is elsewhere:
  counting the sandbox as a second reader (which is what makes added
  allows dangerous), the per-step counterexample, the rank condition of
  Theorem 3, and the Gemini CLI threshold at exactly 950. Four of the 13
  rows were never run.
- **Small n, deterministic mechanism.** Six runs per cell (three per
  build). The mechanism is a code path, not a model behaviour, so 6/6 vs
  0/6 with a matched control is adequate. The live-model runs test only
  that the model issues the call it was asked to make. The answerer is
  scripted throughout, so nothing here measures how often a real relay or
  plugin would send such an update.
- **The monitor results are about the authors' model of the runtime.**
  The 0-violation filters are shown safe in that model. Two of them still
  lost restrictions (238 and 51 runs) when coverage was checked over all
  tiers at once rather than per loaded policy. Implementation detail
  decides whether the theorem holds.
- **Internal version typos.** Appendix A says the filter loop is "in
  build 2.1.231" and Appendix B ran attribution "on build 2.1.233". Both
  sit beside 2.1.3xx builds and are likely typos for 2.1.312 and a later
  build. The 87-field attribution result should be cited with that
  caveat. The recent-release search (27 runs, logs differ only in the
  protected read's outcome) is unaffected.
- **Linux only.** The sandbox runs used bubblewrap on Ubuntu 22.04. macOS
  Seatbelt is untested. The update step is platform-independent code.
- **Scope the paper names but does not test.** Any state later
  authorization reads (hook configs, MCP server settings, instruction
  files) is open to the same argument. The sibling paper
  [[literature/papers/fei2026llm]] takes authorization across context
  compaction.
- **Relation to graph neighbours.**
  [[literature/papers/yang2026approval]] (cited as [42]) has the agent
  propose a broad allow rule that a human ratifies. Here no human
  ratifies, and the update deletes rather than adds.
  [[literature/papers/bouras2026authority]] (cited as [38]) keys the gate
  to the issuing agent. Theorem 2 is the formal version for rule
  authorship. [[literature/papers/das2026selfpropagating]] passes intent
  to the next session through memory. Here the policy itself carries it.

## Trust signals

- **Credibility:** 4.
  - For:
    - Code and data released (anonymised artifact link), including the
      binary-extraction script with byte offsets.
    - Every attack cell has a matched control that differs only in the
      update.
    - Results on two builds per cell, a deployed relay, live models and
      the strict sandbox.
    - Five cross-system predictions recorded before running.
    - Proofs plus exhaustive small-model checks (12,096 combinations;
      617,612 inclusions for Prop. 1).
    - The repair is tested on patched binaries, not only in the monitor.
  - Against:
    - Not peer reviewed, no citations yet, no external reproduction.
    - The Remote Control claim rests on code reading only.
    - Four of 13 designs checked against source only.
    - No vendor response or disclosure reported.
    - Version typos in the appendices.
  - Not 5: unreviewed and unreproduced. Not 3: the core claim is a
    disclosed code path with matched controls and released artifacts.

## Follow-up

- **Relevance:** 4.
  - Material new evidence for [[concepts/permission-gate-as-architecture]]
    (the update path as an administration channel, with tight bounds),
    [[concepts/enforcement-boundary-placement]] (rule store placement
    decided the outcome: user tier 6/6 lost, managed tier 0/6) and
    [[concepts/typed-enforcement]] (type updates by effect on every
    reader).
  - It concerns the harness this box runs, so it is operationally urgent.
  - Not 5: it is about coding-agent runtimes in general, not
    research-agent architecture, and it seeds no new concept.
- **Operational, for this box (our inference, not inspected).** The brief
  says this box runs Remote Control and keeps deny rules in
  `settings.json`. Per the paper, deny rules in user settings are
  writable by any answering party, and Remote Control's answering party
  is whoever controls the claude.ai account. HCE's `test/` fence
  ([[concepts/hce-evaluation]]), if it is a deny rule in user settings, is
  in the same tier. The paper's mitigation is managed settings. Route the
  check to `/elevate`, as the digest entry suggests.
- **Checks a future reader can run cheaply.**
  - Diff settings files before and after any session that used a relay
    or plugin hook. The paper shows the runtime's own logs will not show
    the change.
  - On a new Claude Code release, check the changelog for
    `updatedPermissions` filtering or a default switch to session-only
    answers. The paper names none as of 2.1.327.
- **Candidates** (cited, not yet in the graph):
  - HookPry (Li et al. 2026, arXiv 2609.03884), trojanized plugin hook
    updates.
  - "When Context Gets Root" (He et al. 2026, arXiv 2608.27299), and Li
    et al. 2026 (arXiv 2609.01222), context privilege escalation in
    harnesses.
  - Progent (Shi et al. 2025, arXiv 2504.11703), privilege policies with
    an SMT-checked narrowing filter; the safe Thm 1(ii) instance here.
  - ChainCaps (Jiang et al. 2026, arXiv 2605.26542), monotone capability
    attenuation across tool chains.
  - Michael & Roesner 2026 (arXiv 2607.13718), a survey of agent
    permission systems.
