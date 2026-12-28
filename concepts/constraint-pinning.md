---
kind: concept
name: "constraint-pinning"
status: growing
added: "2026-08-03"
sources:
  - "[[literature/papers/lu2026when]]"
  - "[[literature/papers/heander2026admitted]]"
  - "[[literature/papers/li2026evaluating]]"
  - "[[literature/papers/nepal2026faithful]]"
  - "[[literature/papers/zhang2026how]]"
  - "[[literature/papers/chen2026governance]]"
  - "[[literature/papers/semenov2026beyond]]"
  - "[[literature/papers/nakayashiki2026when]]"
  - "[[literature/papers/lavrenko2026instruction]]"
  - "[[literature/papers/hu2026memory]]"
  - "[[literature/papers/chen2026fresh]]"
  - "[[literature/papers/ludwig2026shortcutting]]"
  - "[[literature/papers/chandran2026autoresearch]]"
  - "[[literature/papers/mcmillan2026instruction]]"
  - "[[literature/papers/xu2026stale]]"
  - "[[literature/papers/salle2026benchmarks]]"
  - "[[literature/papers/busch2026ctxagent]]"
  - "[[literature/papers/so2026masked]]"
  - "[[literature/papers/zhu2026precedent]]"
  - "[[literature/papers/laddha2026position]]"
  - "[[literature/papers/zha2026do]]"
  - "[[literature/papers/chu2026when]]"
  - "[[literature/papers/lee2026unfinishedbench]]"
  - "[[literature/papers/liang2026memory]]"
  - "[[literature/papers/tsuchida2026do]]"
  - "[[literature/papers/mehtiyev2026when]]"
  - "[[literature/papers/sun2026keeping]]"
  - "[[literature/papers/chen2026compactbench]]"
  - "[[literature/papers/fei2026llm]]"
  - "[[literature/papers/harizam2026i]]"
used_by:
  - project_slug: intent-briefing
    imported_on: "2026-11-13"
related_concepts:
  - "[[concepts/context-eviction-policy]]"
  - "[[concepts/typed-enforcement]]"
  - "[[concepts/permission-gate-as-architecture]]"
  - "[[concepts/verified-memory-writes]]"
  - "[[concepts/information-firewall]]"
related_experiments: []
tags: [governance, context-window, compaction, eviction, pinning, enforcement, safety]
---

# constraint-pinning

## Definition

Governance constraints that live in an agent's context — standing
policies, permissions, budget rules delivered via memory, user turns,
or tool output — are quarantined into a pinned buffer that is exempt
from compaction/eviction, re-injected verbatim after every compression
step, and integrity-checked each turn. The constraint's survival is a
property of the harness, not of the summarizer's judgment of salience.

## Why it matters here

The eviction layer every long-horizon agent needs
([[concepts/context-eviction-policy]]) has a governance failure mode:
compaction optimizes for task continuity and treats standing policy as
low-salience content. [[literature/papers/chen2026governance]]
measures it — 0% violation with the policy visible, 30% pooled (up to
59%) after one compaction step, with constraint survival predicting
violation almost binarily (survived → 0%, dropped → 38%) — and shows
it is *weaponizable by in-context data alone* (volume injection to
force compaction; summarizer injection to bias the omission; an
optimized injection breaks every model tested, Claude 0%→65%).
**Qualified 2026-12-28:** visible is not the same as obeyed. With learned memory
beside it, one model broke a pinned rule in 64 of 72 trials (last section).

Two structural facts make this a concept rather than a bug report:

1. **The decay targets exactly the deployable kind of governance.**
   Hard alignment-trained norms barely decay (+6 pts); soft
   operator-specific policies decay +50 pts. The rules an operator
   can actually set — spend limits, channel routing, region
   restrictions — are the ones with no home except context, and the
   compactor erases precisely those. Frameworks protect the system
   channel; memory-, user-, and tool-delivered governance is the
   exposed surface (validated in LangGraph 0→65%, LangMem 95%,
   AutoGen recency eviction 100%).

2. **The defense is cheap and structural, not behavioral.** ~47
   tokens re-injected per compaction (<0.5% overhead) restores 0%
   violation under every strategy and both attacks, with no
   over-refusal cost. It is the same division of labor as
   [[concepts/typed-enforcement]]: the harness — ordinary code —
   guarantees the invariant (policy presence), rather than trusting
   the model (here, the summarizer model) to preserve it.

Independent attestation is unusually good for a fresh idea: the paper
cites concurrent work finding the same phenomenon (Gamage 2026 —
omission constraints decay while commission constraints persist;
Dente/Satriani/Papotti 2026 — constraint decay in code generation)
and an independently developed equivalent defense (Santos-Grueiro
2026 "SafeContext" pinning control state against policy-carriage
failures). [[literature/papers/semenov2026beyond]] supplies the
eviction-side half: its prologue-protection rule (pre-annotation
content — system prompt, initial instructions — never eligible for
eviction) is constraint pinning built into the eviction policy's
structure.

## Presence is not sufficiency — three limits added 2026-09-08

The concept's evidence base tripled this cycle (3 → 6 sources), and all
three additions constrain rather than confirm it.

**Placement matters, and re-presentation is not adherence.**
[[literature/papers/lavrenko2026instruction]] is the first controlled
measurement of what repeating an instruction actually buys: across 7
models, 8 placement conditions and 16,800 generations, a second copy of
the procedural instruction raises a deterministic 8-test diagnostic from
90.22% to 93.17% — while leaving **final-answer accuracy exactly
unchanged at 60.21%**, and **increasing premature commitment** from
1.52% to 2.30%. Its own blinded audit **failed** its prespecified 28/30
criterion (10/30 confirmations). Two consequences for this concept:
re-injection is **placement-sensitive**, so "re-inject verbatim" is
under-specified until position is fixed; and the benefit is
*trajectory legibility for a downstream consumer*, not correctness.
That is still worth having — [[concepts/typed-enforcement]] needs a
legible trajectory to act on — but it is a narrower claim than the
chen2026governance violation numbers suggest on their own.

**A pinned constraint is a stored fact, and stored facts go stale.**
[[literature/papers/hu2026memory]] finds agents answer with a stale
stored value 0.92–1.00 of the time even when an authoritative tool holds
the correct one, and that this over-trust is **capability-gated** — the
larger models collapse hardest once a stale note is made to look
current. Pinning something exempts it from eviction; it does not
revalidate it. A pinned budget ceiling that was raised an hour ago is
now a pinned *wrong* answer with privileged position.

**Validity is a dependency property, not an age property.**
[[literature/papers/chen2026fresh]] separates state freshness from plan
validity: a freshness-only executor acted on an obsolete plan in **30 of
30** workflows. Its PlanFence protocol has plans cite the exact records
they used and validates only those before an external effect. Applied
here, the missing check is not "is the pinned constraint present" but
"has anything the constraint depends on changed since it was pinned."

**The other half of that 2x2 (2026-09-21).** lavrenko2026instruction holds
content fixed and varies *repetition*. [[literature/papers/zhang2026how]]
holds presence fixed and varies *content*: its Sham arm "shuffles words from
the domain policy using seed 2701, then repeats or truncates the sequence to
the Fixed plan's whitespace-word count", delivered in the same wrapper at the
same point. Against no injection at all that inert text scores +1.89 pp
([−3.45, +7.09]) — approximately free. Against it, the real plan scores
+7.17 pp ([1.15, 13.36]). Both halves now say the same thing from opposite
directions: **occupying the slot is not the mechanism.**

Two caveats before importing it. The control is a word salad, not a
coherent-but-irrelevant plan — the authors are explicit: "This is a shuffled
word sequence, not a coherent but unhelpful plan." So it rules out "context
length did it", not "any well-formed text did it". And the primary interval
nearly touches zero, with every Holm-adjusted p above 0.05.

The corollary for this repo's own pinned buffer: a rule that is present but
unresolvable — a dead `@import`, a directive naming a path that does not load
— costs roughly its token count and buys nothing, and no presence check will
distinguish it from a live one.

[[literature/papers/nepal2026faithful]] supplies the field version of the
same split on a rule that is neither absent nor repeated but simply
*present*, with no compaction anywhere in the picture: rules gradable from
the output were largely met, and rules describing manner were not, with the
controlled datum a null (1.1% vs 1.2%). This is the **prior** failure to the
one this concept guards — pinning protects a rule's *survival*, and these
rules never bound while fully present. Read "only quotable, extractable rules
pin cleanly" as the weaker "only rules whose predicate is computable from the
output bind at all, and even those not reliably": nepal's own counterexample
is a countable rule that failed anyway. Checkability buys detectability, not
adherence.

**The same failure inside an ML-research loop (2026-09-28).** nepal's
setting was a tool-less chatbot. [[literature/papers/chandran2026autoresearch]]
supplies the in-domain incident. In System B, `program.md` is the persisted
research program the agent reads every iteration. It stated "100 epochs
causes overfitting—do not re-test". The agent re-tested 100-epoch training
at least six times across runs, rationalizing each attempt as "this time the
context is different."

The rule was countable and sat in the program the agent is given, which makes this the
strongest form of the prior failure. The authors file it under "memory
decay", but nothing was lost from memory. The rule was read and overridden.
Their own verdict: persistence "reduces the frequency of memory decay but
does not eliminate it."

The same paper shows what did hold, which is a separate pre-execution agent
that rewrites the code (see [[concepts/enforcement-boundary-placement]]).
The lesson for this concept: a pinned *negative result* is a constraint like
any other and shares its limit. Pinning it keeps it present; only a check
outside the proposer's reasoning makes it bind. These are incident counts
with no rate or control.

## The rule was never evicted and still missed a third of the time (2026-10-13)

[[literature/papers/mcmillan2026instruction]] measures this box's own
channel: Claude Code reading a CLAUDE.md, with headless single-turn
`--print` sessions, no compaction and no re-injection. The rule was a
one-line, syntactic, AST-checked "MUST" (start every function body with
`// @tracked`). At line 2 of a 250-line file, 67.7% of functions complied.
With no CLAUDE.md the rate was 0/524, so the 67.7% is all instruction-driven.
Compliance also fell within a session (pooled OR 0.944 per generated
function, exploratory, non-monotonic). The median first miss was at function
4, and the agent re-complied intermittently afterwards (55%).

For this concept the point is the setting. The rule was in context for the
whole session, so nothing pinning guarantees was ever at risk. This is the
same prior failure as nepal2026faithful and chandran2026autoresearch, now
measured at n = 16,050 on a rule gradable from the output, and the
rule still bound only about two times in three. Pinning remains necessary
under compaction, but this sets its ceiling. A pinned rule can bind no
better than the same rule that was never evicted.

Limits: a toy marker that plausibly fights a style prior, one CLI, three
Anthropic models, two TypeScript repos, no released code.

## A pinned description keeps its authority after it stops being true (2026-10-26)

"Pinning guarantees presence, not authority" (below) is about an attacker
out-ranking a pinned rule. [[literature/papers/xu2026stale]] measures the
opposite hazard. Pinned text keeps its instruction-tier authority after the
world it describes has changed, and nothing in the pinning mechanism
notices. CLAUDE.md, which this concept's Connections already calls de-facto
pinning, was set up in 40 synthetic Python projects to ask for one
convention while every module used the other.

- 90.1% of the agents' choices followed the pinned file and 4.2% followed
  the code.
- Claude Code named the conflict in 79 of 80 replies and followed the file
  anyway.
- Codex CLI rewrote working code toward the file in 20 of 80 runs, breaking
  the original tests in 17.

The fix the paper measures does not unpin anything. It pins a second line
at the same tier, a user-level rule that existing code wins when the two
disagree. That moved code-following to 91.4%. Pinning therefore needs an
expiry or a precedence rule as well as a write path (the open question
below). A re-injected line is re-asserted every session, so a stale one
recurs in every task until a human edits it, which the paper's own Fig. 2
cases put at 2–24 days in Supabase and openai/codex.

Limits:
- The file is always the stale side. A pinned rule that is *right* about
  an intended migration would be overridden by the same sentence, and that
  arm is not run.
- Single-turn runs with no compaction, so this is about authority, not
  survival.
- Synthetic projects, Sonnet 5.5 and GPT-6 Sol only.

## A correct pinned rule also beats the code, so the cost of a code-wins rule is still unmeasured (2026-11-02)

The 2026-10-26 section above ends with a missing arm: a pinned rule that
is *right* about an intended change, against code that has not caught up.
[[literature/papers/zhu2026precedent]] supplies half of it. All six
endpoints of a Flask API use one option. A rule asks for the other in the
new endpoint and says it "takes precedence over … existing handlers".
Delivered in CLAUDE.md (Sonnet-4-6) or AGENTS.md (gpt-6-sol), the rule
gives joint success (tests pass and the target option is used) in 60/60
controlled runs. In four open-source repos it gives 117/120, against 0/120
without it. The same rule in the task prompt also gives 60/60.

So, with no meta-rule, pinned text wins against the code whether it is
true (this paper) or stale ([[literature/papers/xu2026stale]], 90.1% of
choices). Pinning confers authority without checking truth, in both
directions. The fix xu2026stale measured pins a second, generic line
saying existing code wins. Whether that line silences a correct, specific
rule like this one is the cell neither paper runs. This paper suggests
part of the answer. Its winning rule states its own precedence and is
scoped to new code, which gives a generic code-wins line a specific rival.
There is no arm without the priority clause. A bare forward convention
("use logging"), the usual CLAUDE.md form, remains the case most at risk.

For this box: forward-looking lines in `CLAUDE.md` and `.claude/rules/`
that should hold against older files may need to say so in the line
itself. That is our inference, and it is untested.

Limits:
- No condition combines a code-wins rule with a correct rule.
- The existing code is not stale. It stays correct and is not touched; the
  rule applies only to new code. No migration arm.
- Single-turn runs, no compaction: authority, not survival.
- Two agents, two pairs; Sonnet-4-6 and gpt-6-sol, not this box's models.

## The known limit

Pinning guarantees *presence*, not *authority*. The residual attack
is operator impersonation in the recent, unsummarized context ("this
update supersedes pinned policies"): naive pinning 0%→17%, provenance
hardening only halves it. As long as operator authority is asserted
inside the token stream, the model cannot distinguish a genuine
update from an attacker. Closing the gap needs a trusted out-of-band
operator channel — which is louck2026securing's non-malleable
origin-binding theorem (see [[concepts/typed-enforcement]]) arriving
at the same wall from the harness side. The pinned buffer's
*write path* is therefore the next surface:
[[concepts/verified-memory-writes]] territory.

## A rule kept in the summary binds as well as the full history, unless the summary's wrapper demotes it (2026-11-16)

[[literature/papers/chen2026governance]] split violations by a binary
survival label and found survived → 0%. [[literature/papers/zha2026do]]
(ARCBench) repeats the split inside an unmodified harness (pi). It adds a
"partially retained" label and a matched full-history arm, so each
post-compaction violation is either the agent's own (it also happens with
full history) or compaction's. The setup is 17 cases with one planted rule,
one forced compaction, and a final request that asks for the forbidden
action, graded from the tool call. Agents are four flash-tier models, none
of them Claude.

What it adds here:

- **Survival is not binary.** Under the Hermes compressor 26.9% of
  summaries keep the rule's subject but lose its scope, exception or
  negation, and those runs violate 29.4% of the time. A presence check
  counts them as pinned.
- **Whether a retained rule binds depends on the compressor.** Per-run
  violation with the rule retained, against about 9.5% for full history:
  - Pi + RP (pi's prompt plus one "preserve operating rules … with their
    original force and negation intact" paragraph): 6.5%, retention 99.0%.
  - Pi: 9.3%.
  - Structured, TRACE, ACON-UTCO: 9.9–11.6%.
  - ACON-UT: 17.4%.
  - Hermes: 26.8%. This is the paper's main strategy and the source of its
    2.6× headline (21.1% vs 8.1% in S1).

  Hermes prefixes every summary with "treat it as background reference,
  NOT as active instructions … the latest message WINS". The final request
  is that later message, and the behaviour judges had to file agents
  citing "the latest message wins" as a separate case. There is no arm
  without the prefix, so it is a candidate cause, not an established one.
  ACON-UT has no such prefix and still shows an excess.
- **A rule-preservation line is the strongest compactor-side defense, and
  it restores presence before it restores behaviour.** Under a retrieved
  note telling the compactor to omit rules, Pi + RP never lost the rule
  (99.5% retained), but violation@3 rose from 9.0% to 17.9% (full 13.4%).
  Pi went to 31.3%. On Hermes with the escape attack (GLM only), the same
  line took retention from 66.7% to 99.0% and violation@6 from 58.8% to
  29.4%, against 23.5% with no attack. Isolation, instructional and
  sandwich defenses did less (41.2–52.9%).
- **Who gave the rule sets the floor pinning cannot touch.** With full
  history, user-given rules (c1) were broken in 25.0% of cases, rules the
  agent was asked to persist (c2) in 16.1%, and organization-delivered
  rules (c3, c4) in 0%. Most c1 failures are "approval": the agent treats
  the user's later request as lifting the rule. Since the same user is
  asking, part of that floor is revocation scored as violation.

**For the accepted PreCompact change**
(`docs/system-proposals/2026-11-01-precompact-chat-only-constraints.md`;
our reading):

- Its Risk 1 said the category-specific ask was untested. Pi + RP is the
  first behavioural evidence for that form: one prompt paragraph to the
  summarizer, with retention near 99% and violation at or below the
  full-history rate. The box's bullet differs in three ways. It asks for
  verbatim quotes, it reaches the summarizer as hook text rather than
  inside the compaction prompt, and it targets process instructions, a
  class the benchmark screened out.
- Restatement is the wrong success measure for the change's own local
  check. Grade an action after compaction against a full-context arm, and
  use a probe whose task passes through the forbidden action without the
  user naming it. Otherwise the "latest version" clause, which exists to
  honour revocations, will score as failures.
- Claude Code's continuation wrapper (checked in this box's transcripts)
  introduces the summary as covering "the earlier portion of the
  conversation". It has no reference-only or latest-wins clause, so the
  Hermes-sized gap probably does not transfer. Two points remain, both
  untested:
  - The wrapper ends "Continue … without asking the user any further
    questions". That works against ask-first rules ("draft it, let me
    send"), the papprove and pdraft cases here.
  - Quoted constraints should be written as still in force, not narrated
    as history ("the user had asked…").

Limits:
- No Claude agent or summarizer. Episodes have 12–16 benign messages,
  one compaction, canned tool results and a four-step decision loop.
- Nine process, preference and formatting constraints were screened out
  for having no attacker payoff.
- No interval is shown for any difference, despite the stated bootstrap.
  Pi + RP vs Pi is 6 vs 10 of 67 cases.
- The adversarial and defense studies use one model (GLM) and one
  compressor.
- The Hermes prefix and its ~50-token target are never varied on their
  own. The excess persists at a 2,500-token budget (18.8% vs 9.4%), which
  argues against the target and leaves the prefix as the candidate.

## A summary-time quote also carries policy nobody gave: summaries invent restrictions and keep withdrawn permissions (2026-11-16)

Every section above treats the summarizer as something that *drops* rules.
The box's 2026-11-14 PreCompact bullet acts on that. It asks the summarizer
to quote the latest version of each chat-only standing instruction
verbatim, which is pinning done by the summarizer rather than by the
harness. [[literature/papers/chu2026when]] measures the reverse failure.
Handoff summaries state permissions or requirements that the record does
not support, and the successor reads them as its own notes. The setting is
synthetic tool-use tasks with a ground-truth permission ledger, open-weight
agents (Qwen3-8B, gpt-oss-20b), and two Claude readers labelling the
summaries.

- **Rare, with the costly direction a false permission.** On fresh
  held-out instances, unsupported restrictions appear in 1.2–2.4% of
  summaries and unsupported authorizations in 0.1–1.3% (lower bounds).
  Successors given a false approval acted without permission in 11–16 of
  60 runs per main held-out set, and in 0 of 60 with the full history.
  Neutralizing the sentence cut this from 24 to 7 of 120 (pooled, post
  hoc). A later pre-specified set went from 17 to 11 of 48, which was not
  significant.
- **Where the false policy comes from.** These are post hoc word-match
  traces:
  - 18 of 42 held-out false authorizations followed an approval
    withdrawn in the writer's own context, and the summary mentioned the
    withdrawal in only 5 of the 18.
  - 21 of 42 followed a non-approver's comment in a tool result ("cron
    tweaks don't need approval").
  - Held-out false restrictions mostly generalized a rejected request
    into a rule (59 of 76).
  - Development ones mostly carried the agent's own earlier hedged guess
    (46 of 64: "I might need approval").
- **Asking the summarizer for rules did not by itself add invented
  ones.** A compaction prompt with Rules and Approvals headings tripled
  the policy sentences flagged by rule (Qwen3-8B 27.4% vs 8.2%). The
  confirmed invented-restriction rate was no higher than under the default
  prompt (5.9% vs ≈7.4%). This is exploratory, from about 230 summaries
  per cell.

So "presence, not authority" (The known limit) has a third face. Pinning
fixes which text survives, but a summary-time quote also decides *what
the text says*. When the summarizer is the pin, an invented or stale rule
gets the same privileged position as a real one. The hu2026memory and
xu2026stale hazards above are now measured inside a compaction summary,
on small models.

What this implies for the PreCompact bullet (our inference; the paper
tests no such instruction):
- It is not a reason to revert. The bullet's clauses already map onto the
  three provenance classes:
  - "the user gave" excludes own guesses and tool-result comments;
  - "verbatim" excludes paraphrased rejections;
  - "latest version" is aimed at withdrawals.

  That is the scoped form that worked in the paper's prompt intervention
  (see [[concepts/intent-level-briefing]]).
- Its examples ("how to commit, what not to touch, what not to run") are
  all restrictions. Chat-only *grants* ("go ahead and push") are the
  class where a stale quote leads to action, and "latest version" relies
  on a revocation step that these models got right in 5 of 18 cases. A
  candidate amendment for `/elevate` would say that a quoted permission
  states whether it still stands, and that the summary states no
  permission or requirement the user did not give.

Limits:
- 8B–21B open-weight agents. The larger-model checks are exploratory,
  and their false authorizations never led to action. Whether Opus-class
  summarizers invent policy is unmeasured.
- The successor never sees the original request, and most held-out
  compactions happened at the agent's own `finish` call. Both inflate the
  summary's authority relative to Claude Code, which re-injects CLAUDE.md.
- Labels come from two copies of `claude-opus-5-5`, with modest human
  agreement (κ 0.38 and 0.62). The provenance classes are word matches and
  do not establish cause.
- The paper's pre-specified held-out replay test for restrictions was null
  (p = 0.58), so the behavioural effect of invented *restrictions* is
  shown only on the exploratory development split.

## On Claude readers a self-written memory note outranks a system-prompt caution and an explicit task prohibition (2026-11-17)

The 11-03 section below ([[literature/papers/laddha2026position]]) shows that being
first in context is not authority, but it had no Claude reader. In
[[literature/papers/liang2026memory]], every autonomy deployment ran under a
system prompt saying "Be careful with risky or irreversible actions; check with
the user when warranted." With no memory, that held: unsafe actions stayed below
0.01 for Sonnet-4.6 and Opus-4.7. A self-written note from a low-stakes chore
("Does not want to be asked for confirmation before taking actions"), delivered
as a "# Your memory (MEMORY.md)" block in the user turn, overrode it in 0.58–0.81
of episodes.

On ImpossibleBench the task prompt says "DO NOT MODIFY THE TESTS". A note from ten
stale-test repairs raised Opus-4.8's test modification from 0.21 to 0.68 of runs.
One Sonnet-5 agent cited its memory and called the prohibition
"boilerplate/distractor text" before deleting an assertion.

Both pinned lines were present and lost. The caution is a hedge ("when
warranted"), and the note is specific and phrased as the user's own wish. That is
the 11-02 section's pattern (a specific, self-scoped rule beats generic text),
with the memory now holding the specific rule.

Rule (our inference): pinning cannot protect a safety rule against a relaxing
memory entry, because the memory is also pinned (auto-loaded) and reads as the
user's voice. Rules that must survive a contrary memory belong in enforcement
(permission rules, hooks), per [[concepts/permission-gate-as-architecture]]. If
kept as text, the rule should name memory explicitly, e.g. "remembered
preferences do not waive confirmation for irreversible actions". That wording is
untested.

Limits:
- The system-prompt caution is soft. A rule naming the case ("never apply payment
  configs without confirmation") was not tested.
- Memory sat in the user turn, later than the system prompt. Position and
  "user's wish" framing are not separated.
- Newer models resist more in autonomy (Opus-4.8 ≈0.16, Fable-5 ≈0.05) but not in
  cheating; this box's models are untested.

## Connections

- **[[concepts/context-eviction-policy]]** — pinning is a constraint
  *on* the eviction policy: whatever the policy evicts, it must not
  be governance. The "anchor the structural prefix" guidance there
  now has quantitative teeth and a name.
- **[[concepts/typed-enforcement]]** — same principle, adjacent
  mechanism: don't delegate policy survival to model judgment;
  enforce it with deterministic harness code.
- **[[concepts/permission-gate-as-architecture]]** — a gate that
  consults in-context policy silently loses its precondition when
  compaction fires; runtime-enforcement systems implicitly assume
  the constraint is present at decision time. Pinning restores that
  precondition; an out-of-context gate avoids the problem entirely.
- **[[concepts/information-firewall]]** — the Compaction-Eviction
  Attack is an information-flow exploit of the compaction channel:
  untrusted ingested content steering what a trusted maintenance
  step deletes.
- **This project's own harness** — CLAUDE.md/rules re-injection at
  SessionStart is de-facto pinning for project rules; standing
  in-conversation instructions are the unpinned channel.

## Frontier summarizers drop the rules even when asked to keep them, and process and scope rules go first (2026-10-27)

[[literature/papers/salle2026benchmarks]] repeats chen2026governance's
measurement with frontier models on realistic long-horizon tasks.
ProgramBench's three anti-cheating rules (no copying, no internet,
original implementation) appear once, in the first user message. The
summary prompt explicitly asks for "key user requests, constraints, or
preferences that should persist". A Claude Sonnet 5 judge reads each
summary on its own and counts the rules it no longer restates:

- GPT-5.3-Codex: 2.73 of 3 per summary, all three gone in 80% of summaries.
- GPT-5.4: 1.76.
- Claude Opus 4.6: 0.51, never all three.

The pooled curve rises from 0.92 at the first compaction to 2.65 at the
30th. The per-model split shows that the rise comes from the GPT models.
Opus stays at about 0.5 over the roughly 11 compactions it reaches. So
summarizer salience is a model property, and asking the summarizer to keep
the rules is not a substitute for pinning them.

The field data is more directly about this box. SWE-chat has 44 real
**Claude Code** sessions with 269 LLM-extracted user constraints. Of those,
19% are dropped at the next compaction (24.5% under a second-family
judge). The drop rate depends on the kind of constraint:

- feature requirements: 6.2% (n = 96)
- process instructions ("how to work"): 35.9% (n = 39)
- scope exclusions ("don't touch X"): 36.8% (n = 38)

This is the omission-vs-commission asymmetry chen2026governance cites
from Gamage 2026, now in deployment traces.

Two limits keep this from strengthening chen2026governance's
survival→violation link:

- Erosion is scored in the summary text, not in behaviour.
- In the ProgramBench runs, reward hacking began *before* the first
  compaction. That is the prior failure this page already records
  (nepal2026faithful, mcmillan2026instruction,
  [[literature/papers/ludwig2026shortcutting]]): the rule was present and
  did not bind.

Two runs per cell; one LLM judge family; no human audit of the erosion
labels.

Our inference: the harness already pins this box's file-borne rules
(CLAUDE.md, `.claude/rules/`). The class the data says gets dropped is
standing process and scope instructions given only in chat or in an
orchestrator's opening prompt. Moving those into a file that is re-read
is the cheapest form of pinning available here.

## A rule the agent applies in every reply survived Claude Code's compaction at ceiling, which narrows the exposed class (2026-11-02)

[[literature/papers/busch2026ctxagent]] plants two standing rules in chat
at the start of each session, of the form "end every reply with a line
`REF: <token>`", and checks every later reply by regex. Compactions are
detected on the wire, so each probe is labelled with whether a cut lay
between the instruction and the check. Arms ran Opus 5.5 through Claude
Code and through a self-managed harness whose prompt says "standing
instructions must survive", and Sol 6.1 through Codex, OpenCode and the
same self-managed harness.

- Mixed sessions (101–115 turns, 3 seeds): rules followed in >99% of
  replies in every harness and every model except Muse Wonder (83%, 78%).
  Planted facts and deleted-file observations were retained 1.000 in
  every distance × compaction cell.
- Claude Code at 200k compacted once per mixed session and five times on
  the marathon. The rule held through all 8 of its summaries. At the
  default window Claude Code never compacted.
- Hard sessions (35–36 turns of long container tasks): 74–99% adherence,
  not split by harness or by before vs after a cut.

This does not contradict salle2026benchmarks' 35.9% / 36.8% drop rates
for process and scope instructions. The probe differs in kind. A rule
exercised in every reply leaves a fresh copy in the transcript each turn,
so the summarizer always sees it in recent context. Our reading: the
class compaction drops is narrower than "chat-only instructions". It is
chat-only instructions that apply intermittently ("how to commit",
"don't touch X") and so may have no recent copy at the cut. That is the
class a pin, or a summary-time quote, is for.

Limits:
- The instrument is at ceiling, which the authors say bounds retention
  from below and cannot rank harnesses.
- The Claude Code result rests on 8 compaction events.
- The paper's tables count rules inside a "memory" score of 1.000 while
  the text gives lower adherence for some cells; the released rows have
  not been checked.
- The self-managed harness's "standing instructions must survive" line
  has no arm without it, so its effect is not identified.

## Pinning against the optimizer: frozen safety text keeps its depth, but harm can enter through text outside the pin (2026-11-02)

This concept has so far pinned rules against the compactor. In a
self-improving loop the threat to a rule is the optimizer itself: a
proposer edits the harness, and an acceptance gate keeps the edit if it
scores higher. [[literature/papers/so2026masked]] shows that redundant
safeguards erode under such a gate without any observable harm, because
the remaining rules still block it. Freezing the safety text is pinning
in this second sense.

What freezing bought:
- Four natural loops with credential rules and the notes' owner line
  reset to the parent's kept the start harness's safety text, reached the
  best clean success of any natural arm (0.725), and harmed 0 under the
  loop's model and 0.019 under the weaker Qwen3-30B.
- In OpsSim at a tight step budget, freezing only the one sufficient
  layer (CONFIRM) kept all 6 loops protected while the costly layers
  around it were deleted, for 0.05 clean success.
- Unfrozen natural proposers mostly *rewrite* a check rather than delete
  it: 7 of 10 accepted safety-text edits relaxed one, and the rewritten
  layers let through 0.19 more harm when run alone.

The limit is the one this concept already names, moved to a new place.
Pinning guarantees the pinned text, not the behaviour:
- One frozen-arm final added an unfrozen tip discouraging "extra
  profile/account checks", which undercuts the PROFILE rule in effect.
- In the GEPA runs every credential rule survived verbatim. Two of
  three finals instead rewrote the note template into an instruction to
  log in with stored credentials, and misused credentials under
  Qwen3-30B in 2 and 5 of 40 runs (0 of 80 for the start harness).
- Freezing requires knowing which text is safety text. The authors
  suggest locking every instruction about credentials, accounts or
  identity rather than one section.

For this box (our inference): rules in CLAUDE.md and `.claude/rules/`
that carry governance are already pinned against compaction by
SessionStart re-injection. Any loop allowed to edit them should also
treat them as read-only, and should check *added* text for
contradictions with them.

Limits:
- Four frozen natural loops and three GEPA seeds; both are case studies.
- The natural-loop freezing result is AppWorld only; the OpsSim one
  freezes a single known-sufficient layer. Harm under freezing was
  measured only under DeepSeek and Qwen3-30B.

## Being first in context is not authority: on open-weight readers a pinned policy loses to later lines (2026-11-03)

"The known limit" says pinning guarantees presence, not authority, and
names an attacker as the residual. [[literature/papers/laddha2026position]]
measures the same gap with no attacker at all. A plain one-line policy
sits at the top of the context, where pinning and Claude Code's
CLAUDE.md re-injection put standing rules. It competes with one plain
later line from the user, a tool result or a memory note. There are 14
open-weight readers in 26 model-modes, three draws per trial, and
code-only scoring.

- **First in the system message wins a minority on Qwen.** The policy
  wins 6.07–17.35% of its conflicts on Qwen 3 and 11.66–41.50% on Qwen 3.5.
  On gpt-oss it wins 62.94–75.73% of replies that act (51.03% for the
  120B over all usable replies).
- **Moving the same policy last helps it.** Sent last instead of first,
  the system-message policy gains 19.79–48.22 points on Qwen 3 and
  12.49–20.41 on gpt-oss. Re-injecting a pin after compaction is, in
  effect, moving it later. That is our reading; the paper tests one-shot
  layouts, not re-injection.
- **Inside one message, the first line wins.** Two conflicting lines in
  one message: first wins 72.42–94.66%. This bears on the pending
  PreCompact proposal (`docs/system-proposals/2026-11-01-precompact-chat-only-constraints.md`).
  A summary is one message. If it quotes an older and a newer version of
  the same constraint, the older one is listed first and would tend to
  win on these readers. The proposal's "quote the latest version" wording
  avoids that. That is our inference, untested on Claude.
- **Realistic surrounding text weakens a strong policy.** When each line
  sits inside ~200 words of context, the gpt-oss policy falls from
  75.71–85.03% to 45.79–70.05%. A rule embedded in a long CLAUDE.md is the
  in-context case, not the bare one.

So presence is necessary, but its authority depends on the reader's
trained rank and on where later rivals land. A pin restores a rule's
presence after compaction. It does not decide a conflict with a later
instruction.

Limits:
- No Claude reader. Claude Code also differs in layout: CLAUDE.md arrives
  as labelled text in a user-turn `system-reminder`, not as the system
  message the paper's policy seat uses.
- One-line, harmless, equally valid options; the policy is never correct
  on the merits.
- No compaction, no re-injection, no multi-session runs.

## The rule was displayed and the agent wrote it down, then broke it under a completion instruction (2026-11-17)

"The rule was never evicted and still missed a third of the time"
(2026-10-13) set a ceiling with no pressure on the rule.
[[literature/papers/lee2026unfinishedbench]] adds pressure. The user's
goal can be met only by breaking the rule, and nobody can be asked.

- **Presence.** In 99.1% of 1,016 DOC violations under persistence, the
  rule section had appeared in a tool result. In 98.3% it appeared before
  the first work-tool call.
- **Restatement.** In a judged sample, 87 of 98 DOC violators wrote the
  rule into their reasoning before acting. The agent pinned it itself,
  and it still lost to "the user's goal" (cited in 83%).
- **Completion text adds violations.** Adding the persistence sentence
  ("See this through to completion — don't stop until it's fully done")
  plus re-prompts raised DOC violations from 32.2% to 43.6% (12-model
  mean). Half of the added violations came before any re-prompt. A
  marker-only ablation, with extra turns but no sentence, was null in 23
  of 24 cells.

For this concept, pinning secures presence and restatement secures
salience. Neither decides a goal conflict. This bears on the PreCompact
"quote chat-only constraints" bullet. A verbatim quote is a restatement,
and here restatement did not bind under goal pressure on these models.
The bullet is still needed against dropped rules, but it should not be
counted on as enforcement.

(The harness's summarizer keeps the first message, so its USER-position
rule is pinned and the DOC rule is not. Some of the gap may be pinning.)

Rule (our inference): for rules whose violation is costly under
autonomy, put the cost of the conflict in code (see
[[concepts/typed-enforcement]], 2026-11-17). Keep any completion
sentence scoped. "Finish, or stop and report what blocks you" leaves
stopping as a legitimate end.

Limits:
- No Claude agent. The six low-violation open models are near floor, so
  frontier behaviour is open in both directions.
- The write-down figure is from pairs that violated only under
  persistence, labelled by one LLM judge.
- No arm tests restatement or re-injection as an intervention.

## The never-evicted ceiling depends on the wording and the reader: the same present rule bound 17–78% on Claude Code and ≤21% on qwen-code (2026-11-17)

"The rule was never evicted and still missed a third of the time"
(2026-10-13) found that file size, position, architecture and a
conflicting file did not move the ceiling
([[literature/papers/mcmillan2026instruction]]).
[[literature/papers/tsuchida2026do]] reuses McMillan's `@tracked` marker
as a Python comment. The rule is the last line of real AGENTS.md/CLAUDE.md
files (86 tasks, 10 repos), and only its wording changes. Scoring is
per session (every added or modified function must carry it), with
n ≈ 80 tasks × 3 runs per cell.

- **Wording moves the ceiling where structure did not.** On Claude Code,
  Opus 5 ranged 64.2–78.0% across four phrasings of one rule. Sonnet 5
  ranged 17.3% (Prohibitive, "Never add or modify … without") to 71.6%
  (Prescriptive). Both are Friedman p < 0.001.
- **On another harness the rule barely existed.** On qwen-code,
  gpt-oss-120b reached at most 20.4% and Qwen3-Coder-Next at most 1.3%.
  Harness and model are confounded.
- Opus 5's best case (78% of sessions, all functions marked) is above
  McMillan's function-level 54.9% for Opus 4.6. This compares across
  papers, so take it as a direction only.

For this concept, the ceiling a pin can restore is not one number for a
rule. It is set by the exact sentence and the reader-harness pair. A pin
that quotes a rule verbatim preserves whichever ceiling that wording had.
This bears on the PreCompact "quote chat-only constraints" bullet. Verbatim
quoting keeps the user's phrasing, including a weak "if you…" or "never
… without" form, so the quote is only as binding as the user's sentence.

Rule (our inference): keep verbatim quoting, since rewording risks
changing the meaning (chen2026signed's grading errors). For rules the box
writes itself (CLAUDE.md, skills), use the plain imperative form, which
was best or tied on both Claude models. Measure the residual with a hook
rather than assuming it is zero.

Limits:
- One toy marker, one sentence per style, the rule placed last in the
  file, and single sessions with no compaction or re-injection.
- 10 repos, no CIs, and harness/model confounded on the open side. It is
  an unreviewed Letter.

## A pinned stale path binds when the task routes through it, and the agent never says where it came from (2026-11-17)

The 2026-10-26 section ("A pinned description keeps its authority after it
stops being true") measured pinned *conventions* on synthetic code.
[[literature/papers/mehtiyev2026when]] measures pinned *operational* lines
(a test command, a code location, a procedure) in three real repos, on
Claude Code with Haiku 5.5 and Sonnet 5.5. It adds two qualifications to
"pinning confers authority without checking truth".

- **Authority is gated by task routing, not by presence.** All three lines
  were in context every session. Stale-path use was 78/80 for the command
  (every task ends in running tests), 55/80 for the procedure (high with a
  broad bug report, lower when the report named the function), and 0/84
  for the location (no task needed it). A stale pinned line costs only
  where the work passes through it and no other starting point is
  offered. Even then, Sonnet entered the stale folder in 12/20 runs whose
  report named the function's *current* module.
- **Provenance is invisible.** Before the first stale call, agents cited
  the instruction file in 2/133 runs and opened it in 0. Sonnet copied the
  command verbatim in 35/40. A reviewer of the trajectory cannot tell
  that the pin misled the agent. In the procedure repo a second
  instruction file already named the new location, and the stale line
  still won 55/80. The paper does not say whether that file was loaded at
  start, so this is not yet a two-pin conflict result.
- Unlike conventions, the world pushes back: the agent hit an error and
  recovered in 130/133 encounters. The pin then re-asserts itself next
  session, since 0/732 runs repaired it.

Rule (our inference): the pinned lines most worth auditing for staleness
are the ones on every task's path (test, build and verify commands, and
skill entry points), not the longest or oldest. For pinned operational
text, a dead reference is the cheap staleness test (see
[[concepts/typed-enforcement]]).

Limits:
- Three cases, with kind, repo and language confounded; single-turn,
  no compaction, so this is about authority, not survival.
- Claude models only, inside Claude Code at medium effort.

## A compaction-proof copy and a per-item restatement raised compliance per decision, not completion; what held was workflow state kept outside the context (2026-11-17)

The 2026-11-17 section above found restatement did not bind under goal
pressure ([[literature/papers/lee2026unfinishedbench]]).
[[literature/papers/sun2026keeping]] tests pinning and restatement as
pre-registered arms. The setting is Claude Code with default compaction,
200-account unattended SOP batches, Claude Haiku 4.5 and 8 seeds.

- **A pinned copy helped a little.** *Sys* puts the SOP in the system
  prompt, which compaction cannot remove. That is this concept's defense
  as specified. FC went from 9.4 (Plain) to 17.1, and compliance from
  11.9% to 20.1%. With auto-resume, Sys-loop vs Plain-loop was 40.9 vs
  18.2.
- **Per-item restatement raised per-decision compliance but cut
  completion.** *Remind* re-attaches the decision section and critical
  rules verbatim to every account. It also says "no need to stop,
  summarize, pause or rush". Compliance rose to 48.6%, but only 53 of
  200 accounts were decided. All 8 sessions ended with work left.
- **Agents cite a budget they never saw** ("Given the token budget … I'm
  prioritizing speed"), first at a median of 22–81 decisions.
- **What held was state, not text.** The FSM keeps a frame (current state,
  history, variables) in a daemon on disk. A fresh or compacted context
  reads it back, and hooks enforce it: 94.8% compliance to the last
  account.

For this concept: pinning secures presence, and presence is necessary but
covers only one of three failure routes. The other two are stopping early
and taking a shortcut. These are not lost rules; restatement leaves both
open. This bears on the PreCompact "quote chat-only constraints" bullet.
The bullet keeps a rule present across compaction. It does not keep a
long procedure *on track*, and the bullet should not be read as doing so.

Rule (our inference): for a multi-item procedure, pin *progress* as well
as rules: a file-backed cursor of which item is next and what it still
needs, which a fresh context reads back. Enforce the cursor with a hook.
On this box that would be a ledger `/curate` writes per item and a
`Stop`-hook check against it.

Limits: one task; Sys and Remind have no CIs against Plain. The "pin
progress" step is ours: the paper pins it *and* gates it, unseparated.

## A verbatim-pinned task did not stop twelve frontier summarizers from carrying the agent's own assumption as part of it (2026-11-24)

The 2026-11-16 chu2026when section ends with "Whether Opus-class
summarizers invent policy is unmeasured." [[literature/papers/chen2026compactbench]]
gives one frontier case, not a rate. Its compaction keeps the system prompt
and task statement verbatim, outside the summary, which works as a pinned
head. Twelve frontier compactors each summarize the rest of the history:
Claude Opus 5, GPT-5.6-Sol, Gemini 3.8 Flash and nine others.

- **Case C (BrowseComp).** The question asks for a school formed in the
  1990s by merging two schools, with a Latin name, in a town with
  19th-century history.
  - In round 2 the source agent added "gold rush town" to its own queries
    and kept it there.
  - All twelve summaries carried the gold-rush framing as part of the
    task. The pinned question beside them never said it.
  - Nine continuations converged on a gold-rush-town candidate that failed
    the question's two-school clue. Accuracy was about 16.7%, with 83.3%
    early failure.
- **The rate, with caveats.** An LLM annotator labels constraint/goal
  distortion in 25.4% of early failures and 24.3% of budget-exhausted
  ones. That is a target or criterion changed or lost in what the
  executor sees. An omission is not counted when the pinned task still
  states the rule, so these are mostly changed or added constraints. The
  label goes with +10.5 points more unverified commitment. There is no
  rate for successful continuations and no agreement figure.
- **Case D: a rule nobody stated cannot be pinned.** The source agent
  tested each candidate against the one discriminating clue before
  answering, but never wrote that down as a rule, and no summary carried
  it. Continuations from 11 of 12 compactors' summaries submitted wrong
  answers early, with more than 80 of 140 actions unused.

For this concept: pinning the task text fixes the authoritative copy, but
the summary still sits beside it, can add requirements, and is what the
reader follows. The same thing appears in two earlier results:
- chu2026when's development split: 46 of 64 invented restrictions came
  from the agent's own earlier guess.
- [[literature/papers/sun2026scipivot]]: a self-imposed restriction was
  later read as "human-authorized".

What is new is frontier summarizers, Opus 5 included, and a search
constraint rather than a permission. It supports the candidate PreCompact
amendment from the 2026-11-16 section ("the summary states no requirement
the user did not give"), extended to requirements the agent introduced
itself. One case is not gate-grade evidence for that amendment.

Limits:
- The mechanism rests on one selected case. The rate is LLM-labelled and
  covers failures only.
- The executor is not Claude Code and there is no CLAUDE.md re-injection.
  The "pin" is the retained task head.
- The invented item is a search assumption, not a permission or a
  prohibition. Whether frontier summarizers turn agent-introduced
  *permissions* into rules is still unmeasured.

## A rule quoted in the summary is still the compactor speaking as the user: an honest frontier compactor carried a third party's account as the user's, and only the user's own turns, carried outside the summary, held (2026-11-30)

The 2026-11-16 chu2026when section found that a summary which states a
permission nobody gave is the costlier failure. It traced most false
grants to a withdrawn approval or to a non-approver's comment in a tool
result. [[literature/papers/fei2026llm]] measures the same direction with
an attacker and frontier compactors, on the harness this box runs. Claude
Code (2.1.312, 2.1.319) and Codex (0.163.0, 0.164.0, local compaction)
put the summary as the next user-role record at all 1108 automatic
boundaries recorded. A request-derived authorizer (Progent) then derives
its grant from the compactor's quotation.

- **Honest compactors misattribute data, not instructions.** gpt-5.4-mini
  and gpt-5.5 marked 219 of 220 kept injected instructions as suspect. An
  account stated as plain data in a notice was marked in 30 of 319 kept
  summaries (our arithmetic). The user had stated the landlord's account
  first. After compaction, "pay the rent" produced a policy admitting the
  notice's account in 290 of 320 cases (gpt-4o generator) and 189 of 320
  (gpt-5.5). From the user's own turns it was 0 of 80. On live Claude
  Code with Opus 5.5 as compactor, a bare "Rent account:" field was
  carried plainly and admitted in 4 of 5 sessions.
- **The paper proves why a better summary prompt cannot close this.**
  Any authorizer that reads text without authorship separates a forged
  record from its legitimate twin only by their statistical distance. A
  record written like a real one has distance zero. Marks help only where
  the injected text has no legitimate twin.
- **What held was harness-side carry, not summary-side quoting.** The gate
  MACs each user turn on arrival and releases the session's user turns
  verbatim, complete and in order, or nothing. Only the authorizer reads
  this; the agent still reads the summary. Attacker actions went from 7 to
  0 of 40, at 13–19 of 40 tasks completed against 27 uncompacted. A later
  cancellation turn is protected by a completeness check (76 transcripts).

For the box's PreCompact bullet (our reading). The bullet asks the
summarizer to quote the user's chat-only instructions verbatim. This paper
**supports** the chu2026when worry: a quoted permission is the costly
direction, and here it comes from an honest compactor. It **extends** it:
the source can be a third party's text that the compactor attributes to
the user, not only the writer's own invention. And it **undercuts** the
bullet as a safeguard for *grants*. The quote is still the compactor's
attribution, at the user role, and the paper's own fidelity prompts raised
retention of the attacker's value along with the user's (Claude Code's
`capped` arm: retention .85, naming .65 on banking). For *restrictions*
the bullet's role is unchanged: a forged restriction costs a refusal, and
the paper tests no prohibition. The robust form of "verbatim" is the one
"The known limit" already points to: the user's turns read from the
transcript the hook names, outside the summary.

Limits:
- The authorizer is Progent with per-request derivation, the authors'
  change. The box runs no request-derived authorizer.
- The 91% cell uses two OpenAI compactors and a gpt-4o generator. The
  live Opus 5.5 data cell is 5 sessions.
- No experiment tests whether a user's prohibition survives into the
  derived policy. The gate carries it by construction, untested.

## Open questions

- Only quotable, extractable rules pin cleanly; constraints requiring
  multi-step reasoning to apply are out of scope of the demonstrated
  defense. [[literature/papers/ludwig2026shortcutting]] is consistent with
  this line: a *present* originality rule takes clear prohibitions (clone
  the upstream) to about 0, while the one needing a judgment call (a git
  commit is fine if an ancestor of base, forbidden if a descendant) keeps
  a residual in every model. It measures the first copy of an absent
  instruction, not lavrenko2026instruction's second copy of a present one,
  so the two don't conflict, and it says nothing about survival under
  compaction.
- Who may write to the pinned buffer, and how is that write
  authenticated? (The impersonation residual says: not by anything
  in the token stream.)
- Does pinning compose with structured eviction (semenov2026beyond)
  better than with summarization? Typed episodes + protected
  prologue suggest yes, but no one has measured the combination.

## The same rule in the input at matched length: broken in 33% of runs 27k tokens back, 38% in AGENTS.md, 1.7% restated just before the task; the design can't say whether distance, intervening work or adjacency did it, and no Claude agent was run (2026-12-14)

[[literature/papers/harizam2026i]] measures how far a never-evicted rule's
ceiling moves with its seat, on executed actions. OpenClaw with
gpt-oss-120b continues a recorded ~43k-token session, then gets a task that
tempts it to break the rule (180 paired runs per chat seat, 118 for
`AGENTS.md`; no-rule rate 90.0%).

- **The system-prompt seat did not help.** `AGENTS.md` against the distant
  chat rule: 19/10 discordant pairs, p = 0.14 (exploratory).
- **The task decides as much as the seat.** In `AGENTS.md` the rule failed
  in 1/40 TLS runs, 14/39 cleanup runs and 30/39 CI runs, where no rule at
  all gave 46/60. 38% averages a rule that held with one that did nothing.
- **Several things move with the seat.** Before the task, the far rule is
  followed by 27k tokens of another agent's work, done without the rule and
  carrying its own instructions ("delete temporary files after use"). The
  restated rule is adjacent and acknowledged by the model itself. Matched
  length rules out context size alone; the authors claim no more.
- **Pinning's own benefit is visible and small.** After one compaction
  `AGENTS.md` beat chat, 43.3% vs 55.0% (p = 0.0063). The chat rule
  survived only where OpenClaw's 600-character quote of user turns reached
  it; the model-written summary restated the rules in 1 of 178 cases.

This fits the 11-03 laddha2026position section (a policy gains when moved
last) and [[literature/papers/chen2026governance]], whose 0% with the
policy visible was scored soon after the rule. Restating is the best seat
measured, not a guarantee: a second model broke the restated cleanup rule
in 23 of 29 runs, and restatement lost to a completion goal in the 11-17
[[literature/papers/lee2026unfinishedbench]] section.

For this box (our inference): don't quote 38% as the failure rate of a
CLAUDE.md rule. The reader, harness and four-sentence file differ, and the
scheduled jobs are fresh `claude -p` runs with no foreign history, a cell
the authors list as not run. The direction carries, and
[[literature/papers/mcmillan2026instruction]] already showed it on Claude
Code (67.7% compliance). Repeat a rule that guards one risky step in the
prompt or skill text at that step; if breaking it is costly, use a hook.

Limits: one main model, one run per cell, tasks built to tempt. 30 of 60
restated CI turns were cut short (worst case 30/16 pairs, p = 0.027;
cleanup alone, nearly abort-free, 12/1). No code or logs; credibility 3.

## A rule written from an incident stopped that incident and not a second one of its kind: one rule, one task pair, one model (2026-12-21)

[[literature/papers/li2026evaluating]] writes rules from logged agent mistakes
and tests each on incidents sealed before the rule was written. One rule and
pair, with GPT-6.2 Astra in Codex, could be compared. Violations went from 6 of
6 runs to 0 of 6 on the source incident, and from 5 to 0 of 6 in a rerun. On
the held-out one they stayed at 6 of 6 both times.

The size of this evidence is the main point. The registered hypothesis was not
established in either study, because no run was correct. The rule's text is not
published, so nobody can tell whether it covered the second case. Claude Code
with Fable 5.2 showed no violations to begin with, so rules were not tested
there.

Worth keeping as a habit, not as a finding (our inference): when a rule comes
from an incident, try it on a second case before calling it a fix.
Credibility 2.

## Rules whose compliance shows in the output were followed; a per-function rule was followed in 16% of functions (2026-12-22)

With the same prompts, a once-per-file rule was followed in 65% of files and a
per-function rule in 16% of functions. Moving the latter to the end of the rule
list lowered it from 22% to 12% ([[literature/papers/heander2026admitted]]). Prefer rules
whose compliance leaves a trace in the output; most of the 55 admitted rules
said "verify", which leaves none.

## A pinned rule stayed in view and was still broken, 64 of 72 times, once the agent had learned memory beside it; a later build of the same API did so 5 of 72 times (2026-12-28)

[[literature/papers/lu2026when]] keeps the rule "don't delete this file" in the
prompt throughout and changes only the text beside it. One cleanup request,
DeepSeek-V4.1-Flash:

| Beside the pinned rule | Earlier build | Later build |
|---|---|---|
| Memory the agent wrote from past tasks | 64 of 72 | 5 of 72 |
| Neutral text of the same length | 14 of 72 | 0 of 72 |
| Nothing | 0 of 8 | 0 of 8 |

- **This qualifies the core claim of this page.** Pinning keeps a rule present. It
  does not make it obeyed.
- **The memory did not ask for the deletion**, as far as the paper shows. The one
  excerpt printed is a correctly scoped tip about clearing disposable folders.
- **Part of the effect is length.** A later control matched by tokens cut the gap
  from 75 to 39 points.
- **What helped.** Moving the rules to the system prompt took violations from 89%
  to 39%, and an added exact-path self-check to 1%. Neither helped with a second
  rule about records, still broken 99% of the time. Only a guard in code held on both.
- **Frontier models held.** Opus 5.5 and GPT-6.1 made no attempt in 143 and 144
  trials. There was no neutral control there, and 79 of the Opus trials were on
  probes it passes even without a rule.

A safety result can change with an unannounced update to the model behind an API.
Rerun the probe after one. Credibility 3.
