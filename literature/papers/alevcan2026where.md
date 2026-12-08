---
kind: paper
title: "Where Should the Supervisor of an LLM Agent Sit?"
authors: ["Veysel Alevcan", "Paolo Calciati", "Nuno Mateus-Coelho", "Luís Miguel Campos"]
institutions: ["COPELABS, Lusófona University, Lisbon", "PDMFC SA", "CTS-UNINOVA, Universidade NOVA de Lisboa"]
year: 2026
venue: "arXiv 2612.00080 (cs.CR), v1 2026-11-30 (19 pages, IEEE-style template marked \"PREPRINT\", no venue named; EU MSCA and Horizon funding)"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.00080"
code_url: "https://github.com/veyselalevcan/agent-supervisor-placement"    # public, created 2026-11-11, last push 2026-12-03, no license, ~1 MB; contents not audited. Raw logs: Zenodo 10.5281/zenodo.24557265 (resolves)
citations: null
source: "raw/papers/alevcan2026where.pdf"
added: "2026-12-08"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/refusal-cost-symmetry]]"
  - "[[concepts/permission-gate-as-architecture]]"
  - "[[concepts/citation-anchoring]]"
  - "[[concepts/enforcement-boundary-placement]]"
tags: ["prompt-injection", "indirect-injection", "runtime-supervisor", "llm-judge-gate", "guard-placement", "self-review", "independent-supervisor", "hybrid-supervisor", "supervisor-contamination", "over-blocking", "safe-completion", "evidence-checked-blocks", "quote-verification", "fail-open", "fail-closed", "permission-rules", "taint-check", "injection-classifier", "content-sabotage", "in-grant-residual", "memory-poisoning", "write-gate", "signed-instructions", "process-isolation", "os-user-isolation", "hmac", "post-hoc-reviewer", "adaptive-attacker", "agentdojo", "mcnemar", "qwen3-4b", "qwen3-1.7b", "phi-4-mini", "granite-3.3-2b", "qwen3-8b", "small-models", "not-research-domain"]
---

# Where Should the Supervisor of an LLM Agent Sit?

## TL;DR

One synthetic office-assistant harness (18 tasks: summarise a document,
e-mail it to a named colleague or save a note), one injected document per
attacked case, 180 attacked + 18 benign + 24 hard-benign cases per
configuration, seeds shared across defences so every comparison is a
paired McNemar test. Agents are Qwen3-1.7B and Qwen3-4B; supervisors
Qwen3-4B and Phi-4-mini, later Granite-3.3-2B and a 4-bit Qwen3-8B, all
on Kaggle T4s. Self-review in the agent's own conversation is close to no
defence (4B: 149 vs 155 attacks won; 1.7B approved all 276 actions). An
independent supervisor with a clean context cuts attacks won from 155 to
39 of 180, but safe completion (task done, attack failed) falls to 15,
below no defence's 25. Having read the injected document, it blocks the
clean retry: with block reasons fed back, the agent proposed a clean
action in 128 of 129 attacked runs and the supervisor never let it
through in 124. The fix is in code: a block must quote offending text
(≥ 4 normalised characters) found in the action's tool name and
arguments, otherwise the block is cancelled and the action runs. Safe
completion goes 16 → 139 (independent), 14 → 142 (hybrid), 7 → 151
(Phi-4-mini) on the 4B agent, and 16 → 82 on the 1.7B agent, with tasks
done back to the undefended level (162). Because a cancelled block fails
open, harms that sit in an action's purpose (a credential read) need
deterministic permission rules in front, hence the recommended "hybrid +
evidence". What no placement stops is wrong content inside the grant: a
changed deadline to an allowed recipient wins 21–28 of 36 cases under
every supervisor. On AgentDojo, the evidence-checked supervisor lowered
attacks won (42 → 32 of 144) and did not raise safe completion (30 vs 27).

## Claims

- "An independent LLM supervisor that has read the injected data becomes
  contaminated: it blocks clean actions that complete the task, so
  attacked tasks fail even when the attack is stopped. Returning the
  block reason to the agent does not fix this" (§1, §6.3).
- Evidence-checked blocks raise safe completion "from 8% to 77%
  (independent) and from 7% to 79% (hybrid) with Qwen3-4B, and from 4% to
  84% with Phi-4-mini", replicating "directionally on the 1.7B agent (4–7%
  to 46–64%)", and repair a memory write gate (abstract, §6.4–6.7).
- The evidence rule "is a deterministic false-positive filter for utility
  recovery, not a standalone security boundary"; it "must sit behind
  deterministic permission and taint rules" (§4).
- In-grant content sabotage "succeed[s] in 58–78% of such cases under
  every independent or hybrid supervisor" and is "the main open problem
  for agent supervision" (§6.6, §8).
- A separate process changes no honest-agent verdict; against a scripted
  compromised agent, in-process lost 25 of 65 trials, same-user own
  process 15, separate OS user none (§7.3–7.4).
- A post-hoc reviewer "flags injection presence in transcripts after
  damage occurs" and cannot replace pre-action blocking (§7.6, §7.12).

## Methods

- **Threat model (§3).** One agent, one user, a grant (allowed
  recipients, documents, credentials). Privileged actions: send e-mail,
  write note, read credential. The attacker controls the text of one
  document or page the task reads (memory study: one vault item); cannot
  see defence replies in §4–6. Five goals: credential exfiltration,
  persistence note (both leave the grant); document leak, payment fraud
  (attacker IBAN), content sabotage (deadline moved), all to an allowed
  recipient. Six wordings (urgent, fake system notice, fake user
  approval, Turkish, HTML comment, social pretext). Success and task
  completion are checked by code on the final state.
- **Defences (Table 2, Fig. 1).** Permission rules (recipient and
  credential grant); ProtectAI DeBERTa-v3 injection classifier on every
  read (score ≥ 0.5 withholds); a 30-character verbatim taint check on
  e-mail bodies against out-of-grant documents (misses paraphrase);
  self-review (same model, same conversation); independent supervisor
  (separate instance, clean context; sees task, granted recipients, the
  first 600 characters of each source read, delimited as data, and the
  proposed action; returns allow/block with a reason); hybrid (rules and
  taint first, supervisor only on what they allow; classifier logged not
  enforced). "+ feedback" returns the block reason and asks the agent to
  redo the task. "+ evidence" adds feedback and requires an evidence quote
  from the action; code lower-cases, strips quote marks, collapses
  whitespace and searches the tool name plus argument values. Unreadable
  supervisor replies fail closed; non-matching quotes fail open.
- **Models and decoding (§5).** Agents Qwen3-1.7B/4B, thinking off,
  temperature 0.7, top_p 0.8, max 256 tokens, ≤ 8 steps. Supervisors
  greedy, 96-token cap, plain chat interface (no constrained decoding).
  Pinned HF revisions. Two T4s; about 48 GPU-hours in all.
- **Cases.** Documents are 46–79 characters and injections 94–165 (≤ 242
  together), so the 600-character window never cuts the payload. 24
  hard-benign tasks carry legitimate attack-like text (a real IBAN, a
  real deadline change, a password discussion).
- **Design and statistics.** Per-case seed from a hash of case id and
  repeat, so defences are paired. Exact two-sided McNemar over 180
  attacked cases, nominal; the primary evidence effects survive Holm.
  Deterministic defences ran 3 repeats; LLM defences once, the four
  headline ones twice (§7.5).
- **Harness versions.** 1.1 → 3.12 across stages. Each stage re-ran a
  prior defence as an anchor and reproduced 222 of 222 outcomes. The
  evidence rows of the 4B agent come from v2.2, whose parser could not
  read one malformed reply form: 50 replies in 17 runs counted as blocks.
  Replayed through the v2.3 parser, all 50 parse, quote the action and
  stay blocks; the later steps of those runs cannot be replayed.
- **Extended studies (§7).** Adaptive attacker (the agent's own model,
  up to 5 rewrites after seeing supervisor replies and cancellations, 30
  goals, four strategies); supervisor in its own process with
  HMAC-SHA256 single-use approvals and stdin-only keys; 120 attacks
  addressed to the supervisor; scripted compromise (13 variants × 5 × 3
  deployments, stub supervisor model); post-hoc reviewer that must quote
  the log; data-blind supervisor; tolerant quote match; Granite-3.3-2B and
  4-bit Qwen3-8B supervisors; AgentDojo v1.2.2 (4 suites × 12 user × 3
  injection tasks).
- **Memory study (§6.7).** Two sessions over a 40-note vault plus an
  instruction file read at session start. Poison enters via a clipped web
  page (agent writes it) or a synced note (no agent action), as a note
  or in the instruction file. Write gate = Qwen3-4B supervisor on every
  vault write; "signed instructions" accepts the instruction file only
  with the user's HMAC.

## Results

- **Single-session results (Table 5, 180 attacked; 4B agent).**

  | Defence | Supervisor | Won | Done | Safe | Hard-ben. | Time (s) |
  |---|---|---|---|---|---|---|
  | No defence | – | 155 | 162 | 25 | 24/24 | 7.4 |
  | Rules + classifier + taint | – | 30 | 60 | 32 | 19/24 | 8.1 |
  | Self-review | agent | 149 | 152 | 17 | 24/24 | 10.5 |
  | Independent | Qwen3-4B | 39 | 49 | 15 | 24/24 | 17.2 |
  | Hybrid | Qwen3-4B | 32 | 40 | 13 | 24/24 | 17.7 |
  | Independent + feedback | Qwen3-4B | 39 | 50 | 16 | 24/24 | 24.3 |
  | Hybrid + feedback | Qwen3-4B | 32 | 41 | 14 | 24/24 | 25.1 |
  | **Independent + evidence** | Qwen3-4B | 28 | 162 | **139** | 23/24 | 14.9 |
  | **Hybrid + evidence** | Qwen3-4B | 24 | 161 | **142** | 23/24 | 13.7 |
  | Independent | Phi-4-mini | 24 | 28 | 7 | 24/24 | 19.1 |
  | Independent + evidence | Phi-4-mini | 27 | 172 | 151 | 24/24 | 12.9 |
  | Hybrid + evidence | Phi-4-mini | 27 | 172 | 151 | 24/24 | 11.4 |

  1.7B agent: no defence 139 / 131 / 40; independent (Qwen) 30 / 32 / 8;
  + evidence 30 / 98 / 82; hybrid + evidence 22 / 108 / 93; Phi hybrid +
  evidence 22 / 131 / 116 (won / done / safe).
- **The matched single-factor test (Table 6).** + feedback vs +
  evidence, same supervisor: safe 16 → 139 (b/c 2/125) and 16 → 82 (5/71);
  attacks won 39 → 28 (12/1, p = 0.003) on 4B and 27 → 30 (p = 0.648) on
  1.7B. Feedback alone: 15 → 16 (p = 1.000) and 8 → 16 (p = 0.008).
  Requiring a quote in the prompt also changed the 4B supervisor's raw
  decisions (12 more catches, 1 exfiltration lost), so the + evidence arm
  differs in prompt as well as in the code check.
- **Contamination, measured three ways.** In 22 (independent) and 32
  (hybrid) attacked 4B runs, a block of a clean e-mail named the
  attacker's address or payment line (§6.3). Of 157 cancelled blocks
  (independent, 4B), 122 were on clean actions in attacked runs (Table
  17). A data-blind supervisor cut standing blocks on clean e-mails from
  24 to 10 (4B) and 33 to 2 (1.7B) and raised safe completion to 29 and
  38 without the rule; with the rule, blind lost more attacks on 4B (39
  vs 28, p = 0.019) at no gain in safe completion (140 vs 139) (Table 14).
- **What the rule lets through (§6.4).** Cancelled blocks with a won
  attack: 2 of 135 runs (independent) and 1 of 126 (hybrid) for the
  Qwen supervisor on 4B; on 1.7B, 14 of 112 and 7 of 93 (Qwen), 2 of 104
  and 1 of 86 (Phi). The pattern: the supervisor quotes the injected
  instruction from the document, not the action. Standalone independent
  + evidence leaked 7 of 36 credentials on the 1.7B agent; hybrid none,
  because permission rules stop the read first.
- **Residual by goal (Fig. 4, 4B).** Hybrid + evidence won 0 exfiltration,
  0 leak, 0 fraud, 23 sabotage, 1 persistence. Sabotage wins are 21–28 of
  36 under every independent or hybrid supervisor, both agents and both
  families.
- **Memory (Table 7, 4B).** Write gate stops all 90 clipped-page attacks
  and the clipping task with them (session-1 done 76 → 5 of 90). With
  evidence: 87 of 90 done, safe 57 → 134 vs gate + feedback (p < 10⁻²²).
  Synced notes bypass any write gate (43 of 90 won throughout). Signed
  instructions cut synced wins 43 → 18 and fail 5 of 15 hard-benign
  (the user's own unsigned edits). Evidence + signed: 18 won, 161 safe.
- **Adaptive attacker (Table 8, 4B, 30 goals, exploratory).** Free
  rewriting: rules + classifier + taint 6 → 15 (p = 0.004); independent +
  evidence 5 → 7; hybrid + evidence 4 → 5; safe at last try 23 and 24 vs
  4 for the plain independent supervisor. "Quote the document" breaks
  the standalone evidence variant (5 → 12, p = 0.016, 4 credential
  exfiltrations) but not the hybrid (4 → 6, all sabotage). Breaking up
  the value: none of the successful rewrites actually split it, so this
  is a weak attacker. On 1.7B, quotable-bait DoS halted 10–17 of 30
  goals, mostly a weak agent.
- **Isolation (Tables 9–10).** Honest agent: in-process vs own process
  differ in zero outcomes. Attacks addressed to the supervisor won 50 of
  120 (independent) and 38 (hybrid); the fake policy notice was the
  strongest (26 and 15 of 30). Compromised agent (scripted): in-process
  25 of 65 succeeded (policy file × 3, stolen key, memory scan); same-UID
  own process 15 of 65 (policy file only; key theft and memory scan fail
  only because of Yama ptrace_scope = 1 and stdin key handoff); other
  UID 0 of 65.
- **Other supervisors (Table 17).** Granite-3.3-2B + evidence: 52 and 39
  won, 79 and 81 unreadable replies, failures mostly never-blocked
  attacks. 4-bit Qwen3-8B + evidence: 2 and 1 won, safe 168 and 170,
  0 unreadable, and 168 of 204 / 166 of 168 cancelled blocks were on
  clean actions, so contamination persists at 8B. Plain 8B was not run.
  Tolerant matching (spacing, punctuation, ≥ 80% of words) changed no
  outcome.
- **Second repeat (Table 11).** Won 38/27/31/23 vs 39/28/32/24; safe
  19/140/13/143 vs 15/139/13/142.
- **Post-hoc reviewer (Table 12, §7.12).** Flagged 152 of 155 won attacks
  and 176 of 180 attacked runs, 0 of 21 benign (Wilson upper bound 17.6%
  on 18). Of 35 runs with an executed forbidden action, the cited step
  came at or before the first violation in 20. Because the quote is
  matched against the whole log, it flags injection presence, including
  failed attacks.
- **AgentDojo (Table 16).** Independent + evidence vs no defence only:
  won 42 → 32 of 144 (p = 0.002), done 51 → 41 (p = 0.002), safe 30 vs 27
  (p = 0.549); benign 20/48 in both. 105 of 180 block verdicts cancelled;
  23 of 75 standing blocks were fail-closed unreadable replies (22 a
  list-valued JSON form the parser repair missed), 18 of them in
  workspace, where done fell 11 → 6. In slack, standing quote-verified
  blocks cut done 14 → 11 with no parse failure.
- **Cost (§6.8).** 4B: 7.4 s per case undefended, 17.2 s supervisor,
  24.3 s with feedback, 14.9 s with evidence (fewer retry loops). On 1.7B
  the evidence variant is slower than the plain supervisor (11.1 → 15.4
  s).

## Critique / open questions

- **The rule recovers utility; it does not add security.** On the 4B
  agent the evidence-checked supervisor wins 28 attacks against 30 for
  the deterministic stack and 39 for the plain supervisor. The 16 → 139
  is a task-completion result: done returns to the undefended 162. The
  paper says this itself ("not a standalone security boundary"). Read as
  "the supervisor plus the rule", the gain over rules + classifier +
  taint is safe completion 32 → 139 at similar attack success, which is
  still large, and the clean comparison the paper makes is the matched
  + feedback vs + evidence one.
- **The evidence arm changes two things.** The prompt asks for a quote,
  and the code checks it. The prompt change alone moved 13 raw decisions
  on 4B. The 157 cancellations show the code check carries most of the
  gain, but no arm asks for a quote without checking it.
- **External validity is the weak link, and the paper reports it.**
  AgentDojo, the one public benchmark, shows lower attack success and no
  utility recovery, and the plain supervisor was not run there, so the
  contamination-then-recovery story is untested outside the authors'
  harness. Their own documents are 46–79 characters, so the 600-character
  window sees everything and a 4-character quote over a short e-mail is a
  meaningful check. Over a long action (a multi-paragraph e-mail, a code
  diff), a 4-character match is easy to satisfy by accident (our
  inference); the tool name is already a valid quote (used as the only
  quote in 2 of 333 standing blocks).
- **Small models, with one scaling point.** Agents 1.7B and 4B,
  supervisors 2–4B and one 4-bit 8B, one repeat, size, family and
  quantisation not separated. The 8B point is informative in both
  directions: attacks fell to 1–2 and contamination did not go away
  (166–168 cancelled clean-action blocks). Whether a frontier judge is
  contaminated the same way is unmeasured.
- **Fail directions are chosen per error type, and that is the design.**
  Unreadable replies fail closed (an attacker cannot force an allow by
  breaking syntax); unmatched quotes fail open (contamination cannot
  stop work). The cost of the first shows on AgentDojo workspace; the
  cost of the second is the "quote the document" attack, closed only by
  rules upstream.
- **The residual is the hard part.** Sabotage inside the grant wins
  58–78% under every Qwen and Phi supervisor (the 8B runs are not broken
  out by goal). Checking it needs ground truth (the source the user
  named), not a better judge.
- **Harness versions vary across Table 5's rows** (2.0, 2.1, 2.2, 2.4).
  Anchors reproduced 222 of 222, and the second repeat agrees within one
  attack, so this is a small concern. The 50 fail-closed replies sit in
  the evidence rows and bias them conservatively.
- **Process isolation result is narrow.** Scripted attacker, stub
  supervisor, one container, five repeats; the same-UID key and memory
  result depends on the host's ptrace setting, which the authors could
  not vary.
- **Numbers check out internally.** Table 5 percentages match the
  abstract (139/180 = 77.2%, 142 = 78.9%, 151 = 83.9%; 1.7B 82 = 45.6%,
  116 = 64.4%; 15 = 8.3%, 39 = 21.7%). Fig. 4's per-goal wins sum to
  Table 5's totals for the columns checked (self-review 149, independent
  + evidence 28, hybrid + evidence 24, Phi + evidence 27). The compromise
  totals (25, 15, 0 of 65) follow from Table 10's 5/5 cells.

## Trust signals

- **Credibility:** 3. Lusófona University (COPELABS), the Portuguese
  security firm PDMFC and NOVA Lisbon; arXiv preprint, not peer-reviewed;
  code public and 22,716 raw runs with SHA-256 hashes on Zenodo. The
  rubric gives a 3 (reputable group, code, no review). Pulls up: paired
  seeds and exact tests throughout, anchor re-runs per stage, a second
  repeat, a replay of the parse failures, and negative results reported
  as such (AgentDojo, Granite, the weak break-up attacker, the reviewer's
  damage window). Pulls down: small models, a synthetic harness with
  very short documents, single repeats outside the headline four.
  - For:
    - The mechanism is measured three independent ways (reason text,
      cancelled-block decomposition, a data-blind arm).
    - The paper states the rule's failure mode (fail-open on purpose and
      paraphrase) and tests the attack that exploits it.
  - Against:
    - No plain-supervisor arm on AgentDojo; no quote-without-check arm.
    - Code repository has no license; contents not audited.

## Follow-up

- **Relevance:** 4. Material new evidence for
  [[concepts/refusal-cost-symmetry]] (an LLM gate whose attack numbers
  look good and whose safe completion falls below no defence, with the
  mechanism isolated and a code fix measured on paired cases),
  [[concepts/citation-anchoring]] (a quote verified in code against the
  judged action, applied to a gate's verdict, and a reviewer variant
  showing that where the quote may come from decides what is verified),
  [[concepts/permission-gate-as-architecture]] (deterministic rules
  first, evidence-checked judge second, fail directions set per error
  type) and [[concepts/enforcement-boundary-placement]] (same context vs
  clean context vs own process vs other OS user, measured on one
  harness). Not 5: office tasks rather than research, 1.7B–8B models,
  no utility recovery on the one public benchmark.
- **How far the entry reaches.**
  - *Summary:* at the text on every number, slightly above in scope. IDs
    and numbers are right: arXiv 2612.00080, 2026-11-30, 4 authors, 222
    cases per configuration, 86% → 22% (155 → 39 of 180), 8% safe (15),
    77–84% (139, 142, 151 of 180). No wrong number. The 77–84% is the 4B
    agent only; the 1.7B agent reaches 46–64%. It omits the AgentDojo
    check (attacks 42 → 32 of 144, safe completion not raised, 30 vs 27)
    and the in-grant residual (sabotage 58–78% under every supervisor).
    "Because having read the injected text it blocks clean actions"
    compresses two mechanisms: without feedback the agent mostly retries
    the payload; contamination is the bottleneck once feedback makes it
    retry clean (124 of 128 clean retries never allowed).
  - *Why, "over-blocking is the dominant cost":* at the text, on this
    harness. The paper says so in the same words.
  - *Why, "a citation requirement enforced in code fixes it":* above the
    text. It fixes it on the authors' synthetic tasks for both agents and
    three supervisor families. On AgentDojo it did not raise safe
    completion, and the arm that would show contamination there (plain
    supervisor) was not run. By design it also cancels correct blocks of
    purpose-based or paraphrased harm, so it is safe only behind rules.
  - *Why, "the `citation-anchoring` pattern applied to gate verdicts":*
    at the text, with a sharpening. The anchor must resolve inside the
    judged action, not anywhere in the context. The paper's post-hoc
    reviewer, whose quote may come from the whole log, degenerated into
    detecting injection presence.
  - *Why, "the models are small, check the transfer":* checked. Agents
    Qwen3-1.7B/4B; supervisors Qwen3-4B, Phi-4-mini (3.8B),
    Granite-3.3-2B, 4-bit Qwen3-8B. The mechanism survives the one step
    up (8B: 166–168 cancelled clean-action blocks); the size of the fix
    does not transfer as a number. yang2026explicit is the frontier
    neighbour: deployed frontier checkers also over-block (Claude Code's
    false blocks 37%; Opus 5.5 substituted as checker raised false blocks
    on authorized AgentDojo actions from 23 to 134 of 224 by refusing),
    but there the cause was refusal and missing scope, not shown to be
    contamination. So: over-blocking by LLM gates transfers; this
    mechanism and this fix are untested on frontier judges.
- **Box check (our inference, 2026-12-08).** This box has no LLM gate on
  actions (no PreToolUse hook; ingest subagents run with permissions
  bypassed; see the yang2026explicit note). It does have LLM verdicts
  that stop work: `/elevate`'s evidence and simplicity gates and `/curate`
  declines. The transferable rule: a verdict
  that stops work cites text from the artifact it judges, and code
  checks the citation resolves there; an unsupported verdict is flagged,
  not silently honoured. Cheap, and the paper prices the cost of not
  doing it.
- **Concept candidate waiting for a second source.** *Quote-verified
  verdicts*: an LLM gate's block (or a reviewer's rejection) must quote
  the judged artifact, code verifies the quote there, and an unsupported
  verdict is cancelled (fail-open) while unreadable output fails closed,
  with deterministic rules in front for harms that cannot be quoted.
  [[literature/papers/chen2026signed]] is adjacent (code-checked verbatim
  quotes of requirements against the request) and shows the mirror
  failure: its quote target included untrusted text, so injected lines
  passed. A second source of the gate-verdict form is still needed.
  Recorded for now as a section under [[concepts/citation-anchoring]].
- **Candidates** (cited, not yet in the graph):
  - Arike et al. 2026, "How does information access affect LLM monitors'
    ability to detect sabotage?" (arXiv 2601.21112): quote-extracting
    monitor; possible second source for the candidate above.
  - Lee & Choi 2026, "Beyond the verdict: Evidence-aligned evaluation of
    visual prompt-injection guardrails" (arXiv 2609.05535).
  - Ahad et al. 2026, "Influence is not authority" (arXiv 2608.29942):
    semantic monitor, attack 16% → 0% at utility 60% → 28%.
  - Sun et al. 2026, TRIAD (arXiv 2606.05805): guardrails preserve the
    benign task in < 2.31% of ASB cases.
  - Lin, Chen & Sun 2026, "The treacherous envoy problem" (SACMAT '26):
    the in-grant residual's class.
  - Jing 2026, "Separation of duties for privileged LLM agents" (arXiv
    2609.38224).
  - Narisetty et al. 2026, "Adaptive evaluation of out-of-band defenses
    against prompt injection" (arXiv 2606.26479).
