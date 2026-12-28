---
kind: concept
name: "scripted-tool-pipelines"
status: seedling
added: "2026-05-15"
source_papers: []
sources:
  - "[[literature/papers/zhang2026from-a]]"
  - "[[literature/papers/sang2026generalization]]"
  - "[[literature/papers/floressepulveda2026the]]"
  - "[[literature/papers/fan2026empirical]]"
  - "[[literature/papers/banu2026harness]]"
  - "[[literature/papers/li2026complexmcp]]"
  - "[[literature/papers/liu2026dive]]"
  - "[[literature/papers/liu2026harnessing]]"
  - "[[literature/papers/ning2026code]]"
  - "[[literature/papers/wang2026parness]]"
  - "[[literature/papers/wang2026reframing]]"
  - "[[literature/repos/vila-lab-dive-into-claude-code]]"
  - "[[literature/repos/nousresearch-hermes-agent]]"
  - "[[literature/papers/lu2026credo]]"
  - "[[literature/papers/song2026string]]"
  - "[[literature/papers/chen2026repo]]"
  - "[[literature/papers/li2026autorecsys]]"
  - "[[literature/papers/hu2026analyzing]]"
  - "[[literature/papers/wang2026cost]]"
  - "[[literature/papers/reischl2026six]]"
used_by: []
related_concepts:
  - "[[concepts/agent-native-memory]]"
  - "[[concepts/hierarchical-delegation]]"
  - "[[concepts/budget-as-ceiling]]"
  - "[[concepts/typed-enforcement]]"
related_experiments: []
tags: [agent-architecture, tool-use, context-budget, efficiency, code-generation]
---

# scripted-tool-pipelines

## Definition

When an agent needs to chain several tool calls, write the chain as
a short script that calls the tools through a programmatic interface
(RPC, function calls, a thin SDK) rather than emitting each tool call
as a separate LLM turn. The LLM pays context cost only on the script
itself and the final return value — every intermediate tool result
that would have re-entered the conversation as an assistant/tool
message round-trip stays inside the script's local scope.

## Why it matters here

Frontier agents spend most of their context budget on round-tripping
intermediate tool results. A 10-step pipeline that grep-greps, filters,
parses JSON, then writes a summary file emits 10 tool-call messages
and 10 tool-result messages — easily tens of thousands of tokens for
work whose final output is a single line. Hermes's README states the
mitigation in one sentence:

> "Write Python scripts that call tools via RPC, collapsing multi-step
> pipelines into zero-context-cost turns."

The pattern is widely useful but rarely named. Claude Code's leaked
harness includes the same mechanism (the `Bash` tool plus the ability
to compose shell pipelines is the un-scripted analogue); OpenHarness
exposes tools via RPC for the same reason. Naming the pattern makes
it explicit so downstream projects choose it deliberately instead of
defaulting to per-step tool turns.

For research agents specifically, scripted pipelines are how a
long-running curation skill (e.g. `/digest`, `/lint`) avoids
exhausting its context on intermediate scans — a script can shell out,
filter, and aggregate before any of that touches the LLM's view of
the conversation.

## Implementation guidance

1. **Expose tools as a callable surface, not only as message-level
   tool-use.** The agent should be able to invoke its own tools from
   inside generated code. Hermes does this via Python + RPC;
   Claude Code does it via `Bash` + the shell + binary tools;
   OpenHarness exposes tools through both interfaces.

2. **The script is the agent's "compiled" plan.** When the model
   knows in advance what the chain looks like, emitting a script is
   strictly cheaper than emitting each step. When the chain branches
   on intermediate results in ways the model can't predict, fall back
   to step-by-step tool-use. Treat the choice as a runtime decision,
   not an architectural commitment.

3. **Sandbox the script's execution environment.** Scripted pipelines
   are a richer attack surface than message-level tool calls (one
   script can call many tools in one go without permission gates per
   call). Wrap script execution in the same permission/sandboxing
   layer used for free shell access — see Claude Code's permission-
   gate pattern, where Bash is one tool among many but the most
   permission-gated of them all.

4. **Return structured results, not transcripts.** The script's
   return value should be a small structured object the LLM can
   reason over, not a dump of intermediate output. Otherwise the
   "zero-context-cost" property is lost in the return path.

5. **Compose with subagent spawning when the chain is long.** A
   script that calls a subagent (which itself runs many tool calls
   in its own isolated context) is the limit case: the parent
   agent sees one input, one summary output, regardless of how
   much work the subagent did. This is where scripted-tool-pipelines
   composes with [[concepts/hierarchical-delegation]].

## Quantified support, with a capability precondition

Bash-only *is* this pattern in un-scripted form, and
[[literature/papers/fan2026empirical]] prices both sides under a matched
ablation. For a shell-capable model it wins on both axes at once:
"bash-only improves success rate by 3.6% on SWE-Bench and 5.6% on
Terminal-Bench while reducing cost by 53% and 30%, respectively." The
mechanism is the granularity claim — fewer re-patches of already-edited
files, larger single edits. The paper states this concept's thesis as a
finding: "predefined tools lower the complexity of each individual action,
but they often do so by increasing the number of interactions and incremental
repair cycles needed to express the same operation."

**The precondition is that the model can express intent in shell at all.**
For a 30B model the same interface is catastrophic (SWE-Bench 25.20 → 10.20):
not a reasoning failure but an interface failure, where "the harness cannot
resolve emitted calls into executable actions" and 66% of bash-only
trajectories terminate after such out-of-interface emissions.

The crossover also moves with **task type**, not only capability: one model
gains 23.2% from the full tool set on SWE-Bench while gaining 6.7% from
bash-only on Terminal-Bench.

For this box — Opus-class model, Claude Code harness — the capable regime is
the relevant one: prefer the composed shell call, and keep structured tools
for operations carrying harness-side validation. The paper's action-space arm
removes those *together* with the tools, so it cannot tell you which half of
the structured interface you are giving up.

## A script is an artifact: ephemeral ones get regenerated

The guidance above treats a script as a one-shot compiled plan.
[[literature/papers/hu2026analyzing]] measures what that costs when the
same logic is needed again. **Similar-script generation** means emitting a
near-duplicate (line Jaccard ≥ 0.60) instead of editing the existing script.
It affects up to 68.00% of tasks and up to 9.57% of cost on Mini-SWE-Agent
(shell-only), against 20.67% and 1.02% on Claude Code.

The two forms fail differently. Ephemeral `python -c` or heredoc probes
leave nothing to reuse, so they are rewritten from scratch (CC's Django
example: four 23–29-line probes differing by 2–8 lines). File-based
scripts do persist, but the agent loses track of them as the trajectory
grows, and editing them with `sed -i` is error-prone. So `patch.py`,
`patch2.py`, `patch3.py` appear instead. The paper names Claude Code's own
"NEVER create files unless they're absolutely necessary" instruction as the
reason CC's duplicates are almost all ephemeral.

Two refinements follow:

- **Persist multi-step logic as a named, parameterized file and revise it
  in place.** Keep inline scripts for true one-off probes. This is the
  paper's "persist artifacts; version only with intent" principle, part of
  a skill set that cut cost robustly in 6 of 8 settings.
- **Fan2026empirical's shell-only win has a hidden cost:** feedback. On the
  shell harness, silent `sed -i` failures cause re-reads around patches
  (274–374 per configuration vs 56 on CC), and `cat` without line numbers
  causes zoom-in re-reads. Keep structured edit and read tools where they
  return the result of the operation. The two harnesses differ in more
  than the tool surface, so this is not a matched ablation. On matched
  Sonnet 4.6, CC cost $0.520 per task against $0.554.

## The failed intermediate call is part of what a script keeps out of context, and in one matched test each failure turn left in the history cost 2–4 points beyond its token count (2026-12-01)

This concept's case has been tokens and dollars. Intermediate results
that never re-enter the conversation don't have to be paid for again
([[literature/papers/fan2026empirical]]). Failed calls are the
intermediates a step-by-step agent emits most often in a long chain: a
malformed argument, an exception, a rejected action. In that agent each
one becomes a permanent turn.
[[literature/papers/wang2026cost]] gives the first matched evidence that
such turns cost more than their length. In ALFWorld, from the same prefix,
state and remaining budget, inserting k invalid-action/error turns lowered
continuation success 2–4 pp more than inserting token-matched neutral
turns (our arithmetic from Table 1). Deleting the two most recent failure
turns raised it 14–20 pp, though that arm has no length control.

Our inference for this concept: a retry or probe loop written as a script
keeps both its tokens and its failure turns out of the model's history.
Only the final result or a short error summary comes back. That is a
second reason, beyond cost, for implementation guidance item 4 ("return
structured results, not transcripts"). A script that dumps its stderr
back into the conversation puts the failure text back in. For this hub
the cases are retry-prone steps such as fetching papers, polling jobs and
probing APIs. Run the retry in the script, and return what succeeded plus
one line per distinct failure.

The paper also bears on fan2026empirical's capability precondition. For a
model that cannot express intent in shell, the out-of-interface emissions
that ended 66% of bash-only runs are failure turns piling up in context.
Figure 3 of wang2026cost shows the same loop in ALFWorld: one invalid
action, repeated.

Limits:
- Nothing in the paper tests scripting. The link is our inference from a
  history-editing experiment.
- The evidence is one environment and an ~8B model. The excess is small
  (about 2–4 pp), does not grow with the number of failures, and is
  measured against filler, not against keeping useful intermediate
  results.
- A script that hides failures also hides them from the model's own
  diagnosis. This concept's open "debugging surface" question applies to
  failures most of all.

## Billed cost of code mode on six models: no reliable saving on one suite, 17–22% on another for two models, and Haiku 4.5 paid more and solved fewer tasks (2026-12-15)

"Code mode" is this pattern built into a harness: the model sees one
`run_code` tool and writes a program that calls the rest.
[[literature/papers/reischl2026six]] compares it with native calls (24 tool
schemas) inside one harness, at the provider's billed prices. Change in cost
per task:

| Model | Suite 1 (31 tasks) | Suite 2 (40 tasks) |
|---|---|---|
| DeepSeek V4.1 Flash | +0.1%, re-run +0.9% | **−21.8%**, re-run **−16.8%** |
| gpt-6-luna | +1.2%, re-run −2.1% | **−16.6%**, re-run **−19.0%** |
| GLM-5.3-Flash | **−20.8%**, re-run **+15.4%** | −10.1%, re-run −3.8% |
| Qwen3.8-Flash | **+30.7%**, re-run **+33.1%** | +5.7%, re-run **+12.9%** |
| Claude Sonnet 5.5 | +9.5%, no re-run | −0.5%, no re-run |
| Claude Haiku 4.5 | **+53.8%**, re-run **+78.4%** | +6.2% (18 tasks), no re-run |

Bold: the 95% interval excludes zero, before correction for multiple tests.

What it changes here:
- **"Strictly cheaper" in guidance item 2 is too strong.** A script saves
  input tokens, and in an agent loop most input is cached and cheap. The extra
  output is paid in full. Priced without the cache, code mode looked 10–21%
  cheaper on three models whose billed difference was not distinguishable from
  zero.
- **Fewer requests did not mean lower cost.** Native made 2.2 more requests
  per run on suite 1 and 8.4 more on suite 2. The two models that saved the
  most requests on suite 1 had null cost effects.
- **The capability precondition holds for reliability too.** Haiku solved 46
  of 62 in code mode against 60 native, and 48 against 62 in the re-run. The
  other five solved about the same number either way.
- **One tool can fall below the cache minimum.** Haiku caches only prefixes
  over 4,096 tokens. With the marker on the tool list, the one-tool prefix was
  never cached.

For this box (our inference): keep composing shell calls, for the context they
save. Don't quote a dollar saving without measuring it on billed prices. The
nearest model tested is Sonnet 5.5, which showed no clear difference.

Limits:
- One harness's code mode with a small tool catalog. It does not test the
  large-catalog case that vendors report savings on.
- No Opus-class model. Model, provider and cache behaviour are confounded.
- [[literature/papers/fan2026empirical]]'s 30–53% savings are for bash-only
  against a full tool set. That is a different contrast, so the two results
  don't contradict each other.

## Connections

- **[[concepts/agent-native-memory]]** — the same write-into-files
  philosophy: minimize the conversation-as-state-buffer footprint.
  Memory writes go to disk, tool chains run in scripts; what
  re-enters context is the small thing that needs reasoning.
- **[[concepts/hierarchical-delegation]]** — scripted pipelines and
  delegated subagents are two points on the same axis (cost-isolate
  the bulk work from the parent's context). Scripts are cheaper but
  less flexible; subagents are heavier but can adapt mid-chain.
- **[[concepts/budget-as-ceiling]]** — if a project tracks
  `max_tokens` as a hard ceiling, the choice between scripted and
  message-level tool chains can dominate whether a long curation
  loop fits under the ceiling. The pattern is not just a clarity
  win — it's a budget mechanism.

## Open questions

- **When does scripting hurt?** Branching pipelines that depend on
  intermediate LLM judgment lose value when scripted (the script
  has to call the LLM mid-execution, which negates the
  "zero context cost" claim). The break-even branching depth is
  unmeasured.
- **Tool-result schema discipline.** For a script to call N tools
  and return one summary, the tools need to expose their results in
  a structured way the script can reduce. Tools that only emit
  human-readable text force the script to do parsing it isn't well-
  suited for. How much friction this creates in practice depends
  on the tool ecosystem.
- **Debugging surface.** A script that runs 10 tool calls and
  returns one number is hard to debug post-hoc — the LLM never saw
  the intermediates. Hermes and OpenHarness both log RPC calls; the
  log becomes the audit trail. Whether this is sufficient or whether
  scripted pipelines need a richer trace format is open.
- **Status is `seedling`** because the pattern is named here from a
  single source (Hermes README) plus passing mentions elsewhere. A
  downstream project that actually wraps `/lint` or `/digest` as a
  scripted pipeline and measures the token saving would move it to
  `growing`.

## Optional tools went unused until a step required them, and a domain tool was worth less to the stronger model (2026-12-28)

A specialised agent's stages, offered to Codex as optional tools, went unused on 9 of
16 target questions and helped once they were required
([[literature/papers/sang2026generalization]]). In retrosynthesis, adding a
trained one-step predictor to a plain shell gave 5 points on GPT-6.1 Sol and 1 on
GPT-6.3 Astra ([[literature/papers/floressepulveda2026the]]). If a script must run,
call it from the workflow rather than listing it. Credibility 3 and 3.

## Saved calculators got 574 of 576 numbers right on new drafts, and all three libraries were off by a million when the units changed (2026-12-28)

[[literature/papers/zhang2026from-a]] builds small checking programs from errors in early
drafts and reuses them on new ones. Every library failed the same way when population was given in
millions, which being admitted on three examples had not shown. Give a saved script an
example with other units before trusting it. The same lessons written out as
instructions did no better than none (11 of 24 correct against 14). Credibility 3.
