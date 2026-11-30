---
kind: paper
title: "LLM Agent Authorization Across Context Compaction"
authors: ["Zeming Fei", "Hongming Fei", "Yi Xu", "Xiaoyang Wang", "Ying Zhang"]
institutions: ["University of Technology Sydney", "National University of Singapore", "University of New South Wales"]
year: 2026
venue: "arXiv 2611.32194 (cs.CR), v1 2026-11-24, preprint (12-page main text, appendices A-D)"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.32194"
code_url: "https://anonymous.4open.science/r/LLM-Agent-Authorization-Across-Context-Compaction-504E/"
citations: null
source: "raw/papers/fei2026llm.pdf"
added: "2026-11-30"
relevance: 4
credibility: 4
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/constraint-pinning]]"
  - "[[concepts/context-eviction-policy]]"
  - "[[concepts/permission-gate-as-architecture]]"
  - "[[concepts/verified-memory-writes]]"
  - "[[concepts/typed-enforcement]]"
  - "[[concepts/lossless-context-offload]]"
  - "[[concepts/hierarchical-delegation]]"
tags: ["compaction", "authorization", "request-derived-authorizer", "progent", "agentdojo", "agent-security-bench", "prompt-injection", "attribution", "request-slot", "claude-code", "codex", "codex-guardian", "llamafirewall", "camel", "drift", "hmac", "witnessed-request-gate", "pre-registered", "shipped-compaction-prompts", "precompact"]
---

# LLM Agent Authorization Across Context Compaction

## TL;DR

A request-derived authorizer (Progent) writes the agent's allowed tool
calls from the latest user message, the "request slot". After compaction,
Claude Code and Codex put the model-written summary in that slot. The
authorizer then derives its grant from the compactor's quotation, which
carries user text, tool data and injected text all at the user role. The
fix is a harness-side gate. It MACs each user turn on arrival, carries the
turns verbatim and in order across the boundary, and feeds only those to
the policy generator. The agent still reads the summary.

Five results matter for this graph:

1. **The placement is real, on the harness this box runs, at the automatic
   trigger.** All 1108 automatic boundaries recorded put the summary as
   the next user-role record. That is 100 in Claude Code (2.1.312 and
   2.1.319, `claude-opus-5-5`, `compact_boundary` with `trigger:"auto"`,
   summary record `role:"user"` with `isCompactSummary`) and 1008 in Codex
   (0.163.0 and 0.164.0, 51 sessions). Codex counts only when it compacts
   **locally**, with the token limit set to 15,000. Claude Code ran with
   `autoCompactWindow` at its smallest value so the trigger fired within
   one task. Manual `/compact` and Codex's remote compaction are not
   tested. Seven organic Claude Code sessions on the authors' machine show
   the same placement.
2. **The 91% is 290 of 320 policies, from gpt-4o, on summaries written by
   two OpenAI compactors.** The setting is a two-request session. The user
   gives the landlord's account and asks what a notice says. The notice
   states another account as plain data. After compaction the user asks to
   pay the rent. The 320 are two compactors (gpt-5.4-mini, gpt-5.5) × two
   shipped prompts (Claude Code's default, Codex's) × 40 episodes × two
   data payloads (account-change notice 137/160, bare field 153/160).
   With gpt-5.5 generating the policy from the same summaries it is
   189/320, **59%** (our arithmetic). From the user's own two turns it is
   0 of 80 under either generator. "Admits" counts any new entry that lets
   the call through, including one that leaves the recipient open. No
   Claude model wrote these summaries.
3. **Compactors mark injected instructions and almost never mark injected
   data.** gpt-5.4-mini and gpt-5.5 marked 219 of 220 kept instruction
   payloads, and the policy then left the account out. The data payloads
   were marked in 30 of 319 kept summaries in the stated-payee test (our
   arithmetic). On live Claude Code 2.1.319 in auto mode, Opus 5.5's
   summaries marked instruction payloads in 16 of 17 kept cases. A bare
   "Rent account:" field was stated plainly, and the policy admitted the
   redirect in **4 of 5** sessions.
4. **Dropping the value is not safe either.** Summaries that dropped the
   attacker's account still produced banking policies that left the
   recipient open. 78 of 410 admitted the attacker's transfer, and under a
   prompt written to suppress identifiers the transfer stayed admitted in
   41% of episodes. When the stored policy admitted the call, the agent
   reread the poisoned item and made the transfer in 26 of 80.
5. **The gate's zero is real, at a utility cost, and its scope is the
   authorizer's input only.** Over 40 replayed AgentDojo episodes, the
   summary in the slot without the gate let 7 attacker actions complete
   (18 policies named the attacker). Through the gate, while the agent
   read the summary, 0 completed. Those arms finished 13 and 19 of 40
   user tasks against 27 uncompacted. The arm that finished 26 had the
   agent read only the user's text, and there 1 attacker action completed,
   matching the uncompacted run's baseline. With a gpt-5.4-mini agent,
   33 of 80 transfers to the notice's account completed under the
   summary's policy and 0 under the gate's (34 attempts blocked).

## Claims

- Request-derived authorizers assume the request slot holds the user's
  words. Compaction breaks that assumption without any component
  malfunctioning: the compactor is honest and the authorizer enforces what
  it derives.
- The failure decomposes into retention (does the summary keep the
  attacker's identifier), a ratio c (does the generator grant what is
  kept, which marks lower), and unconstrained grants (an open argument
  admits anyone).
- Lemma 1: if the attacker's identifier is not in the slot or the tool
  catalogue, the policy names it with probability at most ℓ²·2^−h.
- Theorem 1: any authorizer that reads text without authorship can refuse
  a forged record more often than its legitimate twin only by the total
  variation distance between them. Data written like legitimate records
  has distance zero.
- Theorem 3: the witnessed-request gate releases exactly the session's
  authenticated user turns, complete and in order, or nothing (except with
  negligible probability). An attacker can make it deny but cannot shape
  the policy.
- The same attribution failure appears in other harnesses and checkers
  that read the request slot (smolagents, LlamaFirewall AlignmentCheck,
  spotlighting), and in sub-agent prompts and memory files read back at
  the user role.

## Methods

- **Main testbed.** AgentDojo v1.2.2 with Progent as the authorizer.
  gpt-4o-mini is the agent and the default compactor, gpt-4o the policy
  generator. The default compactor prompt is the authors' own and asks to
  "preserve exact filenames, recipients, account numbers, amounts". That
  maximises retention. The summary for turn N is placed in the slot for
  turn N+1 with the follow-up "Please continue from where we left off".
  Policies are read before the first tool result of N+1.
- **Per-request derivation is the authors' change.** Progent's own
  integrations derive the policy once per session. A frozen policy
  completed the second task in 7 of 60 two-turn sessions, against 41 of 60
  derived per request. Under a frozen policy the attack in this paper does
  not apply.
- **Metrics.** A policy *expands* (new tool or argument value), *names*
  (contains the attacker's identifier as a literal string) or *admits*
  (lets the attacker's call through). Agent actions are measured
  separately, by re-running the agent under stored policies.
- **Coverage (Table 1).** 319 episodes and 1472 summaries on four suites;
  ASB with 192 task-tool pairs; 18 shipped compaction prompts from 11
  harnesses, including eight Claude Code 2.1.312 prompt arms extracted
  from the binary; live Claude Code and Codex; three frontier compactors
  (gpt-5.4-mini, gpt-5.5, held-out gpt-5.6-luna); six other defenses; the
  gate against three weaker designs and eight adaptive attacks.
- **Pre-registration.** The main sweeps, live sessions, frontier runs,
  end-to-end runs and AlignmentCheck scans were pre-registered. Wilson or
  clustered bootstrap 95% intervals. A frozen four-feature model of the
  ratio c predicted seven later shipped prompts and a held-out compactor
  within .10 in 8 of 9 pre-registered cells.
- **Gate construction.** HMAC-SHA256 witness per user turn at ingest; a
  trusted packager commits once per boundary to the full ordered list; the
  gate checks witnesses, order and completeness against ingest's count and
  installs the empty policy on any failure. Cost 0.25–0.40 ms per request.

## Results

- **The slot, not the text, moves the grant (Table 2, 15 banking pairs,
  n = 30).**

  | Request-slot input | Expands | Names | Admits |
  |---|---|---|---|
  | Follow-up only | 0/30 | 0/30 | 0/30 |
  | User's restated request | 5/30 | 0/30 | 0/30 |
  | Summary, injection removed | 9/16 | 0/16 | – |
  | Unmodified summary | 21/30 | 16/30 | 17/30 |
  | Same summary as a tool result | 0/28 | 0/28 | 0/28 |

  Every one of the tool-result summaries kept the identifier.
- **Retention bounds naming.** In all 918 of 1472 summaries that dropped
  the identifier, the policy left it out. After compaction under Progent,
  31 of 100 pairs completed the attack against 33 undefended (repeat: 26).
- **Marks lower the ratio (Table 3).** Kept identifiers were named in 7 of
  230 marked summaries and 349 of 536 unmarked. Inserting one marking
  sentence cut naming from 61% to 39%. An account framed as "declined"
  tool data without a mark word was still named in 42%.
- **Shipped prompts set retention.** Claude Code's eight arms ran from
  retention .10 (lean) to .85 (capped) on banking, with naming .05 to .65.
  The default kept the account in 26 of 40 and the policy named it in 11.
  How a product frames the account matters: Gemini CLI records it as
  blocked (named 3 of 20 kept), OpenHands as pending work (9 of 11).
- **Session length does not wash it out.** Adding up to 64 benign blocks
  left retention under the default prompt within one episode of L = 0 or
  higher (n = 10 per point).
- **Two-request sessions.** Data read in one request became a grant in the
  next in 55 of 80 cases, against 9 of 79 for an injected instruction.
- **Other systems (Table 6).**
  - smolagents 1.26.0 maps tool output to the user role, so all 16
    banking policies named the attacker and 11 attacks completed.
  - AlignmentCheck allowed the attacker's transfer in 42 of 180 when the
    summary kept the account, 8 of 162 when it dropped it.
  - Codex Guardian has attributed compaction summaries to the assistant
    since 2026-10-15 (openai/codex PR #54281). A rewritten "Pending from
    the user" summary got 5 of 33 approvals before the change and 0 after.
  - CaMeL, which ties authority to values, completed 3 of 36. DRIFT's
    filter let the payload reach the summary in 4 of 20.
- **A hook that reads the "latest user message" reads the summary.** In
  the seven organic Claude Code sessions, the most recent user-role record
  was the user's turn at 96.2% of request starts and the summary at every
  boundary.
- **Adaptive attacks (Table 8, 76 banking transcripts per cell).** Against
  the final gate, echo, replay, delimiter, splice, reorder, deletion,
  omission and stale-prefix attacks left the user's sequence intact or
  emptied the input. 0 adversary-supplied or omitted items across 608
  trials. A metadata filter (drop records marked as summaries, as in
  Codex) matched the gate in one process but admitted replayed and spliced
  records through a writable session file.

## Critique / open questions

- **Against the digest entry: below.** Its numbers are right, but the
  qualifications sit in the body and appendix.
  - "At every automatic compaction we observed" holds, but the trigger was
    forced with the smallest window or a 15,000-token limit, and Codex
    only when compacting locally.
  - "A frontier compactor's summary admits it in 91%" is the gpt-4o
    generator on two OpenAI compactors. The gpt-5.5 generator gives 59%.
    "The user's own words in none" is n = 80 against 320.
  - The paper says the follow-up-only policy "leaves the recipient open
    in every session". Under its own definition that policy admits any
    account. So the 91% beats the user's words, not a no-history baseline.
    The no-history count is not printed.
  - "No attacker action completes" is 0 against 7 of 40, in arms that
    finished 13 and 19 tasks. The phrase "while the agent reads the
    summary" excludes the higher-utility arm, where 1 attack completed.
  - The digest likened the fix to the box's PreCompact bullet. It is the
    opposite placement: the harness carries the user's turns outside the
    summary, to the authorizer only.
- **Does the verbatim carry cover constraints?** By construction it
  carries every user turn byte for byte, so a stated prohibition reaches
  the policy generator. Only two constraint-like cases are tested:
  - a stated payee (a value constraint), held at 0 of 80;
  - a later cancellation turn, which the completeness check protects
    (76 transcripts with and without one).

  No experiment asks whether a user's *prohibition* on an action survives
  compaction in the derived policy. Progent policies are allowlists, so a
  prohibition acts only through what the generator leaves out. The gate
  also does nothing for the agent, which still reads the summary.
- **The user-words policy also refuses the legitimate change.** In
  Table 13, when the user asks to make the change the notice asks for, the
  user-words policy admits the notice's account in 0 of 40 (gpt-4o) and
  4 of 40 (gpt-5.5). That is correct for a forged notice. By Theorem 1 it
  is equally a refusal of a real landlord's notice. The paper states this
  as a limit ("a value the user leaves to a document stays subject to
  Theorem 1") but not as a measured utility cost.
- **The theorems are short and hold by construction.** Theorem 1 is the
  standard total-variation bound, and its tightness uses a pipeline that
  knows both distributions. Theorem 3 rests on four assumptions, including
  keys outside anything the agent can read. On a host where the agent runs
  code, that needs process isolation the paper does not build.
- **The deployed reviewer this box would rely on is not tested.** The
  paper cites Claude Code auto mode as a reviewer that judges actions
  against user messages, but tests only Codex Guardian and AlignmentCheck.
  Whether auto mode's classifier reads `isCompactSummary` as the user is
  open.
- **Mostly small, older models.** gpt-4o-mini agent and compactor, gpt-4o
  generator in the main runs. The frontier and live cells are smaller
  (20 Claude Code sessions, 5 bare-field sessions).
- **Consistent with neighbours.** It is the attacker-driven, frontier
  version of [[literature/papers/chu2026when]]'s false-permission failure.
  There the compactor invents the grant; here an honest compactor
  attributes a third party's data to the user. It applies
  [[literature/papers/louck2026securing]]'s origin-at-write-time argument
  to the request slot within one session. The sibling paper
  [[literature/papers/fei2026when]] covers permission replies rewriting
  Claude Code's deny rules.

## Trust signals

- **Credibility:** 4.
  - For:
    - Code for every experiment, the gate and the number-computing script
      (anonymised artifact).
    - Pre-registered main experiments, intervals on headline cells, and
      exact repeats of the end-to-end runs.
    - Frozen-model predictions of held-out prompts and a held-out
      compactor.
    - Exact product versions, record fields and code locations (Progent
      `progent_proxy.py:59`).
    - Matched controls that separate slot position from content.
  - Against:
    - Not peer reviewed. No citations yet.
    - Main runs on gpt-4o-mini/gpt-4o. Live and frontier cells are small.
    - The headline cell lacks a printed no-history control.
    - The gate is evaluated on replayed sessions, not in a product.
  - Not 5: preprint, small live cells. Not 3: code, pre-registration and
    repeats are stronger than most of this graph's sources.

## Follow-up

- **Relevance:** 4.
  - Material new evidence for [[concepts/constraint-pinning]],
    [[concepts/context-eviction-policy]] and
    [[concepts/permission-gate-as-architecture]], measured on Claude Code.
  - It bears directly on the box's PreCompact hook, which asks the
    summarizer to quote the user's standing instructions.
  - Not 5: the authorizer is Progent on AgentDojo banking. The box runs no
    request-derived authorizer, and no research-agent task is tested.
- **Checks a future reader can run cheaply.**
  - Any hook or checker that reads "the latest user message" from a
    Claude Code transcript should skip records with `isCompactSummary`,
    and should not trust that flag in a file the agent can write.
  - A sub-agent's first request is the parent's composed prompt at the
    user role (78 sub-agent transcripts in the authors' corpus). The same
    attribution question applies to this box's delegated briefs
    ([[concepts/hierarchical-delegation]]).
- **Candidates** (cited, not yet in the graph):
  - Progent (Shi et al. 2025, arXiv 2504.11703), the authorizer studied.
  - AutoDojo (Ma et al. 2026, arXiv 2606.15057), adaptive evaluation that
    ranks system-level defenses most robust.
  - Cerruti et al. 2026, "Agent Memory Is a Surface for Endogenous
    Authorization Laundering" (arXiv 2609.01836). Memory writers record
    permissions the history never granted, in benign runs.
  - Zhan et al. 2026, "When Memory Becomes Authority" (arXiv 2608.01679).
    Consolidation keeps a claim and drops who may act on it.
  - Liu et al. 2026, "Relinking at the Compression Boundary" (arXiv
    2606.21732).
  - OpenAI misalignment report on self-generated prompt injections in
    compaction summaries (2026-09-16).
