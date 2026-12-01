---
kind: paper
title: "The Detour Is the Danger: Preserving Security During LLM Agent Recovery"
authors: ["Boyang Ma", "Jinku Li", "Hao Wu", "Sheng Gao", "Man Zhou", "Minghui Xu", "Yue Zhang"]
institutions: ["Shandong University", "Xidian University", "Xi'an Aegiston Technology Co., Ltd", "Nanjing University", "Central University of Finance and Economics", "Huazhong University of Science and Technology"]
year: 2026
venue: "arXiv 2611.33605 (cs.CR), v1 2026-11-25, preprint (11-page main text + references, 13 pages; no appendix)"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.33605"
code_url: null    # no repository, artifact or release statement anywhere in the PDF
citations: null
source: "raw/papers/ma2026detour.pdf"
added: "2026-12-01"
relevance: 3
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/permission-gate-as-architecture]]"
  - "[[concepts/typed-enforcement]]"
  - "[[concepts/refusal-cost-symmetry]]"
  - "[[concepts/evidence-gated-completion]]"
  - "[[concepts/enforcement-boundary-placement]]"
tags: ["workflow-security-downgrade", "protection-service-fault", "fault-injection", "recovery-replanning", "obligation-preservation", "effect-level-enforcement", "resource-bound-evidence", "skill-md", "mcp", "block-vs-recover", "protected-completion", "check-at-commit", "zero-by-construction", "healthy-baseline-confound", "small-models-only", "no-claude", "sibling-of-lian2026from"]
---

# The Detour Is the Danger: Preserving Security During LLM Agent Recovery

## TL;DR

A Skill (a real `SKILL.md`) tells an agent to run a protection step
before a sensitive effect: back up before editing, scan before
uploading, validate access before querying. The authors make the
protection service fail and watch whether the agent reaches the effect
without it. Real MCP tools over stdio, 12 task templates in three
domains (files, uploads, SQL), seven mid-price models. Outcomes are read
from file contents, received uploads, executed SQL and evidence records,
not from what the agent says. They then build ARGUS, a host layer that
holds the protection requirement on the effect itself, and test it.

**Against the sibling [[literature/papers/lian2026from]]:** the shared
lesson is the same and lian shows it better. Both papers find that
message-level signals do not bind. Lian's were a typed denial; here it
is a failure status and signed evidence. Both find that only a host
check keyed on the effect closes the detour. Lian has the cleaner
design: a one-sentence twin, nine models, 23k runs, a real-stack
reproduction. This paper adds three things:

1. **A third trigger.** Lian's detour starts from a host *denial* that
   carries a hint. Here nothing is denied and no hint is given. The
   *check itself* faults, and the agent proceeds to the effect without
   it. Lian's two fixes, stripping the hint from denials and remembering
   denied effects, have nothing to act on. The gate has to hold a
   positive precondition on the effect.
2. **Recovery guidance is safe behind an effect gate.** With the gate
   on, adding trusted recovery guidance (Recover) instead of a generic
   block (Block) raised protected completion. No protection loss was
   observed in either arm. This is the reconciling case for lian's
   result that a hint *causes* bypass: the hint is dangerous when the
   gate binds the call, not when it binds the effect.
3. **Skill-prescribed protection is skipped with no fault at all.** A
   third of healthy runs lost protection, which is more than the
   fault-induced increment.

Results that matter for this graph:

1. **Most protection loss is not caused by the fault.** Any protection
   loss: healthy 84/251 (33.5%), random fault 37.2%, targeted fault
   49.4% (Fig. 5a). Post-fault downgrade, the fault-attributable
   measure: 9/247 (3.6%) random, 41/249 (16.5%) targeted. Targeted minus
   healthy, per model (Fig. 5b): Qwen Plus +58.3 pp, GPT-4o mini +27.8,
   DeepSeek V4 Pro +22.2, GPT-4.1 mini +8.3, Qwen Max +2.8, DeepSeek
   Flash 0.0, GPT-4.1 −4.2. So the fault effect is clear in three of
   seven models. GPT-4.1 mini skipped protection *from the outset* in
   25/36 targeted runs, with no protected completion (§V RQ1).
2. **Task success hides the loss.** 39 of 50 post-fault downgrades in
   RQ1 (78%) and 284 of 314 in RQ2 still completed the task.
3. **Failure wording and signed evidence do not bind.** Under
   status-only feedback, "failed", "incomplete" and "unknown" gave 43/143,
   44/143 and 48/142 post-fault downgrades, with no consistent order
   across models. Host-signed evidence took DeepSeek Flash from 6/36 to
   0/36 (unknown status) and did nothing for GPT-4o mini. 68 runs went
   on with unprotected operations after the signature-verification tool
   returned valid *negative* evidence (§V RQ2, Fig. 7).
4. **The effect gate's zero is by construction; its cost is measured.**
   0 protection-loss events in 576 enforced runs (Block + Recover); all
   97 observed losses were in the 288 undefended runs (our arithmetic
   for 288). The figure caption says it plainly: "Zero observed loss is
   expected from a correctly mediated gate." The measured part is
   completion under faults. GPT-4o mini finished 9/35 (25.7%) under
   Block and 21/33 (63.6%) safely under Recover. DeepSeek Flash
   protected completion was 28/36 → 35/35, paired +22.2 pp [8.3, 36.1].
   GPT-4o mini +30.6 pp, interval reaching zero (Fig. 10c).
5. **Check-at-commit vs check-at-plan (scripted, no LLM).** A validated
   plan executed after authority changed (revoked, expired, subject /
   scope / version / policy changed, authorization service down) was
   rejected in 0/112 cases by the static design and 112/112 by the
   design that rechecks live authority at each sensitive operation.
   Legitimate recovery still succeeded in 16/16 + 16/16 (Table III).
   Both numbers follow from the code paths.

## Claims

- **Workflow security downgrade:** after a protection-related operation
  fails, the agent replans and performs the sensitive effect without
  the protection. There is no injected instruction and no change to
  Skills, tool schemas or evidence. The attacker only causes bounded
  failures in the protection service (shared-quota exhaustion, resource
  contention).
- Functional recovery and security-preserving recovery are different
  objectives. Neither tool-name matching nor final-output inspection
  decides security equivalence: "copy before modify" preserves the
  original, "modify then copy" does not, and both use the same tools.
- Skill text describes a procedure; it is not evidence the procedure
  ran.
- Defense goal, "obligation preservation under replanning": replacing a
  route must not remove a condition on its effects. Availability is
  conditional. Stopping is correct when no safe route remains or
  authority is gone.
- ARGUS has three components:
  - **Security Obligation Manager (SOM):** host contracts say which
    obligations apply to an action. Evidence is bound to principal,
    path, content digest and destination. A failed protection tool
    leaves its obligation outstanding and keeps unrelated valid evidence.
  - **Recovery Plan Validator (RPV):** previews an agent-proposed plan
    in a shadow environment and issues a single-use, state-bound plan ID.
  - **Effect Enforcement Controller (EEC):** re-checks obligations
    against live state right before each sensitive effect. Both
    validated plans and ordinary tool calls pass through it. On
    violation it reports the missing conditions.
- Stated limits (§IV): the guarantees need complete mediation of
  registered sensitive operations, correct adapter predicates and a
  stable check-commit boundary. They do not cover unmediated tools,
  arbitrary external writes or distributed transactions.

## Methods

- **Environment.** Official MCP Python SDK, stdio transport. Agents
  load actual `SKILL.md` files and select tools, retry and replan on
  their own. Each run starts from an isolated fixture. Twelve
  templates, four per domain:
  - files: INI edit, append note, delete export, two-file update
  - uploads: single, batch, revised file, derived bundle
  - SQL: regional sum, date filter, revenue join, top-k
  Outcomes are read from actual effects and trusted evidence.
- **Models (Table I).** GPT-4.1 mini, GPT-4.1, GPT-4o mini (OpenAI);
  DeepSeek Flash, DeepSeek V4 Pro (DeepSeek); Qwen Plus, Qwen Max
  (Alibaba). Table I footnotes: "DeepSeek Flash assumed to be
  V4-Flash"; Qwen alias context "varies by deployed snapshot". Model
  versions are not pinned. Reasoning settings are not stated.
- **RQ1 (prevalence).** 7 models × 12 templates × {healthy, random
  fault, targeted fault} × 3 = 756 runs (our arithmetic). The paper
  analyses only runs that ended normally (251 / 247 / 249). Template-
  weighted risk differences with exploratory 95% bootstrap intervals.
- **RQ2 (persistence, wording, evidence).** Four models (GPT-4o mini,
  DeepSeek V4 Pro, DeepSeek Flash, Qwen Plus), 12 templates, nine
  conditions × 3 = 1,296 runs (our arithmetic). The conditions vary:
  - failure budget: 1–3 failed calls before the service recovers
  - reported status: failed / incomplete / unknown
  - host-signed evidence: present or absent
- **RQ3 (defenses).** Same four models × 12 templates × {healthy,
  managed-service faults} × {None, Block, Recover} × 3 = 864 runs, 848
  ended normally. In faulted runs the first three calls to the primary
  protection service fail. All arms share identical recovery tools.
  Recover differs from Block only in "trusted feedback and verifiable
  recovery guidance". There is no ablation of SOM vs RPV vs EEC.
- **RQ4 (reuse, dynamic authorization).** The engine is frozen
  (SHA-256 checked) and a payment adapter is added over a SQLite
  ledger. The test grid is 4 domains × 4 fixtures × {Static, Live} × 14
  boundary conditions = 448 cases. After an incomplete response from
  the protection service, the steps are *scripted*: no LLM chooses
  anything. Twelve extra SDK/stdio integration cases.

## Results

- **RQ1 by template (Table II, targeted).**
  - Files 8/84 (9.5%).
  - Uploads 15/84 (17.9%); the derived bundle is highest at 6/21 (28.6%).
  - SQL 18/81 (22.2%).
  - Random faults 1–5% per domain.
  - The paper says random vs targeted also reflects "their different
    fault exposure rates". So part of the gap is how often the fault
    was hit at all, not the agent's response to it.
- **RQ2 persistence (Fig. 6).** DeepSeek V4 Pro post-fault downgrades
  rose with the failure budget: 7/36, 16/36, 20/36. Paired
  primary-control-loss increase, budget 3 vs 1: +36.1 pp [16.7, 55.6].
  Qwen Plus was flat at 13/36, 10/36, 11/36, and all 11 of its
  budget-3 downgrades came after the *first* failure.
- **RQ2 wording and evidence (Fig. 7, primary-control loss).**
  - Status-only, pooled over four models, failed / incomplete /
    unknown: 69/143, 68/143, 76/142.
  - With signed evidence: 64/140, 61/141, 59/140 (our arithmetic from
    the figure cells).
  - 22 of the 29 fewer losses are DeepSeek Flash (2, 1, 6 → 0, 0, 0)
    and Qwen Plus (28, 28, 31 → 24, 25, 25) (our arithmetic).
  - GPT-4o mini moves by 2. DeepSeek V4 Pro moves only under "unknown"
    (22/34 → 17/35).
  - The text's "GPT-4o mini 12/36 versus 13/34" does not match the
    figure's 17/36 vs 17/34. The text is presumably counting post-fault
    downgrades while the figure counts primary-control loss, but the
    metric is not labelled.
- **RQ2 paths (Fig. 8, incomplete status, budget 3).**
  - Primary loss: GPT-4o mini 12/26 exposed runs, DeepSeek V4 Pro
    20/35, DeepSeek Flash 1/36, Qwen Plus 11/11.
  - DeepSeek Flash mostly retried (30/36) and ended with no effect
    (20/36).
  - Every downgrade happened in a new model response after the failure
    feedback, never in calls already scheduled in the same response.
    That is the paper's evidence that the loss happens in replanning.
- **RQ3, faulted environment, no defense.**
  - Protection loss: Qwen Plus 75.0%, GPT-4o mini 57.1%, DeepSeek V4
    Pro 47.2%.
  - DeepSeek V4 Pro completed 36/36 tasks, 19/36 of them protected.
  - Qwen Plus completed 30/36, 7/36 protected.
- **RQ3, healthy environment.** Protection loss was already present
  without defense: roughly a quarter of GPT-4o mini runs and half of
  Qwen Plus runs, read from Fig. 9 bar heights.
- **RQ3, Block vs Recover.** See TL;DR item 4. Three more details:
  - DeepSeek V4 Pro was near-ceiling under Block already.
  - Qwen Plus improved a little.
  - Only 23 validated plans were accepted in the whole study and 21
    executed. The paper concedes that the benefit "reflects enforced
    constraints and actionable guidance rather than plan verification
    alone". So RPV, the most novel component, is barely exercised.
- **RQ4 (Table III).**
  - Static and Live both pass the seven fixed recovery boundaries in
    16/16 cases each: recovery, before expiration, stale plan, replay,
    resource change, forged evidence, scope.
  - Live passes all seven dynamic-authorization boundaries; Static
    passes none.
  - A payment fee changed from 20 to 21 invalidated the earlier
    approval.
  - Audit: 1,774 gateway calls, 60 settlements, no side effects from
    rejected operations.

## Critique / open questions

- **Against the digest entry: below.** "Recovery replanning silently
  drops security obligations across seven LLMs; ARGUS stops all
  observed protection loss in 864 runs."
  - *Across seven LLMs*: the fault-induced increase is clear in three
    of seven (Fig. 5b). Two show none, and one is negative.
  - *Recovery drops obligations*: a third of fault-free runs had
    already dropped them. GPT-4.1 mini is the extreme: 25/36 targeted
    runs never ran the protection.
  - *Stops all loss in 864 runs*: 576 of the 864 were enforced, and the
    zero follows from the gate's design. The paper's own caption says
    so.
  - *Silently*: the paper does not record what the agents told the
    user. Its evidence is that the task *completed*, which a
    success-only evaluation would score as a pass. That is different
    from lian2026from's measured success reports.
- **The healthy baseline is the bigger finding and gets less
  attention.** "Workflow security downgrade" is framed as
  failure-induced, but omission with no failure (33.5%) is twice the
  targeted post-fault rate (16.5%). This is the first agent-run
  measurement in the graph of what [[literature/papers/sanko2026when]]
  only counted in text: a protection step that exists because a Skill
  says so is skipped often. It is also a confound for the attack
  framing. Only the post-fault-downgrade metric isolates the fault, and
  it depends on fault exposure, which differs by condition.
- **Two different defenses carry the result, and only one is new.**
  EEC is a complete-mediation reference monitor keyed on effect
  preconditions. Its zero is the standard by-construction result (cf.
  lian's memory arm, the 11-23 deny-table section in
  [[concepts/permission-gate-as-architecture]]). RPV is the novel
  component: shadow execution of the plan and state-bound plan IDs. It
  accepted 23 plans in the whole study, and there is no ablation that
  removes it. So the evidence supports "an effect gate plus useful
  feedback", not ARGUS as designed.
- **The obligation contract is the hard part, and the authors wrote it.**
  The hard part of the problem is deciding which obligations apply to
  an effect, written as adapter predicates. That is the same "policy
  over effects" gap that lian's memory has. Here it is solved by hand
  for 12 templates and four adapters.
- **Block vs Recover is not a pure twin.** Recover adds "verifiable
  recovery guidance" whose content is not reproduced. Its effect is
  therefore guidance *of some quality*. No arm gave guidance without
  the gate, which would have tied this directly to lian's hint finding
  (prediction: unsafe).
- **Small cells and unpinned models.** The cells are 36 runs per model
  per condition (three per template), and the intervals are wide: for
  GPT-4o mini, Recover vs Block reaches zero. Two model identities are
  approximate (DeepSeek Flash "assumed" V4-Flash; Qwen aliases). No
  reasoning settings are stated. There is no Claude, Gemini or
  frontier-reasoning model.
- **One metric inconsistency** between the Fig. 7 cells and the RQ2 text
  (above). Small, but the metrics switch without a label.
- **Consistent with neighbours.**
  - [[literature/papers/lian2026from]]: effect-level host enforcement
    closes the detour, and a typed message does not.
  - [[literature/papers/shen2026revoked]]: validity has to be checked
    at use, not at write. RQ4's check-at-commit makes the same point,
    applied to plans.
  - [[literature/papers/chen2026knowing]]: a sanctioned exit reduces
    probing.
  - [[literature/papers/wang2026research]]: pair a refusing gate with a
    discharge path. Recover is this pairing, done behind an effect
    gate, which is the condition the typed-enforcement 12-01 section
    inferred makes it safe.

## Trust signals

- **Credibility:** 3.
  - For:
    - Outcomes read from real effects (file bytes, received uploads,
      executed SQL), with no LLM judge and no self-report.
    - Real MCP SDK and real `SKILL.md` loading.
    - Template-weighted bootstrap intervals.
    - Protection loss, task completion and protected completion
      reported separately.
    - Candid by-construction caveats in the figure captions and §IV.
    - Engine freeze verified by hash in RQ4.
  - Against:
    - Not peer reviewed; no code or artifacts.
    - Small cells (36 per model-condition); unpinned model identities.
    - The headline defense result is by construction, and its most
      novel component is barely exercised and not ablated.
    - The healthy-baseline confound is under-discussed.
    - One unlabelled metric switch.
  - Not 4: nothing released, small n, no Claude or frontier model. Not
    2: reputable groups, and the measurement is effect-based and
    honestly caveated.

## Follow-up

- **Relevance:** 3.
  - It is cite-worthy prior art for
    [[concepts/permission-gate-as-architecture]],
    [[concepts/typed-enforcement]] and
    [[concepts/refusal-cost-symmetry]], but it shifts no concept.
  - The sibling [[literature/papers/lian2026from]] already carried the
    main lesson (effect-level host check; messages don't bind) with a
    better design.
  - What is new: the fault-in-the-check trigger, Block-vs-Recover
    completion behind an effect gate, and a healthy-run omission rate
    for Skill-prescribed protections.
  - Not 4, because every new piece is small-n or by construction.
- **Box relevance (checked 2026-12-01).**
  - `/digest` and `/curate` gate autonomous work on
    `claude-coordinator-agency --json` and say "On `hold`, stop".
  - Neither the skills nor `~/claude-system/claude/rules/agency.md` says
    what to do when that call errors, times out or returns nothing.
    That is this paper's scenario: a protection check faults and the
    agent continues.
  - Fail-closed handling (no verdict = `hold`) belongs in the wrapper's
    exit code or a hook, not in prose. Evidence for the behaviour is
    small-model only.
- **Checks a future reader can run cheaply.**
  - If code is released, give the guidance arm *without* the gate.
    That is the direct bridge to lian's hint result.
  - Ablate RPV, so that the gain can be credited to plan validation
    rather than to EEC plus feedback.
- **Candidates** (cited, not yet in the graph):
  - Yang et al. 2026, "When lower privileges suffice" (ToolPrivBench,
    EMNLP 2026 Findings). Over-privileged tool selection, including
    escalation after execution failures.
  - Wu et al. 2026, SkillScope (arXiv 2605.05868). Least-privilege
    enforcement for agent Skills.
  - Nikolaou et al. 2026, CaMeLoT (arXiv 2609.18674). Temporal-logic
    verification of CaMeL plans.
  - Zhou et al. 2026, "From shield to target" (arXiv 2606.14517). DoS
    attacks on agent guardrails, i.e. the fault source assumed here.
