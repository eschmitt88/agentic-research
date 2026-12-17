---
kind: concept
name: "context-proprioception"
status: growing
added: "2026-08-11"
sources:
  - "[[literature/papers/xu2026llm]]"
  - "[[literature/papers/bai2026how]]"
  - "[[literature/papers/mason2026missing]]"
  - "[[literature/papers/zhang2026judged]]"
  - "[[literature/papers/wang2026clock]]"
  - "[[literature/papers/srinivasan2026continue]]"
  - "[[literature/papers/devoto2026letting]]"
  - "[[literature/papers/li2026herbench]]"
  - "[[literature/papers/zeng2026freehand]]"
  - "[[literature/papers/brilliantov2026how]]"
used_by: []
related_concepts:
  - "[[concepts/context-eviction-policy]]"
  - "[[concepts/lossless-context-offload]]"
  - "[[concepts/budget-as-ceiling]]"
  - "[[concepts/spend-forecast-calibration]]"
  - "[[concepts/selective-memory-retrieval]]"
related_experiments: []
tags: [memory, context-window, self-management, dashboard, runtime-state, budget-awareness, meta-decision]
---

# context-proprioception

## Definition

An agent's runtime resource state — per-item token cost, recency,
archive status, remaining budget — is surfaced to the agent as an
explicit, machine-maintained ledger, so that meta-decisions about its
own working memory (keep / archive / recover / stop) are made *with
perception* rather than inferred unreliably from prompt text or
delegated to a rule the agent cannot inspect.

## Why it matters here

The single source ([[literature/papers/xu2026llm]], VISTA) makes an
unusually crisp claim: state visibility is a **distinct resource from
any policy that acts on it**. Its Theorem 1 (Fano-based) shows that
even with a perfectly lossless archive, a size-blind manager
over-archives and under-recovers in expectation; the ablation confirms
it empirically — removing the dashboard costs more than removing the
recovery tools (37.3 vs 45.3, full 50.7 on LOCA-Bench). And the RL
result inverts the usual framing: GRPO training *implicitly* teaches
the model to estimate its own context state, while simply exposing the
state gets most of the benefit zero-shot. Elicitation over training:
the competence is latent; the interface is what's missing.

Why seed at one source: the pattern is already load-bearing in
claude-system — `/headroom` (token windows, hardware, agency verdict
with a suggested session budget) is precisely a proprioceptive
dashboard for the *session* scale, and `budget.yaml` ceilings plus the
coordinator's GO/SLOW/HOLD verdict are the enforcement half. VISTA
supplies the missing argument for why the dashboard is not just
convenience: without it, the policy — trained, prompted, or scripted —
is acting under partial observability of the one state it most needs.

## Distinctions

- Not [[concepts/context-eviction-policy]]: that axis is *who decides
  and by what rule*; proprioception is *what the decider can see*.
  VISTA's evidence is that the seeing matters independently of the
  deciding (zero-shot gains before any policy change).
- Not [[concepts/budget-as-ceiling]]: a ceiling halts at a boundary
  the agent may never perceive; a proprioceptive budget line lets the
  agent adapt *before* the boundary. The two compose — VISTA keeps
  the hard harness-enforced budget and adds the perception.
- The dashboard is "a ledger over blocks, not a memory oracle": it
  exposes runtime state created by the harness and the agent's own
  earlier actions, never hidden task evidence. That boundary is what
  keeps proprioception from becoming a side-channel.

- **Does per-item cost metadata alone change behavior?**
  [[literature/papers/fan2026empirical]] is not a test of this concept — it
  never ablates visibility, and its manager is the harness rather than the
  model — but it is an adjacent data point. Its elision stubs report line and
  character counts plus a recoverable event id, which is per-item cost
  proprioception in miniature, and it produced almost no recovery behaviour:
  "36 (56.3%) never call recall_event". Consistent with the boundary that
  access to state is not the same as acting well on it.

## A usage indicator plus a near-limit warning made Opus 5.5 stop rather than compact, and the threshold instruction, not the indicator, set when the others compacted (2026-12-01)

[[literature/papers/devoto2026letting]] gives four models a live
context-usage indicator, a context API, an instruction to consider
compacting only at 85% usage, and a warning when usage nears the hard
budget. It is not a clean test of this concept: no arm shows the indicator
without the API and instruction. It does show two things the earlier
sections did not.

- **A pressure signal can trigger the stop decision instead of the
  keep/archive one.** At a 64K budget, from the first warning, Opus 5.5
  mostly returned a final answer (88% of episodes, read from Fig. 7). GPT
  read the API docs and then compacted (69%), DeepSeek inspected its
  history first (46%), Kimi compacted at once (49%). On OfficeQA Pro v2
  Opus trailed the harness baseline at small budgets. Whether its early
  answers were correct is not reported.
  [[literature/papers/zhang2026judged]] found legible state did not
  produce a stop. Here it did, for one model, possibly too early.
- **Timing followed the instruction, not the gauge.** With the 85%
  instruction most models waited until near 85%. Without it, the same
  indicator led Kimi to first compact at 29% of the budget (from ~84%) at
  128K, DeepSeek at 40% (from 83%) at 256K, and Opus at 16%. Kimi and
  DeepSeek then scored about 8 points below the harness at ≥128K. The
  authors call this "context anxiety". It matches
  [[literature/papers/wang2026clock]]: legible state turned into a
  deadline the agent acted on, not a resource it budgeted.

For this concept (our inference): showing remaining budget is not neutral.
The same gauge drove premature compaction or premature stopping depending
on model and wording. mason2026missing's runway point applies: an
85%-then-warn design leaves little room, and Opus used it to finish.
Pair the gauge with an explicit statement of what the model should do at
each level, and test the wording per model.

Limits:
- Indicator, API, instruction and warning are bundled; visibility is never
  varied alone.
- The Fig. 7 episode counts are not given; no significance tests.
- Four models, unknown training; one harness.

## A remaining-budget field with no label was read as budget already spent: the executor quit after one to three calls, and zero-score tasks fell from 53 to 4 of 98 in the round that fixed it (2026-12-15)

The section above shows a budget gauge changing behaviour by model and
wording. [[literature/papers/li2026herbench]] gives a plainer failure: the
gauge was visible and correct, and its meaning was not stated. A harness
written by GPT-6.1-sol sent the executor (Haiku 5.5) a bare field such as
`{model_calls: 16, wall_seconds: 2886.2}`. The executor took the numbers as
amounts used, not amounts left, and submitted a failed result.

- The harness author could not see this in its own tests, because it was not
  allowed to call the executor and tested against stand-ins. It found the
  fault in one round by reading the exact requests that had been sent.
- The overall development score went from 1.19 to 2.79 in that round. The
  round may hold other changes, so not all of it belongs to this fix.

For this concept (our inference): visibility needs a direction and a unit.
Write "16 model calls **remaining** of 16", not a number under a resource
name. Test a new gauge by asking the target model to say what it means
before relying on it.

Limits: one harness, one executor model, a case study with no isolated arm.
Credibility 3.

## Connections

- [[concepts/lossless-context-offload]] — VISTA's Prop. 1 / Thm. 1
  pair proves the two concepts jointly necessary: recovery preserves
  evidence after eviction; proprioception selects what to evict.
  Import both or expect the failure mode of the missing half.
- [[concepts/selective-memory-retrieval]] — the read-side gate is
  also a meta-decision under partial observability; a recency/usage
  ledger is the natural input it currently lacks.
- claude-system instances: `/headroom`, the hardware poller, and the
  agency verdict — session-scale proprioception feeding an explicit
  spend policy.

## Perception is not prediction

[[literature/papers/bai2026how]] marks this concept's boundary from the
outside. Its agents were given what proprioception provides and more —
full tool access, permission to inspect the repository and run
preliminary commands, and an explicit instruction to produce a
stage-decomposed cost estimate before acting — and still reached only
Pearson r ≤ 0.39 against their own actual token usage, with **every model
biased low**, worst on the dominant input-token term. Access to state did
not yield a usable forecast.

So the claim here should stay narrow: surfacing present resource state
(per-block cost, recency, archive status, remaining headroom) improves
meta-decisions about what to keep, archive, or recover — that is an
interface problem and xu2026llm shows the interface fixes it. Predicting
*future* spend is a different problem that the same interface does not
solve, because the trajectory's own branching sets the number. Expose
state; do not trust prediction. See
[[concepts/spend-forecast-calibration]].

## Second attestation: pressure zones as a deployed proprioceptive interface

[[literature/papers/mason2026missing]] is this concept's second source, and
unlike xu2026llm it is a production deployment rather than a benchmark
harness — on 857 Claude Code sessions. Its **graduated pressure zones** are
this concept's interface, built as a policy rather than a dashboard:

- **Normal** (<60K tokens): observe only; the agent is told nothing.
- **Advisory** (60K–100K): inject memory-pressure information into the
  model's context — current fill percentage, the **five largest resident
  blocks**, and the available cleanup operations. Explicitly "the graduated
  equivalent of the 'low memory' notification in desktop operating
  systems."
- **Involuntary** (100K–120K): automatic eviction proceeds; the model is
  informed but not consulted.
- **Aggressive** (≥120K): emergency eviction, context survival over
  working-set preservation.

Two design points are worth more than the thresholds. First, the 60K
advisory trigger was chosen to leave **~40K tokens of runway** — enough for
the model to finish a coherent thought and emit cleanup directives *before*
losing agency over the process. Proprioception with no time to act on it is
just a notification; the interface has to fire while the agent can still
choose. Second, the zones make the perception→action loop explicit and
bidirectional: the proxy informs the model of memory state (phantom tools
`memory_release` / `memory_fault`), and the model directs the proxy through
cleanup tags parsed from its output (`drop`, `summarize`, `anchor`,
`collapse: turns N-M`). The paper argues this two-way protocol is a genuinely
new design point, because hardware replacement algorithms assume a
**non-cooperative** application, whereas an LLM has an incentive to
cooperate — cleaner context means better output and a longer session. "The
processor wants to help manage its own cache."

The concept's core claim gets independent behavioral support too: without
any instruction, a model resuming a session recognized retrieval handles it
had never been told about and chose to fault content in before acting. Give
the agent legible state and it uses it.

## Legible state did not produce the stop it was meant to inform (2026-10-12)

[[literature/papers/zhang2026judged]] tests this concept's claim on the
*stop* meta-decision and finds a boundary. Two arms surface runtime state to
tool-using agents:

- **A budget line** ("[Actions remaining: n]" on every observation). The
  7–8B models used it, but as a deadline: they answered at the last action,
  and doubling the budget doubled their tool calls for no gain.
- **A ledger of their own judgments** ("Consecutive observations judged
  USELESS so far: k"), with a request to decide. Stopping still did not
  follow the count (time-matched contrast −0.14 to −0.24, exploratory).

Only a harness rule that removed the search actions at k = 5 made stopping
track the state. So "give the agent legible state and it uses it" holds for
keep/archive/recover in xu2026llm and mason2026missing, but for stop it held
only partly here, and the most visible budget line changed behaviour in the
wrong direction. Two caveats: the models are mostly 7–8B, and Claude Sonnet
5 partly stopped on its evidence unaided. Read it as support for pairing
perception with an enforced action, as mason2026missing's involuntary zone
already does.

## Wall-clock proprioception fixes the mean and leaves the tail (2026-10-13)

[[literature/papers/wang2026clock]] answers this page's open question about
scopes beyond the context window, for wall-clock time on MLE-bench
(Qwen3.6-27B in OpenCode).

- **Pushed perception works and pulled perception mostly does not.** The
  harness appended "[TIME REMAINING: …]" and the generation time to every
  tool result, which took mean use from 161% to 99.7% of a 15-minute
  budget. On Zork, the same clock offered as a callable tool was rarely
  called (0–0.8 times per episode for Qwen3-4B) and changed little.
  Auto-Clock, which pushes the line every turn, adhered best.
- **The mean is not the tail.** 38% of runs with the clock still overran.
  The failure was an action whose duration the agent misjudged, so the
  perception arrived too late to act on. This is mason2026missing's
  runway point in wall-clock form.
- **Perception is not prediction, again.** With the clock, the model read
  elapsed and remaining time well (budget-left error −19 ± 58 s). It still
  underestimated its total runtime by about nine minutes. Without the
  clock the error was about twelve minutes.

As in zhang2026judged, legible state became a deadline the agent filled
rather than a resource it used well: quality was flat across 10–25 minute
budgets. Pair the clock with a launch-time clamp
([[concepts/enforcement-boundary-placement]]) rather than relying on it
alone.

## Reading the whole prefix does not predict which attempt will succeed (2026-11-02)

"Perception is not prediction" above is about cost.
[[literature/papers/srinivasan2026continue]] tests it for *outcome*, with
external monitors that see more than any dashboard would show. At 20k
tokens on 147,002 coding-agent runs (four settings), the monitors tried
were: 18 behaviour counts (files read, tests run, edits, errors), frozen
embeddings of the first turn, a task-conditional model, and a Qwen3-0.6B
monitor fine-tuned on the transcript. None ranked a successful attempt
above a failed one on the same issue: within-task AUC 0.48–0.51, with
equivalence to 0.50 shown by TOST in three of four settings. By 20k on
the primary corpus, 87.51% of runs had already run a test and 32.80% had
edited code, so the prefix was not empty.
Signal appears late (0.56 at 60k, 0.62 at run end).

What the state did predict was the task: how hard the issue is. That is
known before the run starts.

For this concept (our inference): a legible trajectory state is useful
for keep/archive/recover decisions, as the earlier sections show. It is
weak grounds for an early "abandon this attempt" decision, whether the
agent or a monitor makes it. That matches
[[literature/papers/zhang2026judged]] above, where legible state did not
produce a good stop. Any stop keyed on that state should be checked
against a random stop of the same frequency.

Limits:
- No agent was asked to judge its own run. The monitors are external and
  small (≤ 0.6B), and the neural one is miscalibrated (log loss above a
  constant predictor).
- Coding issues only, early landmarks only. Late-run state does carry
  signal.

## A harness that shows the model its spend won on every frontier setting, but the meter was never tested alone (2026-12-15)

[[literature/papers/zeng2026freehand]] ends each turn with one line: context
size, tokens, cost, elapsed time. It calls this "a meter instead of rules". The
only arm without the meter also removes the editable history and adds an image
tool. That arm scored the same (−0.3 and +0.3 points) and cost 5% and 18% more.
So this is at most a small cost effect shared between two features, and no
evidence that visibility alone raises scores. It does not repeat xu2026llm's
dashboard ablation.

## Time left on request went with better scores; the same facts pushed as scheduled reminders lowered them (2026-12-17)

[[literature/papers/brilliantov2026how]] varies both forms on 24-hour
MLE-bench sessions with GLM 5.2. The base session has a `system` tool it can
call for time left and hardware use, and is told the time left whenever it
ends a turn.

| Change | Percentile | Medal rate (points) |
|---|---|---|
| Remove the tool (and the job tools) | −4.0 [−8.0, +0.1] | −8.9 [−15.9, −1.7] |
| Remove only the job tools | +1.2 | +2.6 |
| Add reminders at 25/50/75/90% of the time | −5.5 [−10.7, −0.7] | −10.6 [−17.9, −3.7] |
| Add a reminder when CPU or GPU use is under 50% (12 h, on top of the time reminders) | −7.8 [−13.9, −1.7] | −10.0 [−20.4, +0.9] |

The first two rows together point at the tool, but no arm removes it alone.
The authors suggest the reminders distract.

**This qualifies the wall-clock section above, where pushed perception worked
and pulled perception mostly did not.** The two measure different things.
[[literature/papers/wang2026clock]] scored keeping to a 15-minute budget, with
a 27B model and a line on every tool result. This one scores the work, over a
day, with a much stronger model and a separate message that interrupts. Its
base also keeps one push, at the end of each turn.

Rule (our inference): put time left where the agent already looks, such as a
tool result or a turn boundary, and make it queryable. Do not interrupt a
working session with status messages, above all not to keep hardware busy.

Limits: one model, 3–4 seeds, no correction for the number of contrasts, the
authors' own harness. Credibility 3.

## Open questions

- How noisy can the state estimates be before the benefit collapses?
  (Thm. 1 bounds the *rate* of the interface; real token accounting
  drifts.)
- Does proprioception help at scopes beyond the context window —
  disk, wall-clock, API spend — where the ledger is cheap but the
  action space (pause, delegate, downscale) is coarser?
- Adversarial surface: a dashboard the agent trusts is a prompt-
  injection target ([[concepts/verified-memory-writes]] adjacent).
