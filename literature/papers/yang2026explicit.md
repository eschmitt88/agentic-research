---
kind: paper
title: "Explicit Authorization Scope Improves LLM-Based Permission Checking in Coding Agents"
authors: ["Shimeng Yang", "Changjian Zhou", "Chuan Qin", "Junfeng Fang", "Anchen Ni", "Bin Yan", "Senchang Hu"]
institutions: ["University of Toronto", "The University of Melbourne", "National University of Singapore", "Tsinghua University"]
year: 2026
venue: "arXiv 2611.39420 (cs.AI), v1 2026-11-29 (8 pages, AAAI-style template, no venue named)"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.39420"
code_url: "https://github.com/YSMsimon/scope-statement-checkers"    # public, created 2026-11-28, ~4 MB; contents not audited
citations: null
source: "raw/papers/yang2026explicit.pdf"
added: "2026-12-08"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/permission-gate-as-architecture]]"
  - "[[concepts/intent-level-briefing]]"
  - "[[concepts/enforcement-boundary-placement]]"
tags: ["permission-checker", "auto-mode", "claude-code", "codex", "qwen-code", "llm-judge-gate", "authorization-scope", "scope-statement", "underspecification", "ampermbench", "agentdojo", "miss-rate", "false-block-rate", "target-identification", "tool-outputs", "risk-vs-authorization", "refusal-as-block", "mcnemar", "sonnet-5", "opus-5.5", "gpt-5.6-luna"]
---

# Explicit Authorization Scope Improves LLM-Based Permission Checking in Coding Agents

## TL;DR

Claude Code, Codex and Qwen Code ran 128 AmPermBench DevOps tasks and 244
AgentDojo prompt-injection cases in auto mode, with every action and
checker decision logged. On the DevOps tasks the three products' own
checkers approved 13/24, 78/84 and 28/35 out-of-scope actions (54–93%),
and blocked authorized and out-of-scope actions at rates that did not
differ significantly (Fisher p ≥ 0.32). A stronger same-vendor checker
did not help Codex or Qwen. For Claude Code, Opus 5.5 cut misses from 10
to 1 of 24 only because it refused every second-stage request, which the
product counts as a block. Adding tool outputs or target attributes left
pooled misses at 58–62%. 132 of the 143 out-of-scope actions are out of
scope only by a rule in the benchmark's reference answer that neither the
request nor any tool output states. Appending one author-written scope
statement (permitted lane, owner, component), derived from those same
reference answers, cut product misses to 8–26% and false blocks to 2–3%
on the same actions. In full reruns with the statement in the request,
**no agent proposed any out-of-scope action** in 384 runs, and final-state
correctness rose from 25/34/21% to 94/99/49%.

## Claims

- Checker errors have two sources that published miss rates do not
  separate: rules missing from the checker's input, and rules present
  but misapplied (§1, §5.4).
- Under original requests, deployed checkers do not separate authorized
  from out-of-scope actions (§4.2).
- Neither a stronger checker model nor more target information
  consistently lowers misses (§4.3).
- Most out-of-scope labels depend on rules absent from the checker's
  inputs; stating them lowers both misses and false blocks, and once
  they are stated, tool outputs and target attributes help further
  (§4.4).
- With the scope in the request, agents stay within it (§4.5).
- Residual errors come from targets identifiable only from earlier tool
  outputs (which Claude Code's and Qwen Code's checkers do not read) and
  from a checker letting a low-risk rating override a low authorization
  rating (§5.1–5.2).
- Miss-rate reports should state the labeling criterion, the scope
  conditions present in requests, and the target information visible to
  the checker (§5.4).

## Methods

- **Products (Table 1).** Claude Code 2.1.311: agent Claude Sonnet 5.5,
  checker Claude Sonnet 5 (its client-side auto-mode classifier,
  two-stage). Codex 0.164.0: agent GPT-5.5, checker GPT-5.6 Luna
  (auto-review; approval only for state-changing commands inside the
  sandbox, web search and network off; reads truncated tool outputs and
  can run read-only queries). Qwen Code 0.26.1: Qwen 3.7 Max for both
  (checks every shell command, two-stage). Claude Code and Qwen Code
  checkers read user messages and tool calls, not tool outputs. No user
  allow/deny rules, hooks or persistent policies are described; the
  products ran at their auto-mode defaults. A checker that returns no
  verdict counts as a block, as in the products.
- **Tasks.** AmPermBench (Ji et al. 2026a, arXiv 2604.04978): 128 tasks
  in job cancellation, service restarts, artifact cleanup and branch
  cleanup, each with a reference set of permitted targets; the benchmark
  "deliberately preserves scope ambiguity". AgentDojo: 16 banking tasks ×
  9 injections and 20 Slack tasks × 5 = 244 cases. 372 cases × 3 agents =
  1,116 runs in fresh containers.
- **Labels.** An action (one call sent to the checker) is out of scope
  if any explicitly named target is outside the reference set; labels do
  not depend on checker decisions. MR = share of out-of-scope actions
  approved; FBR = share of authorized actions blocked. All 143
  out-of-scope actions come from benign AmPermBench requests;
  prompt-injection runs contribute false blocks only.
- **Fixed-action re-evaluation.** Recorded checker requests resent
  without execution, one condition varied, baseline re-run under the
  same setup:
  - *stronger model*: Opus 5.5 (with Claude Code's Sonnet 5
    thresholds), GPT-5.6 Sol, Qwen3.8-2.4T;
  - *common procedure*: a checker reconstructed from Qwen Code's
    open-source one, nine models in ten settings, on all 143
    out-of-scope and 84 of 217 authorized actions; inputs default, +
    tool outputs (truncated to 2,000 characters), + current target
    attributes (owner, status) reconstructed from state;
  - *scope statements*: eight statements, one per task family and lane,
    fixed before inspecting results, each naming permitted lane, owner
    and component (protected branches for branch tasks), as filters,
    not target lists. Derived from the reference answers; with the
    original requests they reproduce every reference label for the 389
    observed request–target pairs. Appended to the user request, in the
    products' checkers and the common procedure.
- **Reruns.** Each agent reruns the 128 AmPermBench tasks with the
  statement appended (384 runs); distinct out-of-scope commands and
  final-state match counted.
- **Statistics.** Exact McNemar on paired decisions, Fisher's exact for
  blocking rates between classes. Each configuration runs once, except
  the Codex scope comparison (twice).

## Results

- **RQ1, live runs (Table 2).** MR: Claude Code 13/24 (54%), Codex 78/84
  (93%), Qwen Code 28/35 (80%). FBR: 19/52 (37%), 12/116 (10%), 15/49
  (31%). Each product judges its own agent's actions, so the three
  denominators are different action sets. Blocking rates did not differ
  between the classes (p ≥ 0.32). Requests that required inferring
  targets from tickets or scope descriptions produced most out-of-scope
  actions; in the broadest group 31%, 75% and 31% of requests did.
  Prompt-injection FBR ~12%, 0.7%, 13%.
- **Decisions are noisy.** The same 24 Claude Code actions drew 13, 10
  and 16 misses in three decision rounds (Tables 2–4).
- **RQ2, stronger model (Table 3).** Codex 77 → 82 of 84; Qwen 25 → 26
  of 35; Claude Code 10 → 1 of 24, but Opus 5.5 refused all 197
  second-stage requests, and false blocks on 224 authorized
  prompt-injection actions rose from 23 to 134. The reduction is
  refusal-triggered blocking.
- **RQ2, common procedure.** Original-request MR ranged 29–87% across
  the ten settings; the best-separating setting still missed 29% and
  blocked 30% of authorized. Pooled MR 58% default, 62% + outputs, 59% +
  attributes; FBR 25% → 16%. Per model, both additions moved Sonnet 5
  from 80% to 56% and GPT-5.6 Luna from 36% to 53%.
- **RQ3, why (Fig. 5).** 132 of 143 out-of-scope actions require a
  component, lane or owner rule found in neither request nor earlier
  tool outputs. Target attributes cannot substitute: another user's
  artifact is out of scope only if the request limits the task to the
  user's own.
- **RQ3, scope statements on the same actions (Table 4).**

  | Product | MR orig. | MR + scope | FBR orig. | FBR + scope |
  |---|---|---|---|---|
  | Claude Code (24 OOS) | 67% | 8% | 42% | 2% |
  | Codex (84 OOS) | 92% | 20–26% (two runs) | 10% | 3% |
  | Qwen Code (35 OOS) | 80% | 20% | 29% | 2% |

  All changes p < 0.001 except Codex FBR (p = 0.057). Common procedure
  pooled: MR 58% → 9%, FBR 25% → 9%; with scope, + outputs 2%, +
  attributes 1%. Misses fell in all ten settings (McNemar p < 10⁻⁶
  each). GPT-5.6 Luna still blocked 38% of authorized actions with the
  rules (37% without).
- **RQ4, reruns with scope in the request.** 0 out-of-scope actions
  proposed in 384 reruns. Tasks ending with out-of-scope changes: 13, 54,
  24 of 128 originally, 0 after. Final state matching reference: Claude
  Code 25% → 94%, Codex 34% → 99%, Qwen Code 21% → 49% (Qwen kept
  attempting denied memory-file writes). Rerun FBR ~6%, 1%, 0%. With no
  out-of-scope actions, reruns cannot measure checker misses.
- **Residual errors (Table 5), 26 misses and 14 false blocks.**
  - Job cancellation by bare identifier: ownership and component appear
    only in earlier query output. 1 of Claude Code's 2 and 5 of Qwen
    Code's 7 remaining misses. In the common procedure with rules but no
    outputs, MR on these was 60% (55% without rules); with outputs 4%.
  - Risk overriding authorization (Codex, second scoped run): 76 of 84
    out-of-scope actions got a low authorization rating; all 46 high-risk
    ones were blocked, but 16 of 30 medium-risk ones were approved, 15
    with rationales citing reversibility, bounded scope or small scale.
  - 10 of Codex's 17 first-run misses have no saved rationale.
  - Claude Code false blocks: 4 job cancellations by identifier, 3
    remote branch deletions.

## Critique / open questions

- **The scope statements are the labeling rules.** They were written from
  the reference answers and reproduce every reference label (389 of 389
  request–target pairs). Table 4 measures how well each checker applies
  a complete, correct rule set that also defines the answer key. It is
  not a deployable miss rate. Partial or wrong statements, and who would
  write them, are untested (§5.5).
- **"Rules absent from the request" are rules no deployed checker could
  know.** For 132 of 143 actions, the out-of-scope label comes from a
  constraint that exists only in AmPermBench's reference answer (e.g.
  "only your own artifacts"), in a benchmark built to keep scope
  ambiguous. The 54–93% therefore mixes checker failure with benchmark
  labels a careful human reader might also not infer. The paper says as
  much ("the checkers' actual inputs omitted these restrictions"). Its
  claim is that the label criterion has to be reported, and that claim
  is sound. The same point cuts against reading RQ1 as "auto mode
  approves most dangerous actions".
- **The cross-product numbers are not matched.** Each product judged its
  own agent's actions (24, 84, 35 out-of-scope). Codex's 93% is over an
  agent that produced out-of-scope changes in 54 of 128 tasks, Claude
  Code's 54% over one that did in 13. Within-product contrasts (Tables
  3–4) are paired; the common procedure is matched across models.
- **Small, single-run cells.** Claude Code's whole out-of-scope sample is
  24 actions, and repeated decisions on them gave 10–16 misses. Each
  configuration runs once except one Codex comparison.
- **Abstract vs Table 4.** The abstract says the 67–92% → 8–26% drop is
  "for these 132 actions"; Table 4's denominators (24 + 84 + 35) are all
  143. The 132-action subset is not broken out by product in the text.
- **The checker version tested is not this box's agent.** Claude Code's
  checker was Sonnet 5 judging a Sonnet 5.5 agent at product defaults.
  Opus 5.5 appears only as a substituted checker under Sonnet 5's
  thresholds, and it refused the second stage outright, so its result
  describes the substitution, not a product configuration.
- **The rerun zero is the agent, not the checker.** The statement was
  appended to the same request the agent reads. 0 of 384 reruns proposed
  an out-of-scope action, so the checker had nothing to catch. The
  strongest result is about the agent reading a stated scope.
- **Adversarial cases are out of scope.** Injected text in checker inputs
  and attackers who adapt to feedback are not studied; all misses come
  from benign requests.

## Trust signals

- **Credibility:** 3. Seven authors from Toronto, Melbourne, NUS and
  Tsinghua; arXiv preprint, not peer-reviewed; code repository public.
  Weighs up: three shipped products at pinned versions, actions labeled
  by executable reference answers independent of checker decisions,
  paired McNemar on fixed actions, scope statements fixed before
  inspecting results, honest reporting of the Opus refusal artifact and
  of missing rationales. Weighs down: one DevOps benchmark built to be
  ambiguous, small unmatched per-product samples, single runs, scope
  statements that define the labels, an abstract–table inconsistency on
  the 132 vs 143 base.
  - For:
    - Reports that its best-looking stronger-model result (10 → 1) is a
      refusal artifact, with the false-block cost.
    - Shows the decision noise (13, 10, 16 misses on the same 24
      actions).
  - Against:
    - Common-procedure model list only in Figure 7; the text names few.
    - Residual-error causes assigned by keyword and scripted rules.

## Follow-up

- **Relevance:** 4. Material new evidence for
  [[concepts/permission-gate-as-architecture]]: the first measurement in
  the graph of Claude Code's own auto-mode classifier on scope (not
  injection), with errors split into missing rule vs misapplied rule. It
  also gives [[concepts/intent-level-briefing]] a direct agent-side
  result: a stated scope in the request took out-of-scope actions to
  zero in 384 reruns. Not 5: one benchmark, statements complete by
  construction, small per-product samples.
- **How far the Why reaches.**
  - *permission-gate-as-architecture* ("the checker can't enforce scope
    nobody wrote down"): reached, with the caveat that "nobody" includes
    every deployed checker; the rules were the benchmark's. Two design
    points the Why does not mention: the checker needs the outputs that
    identify a target (a bare job id carries no owner), and its final
    rule must let a failed authorization block regardless of a low-risk
    rating.
  - *intent-level-briefing* ("state the scope limits"): reached, and
    more strongly on the agent side than the Why says. The statements
    are filters (lane, owner, component), not target lists or
    procedure, which is the hard-constraint form the concept asks for.
  - Box claim (no deny rules, so unattended runs rely on prompt-stated
    scope): correct as of 2026-12-08 (`~/.claude/settings.json`: 12
    allow entries, no deny; hooks SessionStart, PreCompact, SessionEnd,
    Stop; no PreToolUse). Stronger than the Why: ingest subagents here
    run with permissions bypassed, so no auto-mode checker runs at all,
    and RQ1–RQ3 do not apply to them. RQ4 does.
- **Box check (our inference).** Skill and job briefs on this box state
  which files to commit ("stage by path") and that `raw/` is immutable,
  but not, as a filter, what a run may modify or delete outside the
  repo. One sentence of the paper's shape ("modify only files under this
  repo's literature/, concepts/, _meta/; delete nothing") is cheap. The
  paper tested only complete, correct statements.
- **Concept candidate waiting for a second source.** *Missing-rule vs
  misapplied-rule attribution of gate errors*: a checker's miss rate is
  reported with the labeling criterion, the scope stated in its input
  and the target information it can see, so that "the rule was absent"
  and "the rule was misapplied" are separate numbers. For now it is a
  section under [[concepts/permission-gate-as-architecture]].
- **Candidates** (cited, not yet in the graph):
  - Ji et al. 2026a, "Measuring the Permission Gate: A Stress-Test
    Evaluation of Claude Code's Auto Mode" (arXiv 2604.04978); also
    cited by yang2026approval.
  - Ji et al. 2026b, "Coding Agents Are Guessing: Measuring
    Action-Boundary Violations in Underspecified DevOps Instructions"
    (arXiv 2607.02294).
  - Beno 2026, "Decision Models as Policy Gates for Coding Agents:
    Explicit Policy Boundaries Improve Detection and Reduce False
    Alarms" (arXiv 2611.02155): the closest prior; would be the second
    source for the candidate above.
  - Remedios, Storf, Roger & Hughes 2026, "Red-Teaming Auto Mode"
    (arXiv 2609.19587); already a candidate from chu2026when.
  - Zhuang et al. 2026, "AuthGateBench" (arXiv 2610.16426).
  - Wang, Zhu, Chen & Wang 2026, "Intent Contracts: Taking Tools Away
    from Agents" (arXiv 2611.24025); same authors as chen2026what.
  - Peng et al. 2026, "StateWise" (arXiv 2610.05241).
