---
kind: concept
name: "hybrid-model-backends"
status: active
added: "2026-04-24"
source_papers:
  - zhang2026aibuildai
  - hambardzumyan2026aira
  - ouyang2026skillos
  - novikov2025alphaevolve
  - tran2026economics
sources:
  - "[[literature/papers/yang2026do]]"
  - "[[literature/papers/li2026finding]]"
  - "[[literature/papers/banu2026harness]]"
  - "[[literature/papers/chandran2026autoresearch]]"
  - "[[literature/papers/zhang2026aibuildai]]"
  - "[[literature/papers/hambardzumyan2026aira]]"
  - "[[literature/papers/ouyang2026skillos]]"
  - "[[literature/papers/novikov2025alphaevolve]]"
  - "[[literature/papers/zhang2026skillcomposer]]"
  - "[[literature/papers/zhao2026generative]]"
  - "[[literature/papers/wang2026act]]"
  - "[[literature/repos/nousresearch-hermes-agent]]"
  - "[[literature/repos/hkuds-openharness]]"
  - "[[literature/papers/bai2026how]]"
  - "[[literature/papers/esakkiraja2026starharness]]"
  - "[[literature/papers/gao2026agentic]]"
  - "[[literature/papers/guo2026groundability]]"
  - "[[literature/papers/li2026humanize]]"
  - "[[literature/papers/ganesh2026homogenization]]"
  - "[[literature/papers/kumar2026turncost]]"
  - "[[literature/papers/vats2026good]]"
  - "[[literature/papers/khezresmaeilzadeh2026claim]]"
  - "[[literature/papers/zhang2026rethinking]]"
  - "[[literature/papers/weston2026sciresearcheval]]"
  - "[[literature/papers/thareja2026evaluating]]"
  - "[[literature/papers/zhou2026ree]]"
  - "[[literature/papers/shen2026how]]"
  - "[[literature/papers/tran2026economics]]"
used_by: []
related_concepts:
  - "[[concepts/hierarchical-delegation]]"
  - "[[concepts/budget-as-ceiling]]"
  - "[[concepts/spend-forecast-calibration]]"
  - "[[concepts/skill-library-lifecycle]]"
related_experiments: []
tags: [model-selection, budget, ideator-implementer, agent-architecture]
---

# hybrid-model-backends

## Definition

Split agent work by role — strategic ideation versus mechanical
implementation — and let each role choose its own model family. A
single frontier model does not dominate every sub-task; a cheaper /
faster model on the implementer side often matches quality at a
fraction of the cost when the strategic decisions are made by a
stronger ideator.

## Why it matters

AIBuildAI ([[literature/papers/zhang2026aibuildai]]) splits ML
engineering into four roles (manager, designer, coder, tuner) — the
coder and tuner are implementation-heavy and do not need the same
model quality as the designer. AIRA_2
([[literature/papers/hambardzumyan2026aira]]) shows that weak fixed
single-turn LLM operators are a structural bottleneck; the inverse
is also true — using a frontier model for work that a cheaper model
can do is wasted budget.

In practice, the `budget.yaml` pattern already encodes this split:
`models.ideator: claude-opus-4-7` for strategic skills
(`/propose`, `/derive-experiment`), `models.implementer: claude-opus-4-6`
for execution-heavy skills (`/implement`). The pattern shows up
organically because the cost-per-quality curve flattens steeply on
mechanical tasks.

AlphaEvolve ([[literature/papers/novikov2025alphaevolve]]) attests
the same split at a different axis: an **explore/exploit** model
ensemble where Gemini Flash supplies high-volume cheap proposals
("maximizes the breadth of ideas explored") and Gemini Pro supplies
fewer but higher-quality refinements ("provides critical depth").
This is the same hybrid-backend principle (use the right tier for
the right work) re-cast as breadth-vs-depth rather than
ideator-vs-implementer. Downstream projects with evolutionary search
loops should consider both axes — role split *and* tier split within
a role.

## Implementation guidance

1. **`budget.yaml` encodes defaults.** A `models:` block lists
   named roles:
   ```yaml
   models:
     ideator: "claude-opus-4-7"
     implementer: "claude-opus-4-6"
   ```
   Skills read the appropriate role at invocation time.

2. **Skills declare their role.** `/propose`, `/derive-experiment`,
   `/discover`, `/expand` are ideator-side. `/implement`,
   `/new-experiment` (scaffolding bits), any execution subagent
   are implementer-side.

3. **CLI flags override.** Per-call model selection is always
   allowed; `budget.yaml` just sets the default. Overrides should
   be justified in NOTES.md.

4. **Measurement.** Track tokens per role in `_meta/token_log.ndjson`
   so the project can tell whether the split is earning its keep.
   A project where the implementer burns 10x the ideator's tokens
   but produces worse results should shift budget, not ratios.

## Token efficiency is a model property, not a task property

[[literature/papers/bai2026how]] gives this concept the measurement it was
missing. Across 8 frontier models × 4 runs × 500 SWE-bench-Verified
instances, relative token usage holds its ranking on **both** the
shared-success subset (n=230, solved by every model) and the
shared-failure subset (n=100, solved by none) — so the spread is not
"stronger models take on harder problems," it is behavioral. On identical
tasks Kimi-K2 and Claude Sonnet 4.5 consume over 1.5M more tokens than
GPT-5, and the fine-grained cause is visible: token-efficient models issue
fewer file views and edits, while the expensive ones repeat ~50% of their
file actions on the same file.

Two consequences for role assignment. First, backend choice is a *cost*
lever independent of capability, so an ideator/implementer split can be
priced from measured per-model efficiency rather than guessed — and the
parameters are per-model, which is also why
[[concepts/spend-forecast-calibration]] must fit per backend. Second, the
divergence is worst on failure: the success→failure cost increase runs
<0.5M tokens for GPT-5/5.2 but ~2M for Kimi-K2, because models differ in
whether they can recognize an unsolvable task and stop. A backend that
overspends specifically when it is losing is a bad fit for any
unsupervised chain, however good its ceiling-free benchmark score.

## A prompt is not a constant across backends

[[literature/papers/gao2026agentic]] (Meta, A-MLE) holds the agent loop,
skills and prompts fixed on a production ads-ranking model and swaps only the
LLM. It scores an exploration outcome (rMSE improvement ×10⁻⁴, read from the
figure) under a basic and a "stressful, competitive" prompt. Sonnet 3.5 goes
0 → 69, Sonnet 3.7 33.57 → 34.7, Sonnet 4.0 33.57 → **255.87**, Gemini 2.5
116.04 → 156.08, and GPT-5 116.04 → **68.05**. The same change in framing
multiplies one backend's result by ~7.6 and cuts another's by 41%. That
extends bai2026how's point from cost to disposition: how aggressively a
backend explores is a model property, and it interacts with the prompt. A
prompt tuned on one backend is not neutral after a swap, and a backend
comparison run under one prompt ranks prompt–model pairs, not models.
Reliability behaves differently. Workflow-execution completeness is
93.3–100 for four of six models, and the loop fails outright only for GPT-4
(13.3). GPT-5 sits between them at 66.7, although the paper's text puts it in
the high-90s cluster.

Read the magnitudes as a direction only. The cross-model numbers look like
single runs: different backends share basic-prompt values exact to two
decimals (33.57 for Sonnet 3.7 and 4.0, 116.04 for Gemini 2.5 and GPT-5),
which is what a few discrete outcomes from one run per cell would produce,
and no variance is reported. It is also one production model, and the
system is a single agent, so it says nothing about the role split itself.

## Alternating whole model–harness pairs in time, and why a custom harness ages (2026-10-12)

[[literature/papers/li2026humanize]] (HMA) adds an axis this page did not
have. Every section above splits models *by role* (ideator vs implementer)
or *by tier within a role* (breadth vs depth). HMA gives both agents the
same role and splits them *in time*. Two complete native pairs, such as
Opus 5 in Claude Code and GPT-5.6-sol in Codex, take turns on one shared
workspace, five experiments each, with a context reset at every handoff.
Over six pairs on the full 75-task MLE-bench (6 h), alternation beats the
*stronger* constituent alone in every pair. The margins are small: +0.9 to
+5.8 any-medal points, +2.7 on average (our arithmetic). The abstract's
"+6.4" is measured against the *mean* of the two constituents. The best
pair reaches 78.2% against 72.4% for Opus alone. The gain is largest when
the stronger model starts. Mixing in a weak partner still helped in every
pair, though inside noise for most rows, since five of six are single runs.

The paper also names **harness staleness**. Three research MLE harnesses
matched or beat the native DeepSeek harness on DeepSeek-V4-Flash and lost
to it on V4.1-Flash, despite 2–4× the time budget. This extends this page's
first open question: a harness tuned on one backend is a parameter that
ages with the backend, just as the prompt does (gao2026agentic). The
evidence is thin: one model step, 16 tasks, single runs, and ported
harnesses with their prior knowledge disabled. HMA also cannot tell how
much of its gain comes from the second *model* and how much from the fresh
*context*.

## Mixing families on one shared channel is not the same as independence (2026-10-13)

[[literature/papers/ganesh2026homogenization]] assigns different model
families to the roles of an orchestrated panel (generator vs reviewers in
code, evaluators in hiring, author / meta-reviewer / reviewers in peer
review) and every agent still reads the full broadcast discussion each
round. The harms it measures for single-model panels still appear: an
injected biased evaluator still propagates (others reach about 0.1–0.4 on
a 1–5 scale), and specific vulnerability types still climb.

The paper concludes that mixing "fail[s] to provide the expected behavioral
diversity". It never compares magnitudes against single-model panels,
though, and three of its own mixed setups keep conformity nearly flat. So
the supported reading is narrower: a role split across vendors does not by
itself remove what travels over a shared transcript. That matches
li2026humanize's caveat that HMA cannot separate the second model from the
fresh context. When vendor mixing is meant to buy review independence,
the reviewer's *input* has to be separated as well.

## Under prefix caching a cheaper model must beat the incumbent's cached price, not its list price (2026-10-20)

Every section above prices a role split by list price.
[[literature/papers/kumar2026turncost]] shows that under prefix caching the
comparison is different. The strong model reads its own cached transcript
at roughly a tenth of its list input price. Swapping a cheaper model in for
a whole turn means a cold prefill of the full transcript. So an in-band
swap pays only if the weak model's input price is below the strong model's
*cached* price. "A weak model priced at 20% of the strong model's list
price appears to offer an 80% saving under flat accounting but is a net
loss once caching is counted."

Out-of-band delegation leaves the strong model's cache intact. The weak
model gets only a slice, such as one observation, and returns a short
result. This pays only when the remaining turns T − j exceed
roughly p_W^in / p_S^cache, adjusted for compression ratio and prompt
overhead (Eq. 3). At the paper's defaults that horizon is under one turn,
yet delegation still saves no more than deterministic truncation (gap
≤ 0.17 pp over 20 settings, ≥ 0 over 16 price combinations). The binding
limit is that observations are small (median 118–286 tokens), not price.

For this page: cache economics favour splitting by *session*, not by turn.
An ideator and an implementer that each keep their own long-lived context
fit that. Per-turn routing inside one transcript fights it. TRACE-Router's
pin-at-admission design is the routing form that respects the cache.

Caveats:
- Simulated ideal prefix cache, two open-weight models, coding traces. No
  task-success measurement, so nothing here says whether the weak model's
  work is good enough.
- Provider cache pricing and TTLs differ and change. Treat the 0.1 cached
  ratio as a parameter, as the paper does.

Rule: when comparing backends for a role inside one running context, use
the incumbent's cached-read price as the bar.

## A cheap structured controller is priced by the steps its advice causes, not by its own calls (2026-10-26)

The open questions below end on "route structured sub-decisions to
structured specialists" (zhao2026generative).
[[literature/papers/vats2026good]] tests that routing end to end on cost.
A Claude Sonnet 5.5 terminal agent runs a fixed loop on 21 held-out
Terminal-Bench 2.1 tasks (315 trials). At four deterministic decision points
it consults one of four controllers on stop / verify / change approach:
deterministic rules, Haiku 5.5, the typed decision model Jev 1.13, or a
placebo.

The specialist won every comparison the routing argument predicts:
- It cost 0.81× the Haiku controller.
- It answered about 3× faster.
- It ranked finish requests better offline (AUROC 0.78 vs 0.60).
- Its own calls were 0.11% of spend, about $0.00008 a decision.

It still raised cost per attempt ×1.19 [1.02, 1.36] over no controller,
at an identical 73.0% pass rate. Rules (×1.24) and Haiku (×1.47) also
raised cost, and a placebo at the same moments did not (×0.98). The bill
was the reasoning model's extra steps after each piece of advice: 16.0 vs
13.3 steps, plus verify rounds on work that was already correct. A cheap
model on a decision is priced by what the expensive model does next.
kumar2026turncost makes the same point for caching: list price is the
wrong bar.

The cause was the policy, not the model. Jev's mean P(finish) was 0.50 when
87% of finish requests passed, so acting on its argmax sent correct runs
back to verify. A threshold set from the base rate would intervene far
less. Even Jev's least confident group passed 79%, though, so on this
agent no threshold obviously pays.

Caveats:
- One strong agent whose finish requests are 87% precise. On a weaker
  agent, verification may pay.
- The pass-rate intervals are ±11–13 pp, so "no gain" means none
  detectable.
- Terminal tasks, not research cycles.
- The controller can only advise or abandon, and it never abandoned.

Rule: before putting a small model in charge of a loop decision, run it
against no controller and a placebo at the same decision points, with
total main-model spend as the outcome. Map its probabilities to actions
with a threshold set from the agent's base rate, not its argmax.

## A cheap decision model inherits its base LLM's trust in the agent's record (2026-10-27)

The 2026-10-26 section above priced a typed decision model (Jev) as a
controller by the steps its advice caused.
[[literature/papers/khezresmaeilzadeh2026claim]] measures a different cost
of routing terminal decisions (stop / proceed / buy) to such models. For the
four models run in all three domains (decider-4b, Kev-4B, decider-12b and
hosted `jev-1.13`), a failed step whose record claims success still ended in
the terminal choice 53–100% of the time, and in 11 of the 12 cells it was at
least 80%. The other phone models (0.8B–9B, including the encoder Laya) show
the same preference. The paper offers this as the mechanism behind an
earlier end-to-end result: swapping an LLM action selector for Jev cut
AndroidWorld success by 13–18 points, with premature completion among the
leading causes (Ling et al. 2026b, cited, not in the graph).

Three points bear on choosing such a backend:
- **The bias comes from the base model.** Qwen3.5-4B base already weighted
  the claim at +0.51 against +0.02 for the observation, and decision tuning
  did not remove it. One variant's logged-action effect went from +0.15 to
  +1.12.
- **Scale helps a little.** Kev-9B weighted the screen most, and it still
  completed after more than 65% of claimed failures.
- **The fixes need weights.** A middle-layer probe veto and LoRA
  fine-tuning both worked in-domain. Hosted Jev can only be measured, and
  fine-tuning on phones did not transfer to ALFWorld or WebShop.

Rule: a cheap decision model on a terminal decision should not see the
agent's unverified success claims. Failing that, it needs a check against
the environment, fit on states from the deployed agent. A version fit on
offline contrast sets vetoed 95% of live WebShop purchases.

Caveats: the live results use one 4B decision model with injected silent
failures. The decision models are not the Claude models this box runs.

## A cheap cross-family critic paid on weak-baseline agents, and its "1.0× cost" is a price gap, not a token count (2026-11-03)

[[literature/papers/zhang2026rethinking]] gives seven open-weight coding
agents the same reviewer model, Qwen3.7-Plus. Its output price is
$1.194/M, against $5.373/M for the Qwen Max agents and $0.299/M for
DeepSeek V4-Flash. The critic runs once at stop, read-only, in a fresh
context. It returns unmet requirements, and the agent revises once.
Averaged over agents it gave +5.9 to +9.5 pp on a Terminal-Bench subset
and +3.9 to +6.6 on SWE-bench Verified. Cost was 1.13–1.25× and 1.00–1.04×
in dollars.

Read against the 2026-10-26 section (vats2026good):

- **The agent's base rate decides whether a cheap overseer pays.** In
  vats2026good a cheap controller on a Sonnet 5.5 agent with 87%-precise
  finish requests raised cost ×1.19 for no gain. Here the agents start at
  55% (TB) and 71% (SWE), and a cheap critic raised cost by a similar
  factor for +6–9 pp. This is the "on a weaker agent, verification may
  pay" caveat, now observed. It is not a controlled comparison: the
  agents, benchmarks and overseer roles all differ.
- **The dollar ratio is mostly the price gap.** In output tokens, L3 is
  0.95–1.11× baseline on TB and 1.06–1.15× on SWE. The near-1.0× SWE
  dollar figure needs a critic at about 22% of the agent's output price.
  For DeepSeek V4-Flash the critic costs 4× more per output token than
  the agent. The paper gives per-model cost only in figures, so the
  per-agent economics cannot be read off. The rule from the
  prefix-caching section still applies: price a role swap at the
  incumbent's real rates.
- **Width beats depth on cost because the expensive model re-runs less.**
  Four critics on one delivery reached 65.8% at $0.62 per trial. Four
  sequential rounds reached 66.1% at $0.77. Critic spend was about $0.14
  in both. The gap was agent re-execution. This is the same lesson as
  above: a cheap model is priced by what the expensive model does next.
- **A prompt is not a constant across backends, again.** The same
  one-paragraph verification instruction gave MiniMax-M2.5 +12.6 pp on
  SWE and Qwen3.8-Max −2.3.

Limits:
- No same-model critic arm. Whether the gain needs a *different* model,
  or only a fresh context and the protocol, is untested. That is the
  question this page's "mixing families is not independence" section
  raises.
- One critic model, from the sponsor. No intervals; 3 trials on about
  28–29 tasks per agent.
- No agent is a model this box runs. On a Max plan with Opus in both
  roles, the price gap that made this cheap does not exist.

## The effort setting is part of the backend: between medium and xhigh, Opus 5.5 went from tied with Sonnet to matching GPT-6 Astra's default, and older and open-weight models gained nothing (2026-11-24)

Every section above treats a backend as a model name.
[[literature/papers/weston2026sciresearcheval]] varies the reasoning-effort
setting on a judgment task: estimating physical properties with
calibrated 95% intervals from a simulator that lacks real physics. It uses
38 tasks, a judge-free interval score, and a pre-registered test for Opus
at max. Each row is paired against the model's own default:

| Model | Setting | Interval score vs default | Coverage | Tokens/ep | $/ep |
|---|---|---|---|---|---|
| Opus 5.5 | default (medium) | – | 0.62 | 3.5k | 0.14 |
| Opus 5.5 | high | 2.9× better | 0.76 | 5.1k | 0.28 |
| Opus 5.5 | xhigh | 28× better | 0.97 | 47.2k | 1.54 |
| Opus 5.5 | max | 23× better | 0.93 | 75.7k | 2.96 |
| Sonnet 5.5 | max | 7.7× better | 0.89 | 86.1k | 1.61 |
| Haiku 5.5 | max | 11× better | 0.90 | 95.8k | 0.09 |
| GPT-6 Astra | max | 2.1× better | 1.00 | 19.2k | 3.10 |
| Fable 5.2 | low / medium | 12× / 5.5× worse | 0.80 / 0.85 | 2.8k / 4.1k | 0.24 / 0.35 |
| Sonnet 4.5, Gemma 4, Muse | highest | no detectable change | 0.45 / 0.21 / 0.17 | 12–20k | – |

- **The effort level moved the ranking more than the model did.**
  - At default, Opus 5.5 and Sonnet 5.5 cannot be separated (0.77 vs
    0.75), and both are about 20× behind Astra.
  - Opus at xhigh or max is not detectably different from Astra's
    default. This is not an equivalence test; Astra could be up to about
    1.3× better.
  - Haiku 5.5 at max (0.12, $0.09) beats Opus 5.5 at default (0.77,
    $0.14) by about 6× (our arithmetic).
- **The response is a step, not a slope.** Opus gains 2.9× from medium
  to high and about 10× more from high to xhigh, where its output grows
  from 5.1k to 47k tokens.
- **"Default" names different settings.** On Bedrock, Opus and Haiku 5.5
  default to medium, Sonnet 5.5 to high and Sonnet 4.5 to no thinking. A
  comparison at defaults ranks model–default pairs, the effort analogue of
  gao2026agentic's prompt–model pairs.
- **Tokens are not the skill.** Qwen3.8 writes 70k tokens by default,
  about as many as Opus at max, and covers 38%. Sonnet 4.5 and Muse barely
  reasoned more when allowed to. Only the Claude 5.5 generation turned
  effort into the correction. This extends bai2026how: how much a model
  gains from more tokens is also a model property.
- **Per token and per dollar disagree.** Astra is the most efficient per
  token (3.3k for 0.94). Fable 5.2 is the most accurate at default (20.8k).
  Astra's bill is about 80% cache writes and Fable's about 70% output, so
  dollar ratios depend on the platform's cache pricing
  (kumar2026turncost).

For this page (our inference): a role assignment that names a model but
not an effort level is under-specified when the role's work is
judgment-heavy. `budget.yaml` names `opus` for both roles and says nothing
about effort. On this evidence, record the effort each role runs at, and
run backend comparisons at matched or stated effort.

Limits:
- One task family, and it rewards deliberation by design. Mechanical
  implementer work may not respond this way.
- Rows other than Opus default/high/max and Haiku max are one run per task
  against three-run defaults. Effort controls are not equivalent across
  vendors.
- Opus at max and Fable at max were censored by the shared input-token cap
  (see budget-as-ceiling, same date). The Opus row was rerun; the Fable
  row was not.
- These are Bedrock defaults. Claude Code may set different ones.

## Open questions

- The frontier keeps moving. Today's sensible split (Opus 4.7 ideator,
  Opus 4.6 implementer) may invert when 4.8 lands and 4.6 gets
  cheap. Treat the specific model IDs as parameters, not defaults.
- Whether Haiku or a smaller model can serve as implementer for
  simple tasks (scaffolding, boilerplate edits) is an open question;
  downstream projects are encouraged to try it and report back.
- **Trained role-specific small models can beat frontier defaults.**
  SkillOS ([[literature/papers/ouyang2026skillos]]) reports that a
  GRPO-trained 8B *curator* (the ideator-role in their architecture)
  outperforms Gemini-2.5-Pro used directly as curator on the same
  executor. The standard "stronger model on the strategic side"
  default is wrong when the strategic side benefits from being
  *calibrated to the executor's actual usage patterns*. Worth
  testing in this project's own ideator/implementer split — a
  smaller model trained on this project's ideation patterns may
  outperform Opus 4.7 used out-of-the-box.
- **A small strategic model can lift a much larger executor.**
  SkillComposer ([[literature/papers/zhang2026skillcomposer]]) reports a
  **4B** skill composer improving a **27B** executor by up to +4.5 (agent)
  / +3.4 (code). The composer plays the ideator/curator role — it
  authors and evolves the skills the larger executor consumes — and is
  ~7x smaller than the model it improves. This is a second attestation
  (after SkillOS's 8B curator) that the strategic side does *not* have to
  be the bigger model; here the small side earns its keep not through
  executor-specific training but through a *specialized capability*
  (learned skill composition: create/improve/merge). The lesson for this
  project's ideator/implementer split: a role-specialized small model can
  beat a frontier default when the role is a *learnable skill*, not just a
  reasoning-horsepower contest.
- **Third attestation, sharpest ratio yet: a ~3.9M-trainable-param
  specialist beats a frontier API judge at skill selection.** Generative
  Skill Composition ([[literature/papers/zhao2026generative]]) trains a
  tiny decoder (frozen 0.6B encoder + 3-layer AR head) to compose skill
  plans for GPT-5.2-Codex and Gemini-3-Pro executors; it beats
  Gemini-2.5-flash-as-judge by +12.9 pp Set F1 while being two orders of
  magnitude faster, and *degrades more gracefully under distribution
  shift than SFT of a 154×-larger backbone* (−11 pp vs −27.5 pp on the
  real-task holdout). The added nuance over SkillOS and
  zhang2026skillcomposer: when the strategic sub-decision has *closed
  structure* (a fixed library, a bounded output vocabulary), the
  specialist's advantage comes from exploiting that structure — the
  generalist judge cannot even fit the full skill bodies in its context
  budget. Route structured sub-decisions to structured specialists; save
  the frontier model for open-ended reasoning.
- **A cheap reviewer is only as good as the evidence it can check
  (2026-10-06).** [[literature/papers/guo2026groundability]] holds six reviewers fixed, from Llama-3.1-8B to
  GPT-4.1, and varies only the evidence they see about a stronger agent's
  patch. Parameter count does not consistently predict review quality.
  This is observational, with n = 6 across three vendors.
  - **Grounded evidence closes the scale gap.** With the official test
    result shown, the 8B reviewer reaches catch 0.98 at over-rejection
    0.00.
  - **Unchecked summaries do not.** A deployable cascade's residual
    Llama-8B stage, reading generated-test packets, rejects 0.70 of the
    acceptable patches it sees against 0.76 of the defective ones. That is
    essentially no discrimination (our reconstruction from the paper's
    counts).
  - **Small models still misread decisive lines.** Llama-8B misreads on
    10/61 correct patches.
  - **Implication for a cheap `/iterate` reviewer.** Route a small model
    only to decisions backed by a check. Let code, not the model, consume
    any check whose result is decisive. Do not use a small model to audit
    agent-written narrative.


## Skills written with Claude ran on an open-weight backend 0.06 below Claude on a judge's build score, mechanical success was level, and the default picked for availability cost 0.18 (2026-12-01)

Every section above asks which model should fill a role. None asks
whether the instructions written around one model carry to another.
[[literature/papers/gao2026agentic]] found a prompt tuned on one backend
is not neutral after a swap. [[literature/papers/thareja2026evaluating]]
holds a skill plugin fixed (8 skills, 3 agents, 13 example generators, 6
templates, all written and refined with Claude) and swaps the model behind
a science gateway's OpenCode engine. It runs 21 open-weight models from
four free research-CI providers on 17 workflow tasks, with Claude Opus
5.5 as reference.

- **The gap on the headline score is 0.06.** Pooled over 3–4 trials per
  build task (GPT-5.6 judge): Claude 0.820, deepseek-v4-flash 0.761
  (p = 0.01, CI [+0.023, +0.097] over 12 tasks), Kimi-K2.6 0.670,
  qwen-3.8-27b 0.578. 0.761 is the best of the three open-weight models
  repeated, not of all 21; deepseek-v4-flash was fourth at baseline.
- **On mechanical outcomes there is no gap.** The workflow generator ran
  in 25 of the top group's 60 build trials and in 5 of Claude's 12, 42%
  each (our arithmetic). The planner accepted 14 of 30 and 4 of 6.
- **Speed separates what quality does not.** The top five baseline build
  scores sit within 0.038, and their median trial times run 169 s to
  2,106 s (12.5×, our arithmetic). Between the two fastest, the slower
  one (702 s vs 159 s across repeats) scored 0.091 higher pooled.
- **Availability decided the default, at a measured cost.** The gateway
  chose qwen-3.8-27b because all three testbeds serve a Qwen model. Its
  pooled build score is 0.183 below deepseek-v4-flash (p < 0.01), and it
  stopped without writing a file in 13 of 36 build trials. Two of the 21
  models vanished from their endpoints during the study, and a third
  stopped responding.
- **A skill fix does not carry evenly.** The five skill changes the
  feedback loop produced all fixed under-specified instructions (an
  absolute path the file tool reads as relative, an undefined
  placeholder, deliverables not declared). One change helped one model
  substantially, a second partly, a third not at all.

For this page (our inference): a backend swap under fixed skills is a
third axis beside role and effort. On a judge's score, a free open-weight
model came within 0.06 of the model the skills were written for; on
whether the generator ran, it matched. The cost showed up in tail
behaviour instead: trials that stop without output, provider churn, and
10× spreads in latency. A cheaper implementer for this box's skills
would need its no-output rate and wall time measured, not just its
score.

Limits:
- No arm runs without the skills, so the 0.06 says nothing about whether
  the skills help the open-weight models.
- Claude wrote the skills and is the reference; a home advantage is
  plausible and untested.
- The headline is an unvalidated GPT-5.6 judge; 18 of 21 models ran one
  trial per task; repeats used a changed question detector.
- Scores predate a replay that turned 27 of 33 failed container builds
  into successes.
- Workflow construction for a science gateway, not ML research; the
  OpenCode engine, not Claude Code. Preprint; credibility 3.


## The harness's turn-end rule is part of the backend: Grok 4.7 in Claude Code stopped at a mean 2.6 h of 12, and the two leaders tied on score at a fivefold output-token gap (2026-12-01)

The 2026-11-24 section made the effort setting part of the backend.
[[literature/papers/zhou2026ree]] (REE) adds the harness. It ran Opus
5.5, GLM-5.3 and Grok 4.7 in Claude Code and GPT-6.1 Sol in Codex, on
100 scientific improvement tasks of 12 hours each, all at highest
effort, one run per task.

- **A foreign backend inherits the host's stop rule.** Non-interactive
  Claude Code treats a turn with no tool call as the end of the task.
  Grok often closes a turn with text that announces its next test, so
  its runs ended at a mean 2.6 h, and 91% ended within 6 h. GLM-5.3 in
  the same harness did not end runs this way (mean 7.9 h). Grok's mean
  margin over the expert reference was +0.9 [−3.1, 4.7], against GLM's
  +4.2. The paper reads Grok's score as Grok-in-Claude-Code, not Grok.
- **Tokens are not the score, across vendors.** Median output tokens
  per run were 148k (Opus) and 768k (GPT), and total tokens 21.6M and
  106.2M. Mean scores were 39.6 and 38.2, with overlapping CIs. Within
  each agent, score vs output tokens has Spearman 0.20–0.31. Each model
  is counted by its own tokenizer, so the fivefold ratio is
  approximate. This extends the 11-24 point ("tokens are not the
  skill") from one task family to 23 domains.

For this page (our inference): a role that routes a non-Claude model
through Claude Code, or any `claude -p` job, needs a smoke check that a
run does not end on a narrative turn. One check: run length against the
ceiling, with the last turn's tool-call status logged. The hub runs
Opus in its own harness, so this does not touch the current
`budget.yaml` roles.

Limits:
- No arm puts Grok in its own harness, so the harness effect is
  inferred from transcripts. No count of narrative-turn endings is
  given.
- Opus and GPT differ in harness as well as model, so the token gap
  mixes both.
- One run per cell.


## On a Claude Code review gate the sufficient effort is model-specific: low was worst for all three Claude 5.5 models, Opus levelled at medium (1 more catch in 55 at high), Sonnet and Haiku needed high, and Haiku at high cost 8% of Opus at medium (2026-12-01)

The 2026-11-24 section above measured effort on a deliberation task, with
Bedrock defaults, and its gain sat between high and xhigh.
[[literature/papers/shen2026how]] measures effort in a reviewer role on
the harness this box runs. Claude Code 2.1.311 reviews 90 agent-written
Django patches that all pass SWE-bench Verified, at `--effort` low,
medium and high. The reviewer has no internet, has tools to run code,
and returns a strictly decoded pass/fail. By SWE-ABS strengthened tests,
55 patches are wrong and 35 correct. The Opus study is preregistered;
Sonnet and Haiku are exploratory.

| Model | Effort | Wrong accepted (of 55) | Correct rejected (of 35) | $/review |
|---|---|---|---|---|
| Opus 5.5 | low / medium / high | 37 / 26 / 25 | 2 / 2 / 2 | 0.044 / 0.095 / 0.120 |
| Sonnet 5.5 | low / medium / high | 36 / 33 / 27 | 2 / 3 / 3 | 0.023 / 0.027 / 0.047 |
| Haiku 5.5 | low / medium / high | 43 / 35 / 28 | 2 / 7 / 4 | 0.002 / 0.004 / 0.008 |

- **Where the gain stops depends on the model.** For Opus, low→medium
  caught 11 more wrong patches at $0.41 per extra catch.
  Medium→high caught 1 more at $2.30. Medium was non-inferior to high
  (difference .018, 95% CI [−.065, .108], preregistered). Sonnet and
  Haiku gained 6 and 7 catches from medium to high. Medium was not shown
  non-inferior for either, and Haiku at medium breached the false-alarm
  limits.
- **The gain does not track model strength.** From low to high, Haiku
  gained 15 catches and Opus 12. Haiku at high ($0.0078) beat Opus at
  low ($0.0441) on both cost and agreement. It came within an unresolved
  distance of Opus at medium (Youden's J −.094 [−.285, .094]), at 8% of
  its cost.
- **This partly answers the 11-24 limit "Claude Code may set different
  defaults".** The paper cites vendor docs: medium for Opus and Haiku
  5.5, high for Sonnet 5.5. An unstated Opus reviewer therefore already
  sits at the level found sufficient here. An unstated Haiku reviewer
  sits one level below it.

For this page (our inference): the 11-24 rule "record the effort each
role runs at" now has a second source and a reviewer-role instance. A
gate role should state its effort and never run at low. Moving a gate to
a smaller model is a model–effort change, not a model change: re-pick
the effort. On this evidence, raising an Opus gate above medium is not
justified within low–high. Read with
[[literature/papers/weston2026sciresearcheval]]: effort matters in both
papers, but the size of the effect depends on the task. A deliberation
task gained 23×, mostly above high. A pass/fail gate gained 11 catches in
55, all below medium.

Limits:
- Three of five levels. xhigh and max were never run, and that is where
  Weston's Opus gain lived.
- The CLI does not report the effort applied. Delivery rests on one
  pre-run capture and token differences.
- One repo (Django), one prompt, issues the model largely remembers.
  Sonnet and Haiku ran three days after Opus on a newer harness branch,
  so cross-model differences are confounded with time.
- The brief was held fixed, so effort-versus-content cannot be compared
  here.

## Strong-first handoff kept Opus 5.5's quality at 0.41× the list-price cost with level net tokens and 1.44× the total tokens, and per net token a stronger model beat a better search method (2026-12-07)

The AlphaEvolve split in "Why it matters" puts the cheap model on
breadth and the strong one on depth. [[literature/papers/tran2026economics]]
tests the reverse handoff over time. In SFG, Opus 5.5 makes the first
30 Greedy attempts and Haiku 4.5 the other 270. The test uses 4 unseen
tasks × 8 seeds and compares against Opus 5.5 alone.
- **Quality held: 0.981 vs 0.954 of headroom closed** (ratio 1.028
  [1.010, 1.049]). Most of the gain is one task, NanoGPT Recipe
  (0.868 → 0.980), where Haiku is simply the better Greedy proposer.
  The other three moved by ≤ 0.011.
- **The saving depends on the unit.** TRU (list price) 0.41×
  [0.39, 0.46], net tokens 0.92× [0.86, 1.12], and total tokens 1.44×
  [1.41, 1.53]. A Haiku call averaged 22.6k input / 2.0k output tokens
  against Opus's 13.8k / 1.5k. Haiku's tool sends a larger fixed
  prompt. So the saving is the 4:1 price ratio applied to similar
  work, not less work.
- **Model before method, per net token.** Win chance on the same task:
  - strongest vs weakest model: 95% Claude, 77% Codex, 91% Qwen;
  - Parallel Greedy vs Independent Sampling: 82%, 75%, 66%.
  Parallel Greedy was picked after the fact, so the authors call its
  column an upper estimate. **Per TRU, Codex's Luna is level with Sol**,
  so for that family the cheaper model is the better buy.
- **In four parallel chains (SFPG)** it ranked first per TRU in both
  families; no interval of its quality lead excludes zero.

This connects to two sections above. Each attempt is a fresh
coding-agent session, so the handoff splits by session, the form the
10-20 caching section says survives prefix caching. And **all Claude
runs had thinking off at low effort**. The 11-24 and 12-01 sections found
the effort setting can move a ranking more than the model, so "Opus 5.5
beats Haiku by 95%" is a statement about one model–effort pair.

For this box (our inference): `budget.yaml` names `opus` for both roles.
An Opus-first, cheaper-later split inside a long `/iterate` chain is the
cheapest test this paper suggests. Size its saving in the bill this box
actually pays (subscription quota), not in list price, and state the
effort of each side.

Limits: one pair per family, a fixed switch at 30 attempts, Claude at
list price without cache discounts, CPU-scale tasks, no artifacts.

## Neither is a harness a constant across backends: Kimi's malformed edit calls ended 48 runs in one harness (2026-12-21)

The section above says a prompt is not a constant across backends.
[[literature/papers/li2026finding]] shows the same for harnesses on 66
configurations. OpenHands' stuck detector ended 55 runs, 48 of them Kimi K3,
which often sends malformed tool calls. Kimi did best in a harness that hands
such failures back in a usable form. Claude Opus 5 scored 57.1 in OpenHands
and 30.2 in PI on Terminal-Bench 4, while GPT-6 Astra went from 49.2 to 60.3.

A router or fallback that swaps the model should be tested in the harness it
will run in. One run per task, so single cells are noisy; see
[[concepts/harness-prescription]]. Credibility 3.

## Judges underrate one model's work and overrate another's with the names hidden (2026-12-28)

All sixteen judges in [[literature/papers/yang2026do]] picked Opus 5's attempts less
often than they deserved, by 4.5–29.8 points, and Sonnet 5's more often, by
7.0–18.6. Names were hidden, so style is the likely carrier (our reading). When one
model's proposals are ranked by another, compare the picks with executed results
before trusting the ranking across models. Credibility 3.
