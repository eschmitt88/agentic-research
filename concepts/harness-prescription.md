---
kind: concept
name: "harness-prescription"
status: seedling
added: "2026-12-15"
source_papers:
  - zeng2026freehand
  - pan2026harnesstax
  - bulut2026model
  - fan2026empirical
  - liu2026what
  - wang2026act
  - brilliantov2026how
  - luyten2026what
  - shi2026decentralized
  - hu2026beyond
  - li2026finding
  - arjmandi2026harness
  - tan2026can
  - sghaier2026dont
  - wang2026mingbird
  - xu2026selfinduced
sources:
  - "[[literature/papers/gloaguen2026evaluating]]"
  - "[[literature/papers/ali2026the]]"
  - "[[literature/papers/wen2026recursive]]"
  - "[[literature/papers/sang2026generalization]]"
  - "[[literature/papers/floressepulveda2026the]]"
  - "[[literature/papers/zhang2026rsibench]]"
  - "[[literature/papers/jia2026when]]"
  - "[[literature/papers/luyten2026what]]"
  - "[[literature/papers/shi2026decentralized]]"
  - "[[literature/papers/hu2026beyond]]"
  - "[[literature/papers/li2026finding]]"
  - "[[literature/papers/arjmandi2026harness]]"
  - "[[literature/papers/tan2026can]]"
  - "[[literature/papers/sghaier2026dont]]"
  - "[[literature/papers/wang2026mingbird]]"
  - "[[literature/papers/xu2026selfinduced]]"
  - "[[literature/papers/zeng2026freehand]]"
  - "[[literature/papers/pan2026harnesstax]]"
  - "[[literature/papers/bulut2026model]]"
  - "[[literature/papers/fan2026empirical]]"
  - "[[literature/papers/liu2026what]]"
  - "[[literature/papers/wang2026act]]"
  - "[[literature/papers/brilliantov2026how]]"
related_concepts:
  - "[[concepts/intent-level-briefing]]"
  - "[[concepts/context-eviction-policy]]"
  - "[[concepts/context-proprioception]]"
  - "[[concepts/budget-as-ceiling]]"
  - "[[concepts/hierarchical-delegation]]"
  - "[[concepts/scripted-tool-pipelines]]"
  - "[[concepts/hybrid-model-backends]]"
  - "[[concepts/enforcement-boundary-placement]]"
related_experiments: []
used_by: []
tags: [harness-design, harness-vs-model, model-strength, minimal-harness, harness-cost, execution-limits, context-management, autonomy]
---

# harness-prescription

## Definition

How much a harness decides before the model has seen the task, across three
decisions: **strategy** (prescribed workflows, rules, reminders),
**execution** (which tools, how long a command may run) and **memory** (when
history is compacted). The working claim is that the right amount falls as
the model gets stronger. The evidence for it is below. It is early, and one
study points the other way on repository builds (2026-12-21 section).
Permissions, sandboxing and total budgets are a different kind: limits on what
the agent may do. No study here varies them or hands them to the model.

## Why it matters here

The hub had the pieces in separate places: briefs
([[concepts/intent-level-briefing]]), compaction
([[concepts/context-eviction-policy]]), tools against scripts
([[concepts/scripted-tool-pipelines]]). None asked the joint question of what
a strong unattended agent should be left to decide. This page holds that
question and the model-strength evidence. The component detail stays on those
pages.

## The December 2026 cluster: three studies, one conclusion they share (2026-12-15)

The three are Freehand ([[literature/papers/zeng2026freehand]]), HarnessTax
([[literature/papers/pan2026harnesstax]]) and Model or Scaffold?
([[literature/papers/bulut2026model]]).

| | Freehand | HarnessTax | Model or Scaffold? |
|---|---|---|---|
| Design | Own minimal harness against seven others | Claude Code, Codex, Pi as shipped, plus one-component changes | Reanalysis of two public leaderboards |
| Scale | 11 frontier settings, 2–5 rounds; 3 lower-tier models on one benchmark | 8 models, 4 benchmarks, 7,092 runs | 166 and 143 runs |
| Success | +5.1 points [3.3, 7.0] over first-party | No gap survives correction | Model 81–91%, scaffold 5–14%, pair 4–5% |
| Cost | −45% | Median 1.33×, up to 5.1×, at similar success | Not measured |
| Model strength | **Order reverses** | Not tested | Not tested |
| Credibility | 3, evaluates its own harness | 4 | 3, observational |

**Where they agree.**
- The model sets most of what gets solved. Swapping one production harness
  for another rarely changes success by an amount these studies can detect.
- The harness sets much of the bill. More scaffolding usually costs more, and
  has not been shown to solve more for frontier models. The exception matters
  here: with Opus 5.5 on long tasks, Claude Code and Pi cost the same in
  HarnessTax.
- A vendor's own harness is not reliably the best one for its model. Both
  papers that ran Pi against first-party harnesses find it level on success.
- On long scientific tasks the simple harness is no bargain. With Opus 5.5 on
  TB-Science, Claude Code scored above Pi in both (54.3 vs 47.1 and 64.3 vs
  54.3), and level with Freehand (54.3 vs 55.2).

**Where they differ.**
- *Does going below Pi help?* Freehand says yes, by 3.9 points over Pi. Nobody
  else has tested it. HarnessTax could not see a gap that size in one
  comparison, so the two are compatible, and the extra gain rests on its
  authors' own runs.
- *Do weaker models need the vendor's harness?* Freehand finds they do, by
  5–7 points. HarnessTax finds no such edge over Pi for Haiku 4.5 or Sonnet
  4.6. The models, benchmarks and minimal harness all differ, so this is open.
- *How large is the harness share?* Bulut's 5–14% comes from models many
  generations apart. Freehand's swing of 11 points between adjacent tiers
  shows a harness effect that a pooled share averages away.

## The tier reversal

In Freehand the first-party harness wins on every lower-tier model and loses
on every frontier one (Terminal-Bench 4):

| Family | Lower tier | Frontier | Swing |
|---|---|---|---|
| Claude, in Claude Code | Sonnet 5.5: Freehand −6.7 | Opus 5.5: +7.0 | +13.7 [4.1, 23.5] |
| GPT-6, in Codex | Sol: −5.7 | Astra: +2.5 | +8.3 [−1.6, 18.1] |

Two older notes found the same shape with other harnesses:
- [[literature/papers/fan2026empirical]] changes one component at a time.
  Planning gave the 30B model +11.6 points and the two strongest −2.0 and
  −0.4. Predefined tools gave the 30B +15.0; the 550B did 3.6 better with
  bash alone, at 53% less cost.
- [[literature/papers/wang2026act]], on research-intern tasks: the strongest
  model scored best in the smallest harness (68.3% against 62.2% in Claude
  Code), while a weaker one moved only 2 points between harnesses.

A fourth source, on ML engineering, is in the next section. So the direction
has four sources, and only Freehand tests it with current models inside one
family. "Lower tier" is relative. Sonnet 5.5 sits on the
wrong side of the line today, and a later model at that price may not.

## On ML engineering: one plain session led four research harnesses on strong models and lost to one on the weakest (2026-12-17)

[[literature/papers/brilliantov2026how]] asks the question on this hub's
own setting: 30 MLE-bench tasks, one GPU, 24 hours, same model in every
harness. "Malena" is one long coding-agent session with a submission
registry, a tool that reports time left and hardware use, and job tools.

| Model | Malena against AiScientist, Arbor, MLEvolve, ScienceFlow |
|---|---|
| Kimi K3, GLM 5.2 | Ahead of all on percentile (+4 to +22). Medals level with Arbor on Kimi, +15 to +38 points on GLM |
| DeepSeek V4 Flash | Level with Arbor and AiScientist, ahead of the other two |
| Gemma 4 31B | **Behind MLEvolve by 10.5 percentile points [6.4, 14.7]**, level with AiScientist |

- **Same shape as the tier reversal, weaker test.** The models come from
  different families, and Gemma also has a 256K window against GLM's 1M. A
  long session may fail there because the window is small, not because the
  model is weak.
- **What was added on top did not help** (GLM only): search policies,
  subagents, three parallel workers, eight strategy skills. Reminders about
  time or idle hardware made it worse
  ([[concepts/context-proprioception]]).
- **Cost runs the other way from the three studies above.** The plain session
  cost 6.2× AiScientist's tokens ($12.12 vs $1.95, modelled), because it
  re-reads one growing history. The GPU day costs more than either.
- **It is not a bare model.** The harness still owns the memory watchdog, the
  command whitelist, the registry and the re-prompt when a turn ends early.

Limits: the authors' own harness, no code named, no Claude, GPT or Gemini
model, 3–4 seeds, and MLEvolve possibly handicapped by maximum reasoning
effort on GLM and Kimi. Credibility 3.

## Seven more sources: the trend with model strength is real in places and reversed on repository builds; a real pairing effect, few proven reversals (2026-12-21)

**Against the working claim.** In [[literature/papers/hu2026beyond]], on
from-scratch repository builds, the fuller harness helped the two strongest
open models (52.3 vs 47.8 and 48.2 vs 41.7) and most weaker ones not at all.
On issue repair the lead shrank with strength, as the claim expects. So the
kind of task matters as well as the model. Single runs, no Claude or GPT.

**For it.**
- [[literature/papers/luyten2026what]]: the gain from separate agent contexts
  falls from +15.8 points on Qwen3-235B to about zero on Sonnet 5 and Gemini
  3.8 Flash. But the winning single agent had a host loop telling it to keep
  searching. One context is not the same as a thin harness.
- [[literature/papers/wang2026mingbird]]: its harness leads rivals by 0.55 at
  2B and 0.05–0.13 from 4B up. Size and model family are confounded.

**Does the best harness depend on the model?**
- *Yes, somewhere.* In [[literature/papers/li2026finding]] (66
  configurations) moving from OpenHands to PI cost Claude Opus 5 27 points and
  gained GPT-6 Astra 11 on Terminal-Bench 4. That contrast survives
  correction. It is one of 3 in 180 that do (our reanalysis of the released
  data).
- *The headline reversals are not established.* There is one run per cell. In
  39 of 180 comparisons the order flips, and in none are both sides
  detectable (same reanalysis).
- *Claude is not at its best in the lean harness there.* Claude Code beat PI by
  10.7 points on TUA-Bench and 19.0 on Terminal-Bench 4, though the second gap
  does not survive correction. HarnessTax had the two level with Opus 5.5.
  Unexplained: model, effort and routing differ.
- *Leaderboards cannot settle it.* [[literature/papers/tan2026can]] finds no
  top-20 entry on two boards with a protocol-matched comparison of two models
  in two harnesses. A claim on about 89 tasks and five trials needs a gap near
  11 points (our arithmetic). Part of Bulut's 4–5% pair share may be protocol.
- *Vendor tuning:* no average advantage for Opus 4.8 or GPT-5.5 on 80 private
  tasks ([[literature/papers/arjmandi2026harness]]). Gaps under about 10 and 7
  points are not ruled out.

**Thinner is not free.** Over 35 releases of Qwen Code on one mid-strength
model ([[literature/papers/sghaier2026dont]]), tokens rose 71% with no trend
in solve rate. But the ten cheapest releases solved least (25.8%, against
35.8% before and 31.7% after; read from the plotted values).

**On research tasks with eight workers**, see the 12-21 section of
[[concepts/async-worker-pool]] ([[literature/papers/shi2026decentralized]]).

Credibility 2–3 throughout.

## What to hand over, and what to keep

| Decision | Evidence | Reading for a strong model |
|---|---|---|
| Workflow rules, general reminders | Codex's prompt and tools put back into Freehand: −3.8 points (ALE), −2.5 (TB4, n.s.), 1.5–1.7× cost | Leave out what it would do anyway |
| Tool count | 18 of Claude Code's 23 tools never called on short tasks, 31% of cost | A cost question. Smaller sets did not change success |
| Command time limit | A fixed 30 s cap caused 334 polls. No limit at all hung one run 7.5 h | **Default limit, model may raise it.** Freehand itself keeps a 120 s default |
| Compaction | Model-managed against a 90% threshold: no score change. Claude Code compacting at 65K: −24 points. Never, at 1M: no detectable loss | Compact late. Who decides matters less than not doing it early. At small windows compaction can loop, so the harness also owns a stop the loop cannot reset ([[literature/papers/xu2026selfinduced]]) |
| Search policy over attempts | Best-of-N, greedy, UCB1 and chain level with each other; one self-directed session beat all four on medals (GLM 5.2, MLE-bench) | Leave to the model |
| Subagents | 3–24× cost, no detectable gain. On MLE-bench, −10.5 medal points [−22, +1] when encouraged | Not by default. Roles written for the task gained 4–6 points on repository builds; general ones lost. Restate binding rules in every brief |
| Permissions, sandbox, total budget | Not varied by any of the three | Keep in the harness |

The time-limit row is the general lesson. **The model cannot act while it
waits on a command, so the harness must own the stop, and the model should be
able to move it.** "Leave it to the model" means handing over the lever with a
safe default, not removing the mechanism.

## What remains untested

- **An always-on system.** Every result is one bounded task, a fresh
  container, a verifier and a deadline. Nothing covers scheduled jobs, shared
  repositories, standing rules across sessions, or damage that outlives the
  run. The one multi-process case is a warning: jobs started through Claude
  Code's and Codex's background tools stopped when the agent exited, failing
  17 of 48 runs.
- **Governance cost of less harness.** No one measured rule-following, scope
  or audit under a minimal harness. A history the model may rewrite can lose
  its constraints ([[concepts/constraint-pinning]]).
- **An independent Freehand rerun**, above all of its Claude Code baseline,
  which sits below the public leaderboard figure.
- **Which preset helps a weaker model**, and where the crossover falls.
- **Research loops with a closed frontier model.** ML engineering is now
  covered for open-weight models ([[literature/papers/brilliantov2026how]]).
  With Claude, one study on program search: a session won with Opus 4.6 and
  not with Sonnet 4.5 (last section). No current model has been run. On
  TB-Science, the nearest case with Opus 5.5, the minimal harness tied.

## For this box (our inference)

- The cluster is no reason to leave Claude Code. With Opus 5.5 on long
  scientific tasks it tied the minimal harness on success, and it keeps the
  hooks, permissions and scheduled runs that no study here tested.
- It is a reason to keep what sits on top thin: instruction files, always-on
  tools, reminders. That is the direction the 2026-07-31 ablation program
  took.
- **Thin for Opus is not thin for Sonnet.** Cron jobs here fall back from Opus
  to Sonnet with the same prompts. The reversal suggests the fallback run is
  the one that loses from terse skills. Untested.
- Detach any process that must outlive a session.
- One long session that can ask for the time left is the baseline an
  `/experiment` chain should have to beat. We have not run it.

## Connections

- [[concepts/intent-level-briefing]]: the same question for a single brief.
  Its "Capability" boundary is this page's tier reversal.
- [[concepts/context-eviction-policy]]: the memory decision, with the
  compaction-threshold experiment.
- [[concepts/context-proprioception]]: the meter. Freehand bundles it with
  self-editing, so its own effect is unknown.
- [[concepts/budget-as-ceiling]]: total budgets stay with the host in all
  three designs.
- [[concepts/hierarchical-delegation]]: subagent cost, and rules lost on the
  way down.
- [[concepts/hybrid-model-backends]]: mixing tiers means one harness setting
  cannot suit every role.
- [[concepts/enforcement-boundary-placement]]: what must bind goes in the
  harness at any tier.

## Handing the research loop to the model paid with Opus and not with Sonnet (2026-12-28)

[[literature/papers/jia2026when]] is the first test here of a Claude model running
a research loop, which the list above gave as untested. One greedy
keep-if-better search was run twice: as fixed code, and by a Claude Code session.

| Model | Tasks the session won, of 5 | Session's rank among eleven harnesses, by mean (ours) |
|---|---|---|
| Opus 4.6 | 5 | 1st |
| Sonnet 4.5 | 1 by best of three, 0 by mean | 10th |

- **Same shape as the tier reversal**, now inside one family on open-ended
  search. Of the paper's 8 well-separated reversals, 7 involve a harness the
  model runs itself.
- **Thin evidence per task.** Only one of eight replicated
  session-against-code comparisons separates completely.
- **The abstract's 41% has no baseline.** That is the share of harness pairs whose
  order changes with the model. Two seeds of one model already change 30% (our
  count).

For this box (our inference): it supports letting an Opus session run
`/experiment` as it sees fit. A run that falls back to Sonnet is the case where
that lost. Both models are old, so the line may have moved.

## Agents revising their own harness: 16 of 28 searches ended higher on held-out tasks, 4 lower and 8 level, with no single model shown to gain (2026-12-28)

[[literature/papers/zhang2026rsibench]] lets seven models rewrite their own
open-source harness for five rounds in four domains. Averaged over the models, the
held-out gain is between +1.93 and +5.80 points. No model has an interval of its
own, and the largest gain rests on one low baseline
([[concepts/hce-evaluation]], 12-28 section). Restricted to one group of modules at
a time, 8 searches improved, 1 tied and 10 declined.

So a starting harness has some slack, and a self-revision step finds a little of
it on average. No arm keeps the proposer fixed, so recursion itself isn't tested.
Credibility 3.

## Coding agents against specialised agents on 20 non-coding benchmarks, and a minimal shell in chemistry: level on most, ahead only where the special pipeline throws information away (2026-12-28)

**[[literature/papers/sang2026generalization]]** runs Codex against published
specialised agents with one model. It reports 5 wins, 12 without a significant
difference and 3 losses.

- **Under a correction for 20 tests, only three Codex wins survive** (our
  calculation). About six of the 12 nulls could have shown a gap of 5 points or so;
  four could not.
- **A distinction this page lacked.** Some steps *filter what the model sees*, and
  some do work *the model would skip*. The first kind loses: discarded
  information explains 44% [25, 62] of the questions only Codex got right. The
  second can pay. Given a specialised agent's own steps, Codex recovered 32 of 43
  questions it had lost, against 10 in a plain rerun.
- **Offered is not used.** The same steps offered as optional tools went unused on 9
  of 16 questions, and worked once required.
- The re-run specialised agents moved −10.6 to +19.1 points from their published
  scores, so porting costs are part of the result.

**[[literature/papers/floressepulveda2026the]]** runs the unmodified Freehand shell on
retrosynthesis. The authors are chemists with no link to Freehand's.

- Against the weaker harness it wins by 24 points (GPT-6.1 Sol) and 16 (GPT-6.3
  Astra). **Against the better one, Astra is level: 24% against 23%.** That harness
  is also cheaper.
- The weak-model half of the tier reversal holds. On Luna the shells finish 21–26%
  of routes in stock materials, the harnesses 73–96%.
- A free local planner without an LLM matches both, at 26.0%.

Reading: with a strong model, keep a step that makes it check or fetch something
it would skip, and require it. Drop steps that shorten its input. Routes were judged
by software, never in a lab. Credibility 3 and 3.

## Mid-tier models that evolved their harness over four rounds passed frontier agents on experimental campaigns; the fee recurs for each campaign (2026-12-28)

[[literature/papers/wen2026recursive]] lets agents edit the prompts, skills and code
that plan their experiments and model the results. Six campaigns, six fresh
evaluation runs each.

| Executor | Base harness | Flat control, same number of steps | Evolved |
|---|---|---|---|
| GPT-5.6 Luna in Codex | 19% | 33% | 67% |
| Sonnet 5.5 in Claude Code | 19% | 64% | 86% |

- **Not bought with budget.** The control cost 1.6–1.8 times as much. It also
  restarted from the base each time and saw less history, so depth and
  information changed together.
- **Code, not advice.** 18 of the 19 edits kept change a script or a skill.
- **"One-thirtieth of the cost" is the price of a run**, not of the harness. Evolving
  it costs $5–8 a campaign, again for each one. It is still cheap: about $1.87 per
  solved run against $14.41 for Opus (our arithmetic).
- **The evaluation set is the one it was tuned on**, with fresh runs. On the one
  unseen campaign both executors went from 0 to 2 of 6.

This is the clearest gain from self-revision on this page, and it is on weaker
models, as the working claim expects. The lab is replayed or simulated.
Credibility 4.

## Repository instruction files raised cost by about 20% and did not change success detectably, whoever wrote them (2026-12-28)

[[literature/papers/gloaguen2026evaluating]] tests context files such as AGENTS.md on
138 tasks with four agents, one run each. Intervals are ours, rebuilt from its counts.

| Contrast | Points |
|---|---|
| File written by a model, against none | −1.8 [−5.8, +2.1] |
| File written by developers, against none | +2.4 [−1.3, +6.0] |

Instructions in the file are followed. Overviews of the repository did not get agents
to the right file sooner. This is the best evidence here for keeping instruction files
to what the agent can't work out.

**A stronger-models-gain-more claim that doesn't test it.**
[[literature/papers/ali2026the]] reports that a vendor's harness helps strong models most
(r = 0.99, six models). Both of its arms are heavy harnesses, "strength" is the score in
the vendor's own older one, and the baseline ran once. It is no evidence against this
page. Credibility 3 and 2.
