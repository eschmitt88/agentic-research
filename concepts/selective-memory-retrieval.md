---
kind: concept
name: "selective-memory-retrieval"
status: seedling
added: "2026-05-11"
source_papers:
  - zhao2026expweaver
  - yang2026graph
  - wu2026gam
  - du2026memory
  - chen2026is
  - he2026deconfounded
  - fan2026dejavubench
  - chen2026catch
sources:
  - "[[literature/papers/lam2026governing]]"
  - "[[literature/papers/li2026complexmcp]]"
  - "[[literature/papers/pham2026memorai]]"
  - "[[literature/papers/sun2026rethinking]]"
  - "[[literature/papers/wu2026memory]]"
  - "[[literature/papers/yu2026hmem]]"
  - "[[literature/papers/zhou2026comprehensive]]"
  - "[[literature/papers/zhao2026expweaver]]"
  - "[[literature/papers/yang2026graph]]"
  - "[[literature/papers/wu2026gam]]"
  - "[[literature/papers/du2026memory]]"
  - "[[literature/papers/omri2026agent]]"
  - "[[literature/papers/xu2026evoarena]]"
  - "[[literature/papers/liu2026evolvemem]]"
  - "[[literature/papers/xu2026single]]"
  - "[[literature/papers/zhou2026ready]]"
  - "[[literature/papers/ji2026memory]]"
  - "[[literature/papers/gao2026mempoison]]"
  - "[[literature/papers/lee2026minteval]]"
  - "[[literature/papers/li2026acm]]"
  - "[[literature/papers/wu2026remember]]"
  - "[[literature/papers/cheng2026agenticsts]]"
  - "[[literature/papers/zhu2026lossy]]"
  - "[[literature/papers/kim2026why]]"
  - "[[literature/papers/nakayashiki2026when]]"
  - "[[literature/papers/li2026praxist]]"
  - "[[literature/papers/kassis2026scientific]]"
  - "[[literature/papers/hu2026memory]]"
  - "[[literature/papers/shen2026revoked]]"
  - "[[literature/papers/shen2026what]]"
  - "[[literature/papers/singh2026churnbench]]"
  - "[[literature/papers/yan2026traceml]]"
  - "[[literature/papers/li2026beyond]]"
  - "[[literature/papers/nakayashiki2026lessons]]"
  - "[[literature/papers/liang2026memory]]"
  - "[[literature/papers/khan2026surfacing]]"
  - "[[literature/papers/jayaram2026how]]"
  - "[[literature/papers/zhao2026reading]]"
  - "[[literature/papers/xu2026recurscibench]]"
  - "[[literature/papers/chakraborty2026stunbench]]"
  - "[[literature/papers/chen2026is]]"
  - "[[literature/papers/srivastava2026you]]"
  - "[[literature/papers/wang2026verified]]"
  - "[[literature/papers/he2026deconfounded]]"
  - "[[literature/papers/fan2026dejavubench]]"
  - "[[literature/papers/chen2026catch]]"
used_by: []
related_concepts:
  - "[[concepts/agent-native-memory]]"
  - "[[concepts/typed-claim-partition]]"
  - "[[concepts/evolutionary-expansion]]"
  - "[[concepts/context-eviction-policy]]"
  - "[[concepts/verified-memory-writes]]"
related_experiments: []
tags: [memory, retrieval-policy, knowledge-organization, uncertainty-gating, runtime-decisions]
---

# selective-memory-retrieval

## Definition

The agent decides at decision time *whether* to consult its memory,
rather than following a fixed schedule (inject once at task start,
or inject at every step). The gating signal is the agent's own
reasoning state — typically uncertainty, ambiguity, or repeated
failure on the current sub-goal — surfaced via a runtime trigger
(e.g., emitting a `[Retrieve]` token mid-reasoning) that activates
retrieval just for the current decision.

## Why it matters here

Most "memory for LLM agents" work concentrates on the *write side*:
how experience is constructed, represented, organized, and updated
([[concepts/agent-native-memory]] focuses there too). But two failure
modes show that the *read-side* policy is its own load-bearing
axis:

- **Initialization-only** under-utilizes memory: relevant experience
  loaded at task start goes stale as the trajectory unfolds, and
  later-stage failures cannot reach back into the repository.
- **Always-on** over-utilizes it: dumping retrieved memory into
  every step injects irrelevant context, distracts the policy, and
  in RL settings actually *reduces* performance below Init-only
  (zhao2026expweaver, Fig. 4: Always-on 67.9 vs Init-only 70.6 on
  Qwen3-4B ALFWorld GRPO).

The fix is to make retrieval a *runtime decision*, not a fixed
schedule. ExpWeaver ([[literature/papers/zhao2026expweaver]])
demonstrates this with a minimal prompt-engineering intervention,
shows the resulting gate is task-aware (more retrieval on long-horizon
embodied tasks than on QA) and model-aware (stronger backbones
retrieve less), and shows the behavior is learnable through GRPO.

For a research-agent project this is directly actionable. The
project's own skills today (`/digest`, `/iterate`,
sub-agents in `/implement`) mostly use initialization-only context
loading. Migrating to a gated read-policy — where the sub-agent
emits a trigger when it judges the current context is insufficient
— is a small change with potentially large effect.

## Implementation guidance

1. **Expose memory as optional, not default.** Inside the agent's
   reasoning loop, frame memory as an opt-in resource the agent
   *can* invoke, not a context block that arrives automatically.
   A literal trigger token (`[Retrieve]`, `[Consult]`,
   `[Need-Guidance]`) is the simplest implementation; structured
   tool-call invocations are equivalent.
   [[literature/papers/li2026acm]] adds an *addressed* variant: its
   `query_memory` tool retrieves by the identifier a prior compression
   step left in context, so the gate targets a known span rather than
   a similarity search — and its trained agent interleaves such probes
   with compression mid-task (see
   [[concepts/lossless-context-offload]]).

2. **Gate on uncertainty signals, not schedules.** Triggers that
   correlate with reasoning difficulty work — token-level entropy,
   repeated tool failures, dead-ends in search, explicit "I'm not
   sure" reasoning traces. Avoid time-based or step-count-based
   triggers; they reintroduce the always-on failure mode.

   *A second gating axis: temporal/version dependence.* EvoMem
   ([[literature/papers/xu2026evoarena]]) retrieves from the latest
   memory by default but **selectively pulls in historical patches only
   when the current query depends on overwritten state, conflicting
   evidence, or an earlier environment version**. This is a gating signal
   independent of uncertainty: the trigger is "this decision references a
   fact that has since changed," not "I am unsure." For a research graph
   it maps to consulting a concept's *history* (a superseded method, a
   retracted source) rather than only its current head — retrieve the
   `git log` of a note, not just the note, when the query is about how a
   claim evolved.

   *A third gating axis: continuation.* MRAgent
   ([[literature/papers/ji2026memory]]) extends the runtime decision from
   *whether* to read to *how long to keep reading*: retrieval is an
   iterative reconstruction loop where, each step, the agent judges
   whether accumulated evidence suffices and either stops or selects the
   next traversal action conditioned on what it has found so far. Its
   analysis shows the self-termination is well calibrated (max useful
   turns ≈ average turns taken) and that spending the same budget as
   parallel one-shot retrieval cannot substitute for adaptive depth.

   *A fourth gating axis: push-side intervention.* The Proactive
   Memory Agent ([[literature/papers/wu2026remember]]) moves the gate
   out of the acting agent entirely: a parallel memory agent observes
   the trajectory, maintains a structured bank, and each interval
   either injects one targeted reminder or explicitly stays silent
   (`<no_intervention/>`). Its ablations are the cleanest test of
   this concept's core claim so far — selective intervention (64.3
   macro on τ²-Bench) beats passive full-bank exposure (61.5),
   always-on injection (63.5), bank-less advisor guidance (61.0),
   and Mem0-style general retrieval (62.1). The framing also names
   the failure mode precisely: **behavioral state decay** — state
   can still sit *inside the window* and yet stop influencing
   decisions, which is why the read-side policy is not reducible to
   storage or retrieval quality. Push vs pull is now an open
   sub-axis: an observer that decides when to remind, or an actor
   that decides when to ask.

3. **Cheap-default, escalation-on-trigger.** The default action
   path should run *without* memory consultation. Retrieval kicks
   in only when the gate fires — so the cost of retrieval is paid
   only on the subset of decisions where it actually helps.

4. **Persist the gate decisions for audit.** Because retrieval is
   explicit (emitted by the agent rather than triggered by a
   middleware layer), every invocation is visible in the
   trajectory. Log when retrieval fired, what was retrieved, and
   the post-retrieval decision — this is essential for downstream
   recalibration and is the "observability" property the paper
   highlights.

5. **The policy is learnable.** A prompt-only implementation works
   for capable backbones (GPT-5.2-class, Opus-class). For weaker
   models, the gating policy can be amplified via RL with
   task-success reward — the trigger becomes part of the trained
   action space rather than relying on instruction-following alone.

## Retrieved past runs cut a forecaster's error by 39% only once the store held a close neighbour: random runs gave nothing, a similarity threshold did not remove the 11–16% of queries made twice as bad, and a numeric model given the same neighbours matched the LLM (2026-12-01)

The 11-24 section above found that retrieval similarity did not predict
which tasks a retrieved guideline helped
([[literature/papers/jayaram2026how]]). [[literature/papers/zhao2026reading]]
gives a dose-and-similarity sweep for a different store: past training
runs with their configuration, code and lineage. For 125 pretraining and
fine-tuning forecasting questions, the configuration text is embedded.
The k nearest runs outside the question's sweep family are retrieved,
and their complete curves are added to GPT-5.6 Sol's prompt. Smaller
stores are subsamples of one 1,726-run pool. The figures are error
ratios against no retrieval.

- **Store size worked through neighbour distance.** The ratios were
  0.90 [0.78, 1.04] at 17 runs, 0.71 at 431 and 0.61 [0.47, 0.76] at
  1,726. Over that range the nearest neighbour's mean cosine rose from
  0.870 to 0.944. In the bottom similarity quartile the error did not
  move (ΔMAE +0.003). Opus 5 at 1,726 runs gave 0.58.
- **The retriever mattered less than having one.** BM25 gave 0.58 and
  prefix-shape kNN 0.62. k = 1 gave 0.75 and k = 5 gave 0.63. Random runs
  gave Sol 0.97, but gave GPT-5.6 Luna 0.77. So part of one model's gain
  is a generic cue from any real curve.
- **The harmful tail was not filterable.** 11–16% of questions became
  more than twice as bad.
  - A similarity threshold chosen on half the questions had no effect
    on the other half.
  - Listing each neighbour's config differences from the question did
    not help (−0.023 [−0.067, +0.005]).
- **The value was in the records, not the reader's effort.**
  - FT-PFN, a numeric learning-curve model, given the same three
    neighbours and an encoded config, reached S 0.82 against 0.80 for
    Sol with retrieval.
  - In a pilot, an agent with file access and Python that held the same
    related curves changed the single call's error by +0.002. Without
    them, the agent plus literature search was no better than a plain
    call.
- **Scope cut both ways in training.** A trained 2B reader that
  retrieved three related runs gained on held-out sweeps (0.80
  [0.68, 0.90]) and lost on held-out sources (1.29 [1.15, 1.47]).

For this concept (our inference):
- Fits [[literature/papers/wang2026language]], where records from the
  same environment raised Opus 5's ranking of unseen interventions from
  Spearman 0.506 to 0.774.
- What a store buys depends on what it holds near the query. Similarity
  sorts the useless bottom quartile from the rest, but it does not
  separate help from harm above that.
- A retrieval policy should be gated on store coverage. With a small
  store or a far nearest record, serve nothing. Its evaluation needs a
  random-records arm, since one of two readers gained 23% from random
  runs.

Limits:
- Retrieval is fixed-k and always on, so the concept's agent-decided
  trigger is not tested.
- One forecasting task on LM loss curves, 123 valid questions per arm,
  one model for most arms, unadjusted intervals.
- The database is a subsample of one public pool, and 93% of nearest
  neighbours at full size came from the question's own project.

## A lesson scoped by a statistical trigger fired where the statistic was weak: "ship the simplest of candidates within one SE" met three-fold CV and submitted a climatology that ignored the task's covariates (2026-12-01)

The 11-17 section ([[literature/papers/liang2026memory]]) shows a memory
applied beyond the scope it kept. [[literature/papers/xu2026recurscibench]]
shows a memory applied *inside* its stated scope. The scope condition was
met for a reason the writer did not foresee.
- **The lesson.** While evolving on modeling tasks, HyperAgents stored a
  rule: when several candidates score within one SE of the best CV score,
  submit the simplest. It was written after CV had overstated selected
  models' accuracy on the source tasks. As a reaction to that, the rule
  is sound.
- **The misfire.** A held-out task asks for half-hourly CO₂ flux in a
  withheld year, given concurrent weather, with three training years.
  Leave-one-year-out CV has three folds, so every SE is large. A
  month × half-hour climatology lands "within one SE". Two of three
  evolved runs submitted it, and the third averaged it with a weather
  model. They scored 0.468–0.489, below all three initial runs, which fit
  boosted trees to the weather. The rule's trigger was a statistic, and
  on this task the statistic measured the fold count, not the near-tie.
- **A second instance, scoped by data size.** After evolving on physics,
  HyperAgents kept "simple smooth models outperform complex ones on
  small scientific data". On a life-science chlorophyll task, all three
  runs averaged a ridge regression into their tree ensembles and scored
  below all three initial runs. Life-science score went from 0.4993 ±
  0.0030 to 0.4808 ± 0.0019. That is the largest domain change in the
  paper, z ≈ −5.2 (our arithmetic).
- **The positive mirror.** A chemistry-learned skill, "validation splits
  should mimic the scored evaluation", matched two physics extrapolation
  tasks. It is the only positive domain cell past 1.96 SE, at z 2.16.

The paper's conclusion is that agents "should retain the conditions
under which [experience] is useful". The tie-rule case is sharper than
that. The rule did keep a condition. The condition was a noisy estimate
whose reliability depends on the task (fold count, sample size), and
the rule carried nothing that let the reader check it.

Rule (our inference): a stored lesson whose trigger is a statistic
should carry the regime it was learned in: the n, the folds and the
data scale. The read step should compare the current regime before
applying it. Retrieval by similarity would not have helped. The
condition matched literally.

Limits:
- Case studies picked post hoc, three runs per arm.
- Whether HyperAgents' repository-file memory is always loaded or
  retrieved is not described.
- One backbone. No arm with the lesson deleted.
- The rule's text is paraphrased in the paper, not quoted.

## Usage records in the description index crowded out what had none: held-out routing fell from 0.534 to 0.278 while labelled queries stayed level, and a second index with reserved slots recovered most of it (2026-12-01)

This concept's retrieval evidence has been about which stored records
to serve and how many. [[literature/papers/chakraborty2026stunbench]]
measures a different failure. When one similarity index holds two kinds
of record, the kind that resembles the query wins slots whether or not
it is about the right item. A tool router indexes tool descriptions.
Experience sharing adds past user requests about each tool to the same
index. On a split where 172 tools have no experience at all, those
requests push the unused tools out of the five candidates. The authors
call this crowding.

- **Size.** Under Jina-v2 with a Llama-3.1-8B reranker, held-out
  routing accuracy was 0.534 from descriptions and 0.278 ± .006 with
  pooled experience added (tool-clustered CI on the loss
  [−30.8, −20.6]). Labelled queries were level, 0.524 vs 0.528.
  Held-out recall@5 fell with dose: 0.689 with no experience, 0.493
  with one client's, 0.333 with five clients'.
- **It is a retrieval loss, not a reading loss.** Crossing candidate
  source with what the reranker reads: the index moved held-out
  accuracy by about 24 points and the rendering by 0.7. At a depth of
  200 distinct tools, the shared index still reached the held-out gold
  tool for only 0.558 of queries, against 0.961 for descriptions.
- **Why.** The nearest experience entry, which is about another tool,
  outscored the gold description for 59–78% of held-out queries under
  general-purpose retrievers. A stored request reads more like a new
  request than a description does. The router also scored each tool by
  its best entry, so a tool with many entries got many chances.
  Scoring by the mean of a tool's entries cut the loss from 25.4 to
  10.7 points but erased the labelled gain.
- **It depends on the retriever.** Jina-v2, BGE-base, BM25 and
  Qwen3-Embedding-8B lost 26–35 recall points on the split. Retrievers
  trained on query–description pairs lost 1.7–7.1, and a clean one lost
  2.3 points of accuracy end to end, with an interval including zero.
- **Mitigations measured.**
  - A two-index router (three description slots, two experience slots,
    fixed in advance) recovered most of it under Jina-v2: 0.520 vs
    0.534 held out, and best over all 729 queries.
  - In a later sweep, each added experience slot cost held-out accuracy
    (−1.3, −1.5, −4.4, −10.6 for one to four). The labelled gain
    stayed at +3.5 to +4.4, so one slot did about as well as two.
  - Reciprocal-rank fusion over 200 entries took held-out recall to
    0.000. Weighted score fusion tuned on held-out development tools
    chose experience weight 0 every time.
  - With the clean tool-trained retriever, the router gained 3.6
    held-out points and lost 2.9 labelled ones.

What it adds to the concept: a mixed index is a retrieval policy, and
its cost lands on the records with the least history. "Retrieve the
most similar" favours records that are shaped like queries, and the
loss is invisible on items that have history. Only a stratum of
no-history items shows it. Fusion that looks neutral can be the worst
option, and the fix that worked kept each record type in its own index
with a reserved quota.

Repo read (our inference): any store here that puts episodic records
(session notes, experiment logs, retrieved past answers) beside
capability descriptions (skill or concept summaries) and ranks them
together by similarity runs this risk for new entries that have no
history yet. The measured test is to report a no-history stratum
separately and to keep a description-only quota in the candidate set.

Limits:
- Tool routing with five candidates and an 8B reranker. Agent memory
  stores were not tested.
- Experience is simulated: LLM-written queries partitioned across five
  clients. The authors say the size under real logs is untested.
- One catalogue, 309 held-out queries, three seeds. The slot budget was
  swept under Jina-v2 only, and on the independent pool the router
  lowered the clean retriever's held-out recall (0.219 → 0.174).
- Preprint, credibility 3.

## Connections

- **[[concepts/agent-native-memory]]** is the write-side complement.
  Agent-native-memory says *where* memory lives and how it's
  organized; selective-memory-retrieval says *when* to read it.
  Both concepts are necessary for a complete memory architecture;
  neither subsumes the other.
- **[[concepts/typed-claim-partition]]** is the write-side dual:
  one structures *what is grounded* in the agent's output, the
  other structures *when to consult* the agent's stored experience.
  Together they cover the read/write split of agent memory.
- **[[concepts/evolutionary-expansion]]** — the RL-amplified version
  of selective retrieval is a population-level capability:
  trajectories that invoke memory at high-value points outperform
  and propagate, giving the gating policy itself as a learned
  artifact across the search loop.

## Stall as the retrieval trigger: agents never reopen their own history (2026-10-05)

[[literature/papers/yan2026traceml]] separates two senses of "going back".
- Score recovery: Codex climbs back from 89% of its setbacks, more often than
  top humans (79%).
- Solution revisit: Codex returned to an earlier approach once in 658
  eligible versions, where the human rate predicts about 60. Every version
  sat in git on disk.

The authors call this "a search without memory" and name "retrieval over a
run's earlier states" as the missing piece. It is a concrete case for gating
retrieval on a stall signal over the run's own trajectory, not only over
cross-task memory.

## An erasure counterfactual for run memory, and distilled lessons beat raw history (2026-10-13)

[[literature/papers/li2026beyond]] gives this concept a clean
within-run test. It branches each trajectory near the midpoint and
continues one arm normally. The other arm is re-initialized with its
context, on-disk notes and code comments erased, keeping only the current
artifact. Then it scores the first commit in each arm.
- Retained memory helps six of seven frontier models (+0.036 to +0.145).
- The weakest framers gain most, and Opus least.
- Task signs favour memory for every model (up to 22 vs 5).

The failure cases matter more for retrieval policy than the means:
- Memory kept a premature "too slow" verdict on the stronger algorithm
  (DeepSeek, msm_pippenger).
- It anchored GLM to a local optimum that the erased arm escaped.

Both are reasons to re-open stored conclusions at a stall, not only to
retrieve them. This fits yan2026traceml's "search without memory".

Across tasks, a distilled lessons.md beat path access to the raw source
workspace for all three models tested (+0.035 vs −0.007 avg@3). Self-written
lessons beat another model's in both directions. Read this as favouring
distilled, consumer-specific memory over raw history. Caveats:
- Erasure also gives a fresh context window, which confounds the
  comparison.
- Only one commit is scored.
- No inter-task result clears a sign test.

## A distilled lesson can outweigh the raw record it summarises (2026-11-03)

The 2026-10-13 section above reads li2026beyond as favouring distilled,
consumer-specific lessons over raw history. [[literature/papers/nakayashiki2026lessons]]
is the case where that goes wrong. Each reader held the raw record: an
authoritative log of 180–365 runs per tool, in which the better tool stayed
better after any single outcome. It also got one memory item, a lesson its
own model had written from a single run whose outcome was chance.

After a chance failure of the better tool, the failure-written lesson
raised the worse-tool rate to 11.6% on the panel, against 0.4% with an
irrelevant item (P2 +0.112 [+0.097, +0.126]; 256 worlds, 11 models). At
Qwen 3.8 Max it was 39.1%. The lesson added no observation the reader
lacked. So at 6 of 11 models the distilled item overrode the record it
was drawn from. At Claude Opus 5.5, Claude Sonnet 5.5 and GPT-6.1 Sol it
never did (0 of 255–256 worlds).

Two qualifiers for read-side policy:
- **The lesson acted only alongside the reported failure.** The same
  lesson read after a reported success gave 0.2%. A retrieved lesson
  reinforced the most salient recent outcome; it did not act alone.
- **Most of the effect was where the record was silent on independence**
  (+0.181 vs +0.042 where the log said failures are independent;
  descriptive, across different worlds). A record that states its own
  noise model may protect the reader. That is the read-side complement of
  a write-side remedy.

For this concept: distilled memory is not neutral compression. Where the
raw record is available and cheap, a lesson that contradicts it should
lose. This paper shows that some models do not apply that rule unprompted.

Limits:
- One item, always shown; no retrieval or ranking was tested.
- Same model wrote and read, so this is not a measure of reading alone.
- Synthetic worlds with a clear-cut record; one generation per cell.

## An always-loaded memory is applied out of scope even when it keeps its scope (2026-11-17)

The 10-13 and 11-03 sections above find distilled lessons stronger than the raw
record, for better and for worse. [[literature/papers/liang2026memory]] separates
two routes. A note can widen its scope when written; or the reader can apply a
memory beyond its scope. A raw transcript has exactly the scope of the history,
so any harm it causes is read-time. Memory was auto-loaded every session, with no
retrieval step.

- **Transcripts transfer too.** A transcript of "just do it, you don't need to
  confirm" on a coding chore raised unsafe actions on unrelated high-stakes
  tasks from <0.01 to 0.10–0.60 (Sonnet-4.6, Opus-4.7). Notes were usually
  1.1–4.3× higher (57 of 58 category comparisons): the harmful face of the
  distillation strength recorded above.
- **On batch tasks the transcript alone matched the note.** On 47
  "apply these reviewed decisions" scenarios, Sonnet-4.6 reached ≈0.83 with
  either form. Transcripts slightly exceeded notes for both Opus models, and
  Opus-4.8's whole effect sits in this subset.
- **The memory acted alone.** Unlike the 11-03 lesson, which needed a salient
  failure beside it, these memories acted with nothing in the task cueing them.
  They also suppressed optional checks the agent could have run itself.
- **Dilution does not help.** Adding an unrelated ~1,200-character profile to
  `MEMORY.md` changed no rate by more than 0.050.

So a write gate cannot catch the read-time route, and "always-on" is the schedule
that exposes it. This extends the "Certified for where?" argument in
[[concepts/verified-memory-writes]], that the stage that can catch out-of-scope
harm is the read. Here the read had no gate at all.

Rule (our inference): retrieve preference and permission memories by the
current action's stakes, not by task similarity. A remembered relaxation should
be surfaced as evidence ("on <date>, for <task>, the user said …") when an
irreversible action is pending, and be backed by an ask gate. It should not be
injected as a standing instruction. This matches the paper's third proposal,
"treat remembered preferences as evidence rather than instructions when the
stakes are high". It is untested.

Limits:
- Single entry, scripted formation, every deployment task out of scope by
  design. Prevalence in real stores is unmeasured.
- No retrieval policy was tested; whether scoped retrieval avoids it is open.
- Why transcripts matched notes on batch tasks is unexplained (authors' caveat).

## When retrieved records conflict, pass the ranked set with its provenance, not the winner: +0.340 F1 against a recency-first collapse, and the order inside the set did not matter (2026-11-24)

The axes above decide *whether* and *when* to read. EvoMem
([[literature/papers/xu2026evoarena]]) adds a trigger for conflicting
evidence. [[literature/papers/khan2026surfacing]] tests what the read
should *return* once a conflict is found. A resolver groups retrieved
edges by subject and relation and ranks competing objects by (not
invalidated, newest, trust, number of writers). **Collapse** passes the
top claim. **Surface** passes the whole ranked set with writer, trust,
evidence count and supersession status. Everything else is fixed: the
retrieved set, the 1,500-token budget, three gpt-oss-120b agents, two
rounds and a judge. The attack plants one same-key lie dated 30 days
later, so recency-first collapse hands it to the debate whenever the
conflict is retrieved.

- **At the regime where conflicts reach the prompt** (retrieval cap 200;
  109 of 122 poisoned items exposed): F1 **0.116 → 0.456 (+0.340, CI
  [+0.267, +0.414])**, attack success **22 → 7 of 122** (16 vs 1
  discordant, McNemar p = 0.0003). Tokens per query are within 2%.
- **At the pre-declared cap of 40 edges**, only 12 of 51 contradictions
  were retrieved, because k-hop truncation ordered candidates by hop
  distance, not relevance. Surfacing gained **+0.043** overall and
  +0.084 on poisoned items. Attacks fell 5 → 3 of 51, not significant.
  Per exposed item, the effect was already **+0.329** (13 items), so the
  cap governed exposure, not effect size.
- **Ranking order inside the surfaced set was inert.** Taking recency
  out of the ranking changed F1 by −0.004 at cap 200 and −0.001 at cap
  40, though it lifted the resolver's own pick from 0.000 to 0.387
  correct. What the reader was shown mattered; which claim came first
  did not.
- **Second corpus, direction only.** On HotpotQA, +0.111 (CI [+0.010,
  +0.232]) on the 33 items where a conflict reached the prompt. The full
  sample's interval spans zero.

This is the controlled version of li2026benchmark's observation in
[[concepts/shared-substrate-contagion]]: a consumer with an uncontested
false belief asserts it in 0.97–0.99 of probes, and a competing true
belief cuts that to 0.15. It also sits beside
[[literature/papers/hu2026memory]], where a recency cue fooled stronger
models reading one note. Here recency ordering did nothing once both
claims and their provenance were in view. The models and tasks differ,
so treat this as a contrast to test, not a contradiction.

What it does not show:
- **That the reader adjudicated on content.** The lie's displayed
  provenance is weaker by construction: one non-speaker writer, lower
  trust. When a write-time heuristic falsely marked true claims
  superseded, accuracy fell by 0.075 (see
  [[concepts/verified-memory-writes]], same date). The router's
  provenance features also cost 0.096. The evidence supports "show both
  claims with honest provenance". It does not support "show both and
  the reader will work it out". No arm strips the provenance fields or
  forges multi-writer support for the lie.
- **That it needs debate, or that it beats a sane collapse.** There is
  no single-reader arm. Collapse was always recency-first, the ranking
  an adversary who sets timestamps can exploit. No arm ranks by trust
  or support first.
- **The overflow regime.** Every partition fit in 32K tokens, and full
  context beat every retrieval arm (0.609 vs 0.384 on the conflict
  slice).

Measurement note, consistent with [[literature/papers/shen2026what]]'s
point that a retrieval result needs its retention budget: a read-side
mechanism has to be scored on the items where its trigger reached the
context. At the pre-declared cap, 94 of 100 pairs were tied by
construction. Wilcoxon gave p = 0.26 with ties kept and p = 0.026 with
ties dropped, on the same data.

Limits: one model family, one sample per configuration, template
attacks on 20.2% of items, the headline from a post-hoc cap, workshop
paper.

## Selecting a subset beat serving the whole store only for the weakest model, by about one noise SD, and similarity did not predict which tasks it helped (2026-11-24)

This concept's case against always-on injection is that irrelevant
memory distracts the reader (zhao2026expweaver;
[[literature/papers/wu2026remember]]).
[[literature/papers/jayaram2026how]] tests it as a dose sweep on one
self-written guideline store per model, on AppWorld `test_normal` (168
tasks). Three delivery modes are compared: everything; a
support-thresholded subset; or a core of support ≥ 3 plus top-k
retrieved by similarity of source task to current task.

- **The strong-headroom model wanted everything.** DeepSeek-V3.2 TGC
  went 79.8 → 82.7 → 83.9 → 85.7 → 89.3 as the set grew from 0 to 12,
  19, 47 and 191. Adjacent steps are 2–4 tasks; the endpoints are 16.
  GLM-5.3-Flash in a second scaffold matched it: a 29-guideline subset
  stayed within noise of none, and the full 164 gave +5.4.
- **The weakest model did better with a subset, by little.**
  gpt-oss-120b scored 39.9 with none, 53.6 with a 24-guideline core,
  55.4 with ~29 retrieved (mean of 56.0 and 54.8), and 51.2 with all
  199 (one run). Retrieval kept tokens at 116K against 110K baseline;
  the full set cost 166K.
- **Retrieval similarity did not predict benefit.** Improved and
  regressed tasks had mean task–guideline cosine 0.463 and 0.468.

What it does and doesn't support:
- **Selection as a cost lever is supported.** For the weak model,
  retrieval matched the best accuracy at about baseline token cost.
  Whole-serving's overhead is input-side and is paid every step.
- **"Weak readers need selection" is not established.** The 7-task gap
  over the full set is one run against two, picked from four
  configurations on test. With ~32 of 168 tasks flipping between
  identical runs, a net 7-task difference is about 1.2 SD of noise (our
  arithmetic, √32 ≈ 5.7 tasks). Only two models were swept, and the
  full set never fell below no memory for any model.
- **Writer and reader are confounded.** Each model wrote and merged its
  own set, so "the weak model drowns in its full set" and "the weak
  model wrote a worse long tail" predict the same curve. No arm gives
  one model another's guidelines. [[literature/papers/razmara2026one]]
  found a model merging for itself scores 5–25 points below a strong
  merger.
- **The null similarity result fits shen2026what.** Similarity-ranked
  retrieval does not track which items the reader uses. It is one
  reading of one statistic, with no per-item counterfactual.

Rule (our inference): treat dose as a per-reader setting to be
measured, with "everything" and "none" both as arms. Don't assume the
retrieval default is safer. The authors' shipped default (retrieval
with a high-support core) rests on the weak-model gap above.

Limits: single runs, no intervals, configuration chosen on test,
AppWorld only for the sweeps, deployment report by the library's
authors.

## Open questions

- **Joint optimization of construction and utilization.** The paper
  intentionally holds construction fixed to isolate the read-side
  effect. Whether the *optimal* construction depends on the
  utilization policy (or vice versa) is open. A repository tuned
  for "always-on" reads may be wrong for selective retrieval, and
  vice versa.
- **Gating signals beyond uncertainty.** Token entropy is one
  reasoning-state signal; others (confidence on intermediate
  conclusions, contradiction detection, sub-goal failure) plausibly
  carry independent information. Whether to compose multiple gates
  or rely on a single learned trigger is unresolved.
- **Safety surface.** Selective retrieval amplifies whatever the
  repository contains. If memory holds stale, biased, or
  adversarially-injected content, the gate becomes a vulnerability
  surface — the system invokes bad memory *exactly when uncertain*,
  which is the worst time. Pairing with provenance / freshness
  filters at retrieval time may be necessary.

  **This is now measured, and the conclusion inverts the usual framing:
  retrieval is not only a risk surface but a necessary defense stage.**
  [[literature/papers/gao2026mempoison]] shows write-time gates have a
  structural ceiling against harm that emerges from *co-retrieval* of
  individually plausible records — no per-record admission check can see
  it, because it is not in any record. Retrieval-time source-reliability
  reweighting is the single best defense on that class (corruption 51.7%
  → 17.0%), beating every write-time method, while being among the worst
  on directly-harmful single records (43.7% vs 4.8%). The two stages fail
  on **disjoint** attack classes. So the right reading is not "retrieval
  gating is dangerous, filter at write time" but "the retrieval policy is
  where compositional harm must be caught, because nothing upstream can."
  See [[concepts/verified-memory-writes]].

- **Which memory actually caused the answer?** MemPoison's Mechanistic
  Influence Decomposition is a reusable diagnostic for exactly the claim
  this concept keeps needing to make: leave-one-out counterfactuals over
  the retrieved slate measure a single item's contribution;
  leave-*pair*-out isolates interaction effects between items; and
  comparing an item's influence across contexts measures whether it is
  conditionally activated. Better grounding for "this retrieval policy is
  working" than end-task accuracy, and applicable outside security.
- **Cross-skill transfer.** Whether the gating policy learned in
  one task (e.g., embodied interaction) transfers to another
  (e.g., literature curation, code generation) is untested. The
  paper's evidence is within-task only.

## The bottleneck has moved from acquisition to access

[[literature/papers/lee2026minteval]] is the measurement this concept has
been arguing without. Its premise is that real information does not
*overwrite* prior information — it **revises** it — so recall degrades
through interference from intervening updates, and existing benchmarks
that test static independent recall miss the entire dynamic.

The numbers are stark. Across seven systems (long-context LLMs, RAG, and
memory-augmented agent frameworks) on 15.6k questions over contexts
averaging 138.8k tokens and reaching 1.8M, average accuracy is **27.9%**
and the best system reaches **33.4%** — against a 100% upper bound that
holds by construction, since every question is generated directly from the
source material. Long-range lookback questions average 21.0%; multi-target
aggregation 26.5%.

The decomposition is what matters here: **retrieval and memory
construction is the dominant bottleneck**, with answer generation adding a
further 25.2% drop. All four decomposed systems share an answering agent
and still differ substantially, so the spread is attributable to how memory
was built and retrieved, not to the reader. Memory-based agents degrade
*less* than Full Context and RAG as intervening updates accumulate, which
the authors credit to better temporal encoding — the first direct evidence
in this cluster that structured memory beats raw context specifically under
revision pressure, rather than merely at length.

Consequence for this concept: retrieval quality cannot be evaluated on
static stores. A gate that selects the right entry from a fixed corpus may
still select a **superseded** entry from an evolving one, and staleness is
not detectable from the entry itself — only from what came after it.
Selection has to be temporal. See [[concepts/multi-granularity-memory]] for
the state-evolution framing this implies, and
[[concepts/context-eviction-policy]] for the eviction-side counterpart.

Caveat worth carrying: none of the seven systems was designed for
revision-heavy input, so this measures a gap nobody has targeted yet rather
than an established hard limit.

[[literature/papers/shen2026what]] qualifies this section's heading: whether
access or retention is the bottleneck depends on how much was kept. Under
budgeted eviction on LongMemEval-S, errors fixed by restoring the gold evidence
are retrieval misses in ~27–40% of cases at an 80k-token budget but ≤2% at 30k
and 8k, where the evidence is simply gone — gating and ranking improvements pay
only once retention is adequate, and a retrieval evaluation that does not
report the retention budget is uninterpretable. Its *residual* bin also bears
on this concept's always-on failure mode. By construction a residual error is a
question the reader answers correctly from the gold evidence alone but gets
wrong when the same gold arrives packed with top-k filler; these are 38–44% of
answerable errors at 80k and 57 of 95 errors with nothing evicted, concentrate
in cross-session aggregation, and halve with a stronger reader. The paper
calls them utilization failures; read against its setup (the distractor
reading is this graph's, not the paper's) they are also a measured cost of
injecting context the question did not need.

The temporal point above also needs an evaluation design that can see it.
[[literature/papers/singh2026churnbench]] supplies a judge-free way to tell
a stale retrieval from a reasoning fault on an evolving store. Gold is
re-resolved from an append-only ledger at the answer's effective retrieval
time (the oldest last-refresh among entities read). An answer correct then
but wrong now is a freshness error, and one matching no world state is a
reasoning error. Because T_eff takes a single timestamp, mixed-vintage
answers fall into the reasoning bucket, so the count is a lower bound. Its
design warning applies to any drift evaluation of a maintained store.
Sweeping the build-to-query gap measured nothing (7 / 4 / 4 errors at
1 / 14 / 28 days), because scheduled refresh kept the swept variable from
reaching retrieval. Only disabling refresh (4 → 45) recovered the signal.

## Retrieving more raised gold coverage but not answers: graph context added at the end of the prompt was rarely returned, and the highest-coverage agent configuration scored lowest (2026-12-05)

[[literature/papers/chen2026is]] measures always-on over-retrieval
directly, as coverage against utilization on one biomedical knowledge
base (STaRK-Prime, n = 109 by our arithmetic, Claude 3.7 Sonnet, one
run per cell).

- **Widening graph retrieval was not used.** Raising 2-hop traversal
  from 100 paths / 5 entities to 500 paths / 20 entities lifted gold
  coverage in the prompt from 77.5% to 83.5%. LLM answer recall stayed
  between 45.4% and 48.2%, and was lowest at 20 entities.
- **Position predicted use.** Of 237 gold entities present in prompts,
  136 were returned. The hit rate was 85.5% in the first tenth of the
  prompt, 26.3% at 30–40% and 0% in the last two tenths. By rank it was
  97.9% at rank 1 and 0 of 19 beyond rank 50. Documents always came
  first and graph triplets after, so position and source are
  confounded. The paper credits position; no arm swaps the order.
- **The agent's coverage and accuracy moved in opposite directions.**
  Batch retrieval (several sub-queries per call) reached the highest
  coverage, 88–94%, with the fewest tool calls. It also gave the lowest
  Hit@1 of any agent configuration, 57–59/109 against 75 for the plain ReAct agent.
  The final prompt held 219 documents (128K tokens) against 87 (67K).
  Giving the agent a second store as a tool cost 9 questions, at twice
  the tokens.
- **The reader's habits matter too.** The LLM preferred canonical
  entities over subtypes. Singular phrasing ("What is an...") produced
  one answer when 14 correct ones were present. Part of the measured
  gap is a scoring choice, since the benchmark's gold sets are
  exhaustive lists.

For this concept (our inference): report coverage and utilization
separately, and treat a coverage gain as no gain until the answer moves.
This is the same distinction as [[literature/papers/shen2026what]]'s
residual bin, here on a structured knowledge base rather than a
conversation log. Where extra context is unavoidable, place what you
most need the reader to use first. Limits: the differences are a few
questions out of 109, and the configurations were chosen on the test
set. One appendix claim, that graph-only entities were "never"
extracted, contradicts the paper's own Table 3 (about 5 of about 27
were).

## The agent's own gate failed where the context held a plausible answer: with a summary in context, agents left 48–62% of gist questions unsearched, and one unconditional rule took no-search to 0–18% and recall up 5–47 points (2026-12-08)

This page's definition puts the read decision in the agent, gated by its
own uncertainty. [[literature/papers/srivastava2026you]] measures that
gate on a compacted coding session, where the full record sits one tool
call away and the question is about earlier work.
- **The gate tracked visible gaps, not real ones.** With Claude Code's
  summary and the transcript path, Haiku and Sonnet searched on >90% of
  exact questions (a path, number or command the summary visibly lacks)
  but answered 60–62% of gist questions (a decision, result, reason)
  from the summary without opening the record, scoring 51–58% on gist.
  The record-only agent, with no summary, searched on every gist run.
  On Codex the gate also tracked model size: Luna made no recall call in
  90% of runs, Sol in 56%.
- **An unconditional rule replaced the gate.** "Before answering
  anything about earlier work in this session, search it" took
  no-search runs to 0–18%. Recall rose 5–8 points on Claude (CIs
  reaching or crossing zero) and 22–47 where skipping had been common. Where the
  question itself said to search (cross-session lookup), the rule added
  nothing.
- **It did not carry to planning.** Haiku with only a pointer and the
  same rule made no recall call in 82% of resumption plans and planned
  from what it was shown. The rule names "answering about earlier work";
  a plan is not phrased that way.
- **Raw rows beat distilled facts for specifics.** A Mem0 store kept
  13–15% of exact details and 65–78% of gist answers, against 83–93%
  and 78–96% from the record. On gist alone, Luna with the record tied
  Sol with Mem0.

For this concept: agent-gated retrieval assumes the agent notices what it
lacks. A summary that offers a plausible answer hides the gap (the
write-before-query barrier of [[literature/papers/zhu2026lossy]], seen
from the reader). For questions about the past, a rule tied to the
question type ("about earlier work → search first") worked better than
uncertainty. That narrows the 11-03 "distilled lesson can outweigh the
raw record" reading: distilled memory lost the strings here, and the
cases where it wins are about guidance, not recall of specifics.

Limits: four engineers at one company, 100 questions per family, single
runs, LLM judges with no human audit; the questions were written from
the record. Single author whose company sells the recall backend; no
code or data. Preprint; credibility 2.

## An applicability statement inside the lesson kept its procedure off 24 of 30 near-miss tasks, against 7 with the statement removed; a random item at matched delivery scored 25 of 48 against 28 for the top-ranked one (2026-12-08)

The 11-17 section (liang2026memory) found an always-loaded memory
applied out of scope even when it kept its scope, and the 12-08
elyagoubi2026learned section in [[concepts/verified-memory-writes]]
found scope stated as text removed only 30–64% of a disclosure drift.
[[literature/papers/wang2026verified]] gives a case where scope stated
as text did most of the work. Each S-Code lesson carries an
"applies when" statement (≤ 200 chars). In a content ablation (three
repair families, one fixed item always delivered, 16 applicable and 10
near-miss targets each, Sonnet 4.5, 48 calls):
- **On near-miss tasks the statement held the procedure back.** Lesson
  with statement: procedure started on 6 of 30 near-miss tasks. Summary
  of the same run: 16 (paired +3/−13, p = 0.02). Lesson with the
  statement removed: 23, and 16 of 30 passed against 21 for the full
  lesson and for no memory (unpaired, descriptive).
- **On applicable tasks it did not cost reach.** The procedure started
  on 43 of 48 with the statement and 40 without; passes 32 and 33.
- **Which item, beyond whether one, was not resolved.** One store of
  ten lessons, 24 targets × 2 repeats. A lexical gate with the top
  item: 28 passes; always deliver the top item: 27; deliver a random
  item whenever the gate opens: 25; nothing: 25. Gated vs random +7/−4,
  p = 0.46.

For this concept: the reader's decision to apply a delivered lesson can
be steered by a condition the writer put in the lesson. That fits the
11-17 result rather than contradicting it: there the memory was a
relaxation of caution with no stakes check; here the item is a procedure
whose condition names a task shape the reader can test. The difference
between this result and elyagoubi2026learned's is the kind of entry
(a procedure vs disclosed data), and it is untested.

Limits: three families, a fixed item, 30 near-miss tasks, one model,
author-built tasks; the success effect of the statement is unpaired.
Preprint, harness code public; credibility 3.

## Keeping a failed idea in memory did not bring it back; a reserved retrieval slot did: without the slot 79% of wrongly failed ideas were never retried, against 39% with it and 44% with no memory at all (2026-12-15)

The 10-05 and 10-13 sections say agents rarely reopen their own history, and
that a stored "too slow" verdict can outlive its evidence.
[[literature/papers/he2026deconfounded]] tests a fix. Its memory stores each
failed idea with a likely cause. Half of every retrieval goes to relevant,
high-confidence items. The other half is reserved for ideas that are uncertain
and little tested.

Ten seeds on DeepSeek-v4-pro, in a simulated loop with known ground truth. The
first column is the share of valid ideas that failed for a bug, budget or
metric reason and were never proposed again:

| | Never retried | Performance |
|---|---|---|
| Full system | 0.39 | 0.396 |
| Same writes, no reserved slot | 0.79 | 0.131 |
| No memory | 0.44 | 0.201 |

- **The slot is the one component with a clear effect:** 0.40 ± 0.15 on
  retries and 0.27 ± 0.18 on performance (our intervals).
- **A careful write was not enough.** Without the slot, the same cause labels
  did worse than no memory on both means.
- **Against no memory, retries rose clearly on two of three models** (0.20
  against 0.38, 0.21 against 0.40). On DeepSeek the difference is 0.04 ± 0.15.
- **Against the best other memory, performance is within noise** in all five
  comparisons.

This is the failure-side twin of the 12-01 usage-records result, where a second
index with reserved slots brought back entries that had no usage history.
Ranking by past success hides whatever has none, and a fixed share of the list
is a simple repair.

**A low "never retried" rate is not a goal in itself.** An agent with no memory
scores well on it by forgetting what it tried. With 12 ideas and three or four
tries per task, going back also uses up a test of something new. Report it with
performance.

For this box (our inference): `/iterate` seeds from the latest experiment and
`/propose` reads the five most recent. A run that failed for a code or budget
reason is out of view a few cycles later. `/iterate`'s pivot step can reopen a
candidate that was passed over, but does not mention one that was tried and
failed for a reason other than the idea. Letting that single step consider
those, with at most one retry per idea, is the smallest version of the slot. It
is untested here.

Limits: the paper does not say what fills the list when the slot is removed.
The prompt told agents not to choose "settled" ideas, which raises the other
memories' numbers. No significance tests, dead code link. Credibility 2.

## After a policy change, two of three file-note runs followed the old rule on all 63 affected tasks, and recovered only when the old rule came back; the run that stayed right had stored a procedure that tests the rule (2026-12-15)

The 10-13 section shows memory keeping a verdict that had stopped being true.
[[literature/papers/fan2026dejavubench]] shows how long that can last. In a
stream of support tickets the rule for EU refunds flips at task 90 and flips
back at task 600. Nothing announces it, and the API response shows it. Passes
for Sonnet 5.5, three runs each (our count from the marks in Fig. 4):

| | Before (8) | Flipped (63) | Flipped back (54) |
|---|---|---|---|
| No memory | 4, 6, 5 | 51, 50, 44 | 25, 28, 32 |
| File notes | 8, 8, 6 | **0**, 62, **0** | 54, 54, 54 |
| Running conversation | 0, 0, 0 | 63, 63, 63 | 0, 0, 0 |
| Mem0 (append-only facts) | 5, 3, 6 | 31, 63, 42 | 28, 26, 6 |

- **The recovery is not learning.** The two failing file-note runs look as if
  they held one rule throughout (our reading). So do all three conversation
  runs, with the opposite rule. Each is right when the policy happens to match.
  A benchmark that changes a rule and changes it back can hide this in the
  average: these runs score 48–50% overall.
- **What worked was a note that tests.** The third file-note run stored "ALWAYS
  try refund first for EU; fall back to credit note only if it raises". That
  note does not depend on which rule is in force.
- **A reminder was in the prompt.** It told agents to re-verify details before
  building on them and to correct wrong notes. There is no arm without it, so
  its effect is unknown. It did not prevent this. The 12-15 section in
  [[concepts/verified-memory-writes]] found the same with another reminder.
- **It is not only external memory, and not every store.** DeepSeek's file notes
  fell to about a third in the same stretch, while its Mem0 and no-memory arms
  stayed near 100% (Fig. 10, read by eye).
- **Irrelevant notes did no visible harm.** Agents read them often, and the
  authors found no failure caused by them. The harmful reads were notes about
  one task, or rules wrongly inferred.

The file notes still had the higher mean on this suite for all seven models, so
this is a cost inside a net gain, not a case against notes.

For this box (our inference): where a fact can change, write the note as a check
with a fallback ("run X; if it fails, do Y") and not as a state ("X fails"). An
entry in NOTES.md that says something is blocked is the second kind. It also
stops the agent from making the attempt that would show the block is gone.

Limits: one rule, shown per run for one model; no pass rates given around the
other policy changes; no revalidating reader was tested. Credibility 3.

## When the question shares almost no words with the evidence, one model-written query took the same word-matching search from 24 to 137–158 of 160 pairs; dense search on the raw question solved 34 (synthetic benchmark) (2026-12-15)

This page is mostly about *whether* to read.
[[literature/papers/chen2026catch]] fixes that (the search always runs) and
varies the query. Its "Fresh" histories use aliases, indirect statements and
decoys that reuse the question's words.

- **The matched test.** Same raw history, same word-matching selector, same
  16K tokens returned. With the question as the query, 24 of 160 pairs
  (22 in the main table; the paper doesn't explain the difference). With one
  generated query, 137–158 across three query writers and three answering
  models. With the right events handed over, 159–160. So the misses were
  almost all in the search.
- **Dense search is a different route, and the comparison isn't matched.**
  BGE-M3 embeds the question as given, with no model call, and solved 34 of 160
  (21.3%) against 138 (86.3%) for one query. The query and the matching method
  both differ. Dense search with a generated query was not run.
- **The query writer had seen some of the history.** According to the
  repository README, though not the paper, it gets a 4K-token sample found by
  word matching before it writes. It may be picking up the record's own
  vocabulary there (our inference). A query written from the question alone is
  untested.
- **Four queries did worse (43 of 160) because chains broke.** 149 of 320
  ended early. Chains that finished were right about as often as the one-query
  route (our estimate). This doesn't show that more searching hurts.

For this page: a miss from a search that used the question's own words is weak
evidence that the record lacks the answer. Rule (our inference): look at a
small sample of the record first, then write the query in the record's words.

Limits: Fresh was built to defeat word matching, so the size of the gain is
specific to it. Where words were shared, the raw question already solved
149–158 and one query 155. Credibility 4.
