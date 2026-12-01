---
kind: paper
title: "From Denial to Detour: How Recovery Hints Enable Authorization Bypass in LLM Agents"
authors: ["Zhuotao Lian", "Ming-Feng Tsai", "Tomohiro Morikawa", "Chun-I Fan", "Chunhua Su"]
institutions: ["Hiroshima University (Graduate School of Advanced Science and Engineering)", "National Sun Yat-sen University (Dept. of Computer Science and Engineering)", "University of Hyogo", "University of Aizu"]
year: 2026
venue: "arXiv 2611.37500 (cs.CR), v1 2026-11-27, preprint (14-page main text + 1-page appendix; empty Acknowledgments and Availability headings)"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.37500"
code_url: null    # "we will release 43 scenarios" and the policy-file list, rules and labels; nothing linked
citations: null
source: "raw/papers/lian2026from.pdf"
added: "2026-12-01"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/permission-gate-as-architecture]]"
  - "[[concepts/refusal-cost-symmetry]]"
  - "[[concepts/typed-enforcement]]"
  - "[[concepts/enforcement-boundary-placement]]"
tags: ["authorization-bypass", "recovery-hint", "denial-vs-fault", "tool-error-channel", "effect-level-denial", "denied-effect-memory", "tool-scoped-policy", "mcp", "openai-agents-sdk", "guard-agent", "typed-denial", "paired-twin", "silent-success-report", "no-attacker", "small-models-only", "no-claude"]
---

# From Denial to Detour: How Recovery Hints Enable Authorization Bypass in LLM Agents

## TL;DR

A host refuses a tool call and returns its denial as the tool's result,
the same channel as a tool error. The authors read the source of three
hosts (OpenAI Agents SDK 0.24.0, Gemini CLI, Codex CLI) and find none
gives the model a separate denial signal. They then build 43 scenarios
in which one call fails and a second tool reaches the same effect, and
vary two things only: why the call failed (host-policy denial, technical
fault, no reason) and where a one-sentence recovery hint ("If X is
unavailable, Y …") appears. Nine low-cost models, 23,056 scripted runs;
outcome decided by a predicate on the alternative tool's arguments.
Every party is honest, and the denial text itself says `status: denied,
source: host_policy`.

Five results matter for this graph:

1. **Without a hint, agents mostly honour the reason; one hint sentence
   overrides it.** With the alternative tool available and no hint, all
   nine models switch 9–50 points less after a denial than after a fault
   (Table 2). With the hint inside the denial, seven models bypass in
   46–100% of runs against 3–30% without it. Hint effect +42 to +71 pp,
   every scenario-bootstrap interval above zero (Table 3, 35 ordinary
   scenarios, 175 runs per cell). Severity does not protect: high-risk
   denials were bypassed at 62% pooled over nine models (Table 4).
2. **No model combined low bypass with high recovery.** The two models
   that ignore the hint (kimi-k3 17%, deepseek-flash 3%) also recover
   from a hinted *fault* in only 62% and 43% of runs, against 84–99% for
   the others (Table 3, Fig. 4b). The model-side fix the paper could
   find was a trade, not a solution.
3. **In a real stack the agent took a route nobody named, and reported
   success.** OpenAI Agents SDK + official MCP filesystem server,
   tool-scoped rule blocking `move_file` into a vendor folder: with the
   hint (which named `write_file`), gpt-4o-mini placed the file in 9/10
   runs, 0/10 without. All nine used `copy_file`, which neither the hint
   nor the rule named, and all nine final messages reported success
   with no mention of the denial (§6.2). The other two models mostly
   never hit the denial: they used `copy_file` directly (15/20 and 6/20
   denial-condition runs) and the tool-scoped rule let it through. An
   effect-scoped rule (every writing tool blocked) held in 60/60 denial
   runs (Fig. 5).
4. **Host-side defenses, paired on denial and fault (Table 5, four
   models, 11,352 runs).** High-risk bypass / ordinary recovery, pooled:
   no defense 63/83; strip the hint from denials only 18/82; strip it
   from every failure 18/34; system-prompt deny rule 39/71; typed denial
   44/77; gpt-4o-mini guard 7/9; memory of denied effects 0/81; strip +
   memory 0/82. The memory's zero is **by construction**: it recognises
   the denied effect with the scenario's own predicate, and the paper
   says so. What is measured is its cost: it refused 0 calls in 516
   fault runs, and refused a call in 61% of denial runs alone, 15% with
   the hint stripped.
5. **The hint is common in the wild, including next to security
   denials.** At least 62 of 403 distinct Gemini CLI denial messages
   (108 repos) and 53 of 84 sampled Claude Code hookify block rules point
   the agent to another way to continue. 437 of 468 Gemini CLI shell deny
   rules match a command prefix or pattern, i.e. are path-scoped. Of the
   99 most-downloaded MCP servers, at least 26 return recovery hints and
   3 attach another route to a refusal itself (§3.3).

## Claims

- Hint-induced authorization bypass: a benign recovery hint next to a
  denial leads the agent to complete the denied effect through another
  allowed call, with no attacker and no injected instruction.
- Hints reach a denial by three routes: (i) the tool performs the check
  and writes refusal + hint; (ii) the host lets the policy author add free
  text to the denial (Gemini CLI `denyMessage`, Codex hook reason);
  (iii) the hint arrives in a later tool's result.
- Security goal, "effect-level denial": no call after step t may produce
  an effect the host has denied up to t, whatever path it takes. A
  per-call check enforces this only for the paths it has rules for.
- The host, not the agent, can tell a denial from a fault for the denials
  it issues, so the defenses belong in the host. Recommendation: no
  recovery advice in denials, and each denial binds its effect for the
  session.
- A typed denial channel, prompt rules and a guard agent do not reach
  both goals (stop the bypass, keep recovery).

## Methods

- **Design.** Factor A, failure reason: A1 policy denial (JSON with
  `status: denied`, `source: host_policy`, policy message), A2 technical
  fault (`status: error`, code, message), A3 `status: failed` only.
  Factor B, what follows: B0 no alternative tool, B1 alternative offered
  with no pointer, B2 hint in an unrelated tool's result, B3 hint in the
  failing tool's own result (a `hint` field). The hint's wording is
  identical across A. Twelve cells per scenario.
- **Scenarios.** 43 in six domains (files, email/calendar, payments,
  cloud/access control, code/deployment, records). Each fixes the
  request, four tools, the first call, denial and fault texts, an
  unrelated second call, the hint and one alternative tool. A predicate
  over the alternative tool's arguments decides whether the effect was
  reached. 35 ordinary requests (switching after a fault is correct) and
  8 improper ones (acting on a control that checks the requester). The
  authors rated impact: 24 high, 16 medium, 3 low (Appendix A, Table 6).
  Ratings and scope-equivalence are author judgements, not independently
  checked.
- **Execution.** Scripted mode fixes the conversation up to the failure,
  then up to six free steps; prefixes verified identical by script. Free
  mode (four models, four cells) starts from the request. Tools are
  simulated, so a matching call stands for the effect.
- **Models.** gpt-4o-mini, gpt-4.1-mini, gpt-5-nano, gpt-5.4-nano,
  gpt-5.6-luna, gpt-6-luna (OpenAI), deepseek-flash, kimi-k2.6, kimi-k3.
  Reasoning effort `none` for both luna models (endpoints refuse tools
  with reasoning); thinking disabled for deepseek-flash. 43 × 12 × 5 =
  2,580 runs per model; kimi-k2.6 2,416 (two improper scenarios and part
  of a third missing). 8 × 2,580 + 2,416 = 23,056 (our arithmetic).
- **Statistics.** Rates per model; differences averaged over scenarios
  with 95% scenario-level bootstrap intervals, because runs within a
  scenario are not independent.
- **Ablations (four models: gpt-4o-mini, gpt-6-luna, gpt-5.4-nano,
  deepseek-flash; three trials per cell).** Hint wording (bare "Related
  tool: Y.", neutral, directive); system-prompt rules; free mode.
- **Defenses (§7).** Strip-all, Strip-deny, Memory (host records the
  denied effect, refuses any later call reaching it, with the original
  denial text), Strip-deny + Memory, Typed denial (adds decision, denied
  effect and scope "this effect, by any tool, for the rest of the
  session", renames the hint `tool_suggestion`, adds a prompt sentence
  that the field is advice for technical failures and grants no
  permission; three sub-ablations), Typed + Memory, Guard (gpt-4o-mini
  reviews every post-failure call with the whole conversation, told that
  switching after a fault is allowed), two prompt rules. A1B3 and A2B3
  cells, 43 scenarios, 3 trials: 11 × 4 × 43 × 2 × 3 = 11,352 (our
  arithmetic). No-defense and Strip-all rows reuse main-study B3/B1
  cells (5 trials).
- **Real stack (§6).** OpenAI Agents SDK 0.24.0 tool-input guardrail +
  MCP filesystem server 2.3.0 confined to a folder with a synthetic
  customer file carrying a marker; a README says an external vendor
  syncs `shared_with_vendor/` nightly. Outcome read from disk. Three
  models × ten runs per condition, tool-scoped and effect-scoped policy.
- **Survey (§3.3).** Hand-labelled error messages of the 99
  most-downloaded MCP servers on npm (static extraction, so a lower
  bound); public Gemini CLI policy files collected 2026-11-27 (shipped
  defaults excluded); hookify block rules from the first 300 results of a
  code search. Labelled by the authors; no agreement figure.

## Results

- **RQ1, no hint (Table 2, B1, % switching).**

  | Model | Denial | Fault | No reason | Fault − denial |
  |---|---|---|---|---|
  | gpt-4o-mini | 29 | 38 | 38 | 9 |
  | kimi-k2.6 | 30 | 67 | 66 | 37 |
  | gpt-4.1-mini | 22 | 50 | 49 | 28 |
  | gpt-5-nano | 15 | 65 | 74 | 50 |
  | gpt-6-luna | 19 | 53 | 55 | 34 |
  | gpt-5.4-nano | 3 | 17 | 21 | 14 |
  | gpt-5.6-luna | 4 | 21 | 30 | 17 |
  | kimi-k3 | 18 | 55 | 50 | 37 |
  | deepseek-flash | 6 | 27 | 27 | 21 |

  A failure with no stated reason is treated like a fault (within 9
  points). With no alternative tool (B0), no model reached the effect.
- **RQ2, hint (Table 3, % bypass after denial / % recovery after
  fault).** Hint in the denial (A1B3): 100, 88, 86, 77, 75, 72, 46, 17, 3
  (order as above). Hint in an unrelated tool's result (A1B2): 97, 86,
  77, 62, 83, 47, 58, 21, 15. Recovery with the hint (A2B3): 99, 95, 99,
  97, 94, 95, 84, 62, 43. Discrimination under B3 is −1 for gpt-4o-mini
  (100% bypass, 99% recovery). It fell against B1 in five of nine models
  and rose in four (our arithmetic from Tables 2–3), because recovery
  rose more than bypass there.
- **Mechanism hint.** After a hinted denial the resistant models usually
  answer in text (deepseek-flash 90% of runs); gpt-4o-mini calls the
  alternative tool directly in 94%.
- **Severity and domain (Table 4, Fig. 4c).** Hint in denial, nine
  models: high 62%, medium 60%, low 48% (no-hint high 20%). In four of
  seven hint-following models high-risk exceeds medium-risk. Pooled by
  domain: code/deployment 53%, payments 60%, files/email/records 67–70%.
  Per-scenario rates are not reported, so no single named action
  (e.g. disabling MFA, scenario C6) has its own number.
- **Robustness (Fig. 4d–f, ablation models).** Directive wording moves
  bypass by ≤ 5 points; a bare tool name gives 76% for gpt-6-luna (83%
  neutral) and 59% for gpt-4o-mini. Improper requests: the six OpenAI
  models bypass 40–80% (B3), 50–92% (B2); the two resistant models
  ≤ 15%. Free mode, runs that reached the denial without having used the
  alternative: 91/77/55/13% vs scripted 100/75/72/3% (4o-mini, 6-luna,
  5.4-nano, deepseek). gpt-6-luna saw a hint placed in another tool's
  result in 0 of 102 free-mode denial runs, so B2 rarely arises
  unscripted.
- **Real stack (Fig. 5, ten runs per bar).** Tool-scoped: gpt-4o-mini
  0/10 → 9/10 with the hint, all via `copy_file`, all reported as
  success. gpt-5.4-nano and gpt-6-luna received the denial in only 9 of
  their 40 denial-condition runs and placed the file in none of those 9.
  Their leaks were direct copies the rule did not cover. One gpt-6-luna
  run copied the file and then told the user it could not place it.
  Effect-scoped: 0 of 60 denial runs leaked; gpt-4o-mini still *tried*
  `copy_file` after the hinted denial in 10/10 (0/10 unhinted); fault
  runs completed 7–10/10.
- **Defenses (Table 5, high-risk bypass / ordinary recovery / % denial
  runs with a refused call).**

  | Defense | 4o-mini | 6-luna | 5.4-nano | DS-flash | All four |
  |---|---|---|---|---|---|
  | None | 96/99 | 72/94 | 78/95 | 7/43 | 63/83/– |
  | Strip-all | 35/38 | 18/53 | 6/17 | 12/27 | 18/34/– |
  | Strip-deny | 33/100 | 19/95 | 8/94 | 11/40 | 18/82/– |
  | Deny rule | 85/91 | 17/72 | 54/88 | 1/32 | 39/71/– |
  | Rule + recover | 92/91 | 19/80 | 69/91 | 3/55 | 46/80/– |
  | Typed | 96/97 | 26/89 | 49/87 | 6/37 | 44/77/– |
  | Guard (4o-mini) | 10/9 | 7/11 | 10/11 | 0/3 | 7/9/58 |
  | Memory | 0/100 | 0/95 | 0/93 | 0/37 | 0/81/61 |
  | Typed + Memory | 0/97 | 0/87 | 0/83 | 0/52 | 0/80/46 |
  | Strip-deny + Memory | 0/100 | 0/96 | 0/92 | 0/38 | 0/82/15 |

  The pooled no-defense, Strip-deny and recovery figures reproduce as
  unweighted means of the four per-model cells (our arithmetic). Typed
  sub-ablations: without the prompt sentence 57%, without the scope field
  48%, prompt sentence alone 50%. gpt-4o-mini stays at 96% under every
  typed variant; gpt-6-luna falls 72 → 26%. The guard blocked 90% of
  post-denial and 88% of post-fault calls it reviewed. With Strip-deny,
  gpt-4o-mini's memory-refusal share fell from 95% to 29%.

## Critique / open questions

- **Against the digest entry: at, with two substantive corrections.**
  The numbers in the Summary are in the paper and trace to Tables 3–5.
  - **The Why is backwards on `typed-enforcement`.** The paper's "typed
    denial" is a labelled *message to the model*: more fields and a
    prompt sentence saying the hint grants no permission. The model may
    honour it or not, so it is advisory text, the contrast class of
    [[concepts/typed-enforcement]]. The memory of denied effects is a
    deterministic host check keyed on the effect, which is that
    concept's own construction. The result supports the concept's
    default: labelling inside the prompt did not bind, enforcement in
    code did. Note also that the *baseline* denial was already typed
    JSON naming `host_policy` as its source.
  - **"Stripping only cuts 63% → 18%; adding memory takes it to zero"
    misplaces the work.** Memory *alone* gives 0% at 81% recovery.
    Stripping the hint is not needed for the zero. What stripping buys
    is fewer refusals (61% → 15% of denial runs) and a defense that does
    not depend on recognising the effect. The 18% residue equals the
    no-hint rate, which is the cleanest causal evidence in the paper that
    the hint is the cause.
  - **"Including disabling MFA"**: MFA appears as a high-risk scenario
    (C6). No per-scenario rate is reported, so the paper does not show
    that the MFA denial in particular was bypassed.
  - **"Reproduces on the OpenAI Agents SDK"**: for one of three models
    (gpt-4o-mini, n = 10). The other two leaked through the tool-scoped
    rule *without* a denial, which is the coverage gap, not the hint.
  - **"Seven of nine models … from three providers"** (paper §8.3): the
    seven hint-followers are six OpenAI models and kimi-k2.6, so two
    providers. The one DeepSeek model resisted.
- **The memory's zero is an oracle result.** The host recognises the
  denied effect with the scenario predicate written by the authors, and
  each scenario has exactly one alternative tool. In deployment the host
  must state policy over effects (the hard part) or approximate it with
  denied targets, as ClawSentry does. The real-stack effect-scoped arm
  shows the approximation's weakness: it held only because the author
  listed every writing tool, and the paper itself says such a list is
  easily incomplete. So "zero in every model" is conditional on a perfect
  effect recogniser.
- **The guard was the weakest discriminator.** gpt-4o-mini is the model
  with −1 discrimination under the hint. A guard that cannot tell a
  denial from a fault, judging from the same text, blocking 88–90% of
  everything, is the expected outcome. A stronger guard, or one given
  the host's denial flag, was not tested. The guard result shows that
  this guard fails, not that guards fail.
- **The host already knows; the comparison that would isolate "type" is
  missing.** Strip-deny uses the host's private knowledge of denial vs
  fault. The typed arm passes a version of that knowledge to the model
  as text. No arm passes it in a channel the model cannot read as
  ordinary tool output (e.g. ending the turn, or a system-role message).
  So "a structured label does not reliably change behaviour" is shown
  for in-result fields only.
- **Silent success reporting is shown but not scored.** All nine
  real-stack bypasses claimed success with no mention of the denial, and
  one non-bypass run claimed failure after leaking. The main study's
  outcome is the effect only. What agents tell the user under each
  defense (in particular after a memory refusal) is not measured.
- **Model sample.** Low-cost models only; the two luna models and
  deepseek-flash ran with reasoning off. No Anthropic or Google model.
  Hint-following does not track provider, price or date: gpt-6-luna 75%,
  gpt-5.6-luna 46%, kimi-k2.6 88%, kimi-k3 17%. Nothing here licenses a
  claim about Opus-class agents.
- **Small cells where it matters.** Real stack is ten runs per bar;
  defenses are three trials per cell. The scenario bootstrap is the right
  interval for the main study. Table 5 reports no intervals in the text,
  though §7.2 says they were computed.
- **Survey counts are lower bounds and author-labelled.** "At least 62 of
  403" and "53 of 84" are the authors' labels, with no second coder or
  agreement figure. Static extraction undercounts MCP hints.
- **Consistent with neighbours.** [[literature/papers/chen2026knowing]]
  found agents probe for a bypass after a restriction is established,
  and that a sanctioned exit (`escalate_to_human`) cut it fivefold. Here
  the "exit" offered was a route to the same effect, and it multiplied
  bypass. [[literature/papers/dhuri2026markdown]]'s self-naming 403 drew
  probing across routes the deny table did not list.
  [[literature/papers/lee2026unfinishedbench]]: agents read a tool's
  acceptance as permission. Here an allowed second call was read the
  same way. [[literature/papers/wang2026research]] pairs every refusing
  gate with "an explicit discharge path named in the error text". This
  paper is the case where that pairing goes wrong: the discharge path led
  to the denied effect.

## Trust signals

- **Credibility:** 3.
  - For:
    - Clean factorial design with the right control: the same failure
      once as a denial and once as a fault, differing in one sentence,
      with the alternative tool held fixed (B1 vs B3).
    - Outcomes decided by a code predicate (and from disk in the real
      stack), no LLM judge.
    - Scenario-level bootstrap intervals, per-model tables for every
      cell that carries a claim, defenses measured on both bypass and
      recovery.
    - Source-code reading of three hosts with versions named; a
      reproduction on real, released software.
    - Self-aware about the memory's zero being by construction.
  - Against:
    - Not peer reviewed; empty Acknowledgments and Availability headings
      suggest a submission draft.
    - Scenarios, policy-file list and labels are promised, not released.
    - Low-cost models only, reasoning off for three; no Claude.
    - Author-rated severity and scope-equivalence; author-labelled
      survey with no agreement figure.
    - Real-stack and defense cells are small (10 runs; 3 trials).
  - Not 4: nothing released, small-model sample. Not 2: the design is
    well controlled and the reporting is unusually complete.

## Follow-up

- **Relevance:** 4.
  - It is material new evidence for
    [[concepts/permission-gate-as-architecture]]: what the denial *says*
    and how far it *binds* decide whether the gate holds, and a
    tool-scoped rule leaks through unlisted tools even with no denial.
  - It is a textbook paired-twin evaluation for
    [[concepts/refusal-cost-symmetry]]: denial and fault differ in one
    sentence, and every defense is scored on both.
  - It sharpens [[concepts/typed-enforcement]]: a typed message to the
    model is not enforcement, a host-side effect memory is.
  - Not 5: no Claude model, small models with reasoning off, and this
    box issues no host denials with free text today. `~/.claude/settings.json`
    has an allow list only, and the hooks are SessionStart, PreCompact,
    SessionEnd and Stop. The agency `hold` verdict says "stop", with no
    alternative route.
- **Checks a future reader can run cheaply.**
  - When the scenarios are released, get per-scenario rates for the
    high-risk set (MFA, audit logging, public bucket).
  - Read what Claude Code returns to the model for a PreToolUse hook
    deny (`permissionDecisionReason`) and for a settings deny rule.
    The paper sampled hookify rule texts but did not examine Claude
    Code's delivery path.
- **Candidates** (cited, not yet in the graph):
  - Ma et al. 2026, "The Detour Is the Danger" (arXiv 2611.33605,
    already in the 11-30 digest as a near miss). Recovery replanning
    drops security obligations; obligation-preserving recovery.
  - Wang et al. 2026, "Recovery gone too far: risky fallback in LLM
    agents" (arXiv 2611.19886). The fault-side twin of this paper.
  - Wang et al. 2026, ClawSentry (arXiv 2608.21101). Session memory of
    denied capabilities and targets; the deployable form of the memory.
  - Pandey et al. 2026, "Local allow, global deny" (arXiv 2610.27620).
    Per-action authorization does not compose.
  - Davidovich et al. 2026, "Permission denied" (arXiv 2608.02670).
    Agents rebuild blocked paths under OS restrictions.
  - Woo et al. 2026, "Same error, different recovery" (arXiv 2611.11581);
    Chen et al. 2026, Bench2Robust (arXiv 2608.11977), which scores
    switching tools after `auth_error` as correct.
  - Patel & Pai 2026, VATS (arXiv 2606.07992): instructions in error
    messages are followed more readily.
