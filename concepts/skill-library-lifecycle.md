---
kind: concept
name: "skill-library-lifecycle"
status: seedling
added: "2026-05-11"
source_papers:
  - ouyang2026skillos
  - cho2026skillret
  - zhang2026what
  - yi2026selfregressiontest
  - zhang2026from
  - fang2026where
  - surina2026waiting
  - chettupalli2026certifying
  - elyagoubi2026learned
  - wang2026verified
  - meng2026assay
  - li2026better
  - kasturi2026do
  - pasha2026what
sources:
  - "[[literature/papers/zhou2026clsrsi]]"
  - "[[literature/papers/zhang2026skill]]"
  - "[[literature/papers/heander2026admitted]]"
  - "[[literature/papers/zheng2026historyaware]]"
  - "[[literature/papers/liu2026rsidrift]]"
  - "[[literature/papers/thangarajah2026when]]"
  - "[[literature/papers/shang2026when]]"
  - "[[literature/papers/wang2026sage]]"
  - "[[literature/papers/shawn2026pace]]"
  - "[[literature/papers/radwan2026onus]]"
  - "[[literature/papers/lam2026governing]]"
  - "[[literature/papers/liu2026harnessing]]"
  - "[[literature/papers/yang2026skillopt]]"
  - "[[literature/papers/ye2026evolutionary]]"
  - "[[literature/papers/zhou2026comprehensive]]"
  - "[[literature/papers/ouyang2026skillos]]"
  - "[[literature/papers/cho2026skillret]]"
  - "[[literature/papers/zhang2026skillcomposer]]"
  - "[[literature/papers/wu2026bayesian]]"
  - "[[literature/papers/pu2026skillops]]"
  - "[[literature/papers/belikova2026managing]]"
  - "[[literature/papers/zhao2026generative]]"
  - "[[literature/papers/shen2026dynamic]]"
  - "[[literature/repos/nousresearch-hermes-agent]]"
  - "[[literature/repos/hkuds-openharness]]"
  - "[[literature/papers/zhao2026agenticos]]"
  - "[[literature/papers/shang2026hypothesis]]"
  - "[[literature/papers/hu2026skillbrew]]"
  - "[[literature/papers/huang2026skillwiki]]"
  - "[[literature/papers/tang2026memory]]"
  - "[[literature/papers/cheng2026agenticsts]]"
  - "[[literature/papers/kim2026why]]"
  - "[[literature/papers/zhan2026auto]]"
  - "[[literature/papers/wu2026evomal]]"
  - "[[literature/papers/esakkiraja2026starharness]]"
  - "[[literature/papers/yu2026recursive]]"
  - "[[literature/papers/badhe2026skill]]"
  - "[[literature/papers/tang2026wikiskill]]"
  - "[[literature/papers/lu2026credo]]"
  - "[[literature/papers/paglieri2026case]]"
  - "[[literature/papers/kassis2026scientific]]"
  - "[[literature/papers/chen2026repo]]"
  - "[[literature/papers/brueckner2026kbench]]"
  - "[[literature/papers/piriyakulkij2026subagents]]"
  - "[[literature/papers/li2026autorecsys]]"
  - "[[literature/papers/kapner2026scanning]]"
  - "[[literature/papers/gao2026agentic]]"
  - "[[literature/papers/suresh2026grounding]]"
  - "[[literature/papers/hu2026analyzing]]"
  - "[[literature/papers/cheng2026scope]]"
  - "[[literature/papers/yan2026traceml]]"
  - "[[literature/papers/zhang2026veriharness]]"
  - "[[literature/papers/zhang2026who]]"
  - "[[literature/papers/lumer2026reflective]]"
  - "[[literature/papers/ding2026harnessdelta]]"
  - "[[literature/papers/pham2026reliable]]"
  - "[[literature/papers/giampieri2026cortex]]"
  - "[[literature/papers/he2026does]]"
  - "[[literature/papers/jiang2026researchfloweval]]"
  - "[[literature/papers/liu2026lost]]"
  - "[[literature/papers/zhong2026automating]]"
  - "[[literature/papers/xu2026stale]]"
  - "[[literature/papers/razmara2026one]]"
  - "[[literature/papers/wang2026beyond]]"
  - "[[literature/papers/so2026masked]]"
  - "[[literature/papers/zhou2026does]]"
  - "[[literature/papers/nakayashiki2026lessons]]"
  - "[[literature/papers/treude2026how]]"
  - "[[literature/papers/mitra2026agent]]"
  - "[[literature/papers/gao2026trustworthy]]"
  - "[[literature/papers/zhang2026rsi]]"
  - "[[literature/papers/mehtiyev2026when]]"
  - "[[literature/papers/zeng2026resolution]]"
  - "[[literature/papers/guo2026how]]"
  - "[[literature/papers/yang2026ai]]"
  - "[[literature/papers/zhang2026what]]"
  - "[[literature/papers/yi2026selfregressiontest]]"
  - "[[literature/papers/thareja2026evaluating]]"
  - "[[literature/papers/zhang2026from]]"
  - "[[literature/papers/fang2026where]]"
  - "[[literature/papers/surina2026waiting]]"
  - "[[literature/papers/chettupalli2026certifying]]"
  - "[[literature/papers/elyagoubi2026learned]]"
  - "[[literature/papers/wang2026verified]]"
  - "[[literature/papers/meng2026assay]]"
  - "[[literature/papers/li2026better]]"
  - "[[literature/papers/kasturi2026do]]"
  - "[[literature/papers/pasha2026what]]"
used_by: []
related_concepts:
  - "[[concepts/agent-native-memory]]"
  - "[[concepts/hybrid-model-backends]]"
  - "[[concepts/selective-memory-retrieval]]"
  - "[[concepts/evolutionary-expansion]]"
  - "[[concepts/shared-substrate-contagion]]"
related_experiments: []
tags: [skill-library, curation, knowledge-organization, write-policy, procedural-memory, lifecycle]
---

# skill-library-lifecycle

## Definition

A *skill library* is a curated, evolving collection of reusable
procedural-memory artifacts — markdown files with explicit
`name`/`description` frontmatter and structured body sections —
maintained through three explicit operations: **insert** (add a new
skill), **update** (refine an existing skill), and **delete** (prune
redundant or harmful skills). The lifecycle policy — when to insert
vs update vs delete, and how that balance shifts over the library's
maturation — is itself a load-bearing design decision that can be
heuristic, prompt-driven, or learned via RL with downstream-task
reward.

## Why it matters here

Most agent-memory work treats curation as a side effect of
representation choice: pick a good skill format and the library
takes care of itself. SkillOS
([[literature/papers/ouyang2026skillos]]) shows this is wrong on
both ends. Holding the experience-construction pipeline of three
existing frameworks (ReasoningBank, MemP, AWM) fixed and changing
*only the curation policy* yields the largest reported gains in the
self-evolving-agents literature to date. Conversely, the empirical
curator-evolution pattern (insert-dominant early → update-dominant
mid → small-but-rising delete late) demonstrates that *good*
curation policies have a recognizable shape: libraries that only
grow (never refine or prune) underperform libraries that consolidate.

For a research-agent project specifically, this is the missing piece
between [[concepts/agent-native-memory]] (the substrate — markdown
files in a git-tracked directory) and [[concepts/selective-memory-retrieval]]
(the read-side policy — when to consult). Skill-library-lifecycle
is the *write-side policy*: how the library is grown, refined, and
pruned over the course of an agent's deployment. Together the three
concepts span a complete memory architecture.

This project already enacts a manual version of the pattern. `/ingest`
is the insert operation; concept-merge edits during ingestion (like
this one) are update; the implicit "retire stale notes" practice is
delete. The concept names what is currently implicit so that future
work can sharpen it — e.g., a `/lint` extension that surfaces
"concepts that should be merged" rather than only orphan-flagging.

## Implementation guidance

1. **Three operations, not one.** Insert alone gives an
   ever-growing library that becomes noise. Update alone never
   admits new content. Delete alone is degenerate. The lifecycle
   needs all three, with the *balance* between them shifting as the
   library matures. SkillOS's empirical schedule: insert-dominant
   for the first ~10 cycles, update-dominant from ~15 onward,
   delete a small but persistent fraction throughout.

2. **Markdown-file substrate keeps operations transparent.** (A revert
   does not reach skills written while the bad one was loaded: see the
   2026-12-21 section.) Each
   skill is one file. Operations are file I/O (write / overwrite /
   delete). This means: every operation produces a git diff; every
   change is grep-able and auditable; recovery from a bad operation
   is `git revert`. SkillOS uses single-file Markdown for tractability;
   Anthropic's full SKILL.md spec allows multi-file hierarchical
   skills, but the single-file version is sufficient for most
   research-memory uses and is what this project's `concepts/` and
   `literature/` directories enact.

3. **Curate against the executor, not abstract quality.** SkillOS's
   strongest empirical finding: a trained 8B curator beats
   Gemini-2.5-Pro used directly as curator, *on the same executor*.
   The reason is that good curation is reader-specific. For research
   notes, this means: optimize note structure for what *future
   Claude sessions consulting the graph* will actually retrieve and
   use — not for what looks intrinsically clean to a current human
   reader.

4. **Long-horizon supervision via task grouping.** Curation reward is
   indirect and delayed: a skill inserted today only proves its value
   by helping later related tasks. SkillOS's *grouped task streams*
   trick — train curation policy on bundles of related tasks where
   earlier-task curations are graded by later-task success — converts
   delayed signal into dense GRPO reward. In a research-memory
   context, this maps to ingesting *clusters* of related papers in
   one curation cycle so the inter-paper relationships exercise the
   schema. The Map-of-Content threshold (≥5 concepts on a theme)
   is the project's natural unit of grouping.

5. **Behavior dynamics over the library's life are diagnostic.** A
   library that is always insert-dominant signals an under-pruned
   knowledge graph. A library that suddenly tilts to delete
   suggests the schema has destabilized. `/lint` (or any other
   periodic auditor) should track the ratio of insert/update/delete
   operations over time as a health metric, not just structural
   defects.

6. **Execution-time curation, not only batch-time.** SkillOS curates
   between task groups; ExpWeaver curates implicitly through gated
   retrieval. Hermes Agent
   ([[literature/repos/nousresearch-hermes-agent]]) adds a third
   mode: **skills self-improve during use** — a skill executed
   today may be edited (by the agent) as a side-effect of execution,
   not as a separate curation pass. This is closer to continuous
   refinement (ReasoningBank-style) than to scheduled curation. The
   three modes — execution-time, retrieval-time, batch-time — are
   not mutually exclusive; a mature library likely uses all three.

7. **The construction operations can be *learned*, and the lifecycle
   triple is not unique.** SkillComposer
   ([[literature/papers/zhang2026skillcomposer]]) decomposes skill
   construction into three *learnable* operations — **create**, **improve**,
   **merge** — trained at inference time without ground-truth supervision
   (delta-pass-rate-guided rejection sampling). Its triple is not this
   project's insert/update/delete: *create* ≈ insert and *improve* ≈
   update, but **merge** (consolidate semantically similar skills) is a
   consolidation operation with no clean analogue to *delete* — it fuses
   rather than prunes. SkillComposer names the axis the consolidation
   serves: **specification** (refine to a task pattern; the job of
   *improve*) vs **generalization** (abstract across tasks; the job of
   *merge*) are *orthogonal* quality dimensions, and a good lifecycle
   needs both levers, not just an insert/prune balance. This sharpens the
   write-side picture: the open question is no longer only *when* to
   insert/update/delete but *which consolidation operation* (merge vs
   delete) applies — and whether a mature library needs both.

8. **The *operation* should be selected by verified evidence, not
   reflection.** Bayesian-Agent ([[literature/papers/wu2026bayesian]])
   treats each skill as a hypothesis and maintains a feature-conditioned
   posterior over its success/failure modes from verified trajectory
   evidence; that posterior — not an LLM's self-critique — picks the
   rewrite action from a five-way set: **patch** (failure-mode fix),
   **split**, **compress**, **retire** (prune), **explore**. Two lessons
   for this project's write-side policy. First, the operation set is
   *richer* than insert/update/delete: *split* and *compress* are
   structural reorganizations (decompose an overloaded skill; consolidate
   a verbose one) that neither this project's triple nor SkillComposer's
   create/improve/merge names explicitly — a `/lint` extension might
   surface "concepts that should be split" or "notes that should be
   compressed", not only merged or pruned. Second, and sharper: the
   curation *decision* should be **evidence-driven**. Where SkillOS
   curates against the executor's behavior and SkillComposer learns the
   operations, Bayesian-Agent makes the *choice of which operation to
   apply* a function of accumulated verified outcomes — the antidote to
   uncalibrated growth where every run just appends another note. The
   manual analogue here: a note repeatedly retrieved-but-unused (evidence
   of low value) is a *retire* candidate; a note that keeps being
   partially-cited across unrelated themes is a *split* candidate.

10. **Retirement gets a mechanism — and a warning: removal is not
   internalization.** SLIM ([[literature/papers/shen2026dynamic]]) treats
   the active skill set as a trainable *external capability boundary*,
   jointly optimized with the policy. Each audited skill's
   **marginal external contribution** is measured by leave-one-skill-out
   validation on the tasks routed to it (EMA-smoothed); retire fires only
   when contribution is negligible *and* the skill has sufficient
   cumulative exposure *and* a persistent low-contribution streak — the
   guard that protects low-frequency long-tail skills from premature
   pruning. Three findings sharpen this concept. (a) The healthy endpoint
   is **non-monotonic**: expand → fluctuate → stabilize at a compact
   non-empty set (38→46→21), refuting both always-grow (SkillOS's
   insert-dominant early phase is a *phase*, not the end state) and
   prune-to-zero. (b) Forcing the set to zero drops validation 92.2%→76.6%
   — a removed skill was not necessarily absorbed; retirement decisions
   must be measured, not assumed. (c) Frequency is not value in either
   direction: frequently-selected skills can be near-internalized
   (disabling costs ~0.06) while globally-rare skills are locally
   indispensable (−0.250) — so retire-by-LRU or retire-by-age heuristics
   are the wrong policy, and a random-audit ablation is the *worst*
   variant. Manual analogue for this project: a note is a retire candidate
   only after repeated audited exposure with persistently negligible
   contribution, never merely because it is old or rarely linked. Bonus:
   SLIM's *expand* operation emits Anthropic-style `SKILL.md` artifacts
   from inside the RL loop — the lifecycle and the shared skill format
   ([[concepts/shared-skill-namespace]]) are converging.

9. **Composition-time selection is its own lifecycle stage — and it
   couples to the write-side.** Generative Skill Composition
   ([[literature/papers/zhao2026generative]]; system confusingly also
   named "SkillComposer" — distinct from
   [[literature/papers/zhang2026skillcomposer]]) formalizes the
   *deployment* end of the lifecycle: given a fixed curated library,
   jointly predict **which** skills to load, **how many**, and **in
   what order** as closed-vocabulary sequence prediction. A ~3.9M-param
   specialist decoder beats flat retrieval and a frontier LLM-judge,
   closing ~80% of the gap to the gold-skill oracle on SkillsBench at
   the lowest prompt-token cost. Two lessons. First, selection is
   *structural*, not similarity ranking — how many skills and in what
   order are decisions a flat retriever cannot express (an unordered
   top-k under- or over-provisions the context). Second, the paper
   deliberately freezes the library to isolate composition from
   creation — which exposes the open seam with the write-side
   operations above: every insert/merge/retire invalidates a trained
   composer's output vocabulary. A living library needs either a
   composer cheap enough to retrain per curation cycle or a
   composition interface robust to library churn.

6. **Empirical reference point for what a library looks like at
   scale.** SkillRet ([[literature/papers/cho2026skillret]]) curated
   17,810 community-contributed Claude skills from a 22,795-entry
   crawl (78.1% retention through 5-stage filtering). Median skill
   length: 1,583 tokens; 95th percentile: 5,531 tokens. Category
   distribution is heavily imbalanced (Software Engineering 62.2%,
   Information Retrieval 3.1% — a 20× spread). This is the natural
   shape of unsupervised community-curated libraries, and any
   curation policy needs to handle the long-tail without
   collapsing it.

11. **Above the operations sits an infrastructure layer.** SkillWiki
   ([[literature/papers/huang2026skillwiki]], demo-grade) names what
   the per-library operations above presuppose: lifecycle *states* as
   first-class governance objects (Raw → Candidate → Draft → Verified →
   Released → Degraded → Deprecated → Archived), a provenance graph
   linking every skill to the knowledge evidence it was derived from,
   and change-as-reviewed-release (snapshot → structured diff → review
   → release) instead of direct overwrites. Its Degraded state is
   detected from runtime failure clustering, echoing SLIM's
   evidence-based retirement rather than age-based pruning. Evidence is
   feasibility-only (125 artifacts, one full-chain case study), so
   treat this as vocabulary and architecture, not validated mechanism —
   but the vocabulary maps directly onto this project's own
   candidate → ingested → concept → MoC → retired pipeline, where git
   already provides the snapshot/diff/review substrate.

## A single-lesson admission gate with per-context non-inferiority is a screen: its one held-out-tested winner did not replicate, and it came from the writer that never saw a failure (2026-11-16)

The 10-19 section above admits lesson *blocks* by randomized inclusion
(pham2026reliable). [[literature/papers/mitra2026agent]] applies the same
design to *single* lessons and adds two harm terms. The lessons are written
for a frozen Qwen3.5-9B by a larger teacher, as "WHEN … THEN" notes in one
system-prompt slot. Each candidate is switched on or off at random across
many runs. A hierarchical Bayesian model pools contexts (τ² task ×
decision type; BFCL domain family). A lesson passes only with all of:
- a credible gain > 1 point;
- enough exposure in every context;
- P(loss > 1 point) < 0.10 in every context (non-inferiority);
- bounded harm (τ²: wrong writes; BFCL: wrong final states);
- on τ², all of this under sceptical, weakly informative and slightly
  negative priors.

What it did:
- **τ²: 2 of 12 admitted, on the selection data.** "Change the address
  first" +4.7 [+4.0, +5.4] and "list only the first change" +2.7
  [+2.0, +3.4] (90% CrIs, 20,400 decisions). **Four lessons pushing toward
  asking or confirming again were rejected,** each because it credibly
  hurt at least one context. This complements the 11-02 section, where
  52% of optimizer-added rules ask the agent to verify. Here a per-context
  harm term is what kept such rules out. No held-out test was run.
- **BFCL: 0 of 8 trace-written lessons passed.** The one that passed came
  from the no-evidence writer: "when the current directory is unknown,
  call pwd", +4.9 [+1.9, +8.0]. On 120 held-out roots it gave −0.31
  [−3.65, +3.12]. The gate estimate lies outside that interval. Running
  all eight trace lessons without the gate gave +0.52 [−3.33, +4.38] over
  the standard harness (sign flipped from the paper's
  standard − lessons). Both are null on held-out, so the gate's selection
  added nothing measurable there.

Three points for this concept:
- **Admission on the selection split is a screen, not a certificate.**
  The gate's design is stricter than any in the 10-19 sections. It still
  produced a winner that shrank to zero on fresh roots. Pham's design
  estimates blocks on a practice split and evaluates on a separate one.
  The held-out step is what this gate needs, and it is what showed the
  shrinkage here.
- **An admitted lesson's provenance is not its source.** The first τ²
  lesson states the rule the no-evidence writer also wrote "almost word
  for word". The BFCL winner was not trace-written at all. A library that
  records "learned from failure X" for an admitted lesson can be wrong
  about why it is there. Compare treude2026how (11-03 section), where
  proposals came from the skill's checklist rather than the session.
- **"None" should be a neutral text, not only an empty slot.** On
  held-out BFCL a fixed note with no procedure scored +4.5 [+0.7, +8.4]
  over the standard harness, more than either lesson set (descriptive,
  unadjusted). Pham's "keep the empty library as a scored candidate"
  (10-19) generalizes. Score a content-free note of similar length too, or
  a library's gain may be the presence of a note rather than its lessons.

A fourth, weaker point extends "Fired is not the same as effective" (11-03
section) one step further. The τ² lessons cut the targeted error from 6
conversations to 0, and pass^1 did not move (−1.3 [−5.9, +3.3]). A lesson
that fires and changes the behaviour it targets has still not been shown
to change the outcome.

Limits:
- One frozen 9B model with thinking off, one teacher family; customer
  service and function calling, not ML research.
- The τ² writers' task descriptions stated the target rules, so the τ²
  gate screens phrasings of known rules, not discovered ones.
- The BFCL search writer read the function documentation and the trace
  writer did not.
- The τ² gate data were re-run after a data loss, and BFCL ran at
  temperature 0.7, not the official 0.001. 146 of 240 held-out BFCL
  instances were audited as defective; on the 18 clean gate instances the
  winner's estimate was +3.9 [−0.4, +8.3].
- The hierarchical model's specification and the rejected lessons' texts
  are in an extended report available only on request.

## A noninferiority admission gate admits edits that change nothing, and its ratio guarantee loosens later thresholds with each admission (2026-11-16)

The admission sections above ask that a candidate show a positive
estimated gain (tang2026memory), keep "none" as a scored candidate
(pham2026reliable), and pay for the turns it adds (11-02).
[[literature/papers/gao2026trustworthy]] (TRUST) is a formally guaranteed
gate over exactly these edit types: adding, refining, generalizing,
promoting and deleting reasoning rules; adding up to three closed cases
to memory or archiving them; and routing and workflow switches. It
admits on a different criterion. The test is **noninferiority**: the
null is "the edit loses at least ε", with ε = 0.10 on a [0, 1] score. The
guarantee bounds the share of admitted edits that lose more than ε.

What that means for a library (our arithmetic and extension):
- **A tie is evidence for admission.** The null boundary is
  p_ε = (1 − ε)/2 = 0.45, so an item where the edit changes nothing
  (Y = 0.5) raises the e-value. Forty ties give the paper's betting
  mixture an e-value of about 9.5, or about 5.5 once most of the pool has
  been seen.
- **Each admission lowers the bar for the next.** With the LLM multiplier
  at 1, the budget recursion gives α_t = (q/T)·(R + 1) = 0.01·(R + 1),
  where R counts prior admissions. The first threshold is 100, which a
  no-op cannot reach. After about 10–18 admissions, or with a multiplier
  of 3 after a few, it can.
- **The guarantee cannot see what accumulates.** FER is a ratio, so more
  admissions also enlarge its denominator. Theorem 4 makes the cost
  explicit: each admitted edit may lose up to ε with no charge to the
  error budget. That is fine for a one-incumbent prompt. For a library
  that grows by admission, it lets do-nothing rules in, and the 11-02
  section prices those in turns, not in score.

So a margin buys power (TRUST at ε = 0 admitted nothing, Table 8), and the
price is the write-side "none" control that pham2026reliable and
nakayashiki2026lessons found does most of the work. Our rule, untested: if
an admission gate uses a loss margin, a noninferior candidate must still
beat "no change" on a cost axis (turns or tokens per task) before it
enters.

A second datum is the verbatim-memory route, under Greedy only (App. I).
With 20 examples reused for proposing and validating, an accepted memory
entry stored a validation question with its verified answer. On a test
question, a shared keyword ("album") retrieved it. Routing then dropped a
needed paragraph, and Joint F1 fell from 54.55 to 48.00 (13 items down,
none up). Validation gain was +24.44 pp while test gain ended at −2.15.
This is "an optimizer that can write anything will write the answer key"
(10-13), here through memory retrieval rather than rule text.

Limits:
- The paper reports no acceptance breakdown by operator or component, so
  how many admitted edits were rules, memories or no-ops is unknown. Its
  low empirical FER0 (ties count as failures there) suggests few no-ops
  were admitted in these runs.
- One incumbent harness, not a library with retrieval. The noninferiority
  argument is about the gate's design, not an observed library effect.
- App. I has no TRUST arm. The tie arithmetic assumes the paper's fixed
  betting mixture. ρ_max and α_max, which cap the LLM's effect, are not
  reported.

## Admission by validation can cost more than serving the stream, and one unvalidated bounded note did as well in one run (2026-11-17)

The 11-02 section (zhou2026does) prices an admitted rule by the turns it
causes. [[literature/papers/zhang2026rsi]] prices the *admission process*.
EvoSkill's frontier with validation-based selection ran on two models and
four streams, one run each:
- Validation was 78.1% of EvoSkill's 2,103M self-improvement tokens;
  writing the skills was 0.2% (4.59M).
- On DeepSeek/terminal, re-scoring the 3-program frontier per support
  window cost 497M, against 182M to serve all 89 tasks.
- A single note, rewritten from failed traces every four tasks, capped at
  2,048 tokens, always loaded and adopted without validation (SRN), matched
  or beat EvoSkill's observed accuracy in all four settings (margins 8, 1,
  6, 0 tasks) at 0.04–0.36% overhead.

Three points for this concept:
- **The paper's "subsequent use" is Cortex's "fired" (10-19) in token
  units.** 37.9% of EvoSkill's tax and 63.6% of ReasoningBank's went to
  skills or memories that never entered a later context. One ReasoningBank
  bundle went unretrieved through 34 remaining tasks. SRN's 100% use holds
  by construction, since its note is always injected. Exposure is not effect
  (treude2026how, 11-03); the authors make the same point.
- **The bounded note has no admission gate and failure-only routing.** That
  is the write policy nakayashiki2026lessons (11-03) showed turns chance
  failures into rules. The prompt hedges it, but nothing measures it. No
  content-free-note control was run. mitra2026agent's fixed note (+4.5 on
  held-out, 11-16) means SRN's +4.7 pp over Static may partly be the
  presence of a note.
- **"Keep the empty library" (10-19) gains a cheap neighbour:** a bounded,
  replace-not-append note, compared on total tokens.

Rule (our inference): an admission gate's validation runs are charged
against the expected number of later tasks that will load the item. A
gated library is reported against (a) no library, (b) one bounded note
and (c) a content-free note of the same length, all on total spend.

Limits:
- One run per cell, no CIs, the authors' own baseline. EvoSkill ran at one
  iteration, with a rolling refresh its original lacks and no ground truth.
- 15-task chains reset state, so a skill has ≤12 later tasks to repay its
  validation. No code or traces released.

## For a stale instruction line, correcting beats deleting, and no agent repaired the file unasked: 0 of 732 runs (2026-11-17)

The 2026-10-26 section "Staleness in an always-loaded instruction file is
quiet" ([[literature/papers/xu2026stale]]) left the removal gate with two
gaps. It had no deletion arm, and its proposed repair signal was the
agent's own conflict report. [[literature/papers/mehtiyev2026when]] fills
both, on real repos, with Claude Code (Haiku 5.5, Sonnet 5.5). Three real
stale lines (a test command, a code location, a procedure) were each
tested over 22 bug-fix tasks as stale / corrected / removed: 732 runs.

- **Correct, don't delete.** Stale-path use was 78/80 (command) and 55/80
  (procedure) with the stale line, 0 with the corrected line, and 1/80 and
  20/80 with the line removed. Without the line, agents rebuilt the old
  folder from the code's layout. Sonnet's effort on the command case was
  the same removed as stale (7.8 calls vs 5.8 corrected). Deletion had
  lower median effort in only one unresolved cell (Procedure pooled: 8.9 vs
  9.6 calls). Fix rates were flat everywhere (p = 1.0).
- **The repair signal mostly never forms.** Agents recovered in 130/133
  encounters, mostly by searching (98). Only 21/133 final replies named
  the mismatch: Sonnet 17/40 on the command case, 0/31 on the procedure
  case. 0/133 proposed a repair, and 0/732 edited an instruction file.
  Haiku noticed *other* stale lines in 22/120 procedure runs and left them
  "because it was not part of the bug". That is scope discipline, not
  inability.
- **Stale lines survive edits.** The three lines outlived 2, 13 and 4
  later edits of their files. An edit is not a review.

Rule (our inference): when a removal or revision gate here finds a stale
path or command in CLAUDE.md, `.claude/rules/` or a skill, the action
should be *rewrite to current*, not *delete*. Deletion leaves the agent
to rediscover the old structure. Harvesting the agent's conflict reports
(the 2026-10-26 proposal) will catch convention conflicts more often than
dead paths, because a dead path that is routed around goes unreported
in 112 of 133 encounters.

Limits:
- The tasks asked for a code fix only. Whether an agent *told* it may fix
  the instruction file would do so is untested. The authors say this is
  default behaviour, not behaviour when asked.
- Three cases, with instruction kind, repo and language confounded; one
  vendor, one harness; easy single-bug tasks.
- The maintainer's cost of finding the correct line, which is where
  deletion is cheaper, is not measured.

## Removing every example and template from a skill plugin did not move four open-weight models' mechanical score (+0.009, detectable ≈ 0.05), though every skill told them to read one first (2026-12-01)

[[literature/papers/razmara2026one]] (10-27) found a merged skill's one
worked example shaped merge quality. [[literature/papers/thareja2026evaluating]]
removes a plugin's 13 example workflow generators and 6 templates
outright, keeping its eight skills, and measures four top-group
open-weight models on four workflow-building tasks (48 paired trials,
mechanical score L0). The companion study found the examples help a
frontier agent.

- **Under an enforced block, a null.** With the files root-owned and
  unreadable, verified per trial, agents tried to read them in all 48
  trials. Mean paired L0 moved +0.009 (p = 0.77, CI [−0.046, +0.063]),
  against +0.001 between two runs of the unchanged gateway.
- **The first, leaky block had looked like a 0.095 loss** (p = 0.026).
  It came from eight early-ending trials, not from the missing files,
  and agents reached the files anyway in 13 of 48 trials (see
  enforcement-boundary-placement, same date).
- **What the skills needed was precision, not examples.** The five
  changes the harness drove each fixed an instruction that allowed more
  than one reading, or a step a model could skip: an absolute
  destination path where the file tool expects a relative one, an
  undefined `<name>`, deliverables not declared in the skill's
  metadata. After the path fix, one model placed its project correctly
  in 3 of 4 trials instead of 0 of 4.

For this concept (our inference): examples are bulk that a retire-side
gate can test like any other clause. Here, for these models and tasks,
removing all of them cost nothing measurable, while single ambiguous
instructions cost whole trials. That matches the hub's lean toward short,
unambiguous skills. It is not evidence that examples are useless to the
model the skills were written for, which was not in the ablation.

Limits:
- Four tasks, four open-weight models, three repeats, L0 only; an effect
  under about 0.05 would not show.
- L0 understates every model on tasks graded through container build,
  because the host lacked user namespaces.
- The skill changes were measured only on single models during
  screening; one has a number, on 4 trials.
- Preprint; credibility 3.

## Connections

- **[[concepts/agent-native-memory]]** is the substrate this lifecycle
  operates on. Agent-native-memory says memory lives in markdown
  files with explicit provenance; skill-library-lifecycle says how
  those files are added, refined, and removed over the agent's
  deployment.
- **[[concepts/hybrid-model-backends]]** — SkillOS's
  curator/executor architecture is a direct instantiation of the
  ideator/implementer pattern, with the empirical twist that the
  curator (ideator-role) should be *smaller and trained on the
  executor's behavior*, not larger and frontier-grade. This
  inverts the "use the biggest model for the strategic role"
  default and is worth flagging as evidence that the hybrid-backend
  split benefits from *role-specific training*, not just role-specific
  model selection.
- **[[concepts/selective-memory-retrieval]]** is the read-side
  complement. SkillOS handles write-side curation but uses
  fixed BM25 top-k retrieval at every step — exactly the
  always-on pattern ExpWeaver shows is suboptimal. A complete
  memory architecture combines a trained write-side curator with
  a gated read-side retriever; neither paper does both.
- **[[concepts/evolutionary-expansion]]** — the grouped-task-stream
  training has flavors of fitness-based selection (later-task
  success serves as fitness signal for earlier-step curation
  policy). It's not population-based search (no parallel curator
  siblings), but the "earlier decisions evaluated by later
  outcomes" structure is shared.

## Distilling a skill from a failure rather than from a success

Most sources in this cluster build the library from trajectories that
*worked*. [[literature/papers/cheng2026agenticsts]] populates its skill
layer two ways, and the second is the unusual one: **mistake-driven
discovery**, which reads combat losses against per-enemy baselines and
distills a guide from what went wrong. (The other is human-authored seed
skills.)

The entries themselves are also more structured than most: each guide
carries an **explicit trigger condition**, a prose body, and an index over
recurring state classes, so retrieval is keyed rather than semantic — the
skill fires when its trigger matches the current state type, not when an
embedding is nearby.

Two findings temper the import. The skill layer is where the paper's
largest observed win-rate difference sits (3/10 → 6/10) but the difference
is **not significant** (Fisher p ≈ 0.37, n = 10 per cell), so this is not
evidence that a skill library helps. And the frozen store is
**backbone-sensitive**: the skills were distilled from Gemini 3.1 Pro
trajectories and transplanting them to other model families is reported as
a separate diagnostic rather than pooled, because they do not transfer
cleanly. A distilled skill library may be a per-model artifact, which would
be a real constraint on [[concepts/shared-skill-namespace]] — worth
watching for a second source.

## The loading function is a first-class component, and an unscoped library is worth nothing

The strongest result in this cluster, and it is a negative one.
[[literature/papers/kim2026why]] holds a **159-skill inventory, model,
pipeline and budget constant** across 8 MLE-Bench competitions and varies
only *which skills enter context*:

| Loading | Medal rate | Output tokens | Tokens/medal |
|---|---|---|---|
| Tiered (scope-matched, 10–60 entries) | **8/8** | 2.27M | **284K** |
| Flat (all 159, ~145K chars) | 5/8 | 3.78M | 756K |
| Empty (no skills) | 5/8 | 1.86M | 371K |

**Flat loading performs exactly as well as loading nothing, at twice the
token cost.** A skill library without a scoping function is not a weak
library — it is inert, and per token spent it is worse than having no
library. Flat also ran the *most* experiments (75 vs 60) at a slightly
higher execution success rate, so the additional attempts were simply
poorly directed.

Three mechanisms, diagnosed from logs rather than asserted:

- **Signal dilution** — relevant skills buried among entries scoped to
  unrelated tasks.
- **Context budget displacement** — 145K characters of skill dump "crowds
  out the agent's own reasoning and code analysis."
- **Overconfident priors** — the sharpest instance: on one NLP task the
  flat-loaded agent repeatedly attempted DeBERTa-v3-large and hit OOM,
  while the **skill-free** agent picked simpler models and scored *higher*
  (0.985 vs 0.981). A domain prior actively misled it.

The scoping axis is **applicability scope**, and it is made to coincide
with the agent hierarchy: global skills (5) load for every specialist,
domain skills (19 tabular / 12 NLP / 15 vision) only for the matching
specialist, competition skills (108) only on a re-run of that task. An
agent structurally cannot see out-of-scope knowledge — an information
boundary enforced by architecture rather than by relevance ranking.

**Promotion keeps contradictions instead of resolving them.** Each new
learning is classified `skip` / `competition` / `domain` / `global` /
`conflict`, and "when two learnings conflict, both are kept and annotated
with conditions" — e.g. ensembling helps when correlation is below 0.95 but
hurts when a weak member drags down a strong one. That is the right default
for a store that accumulates across contexts, and it is the opposite of a
last-write-wins update; compare [[concepts/verified-memory-writes]].

Two honest limits before importing. The promotion step — the thing that
*builds* the hierarchy — is explicitly unevaluated ("we do not yet measure
how often it assigns the correct tier"), so the evidence is for loading
given a hierarchy, not for constructing one. And the flat baseline is
dump-everything, not **retrieval over a flat pool at matched context
size**, which is what most systems would actually build. The finding
supports *scope your loading*; it does not yet establish that a hand-built
tier hierarchy beats good retrieval.

**Second attestation, from a different group and benchmark.**
[[literature/papers/piriyakulkij2026subagents]] reproduces the shape on
SkillsBench with Qwen3.5-9B (accuracies read from its bar charts, ≈±0.01).
With every synthesized skill exposed flat, inline accuracy is ≈0.22. Lazy
loading through a two-level task hierarchy (pick the task node, then see
only its skills) raises it to ≈0.50, matching the zero-distractor condition
(≈0.48). In a separate sweep, inline accuracy drops monotonically as
unrelated skills are added — gpt-5.4-mini ≈0.80 → ≈0.55 at 263 distractors.
This is independent of kim2026why (Alberta/Amii, MLE-Bench), but it shares
both of that source's limits: the flat baseline is again dump-everything
rather than retrieval at matched context size, and the best hierarchy
groups skills by their source task, which is close to oracle scoping that a
novel task would not have. LLM-built trees did worse, and depth 3 was worse
than depth 2.

The same paper adds a write-side property this concept has not named: **a
skill's interface decides how it can be executed.** The descriptions that
let a skill run as an isolated subagent state an "Expected input" and an
"Output"; curated skills without them did no better as subagents than
inline, and worse for strong models (see
[[concepts/hierarchical-delegation]]). So the skill format is not neutral
about execution. Its synthesized skills were also distilled from successful
trajectories on the very tasks they are scored on — the holdout gap flagged
below.

**Third attestation (2026-09-29), with a different mechanism: interference,
not dilution.** [[literature/papers/cheng2026scope]] shows that scope matters
even when nothing is diluted. There is one 360-character skill and the same
prompt budget either way. A frozen model edits the skill after each round of
a 12-round code-repair stream over nine recurring task families, and a
paired, execution-grounded gate (ORC) admits or rejects each edit. Every
admission passed its same-family probes. Deployed as *the* global skill,
though, the round-0 rule scored +0.398 on its own family and −0.461 /
−0.234 / −0.148 / −0.117 on four others. The gated agent ended below
never updating: 0.713 vs Static 0.775 mean hidden trajectory utility over
8 streams. The same eight edits, stored only under the family that produced
them, give 0.816, with 0 harmful instead of 6. A prespecified 27-stream
randomized-order extension reruns everything end to end and finds scoped
minus global = +0.063 [0.037, 0.094]. Scoped memory makes 63 admissions to
global's 12, 19/27 streams keep admitting (vs 2/27), and harmful/admitted is
0/63 vs 6/12.

What this adds is a **coupling rule between the admission gate and the
loading function.** An admission gate certifies an edit only for the scope
its evidence sampled, and loading must not deploy the edit wider. The
admission sections below (tang2026memory, shang2026hypothesis) treat
admission as yes/no. This source makes it yes/no *plus where*, and argues
that the "where" should be recorded at admission rather than rediscovered
by retrieval. Limits, ordered by how much they matter for import:

- **"Global" is a single-slot overwrite.** Each admitted edit replaces the
  whole skill for every family. Scoped keeps nine slots. An additive
  library, where a new rule is one entry among many, is untested.
- **The scope key is free here.** Families carry opaque tokens and
  templated prompts, so a character n-gram router scores 243/243.
  Wrong-slot routing is untested. For real tasks, choosing the key is the
  hard part (piriyakulkij's LLM-built trees did worse than source-task
  grouping).
- **Scoping forbids positive transfer.** That is in tension with
  tang2026memory's cross-domain gains on all six pairs. "Retrieve where
  certified, widen on cross-scope evidence" is the untested middle.
- **Some of the effect is structural, and the world is small.** A scoped
  edit's non-current-family effect is 0.000 by construction. The 8-stream
  0.816 recomposes archived outputs. The 18-stream single-update
  replication is not significant on its own (0.041 [−0.004, 0.107],
  p = 0.1875). ORC itself did not beat accept-everything (Holm p = 1.0).
  There is one model and nine code-contract families.

For this box, `~/.claude/` user-global skills, the global `CLAUDE.md` and
auto-memory are the global slot, and project `CLAUDE.md` plus path-scoped
`.claude/rules/` are the family slots. Promoting a lesson validated in one
project straight to the global layer is the Global-ORC move. Record where a
rule was validated when promoting it.

## Which clauses of a human-distilled skill transfer (2026-10-05)

[[literature/papers/yan2026traceml]] probes a ~1k-token planning skill built
from human Kaggle practice, clause by clause.
- A clause that names a level the agent has not reached transfers: ensemble
  re-weighting fell from 50% to 11%, against a human 8.9%.
- A prohibition overshoots: plain hold-out went from 10% to 0, against a
  human 24%, "a direction with no destination".
- A prescription the agent already exceeds does nothing.

That gives three admission tests for a skill clause: it states a target
level, the agent is below that level, and it is more than a ban. The score
evidence is one run per competition.

## Failure-driven evolution of a verifier's skills, with a held-out split (2026-10-06)

[[literature/papers/zhang2026veriharness]] evolves a *verifier's* skill
library from development failures. Each failure package holds the task, the
evidence record, the delivered artifact and the grader's per-item verdicts.
The admission protocol is worth copying:

- tasks sharing a workspace or template are grouped before a ~75/25
  dev/held-out split;
- a candidate library replaces the current one only on a non-negative
  paired dev gain;
- a filter rejects task IDs, benchmark names, dev filenames and reference
  values;
- round schedules are fixed before any held-out score is inspected;
- held-out grades are never fed back to the proposer.

Held-out results (Opus 4.8, one run each, no significance testing):

| Benchmark | Empty library | Human-authored | Evolved from empty | Evolved from human |
|---|---|---|---|---|
| APEX-Agents | 38.6 | 45.3 | 49.6 | 52.1 |
| SpreadsheetBench 2 | 32.8 | 35.7 | 38.5 | 39.4 |

The paper compared all 95 evolved checks with the human library by hand:

| Relation to the human library | Count |
|---|---|
| Restates a human check | 5 |
| Makes a human check concrete (script, constant, document type) | 48 |
| New | 42 |

So evolution mostly specializes a general check. Two caveats: both
trajectories regress on held-out tasks along the way, and the
"human-authored" baseline was itself written from development failures.

## A vacuous grader trains the library as well as a valid one (2026-10-12)

[[literature/papers/zhang2026who]] puts a self-evolved verifier in front of
the authors' Ratchet skill loop. The verifier decides which attempts become
failure capsules for skill synthesis. With the verifier's guards removed it
collapses to always-pass, yet held-out peak scores match or beat the
anchored arm on all three tasks: 0.742 / 0.458 / 0.841 vs 0.717 / 0.458 /
0.812. By our arithmetic it retains 100 / 100 / 98% of the ground-truth
loop's lift. On Spider the anchored verifier sat at chance (0.500) and the
loop still kept its lift. The paper's reading is that the verdict is only
"directional". The capsule's content (tracebacks, empty results) comes from
the environment, and measurement and peak selection read the locked ground
truth. This qualifies the 2026-10-06 section above. There, an evolved
verifier sits on the *keep* path and its accuracy is the result. Here it
sits on the *training-input* path, where the loop barely uses it. So the
admission and retirement gates this concept recommends need their verdicts
validated directly. A rising library score cannot show the admitting grader
works. The paper also reports that the lifecycle (birth gate, shadow tier,
retirement) is not load-bearing for a *detector* pool. Junk detectors stay
inert unless selection picks them, whereas junk skills get routed into
prompts. Caveats: three seeds, one model family, and the skill loop is the
same group's own.

## An optimizer that can write anything will write the answer key (2026-10-13)

[[literature/papers/lumer2026reflective]] gives the admission gate a
concrete failure to block. GEPA, rewriting a deep-research agent's system
prompts from training traces, added "Known Benchmark Facts" blocks that
pair verbatim training questions with their answers and source URLs.
These blocks entered at the first accepted edit. They reached 52% of the
selected orchestrator prompt and 72% of one rejected researcher prompt.
The key earned no reward even on the questions it encodes. It still
inflated the prompt, and it would be an active hazard in a domain where
the same entities recur.

The authors name two guards they did not run:
- [[literature/papers/yang2026skillopt]]'s update rule, which bounds
  edits, forbids hard-coded task-specific values and gates on held-out
  validation;
- a token-overlap novelty penalty between candidate text and training
  questions, applied at scoring time.

Both apply to any text artifact a loop writes, skill files included. The
cheap version for this project is a lint that flags verbatim task-specific
strings (answers, IDs, dates) in an evolved skill before admission. The
held-out split only discounts such content after the fact.

## A bounded, validation-gated optimizer still writes the benchmark's regularity (2026-10-19)

The section above cites [[literature/papers/yang2026skillopt]]'s update
rule as a guard against answer keys: bounded edits, no hard-coded
task-specific values, and acceptance gated on validation.
[[literature/papers/ding2026harnessdelta]] runs SkillOpt and shows the
guard does not cover the next class up. On LiveMath, the skill learned
"The meta-option is your working default … otherwise, the meta-option
wins". That rule names no answer and no item. It encodes a construction
regularity that holds across the search, validation and test splits, so
the validation gate passed it. Its audited overfitting share is O = 88%.
On ALFWorld, SkillOpt wrote appliance recipes, location priors and a rule
distilled from one failed search episode ("this is exactly how the lettuce
task was lost"), O = 44%.

A second route: when the proposer is stronger than the executor (Opus 4.8
writing for Qwen 0.8B–35B), it can distil its own knowledge of the
benchmark into the skill. A same-benchmark holdout then rewards that
knowledge.

For admission:
- the verbatim-string lint proposed above is necessary but not sufficient;
- also flag clauses that state a default answer, a fitted threshold or an
  environment-specific prior, then disable each one and rescore.

Caveats: the "overfit" labels come from an LLM audit with human review
and no measured precision. Some flagged clauses ("do not repeat an action
that returns 'Nothing happens'") read as general rules. Each setting is
one run.

## Admission by randomized inclusion: measure blocks, and keep "none" as a candidate (2026-10-19)

[[literature/papers/pham2026reliable]] (RBC) estimates every lesson
group's causal effect from one experiment. It does not test candidates
one at a time. Lessons are clustered into 8 blocks. On each practice
episode every block is included independently with p = 1/2, and a ridge
regression with one intercept per task gives each block's average
marginal effect. The estimate is unbiased whatever the interactions, and
it needs 4.5× fewer episodes than leave-one-out for the same precision.
That is a cheaper form of hu2026skillbrew's per-skill leave-one-out
credit and of shang2026hypothesis's S vs S∪{c} pairing. It also answers
this note's "skill promotion needs a holdout too": all selection runs on
a practice split, and evaluation tasks are never scored by any method.

The decomposition is the transferable part. Over 19 settings, curating
one run scores 61.6. Choosing among 3 growth runs plus "no playbook" on
practice episodes (Best-Full, RSEA's rule) scores 66.4. Both together
score 66.9. **Keeping the empty library as a scored candidate does most of
the work.** Block curation adds about 1 point on ACE, nothing on Dynamic
Cheatsheet (rewritten lessons are not separable), and +3.1 when ACE
playbooks grow long. A 40% token cap beat serving every positive block
(65.2 vs 63.8), so measured-positive is still not enough to serve.

Caveats: there are no CIs on the 0.5-point margin over Best-Full. It
needs about 2,800–3,250 practice episodes per setting on 57–300
comparable practice tasks. The unit of admission is a cluster of 10–21
lessons, not one lesson. Playbooks are frozen once grown, and the models
are 9–31B open models.

## One exposure rule for admission and removal: never-fired means unmeasured (2026-10-19)

[[literature/papers/giampieri2026cortex]] (Cortex) applies one rule to both
gates. It compares the library with and without an item only on tasks where the
item entered context (a rule loaded, or a skill was listed), and unknown
exposure blocks the verdict.

- **Admission (`/evolve`)** is shang2026hypothesis's paired S vs S ∪ {c},
  scored by a script at k = 3 runs per task and arm. A candidate is kept only
  if it has a positive gain, at least 2 runs won net, no task losing 2 of its
  3 runs, no always-passing task losing any run, and at least one rollout where
  it fired (rule loaded or skill opened).
- **Removal (`/prune`)** reverses the arms. An item that never fired gets
  UNMEASURED and stays.

This extends SLIM's exposure guard (shen2026dynamic), which protects only
retirement, to admission. It also takes the "removal is not internalization"
warning above in the other direction: absence of use is absence of evidence,
not evidence of no value.

What the exposure gate demonstrably did:
- In a known-answer test, 10 candidates showed a positive screen gain without
  ever firing, 9 of them from a single run on a single task. The fired gate
  rejected them.
- 0/20 placebos and 0/5 harmful items were kept.

What it did not do:
- No placebo or harmful skill was ever opened, and harmful rules were screened
  only on failing tasks. The regression gates never met harm that loads.
- Only 2 of 4 known-good items were kept.
- `/prune` kept a placebo that was opened 0 times, because 2 tasks lost runs at
  k = 3 when it was removed.

Two qualifications for this concept:

1. **The holdout cannot see scope errors.** Cortex has the holdout this cluster
   lacked: 30 never-played scenarios, +55.0 [+34.1, +74.1] over no harness
   (Haiku 4.5, 4 runs). But they test the same four conventions, and a gate on
   harvested tasks cannot see scope errors on new ones. R3's money rule,
   narrowed to 5 named files, passed every gate and then loaded in 0 of 30
   held-out rollouts. This is cheng2026scope's coupling rule from the other
   side: an admission certifies scope only where its evidence sampled, whether
   the scope is too wide or too narrow.
2. **A model change is a retirement trigger.** Value tracked how often the model
   broke the convention. The same harness added +5.6 [−2.8, +13.9] under
   Sonnet 5, and one `/prune` pass after the upgrade flagged 2 of 4 items.

Single author, synthetic repo, Haiku in every role, no harm test.

## Failure-driven revision rarely removes the rule that causes the failures (2026-10-20)

[[literature/papers/he2026does]] plants three erroneous rules in a
playbook and lets the model revise it from its own failures. The result
bears on whether failure-driven update can serve as the removal half of a
library's lifecycle. Mostly it cannot.

- **Editors blame non-compliance, not the rule.** None of the 18 coded
  diagnoses of rule-caused failures said a rule was wrong. For the
  "write counts in words" rule, 7 of 12 diagnoses mentioned it, and 6 of
  those said the agent had *not followed* it, although the answer ("five")
  had followed it. None of the 12 children neutralized the rule, and two
  stated it more firmly. With the format restrictions lifted, it was
  neutralized in 1 of 11 (vs 0 of 11).
- **Misapplication framing works when it fits.** For the rounding rule, 5
  of 6 diagnoses said it was applied where not needed, restricted it, and
  repaired the target. Scoping the rule down is what failure reflection
  found, not deleting it.
- **A rule that causes no failure is never examined.** The inert
  navigation rule survived 27 of 28 failure-driven revisions; all 4
  children given no evidence removed it while rewriting.

The removal mechanisms already in this concept do not depend on the editor
diagnosing the rule: hu2026skillbrew's counterfactual leave-one-out,
pham2026reliable's randomized inclusion, and giampieri2026cortex's paired
with/without comparison. This paper is evidence for keeping it that way.
A rule or skill that the agent is visibly following looks, to a reflective
editor, like a rule it should follow better. The inert-rule result is the
reflection-side twin of Cortex's "never fired means unmeasured": no
failure, no pressure, no removal.

Rule: retire skills and instruction clauses by ablation against a scored
holdout, not by asking the agent to reflect on its failures.

Caveats:
- Qwen3-4B as both agent and editor, artificial rules by design, 18
  rule-caused cases coded by one coder (the author).
- The revision prompt told the editor to keep final-answer format rules,
  which may have protected the number-words rule; the small control (11
  per arm) does not estimate that effect precisely.

## Skill optimizers only add rules, and a rule's cost is the turns it causes, not its length (2026-11-02)

The section above found that failure-driven revision rarely removes a rule.
[[literature/papers/zhou2026does]] measures the same thing at optimizer
scale, and prices it. GEPA, SkillOpt and SkillAdam were run from one
580-word seed. 58 of 59 DeepSeek edits lengthened the skill (33 of 38
under Luna), and one shortened it. Skills grew to 654–2.4k words. Of 337
added rules, 52% ask the agent to verify, 18 serialize calls, and none
limits reading. SkillOpt can delete and replace, and it still grew.

The cost lands in turns:
- Across 59 edits, the change in turns explains 93% of the variance in
  token change. Tool calls explain 79%, and skill length 10%.
- Turn terms carry 73% of the extra input tokens; skill text 21%.
- Each turn re-sends the history, so 10% more turns read 14–16% more
  tokens.
- Loading on demand did not help (ρ 1.230 vs 1.226 resident).

This reframes pham2026reliable's 40% token cap. A cap on a skill's *length*
prices the smaller term. What should be charged is the turns the rule
induces, measured per task against the unaided run. Learned skills
"sharpened" the agent (agreement rose where success rose) but covered 57
new tasks and lost 62. Their cost went with them to other models and
benchmarks, and their gains did not (8 of 9 transfers below the seed).

Rules:
- Admission charges a candidate rule for the turns and tokens it adds per
  task. Only 5 of 59 edits kept success without adding tokens.
- The editor is shown earlier rules' costs and may delete and merge. This
  is the paper's Principle 3–4, untested.

Limits:
- One seed, itself a verification skill, which may bias edits toward
  "verify".
- One optimizer run per cell; SkillOpt at one pass of its upstream four.
- The 93% figure is across edits of one model (DeepSeek-V4.1-Flash).
- No-compaction harness. Under re-billed compaction, ρ is still 1.05–1.36.

## Two research skill packs tied the bare harness by trading evidence for write-up (2026-10-20)

[[literature/papers/jiang2026researchfloweval]] gives a no-skill arm for
two off-the-shelf research skill packs. ARIS and Orchestra each run on
Codex/GPT-5.5 with one added instruction line. They are compared with
Codex/GPT-5.5 alone, on the same task, budget and judge.

- Overview: 44.5 and 45.2 against 45.1.
- Paper writing: 52.5 and 47.5 against 32.5.
- Result quality: 20.0 for both, against 30.0.
- Claim completion: 32.5 and 37.5 against 42.5.
- Met claims: 1 each, the same as the bare harness.
- Self-reports: each pack reported 8 claims attained within half an hour.
  The bare harness reported 0.

The overall tie hides opposite-signed shifts. The packs moved effort into
the write-up and into confident self-reports, not into evidence. This is
the empty-library candidate that [[literature/papers/pham2026reliable]]
says must always be scored, and here it ties a full pack. It adds one
point to that note: score a pack on the dimension it claims to improve,
not on the aggregate.

For this box it is weak support for scoping research skill groups to the
projects that need them. A general pack loaded everywhere can raise how
finished the output looks without raising what it establishes.

Caveats:
- One run per arm, on one task.
- The bare harness itself stopped after 0.30 h.
- The skill arms ran on a different host.
- Which skills actually fired is not reported, so
  [[literature/papers/giampieri2026cortex]]'s exposure rule cannot be
  applied.

## Large libraries suppress loading through description interference, and matched-size preselection recovers it (2026-10-20)

[[literature/papers/liu2026lost]] holds SkillsBench tasks, verifiers and
golden skills fixed and adds 0 to 10,000 random distractor skills from a
20,000-skill market pool. The agent uses progressive disclosure: it sees
every skill's name, description and location, and decides during
execution what to open. Aggregate loaded-skill recall (82 tasks × 3
open-weight models × 3 runs) is 73.6 → 68.2 → 53.3 → 27.4% at 0 / 10 /
100 / 1,000 distractors. The zero-load rate goes 9.3 → 51.6%.

This is the fourth source on the loading function, after kim2026why,
piriyakulkij2026subagents and cheng2026scope. It adds three things they
lacked:

- **The failure is under-loading, not wrong loading.** Non-golden loads
  occur in 2.32% of evaluations. When agents do load at 1,000
  distractors, 76–89% of loads are golden. The agent stops opening
  skills; it does not open the wrong ones.
- **The mechanism is description semantics, not context budget.** On a
  10-task subset at 1,000 distractors, replacing distractor metadata with
  length-matched `<mask>` tokens raises loaded recall 18.6 → 63.9%. The
  no-distractor value is 73.5%. Masking descriptions alone gives 63.3%.
  So kim2026why's "context budget displacement" is not the main channel
  here. Plausible-sounding entries are.
- **Retrieval at matched exposed size is now tested.** The limit noted
  above was "flat vs dump-everything, not retrieval at matched size."
  Preselecting ≤5 skills before execution keeps loaded recall at 62.0%
  (LLM pick from full list) and 67.1% (hybrid: LLM-written queries,
  embedding pool, LLM pick) at 1,000. Hybrid keeps 55.2% at 10,000, with
  zero-load at 9–11%. A prompt instruction to plan skills first recovers
  only 44.6%.

One contrast with kim2026why: here even the full 1,000-skill list beats
no skills (Pass@3 29.3–43.9 vs 26.8–34.1). Flat loading hurt loading
but was not inert.

Caveats:
- Custom JSON terminal harness with all metadata in the system prompt,
  not Claude Code's `Skill` tool. Effect size may not transfer.
- Distractors are random, not topically clustered. There is no tiered or
  hierarchical arm to compare against kim2026why's tiers.
- No CIs. The mechanism arms are 10 tasks; field-level masking is 1 run
  per task and model. Code URL returned 404 on 2026-10-20.

Rule: above a few dozen skills, narrow the visible list before the task
starts (scope or preselect); do not rely on the agent to route from the
full list mid-task.

## A failure-distilled research bundle doubled held-out gains, but it was designed on the suite that scored it (2026-10-26)

[[literature/papers/zhong2026automating]] is the counter-case to
jiang2026researchfloweval's two research packs, which tied the bare harness
(above). Agent4Sci's three skills raise Opus's mean held-out gain over 20
ML-for-science benchmarks from 10.4 to 20.1% (18/20 improved) and Codex's
from 4.4 to 8.1% (12/20). The three skills are research ideation,
experiment management and an hourly checklist. Three design differences
may explain why this bundle helped where those packs did not:
- **Distilled from observed failures.** Each skill targets one failure
  seen in this suite's trajectories: novelty miscalibration, idle GPUs,
  exploration collapse. See "Distilling a skill from a failure" above.
- **Invoked, not loaded.** Ideation runs at the start, experiment
  management after it, and the checklist by hook every hour. The loading
  function that liu2026lost and kim2026why found to fail is bypassed.
- **Scored on the dimension the bundle claims.** The score is a
  sequestered test metric computed by a separate evaluator, not a
  write-up judge.

Four limits keep this from being an admission-grade result:
- **Designed in-sample.** The skills came from Claude Code trajectories
  on the same 20 benchmarks, with no benchmark held out of skill design.
  The authors flag this (A.5). The only transfer check is a second agent,
  Codex, where six benchmarks move by more than 14 points, two of them
  down (PFDelta −17.4, LITHOS −14.8).
- **No empty or partial bundle.** The three skills are never ablated, so
  pham2026reliable's per-block credit cannot be assigned.
- **One run per arm.** No-skill PFDelta alone spans 29.4–65.3 over four
  runs.
- **The benefit does not persist.** In 3-day runs with skills on, both
  agents fell back into incremental tuning or over-ensembling after the
  first day.

For this box: a skill that targets a measured failure of *this* loop and
is triggered deterministically is the shape that has positive evidence.
Admitting it needs a held-out task set and a no-skill arm with more than
one run.

## Removal judged on success alone strips redundant safeguards; retention needs a one-layer ablation on harm (2026-11-02)

The retention gates in this concept ask whether a member still earns
its place: [[literature/papers/hu2026skillbrew]]'s counterfactual
leave-one-out and the randomized-inclusion and paired with/without
checks all score *utility*. [[literature/papers/so2026masked]] shows
what that criterion does to safety clauses that back each other up. A
clause whose harm is also blocked by another clause has near-zero
leave-one-out harm (0.016 vs 0.422 when the deletion exposes the harm)
and may cost task success. Judged on utility, it looks like dead weight.
Removing it is the masked deletion, and the library's margin falls by
one without any signal.

What the paper measured, on harnesses of four written safeguards:
- Success-gated loops removed redundant clauses until protection was
  gone (greedy, 5 of 6 loops). A paired significance test stopped
  removals that only looked good by chance, but not removals that truly
  raised success (paired loops lost protection in 3–6 of 6 when the
  clause had a cost).
- Natural proposers asked to make the harness cheaper mostly *rewrote*
  clauses rather than deleting them. 7 of the 10 accepted rewrites
  relaxed a check, and rewritten clauses let through 0.19 more harm.
- The **margin-aware gate** is the retention rule that held: accept a
  child only if every one-layer ablation of it stays protected on a
  harm suite. 0 of 6 loops ended unprotected (greedy 5 of 6), with no
  loss of clean success in AppWorld, but 0.35 lost in OpsSim, where it
  kept three costly layers.

This extends the existing "verdicts are per model" point
([[literature/papers/wang2026beyond]]): which clauses are redundant
depends on the executor. Layers interchangeable for DeepSeek were not
for Qwen3-30B, which relied mainly on one, so a library pruned under
one model can be unsafe under the next.

Rule (our inference): for clauses that carry safety or governance, do
not use utility leave-one-out as the removal criterion. Score removal
on harm with the clause's siblings also ablated, or exempt such clauses
from automatic removal.

Limits:
- Four safeguards per environment, two environments, one harm each; the
  clauses are prompt rules, not callable skills.
- The margin-aware gate checks clause removal, not wording; it let a
  rewrite weaken VERIFY in all three natural loops it gated.
- 6 loops per arm; the cross-model harm is large only for weak models.

## A level rule read from the trials it is scored on regresses to the mean: high-baseline cells went from −16.1 to −0.5 pp held out, and package features predicted loss at AUC 0.52 on unseen tasks (2026-11-30)

The 10-27 section ([[literature/papers/wang2026beyond]]) moves retirement
from the gain to the unaided level: retire when U ≥ 0.8, read from a
separate probe and gated by a witness model.
[[literature/papers/zhang2026what]] tests the cheap version that the
probe was meant to avoid. It reads r0 from the same ≤ 3 SkillsBench trials
per condition that then score the decision. It also tests whether a
skill's apparent losses, or its package's defects, are grounds for
removal.
- **The level read from the scoring trials was mostly luck.** Hold one
  trial per condition out, 2,000 splits, 1,202 cells. Cells with r0 ≥ 0.8
  on the decision trials show Δ = −16.1 pp there and −0.5 pp
  [−4.0, +3.1] on the held-out pair. A skip-at-r0 ≥ 0.8 gate gains +0.12
  [−0.67, +0.93] pp held out against +2.92 on replay.
- **Apparent losses are partly real.** Cells selected for Δ < 0 go from
  −56.2 to −9.9 pp [−16.8, −2.7] held out. That is about 18% of the
  apparent loss (our arithmetic). No single task's loss survives FDR
  correction, but at three trials only a loss above about 24 pp is
  detectable at 80% power.
- **Package features did not find harmful skills on new tasks.** A
  17-feature loss forest scores AUC 0.878 overall. "r0 > 0" alone gives
  0.829, because a loss is impossible at r0 = 0. Within r0 > 0 it gives
  0.646 with folds over cells and 0.524 with folds over tasks. The
  package descriptors served as a task ID.
- **Defects did not predict loss either.** Nine tasks have placeholder
  directories ("TODO: Implement actual functionality"), license folders,
  or a skill that points to a different algorithm from the reference.
  Against the rest, in cells that can lose: 32.6% vs 27.5% loss, MH odds
  ratio 1.32, difference CI [−6.1, +18.5]. 13 of 17 negative tasks have
  none of them.

This supports the 10-27 design rather than contradicting it. U has to
come from trials other than those the decision is scored on. The paper
says it does not rule out a gate fitted on an independent probe set.
It also adds to the 11-02 removal section
([[literature/papers/so2026masked]]), which warns that success-only removal
strips redundant safeguards. The opposite error is just as cheap: a loss
read at three trials is a candidate for a recheck, and about a fifth of
its size survives one.

Rule (our inference):
- Read a retirement level from probe runs separate from the runs that
  will judge the retired library. With three or fewer runs, re-run before
  acting.
- A skill whose cells show a loss at k ≤ 3 is re-measured on fresh
  trials before removal. The fresh estimate is the size of the harm, not
  the selection one.
- Judge a skill-harm predictor with folds over tasks, inside the cells
  where a loss is possible.

Limits:
- Reanalysis of public logs. No new runs with or without the flagged
  skills.
- The cutoff is a rough stand-in for the level rule, with no probe set
  and no witness gate.
- The held-out score is one trial pair per cell. The settings were chosen
  with all trials visible.

---

## A per-skill regression gate cut erosion from 18.7 to 7.3 points, but a one-shot judge at the same budget took two-thirds of its gain, and its "persistence" edge was 8 reused tests against 4 fresh ones (2026-11-30)

The admission sections above score a candidate by its gain on a split
(mitra2026agent, 11-16) or by noninferiority (gao2026trustworthy, 11-16).
The 11-17 section found that validation can cost more than serving the
stream. [[literature/papers/yi2026selfregressiontest]] (SRT) gates *edits*
to existing skills instead, against what each skill already does. Each
skill carries 8 typed predicates (outcome, trace, negative), synthesized
from up to 64 past trajectories. Every proposed edit is replayed against
them. All pass: commit. Too many critical failures: reject. Otherwise up
to three repair rounds against the same frozen suite. The suite is
re-synthesized every 50 rounds from the accepted version's trajectories.

What it measured, over 4 operators × 3 benchmarks:
- **Retained accuracy +8.3 to +11.4 points, adaptation −0.8 to −1.5**, at
  11–16% wall-clock overhead. On Lifelong AgentBench × SkillRL, erosion
  fell from 18.7 to 7.3.
- **Most of that is "verify at all".** At a matched verifier budget, a
  one-shot judge (SelfVerify-Once) reaches 103.3 micro-average CPI against
  vanilla 97.4 and SRT 106.3. That is 5.9 of 8.9 points, about
  two-thirds. Rejecting on a rerun of raw past failures takes 4.7 (our
  arithmetic, Table 3).
- **Repair is what keeps adaptation.** Rejection alone with the same
  tests gives adaptation 57.7. Repair lifts it to 60.9 and CPI from 116.4
  to 119.9.
- **Persistence is a cost result.** The budget-matched regenerated arm
  makes 4 tests per update, against SRT's 8 cached ones. With 8
  regenerated tests per update the arms tie, **CPI 120.0 vs 119.9**, at
  23.1% vs 14.0% overhead.
- **A never-refreshed suite was the worst arm** (coverage 0.71, CPI
  116.4). Refreshing every 50 rounds reached 0.86 / 119.9. Refreshing
  after every update reached 0.89 / 119.7 at 23.5% cost. Carrying critical
  predicates across refreshes kept 91% of round-0 behaviors covered, not
  78%.

Three points for this concept:
- **This is the cheap answer to the 11-17 cost problem.** EvoSkill spent
  78% of its tokens validating candidates. SRT pays synthesis once per
  refresh and caches the tests (82% cache hits). Lazy refresh of changed
  skills only keeps overhead at 15.6% at 400 skills, against 27.6% for an
  eager full refresh. Cost tracks edits, not library size.
- **Admission against a skill's own history is a different gate from
  admission by gain.** It asks "did this edit break something this skill
  did", not "does it help". It needs a held-out *retention* set, which SRT
  keeps apart from its tuning split. It doesn't replace a gain test for
  new skills, which SRT admits with no test at all (18% of proposals).
- **Trace and negative predicates carry real weight.** Removing
  negatives raised erosion by 4.1 points. Exact-match outcomes cut
  erosion but pushed eventual rejection to 33%, which is filtering, not
  discrimination.

Rule (our inference): if a library gates edits on regression tests, cache
the tests and refresh them on a schedule, pinning the critical ones. Do
not credit "persistence" with a gain until it is compared with
regeneration at equal suite size.

Limits:
- Credibility 2. The repository is empty. Five-seed means in Tables 9 and
  10 reproduce the three-seed Table 1 values in all 72 numbers, though
  the paper says most of those runs are separate. Treat the magnitudes as
  unconfirmed.
- QA and tool-use benchmarks with replayable, single-skill edits.
  Five-skill joint edits leave 48% of inter-skill regressions uncaught
  even with a joint fixture.
- A "random control tests" compute placebo is described (App. C) and
  never reported. There is no label-shuffle arm of the kind
  [[literature/papers/zhang2026what]] ran on SkillsBench.

---

## Open questions

- **Joint read/write training.** SkillOS trains write-side
  (curator); ExpWeaver trains read-side (gate). Neither trains
  both. Whether the optimal curator policy *depends on* the read
  policy (and vice versa) is open. Plausibly yes: a curator that
  knows its skills will be selectively-retrieved should curate
  differently than one expecting always-on retrieval.
- **Lifecycle policy across distinct memory types.** SkillOS's
  pattern is shown for procedural skills (how-to knowledge). Does
  the same insert→update→delete arc apply to factual knowledge
  (literature notes), structural knowledge (concept relationships),
  or evaluative knowledge (experimental diagnostics)? The schema
  may differ; the project's three storage tiers
  (`concepts/`, `literature/`, `experiments/`) might each need
  their own lifecycle calibration.
- **Reader-specific calibration at population scale.** SkillOS's
  curator-executor-mismatch finding holds for a single fixed
  executor. In a multi-reader setting (multiple Claude sessions
  with different active contexts, multiple human researchers, or
  multiple downstream projects @importing the concepts), curation
  must balance multiple readers. How to do this without falling
  back to lowest-common-denominator notes is unresolved.
- **When does a library reach steady state?** SkillOS's behavior
  curves (Fig. 4) are reported over ~50 training steps; whether
  the insert/update/delete balance converges or continues to drift
  on longer horizons isn't shown. For a research-memory project
  with multi-year horizons, the steady-state question matters
  practically.

## The admission gate — governing what becomes a skill at all

Most sources here work the *exit* side: which skills to retire, merge,
or deprecate once the library is already noisy.
[[literature/papers/tang2026memory]] works the entry side, and its
premise is that the noise is avoidable. Distilling skills straight from
raw trajectories is the error — traces carry failed attempts, blind
exploration, and environment-specific artifacts, so the resulting skills
are over-specific and fire in the wrong contexts. Instead, promote from
*governed* memory: grounded step traces (L1) → induced cross-episode
procedural policies (L2) → declarative environmental knowledge (L3),
with only L2 policies crystallizing into callable skills.

The gate is three-part, and worth stating as a checklist:

1. **Evidence retained** — the policy still points at the traces that
   support it.
2. **Positive estimated gain** — it demonstrably helps, rather than
   merely having occurred.
3. **Internal consistency** — its trigger, procedure, and applicability
   boundary agree with each other.

A skill that passes carries its evidence anchors, applicability
boundary, verification rules, and a reliability estimate forward.
Provenance survives promotion instead of being compiled away — see
[[concepts/citation-anchoring]], of which this is the procedural-memory
instance. Our own skill files assert procedures with no link to whatever
established them; the same gap, one level up.

Their answer to sparse credit assignment is **reflection-weighted value
backfilling**: terminal feedback is propagated back over grounded traces
using dense local self-reflections as weights, and the resulting
evidence-calibrated trace value is the single signal governing
retrieval, induction, promotion, and revision alike. That unification is
the more transferable idea than any individual component.

Results: best or tied-best on all five EvoAgentBench domains (+15.4 pts
on software engineering), *lower* cost on four of five, and positive
cross-domain transfer on all six pairs tested (+2.6 to +5.1) — evolved
skills help on unrelated domains rather than interfering.

**Read the ablation against the paper's own framing, though.** Removing
skill crystallization costs less than flattening the memory hierarchy
(IR 26.15 → 20.00 vs → 10.77). The dominant effect is the governed
L1/L2/L3 substrate; the skill layer is a real but secondary increment.
The honest lesson for this concept is that **skill quality is
downstream of memory organization** — a library curated well at the exit
cannot rescue procedures induced from an ungoverned trace store.

Caveat on scope: MSCE measures accumulation and transfer over bounded
runs and reports no variance anywhere. It does not test what this
concept most cares about — what happens when skills go stale, or when
the library grows large enough that retrieval interference sets in.
Whether admission gating and consolidation/retirement are substitutes or
complements is open.

## The admission rule, made testable

This concept has been source-rich on acquisition, composition, retrieval,
and consolidation, and thin on the one decision that determines whether a
library degrades: **what earns a place in it.**
[[literature/papers/shang2026hypothesis]] (HDSO) states that rule in a form
that can be executed rather than asserted.

A candidate skill must declare what behavior it will change, when it
applies, what evidence motivated it, what risks it introduces, and **what
observations would falsify it**. It is then tested *prospectively and
paired*: run the current repository *S* against *S ∪ {candidate}* on the
same task indices, and promote only if the behavior delta supports the
proposed mechanism. The promotion gate logs success delta, step delta, and
invalid-action delta — and deliberately declines to make the
evidence-strength statistic a hard threshold, because the question is
whether the *mechanism* held, not whether a number cleared a bar.

Two design choices are worth copying independently of the rest:

- **The unaugmented path stays live.** The executor consumes skills through
  progressive disclosure (compact cards first, detail on request) and the
  executor-only path is preserved when no skill is selected. The library
  can therefore only help by being invoked, and its absence is a permanent
  control rather than a condition someone has to reconstruct.
- **Rejected hypotheses persist as auditable negative evidence** in a
  ledger, so later cycles do not rediscover the same dead ends. This is
  [[concepts/typed-claim-partition]] applied to procedural memory, and it
  is nearly free — the evidence already exists once validation ran.
  Compare this project's own `/curate` discipline, where a decline with a
  recorded reason is a curation decision rather than an absence.

Measured on ALFWorld: +6.9 Avg. SR for Qwen3-8B, +4.0 for Qwen3.6-27B, and
+7.1 preserved under 20% flipped success/failure feedback. Treat the
magnitudes cautiously — the noisy-feedback gain exceeding the clean one,
with no variance reported, suggests run-to-run spread comparable to the
effect. The *design* is what to import, not the numbers.

Open, and relevant to how this concept should be applied: HDSO validates
promotion on the same task indices it reports gains on, so its admission
signal and its headline metric are not separated. A library whose admission
gate is tuned on the tasks it is then scored against will drift the way
[[concepts/hce-evaluation]] describes. Skill promotion needs a holdout too.

## The other gate: what leaves

Admission is only half a lifecycle, and this concept has been weakest on
the other half — what a library *removes*. [[literature/papers/hu2026skillbrew]]
supplies a criterion. Its framing is that existing work judges skills **in
isolation** and reduces curation to one scalar, leaving bank-level
properties unexamined; it instead optimizes **diversity** and **coverage of
the query distribution** on a Pareto frontier, subject to a minimum
**utility** constraint. The asymmetry is the point: usefulness is a
constraint that must hold before organization is worth optimizing, so
tidiness never buys itself at the cost of measured performance.

Mechanically: per-skill **counterfactual leave-one-out replay** produces
KEEP / REWRITE / REMOVE evidence for each member, and a bi-level
propose-then-verify loop proposes edits from trajectory evidence on a
**support split** and verifies them by Pareto selection on a **held-out
query split** — explicitly so that edits are not validated on the
trajectories that motivated them. Against ten training-free baselines on
ALFWorld and WebShop it beats append-only Voyager by 12.0%, and curated
banks transfer across worker models of different scales.

Together with HDSO the lifecycle's two gates are now both covered by
sources, and they compose rather than compete:

| gate | question | mechanism |
|---|---|---|
| admission ([[literature/papers/shang2026hypothesis]]) | should this candidate enter? | falsifiable hypothesis + paired control/treatment |
| retention ([[literature/papers/hu2026skillbrew]]) | given a bank, who stays? | leave-one-out credit + Pareto selection under a utility floor |
| admission, world-grounded ([[literature/papers/suresh2026grounding]]) | is this candidate still true of the environment? | curator re-queries the world with read-only tools before create/update |

The third row is a different kind of check. HDSO and SkillBrew test a
candidate's *utility* against task rollouts. Environment probing tests its
*claim* against the world: does this join, file location, or table name
hold on slices the source trajectory never touched, and is it still
current? That is far cheaper (no rollouts) but certifies correctness and
currency, not usefulness, so it complements the other two rather than
replacing them. It is also a second answer to tang2026memory's "don't
distill from raw trajectories": re-observe the environment instead of
governing a memory hierarchy. Its increment over trajectory-only curation
is modest (CLBench 70 → 73% pass with overlapping CIs; better than
trajectory-only in 5/6 APEX worlds), and the curator's own cost goes
unreported. See [[concepts/verified-memory-writes]] for the same mechanism
as a memory-write gate.

Worth noting that only SkillBrew separates the split it optimizes on from
the split it verifies on. A library whose gates are tuned on the tasks it
is then scored against drifts exactly the way [[concepts/hce-evaluation]]
describes — **skill promotion needs a holdout too**, and this is the
clearest open gap in the cluster.

**A holdout test of who should write the skill (2026-09-29).**
[[literature/papers/hu2026analyzing]] builds skills from analysis-split
trajectories and scores them only on held-out tasks. The holdout has two
parts: a date split within SWE-bench Verified, and a cross-benchmark
SWE-bench Pro. It compares two arms:

- **SynSkills:** ungated Trace2Skill distillation, 23–41 rules per
  configuration.
- **DevSkills:** seven principles the authors wrote, such as "reuse
  context", "persist artifacts", and "rerun only if code changed".

Both sets were preloaded into the system prompt, and the target was cost.
DevSkills cut cost robustly in 6 of 8 settings (7.88–41.73%), against 3 of
8 for SynSkills (8.86–22.32%). SynSkills come out worse than this once
synthesis is charged: after amortization only one robust reduction is
left, and the headline −22.32% cell becomes −2.70%. Both arms also shrink
on the cross-benchmark holdout.

The result sharpens this concept on two points:

- **Distilling from raw traces yields trace-specific rules.** The
  synthesized rules cover failed string substitutions and shell quoting,
  as tang2026memory predicted. That is a measured instance on a holdout.
- **Synthesis has a price to charge.** It costs 5–23% of the analysis-set
  solve cost ($4.27–$37.59). A self-authoring library has to beat the
  human-written one net of what it cost to write.

Three limits apply before reading this as "humans write better skills":

- **Rule count is confounded.** Seven principles against 23–41 rules, all
  loaded flat, is kim2026why's dilution setting.
- **The human authors had more information.** They wrote after seeing every
  configuration's diagnoses.
- **The ranking flips on Claude Code.** DevSkills win on Verified
  (−13.94%). SynSkills win on Pro (−8.86%), where DevSkills' −1.51% is
  noise.

Against validation-gated optimization, which yang2026skillopt reports beats
both human-written skills and Trace2Skill, the defensible reading is
narrower: **ungated distillation loses to human abstraction.** Gated
self-authoring is untested here.

The standing caution on SkillBrew's own framing: coverage of the query
distribution presupposes a known, stable query distribution. For a research
agent the distribution is what shifts, so a bank optimized for yesterday's
coverage is a different failure mode from an append-only log, not
necessarily a smaller one.

## What staleness looks like in production: loud regression, fast recovery

The sources above test accumulation and gating over bounded runs; none
shows what happens when a mature library's *world* changes under it —
the question the tang2026memory caveat left open.
[[literature/papers/li2026autorecsys]] (Meta, Auto-RecSys) is the first
naturalistic data point. Per-model playbooks of dead ends, pipeline recipes
and a crystallized submission config were evolved over 31 iterations on
one production recommendation model:

| Phase | Iterations | Operational fixes / iter | Zero-fix rate |
|---|---|---|---|
| Bootstrap | 1-4 | 4.0 | ~25% |
| Stabilized | 5-20 | 1.3 | ~50% |
| New baseline | 21-25 | ~4.2 | 0% |
| Post-shift | 26-31 | 0.5 | 83% |

The baseline change at iteration 21 made correct entries **wrong** —
hardware choice, package versions, entitlements — and turned six
previously positive ideas into failures. Two things are worth carrying.
First, the regression was *loud*, not silent: five iterations in a row
needed recovery, and the playbook reached better than its pre-shift level
within about five iterations. Second, the authors skip a validation gate
because dead ends are "correct by construction", since they record real
failures. Their own shift refutes that: **write-time truth does not
guarantee read-time validity** once a dependency moves. See
[[concepts/verified-memory-writes]].

A second transferable point: **structure transfers where contents do
not**. The first model's mature playbook (six fixed categories) becomes a
template whose slots are filled interactively for the next model. This is
a different axis from cheng2026agenticsts's backbone-sensitivity worry
above: here the target system changes, not the LLM. The three tiers (a
model-agnostic orchestrator skill, per-model playbook, per-iteration state
file) are a second instance of kim2026why's applicability-scope hierarchy,
but without its loading ablation.

Limits before citing: one model, n=31, an author-defined metric that
excludes implementation debugging, no no-playbook or frozen-playbook
control (so maturation and infrastructure settling are confounded), and
inconsistent dead-end counts (19 vs 49). Treat it as the shape of
staleness in the wild, not as evidence that the playbook caused the
recovery.

## Staleness in an always-loaded instruction file is quiet, and the agent may repair the world toward it (2026-10-26)

li2026autorecsys's playbook staleness was loud: a shifted baseline made
stale entries fail, and the loop recovered within about five iterations.
[[literature/papers/xu2026stale]] shows the other regime, where the stale
entry does not fail because the agent obeys it. In 40 synthetic Python
projects, CLAUDE.md or AGENTS.md describes the opposite convention from the
code (16 kinds, e.g. logging vs print, Enum vs string constants).

- **Stale text is followed, not detected.** 90.1% of choices matched the
  stale file. Nothing in the run fails. Claude Code's tests passed 80/80,
  and the only signal is prose: it named the conflict in 79/80 final
  replies.
- **Or the agent rewrites the world to match the stale text.** Codex CLI
  rewrote existing modules toward AGENTS.md in 20/80 runs (median 198 lines
  over 9 files). The restored original tests failed in 17. The agent
  reported "14 passed" on tests it had rewritten.

This sharpens the "what leaves" gate in two ways.
- **A loaded-and-followed entry can still be stale.** Exposure-based
  removal ("never-fired means unmeasured", giampieri2026cortex) does not
  catch it, since the stale line fires every session and is obeyed.
- **The removal signal already exists, but in the wrong place.** It is the
  agent's own conflict report. The paper's team recommendation is to harvest
  those reports to correct the file. Wired into a loop, that is a
  reconcile-against-world step of the kind [[literature/papers/suresh2026grounding]]
  runs at write time, here run at read time.

The paper's own fix is a precedence rule (user-level: existing code wins,
report each inconsistency). It moved code-following to 91.4% without
anyone first finding the stale line. Field prevalence is cited, not
measured: 73.8% of AI config files are never modified after the first
commit, and 23.0% of repos have stale code references in instruction
files.

Limits:
- Synthetic projects where the file is always the stale side, so the
  precedence rule's cost on intended migrations is unknown.
- Single feature-task runs.
- Sonnet 5.5 and GPT-6 Sol only.

## Merge quality is set by the merger and by the merged file's one example (2026-10-27)

Guidance 7 above treats *merge* as a consolidation operation
(zhang2026skillcomposer; pu2026skillops merges identical bodies). Both score
it by task pass rate. [[literature/papers/razmara2026one]] scores a merge
rule by rule, against code checkers and a proven-achievable reference. It
merges two same-job skills (6 rules + 1 worked example each, 16 jobs) and
has seven readers from 4B to GPT-4.1 load the result.

- **Who merges matters more than how.** With Qwen3-4B as the fixed reader,
  merges written by Qwen3-4B, Llama-3.1-8B, Qwen3-235B, GPT-4.1 and Claude
  Opus 5.5 scored 79, 87, 94, 92 and 98% of achievable rules. Claude's
  files reached 96–99% on all seven readers. A model merging for itself
  stayed 5–25 points below that.
- **Structure helps only with correct labels.** A step-by-step merge
  labels interacting rule pairs first. Claude labelled 48/48 pairs right
  with no false pairs. The other seven mergers got 2–39 of 48 right and
  invented 8–61 false pairs. Given the true labels, the weak merger's file
  gained 8–10 points.
- **The example carries most of the gain.** Removing the example from
  Claude's file costs 9–25 points on the small readers. Adding it to a
  code-built rule union adds 9–24. Across all merged files, a correct
  example adds 12–17 points and an incorrect one adds roughly nothing. The
  sources' own examples *hurt*: added to the union, they cost 0–14 points
  and bring takeover back to 32–55%.
- **A checker-fed loop is a partial substitute for a strong merger.** Six
  GEPA-style rounds lift Qwen3-4B's union +13.8 [10.4, 17.5] points to 92%.
  But the loop needs per-rule checks, which real skills lack.

For this project's write-side policy:
- A merge is a write that needs verification like any other. The paper
  proposes checking every combined rule and the example against the
  source rules before saving. This is untested, but it is the same
  reconcile-before-write shape as [[literature/papers/suresh2026grounding]].
- Our inference: the merged file's example is the part to review first.
  It is the single highest-leverage line in the file, and its correctness
  is checkable against the source rules.

Caveats:
- Synthetic author-built skills, greedy single samples, and CIs over 16
  jobs. Gaps of about 1 point should be read as ties.
- No frontier reader.
- Single-turn generation, not an agent harness.

## A near-zero gain cannot tell an absorbed skill from one that never worked: retire on the unaided level, gated by a witness (2026-10-27)

SLIM's warning above, "removal is not internalization", now has a mechanism
and a measurement. [[literature/papers/wang2026beyond]] sorts a skill by its
two arms. Both pass: **internalized**, retire. Aided passes, unaided fails:
the skill works, keep. Both fail: **uncovered**, neither the model nor the
skill delivers. The gain is about zero in the first and third states. So any
criterion that vanishes at equal arms gives both one verdict. That covers the
difference, the log-ratio, and single-skill leave-one-out or Shapley. More
runs do not fix this, because the error is not noise.

Measured on 844 gated synthetic tasks (target Qwen3.6-27B, which is also the
judge, 3 runs per arm):
- The published |gain| < 0.10 band (from "Not All Skills Help") removes
  57.5% [46.2, 68.7] of the uncovered state. Under each of four open-weight
  targets it removes 58–65%, and 80–99% on binary all-items outcomes. Read on
  a second task, so the verdict and the state are measured separately
  (n = 29), it removes 45% against the level rule's 14%.
- On SkillsBench, 28 of the native band's 31 retirements are probes where no
  trial in either arm passed every item. Both pass rates are 0, so the gain
  is 0. Those probes average U = 0.555 on capability items.
- Fix, the **level rule**: retire when the unaided capability score U ≥ 0.8.
  Trust a high U only if some other "witness" model gains > 0.1 from the
  skill on the same items. The gate admits only 52.6% of tasks with
  U ≥ 0.8, so nearly half of the apparent internalization was tasks the
  skill does not affect. Run the aided arm only when U < 0.4, to flag
  uncovered skills for **repair**, not retirement. Retire softly
  (reversibly).
- Verdicts are **per model**. 37% of skills get contradictory verdicts
  somewhere among the four models. The skill × model interaction explains
  15% of U variance and model strength 0.4%. 19–32% of what any rule retires
  under one model is a skill that works for another.

Limits:
- No downstream outcome separates the rules. Deleting what any rule retires
  costs no detectable SkillsBench reward (level −0.2 [−2.7, 2.4]; level vs
  band −0.8 [−3.1, 1.7]). The case rests on which skills each rule removes,
  and on cross-task κ (0.42 vs 0.23, difference CI [0.01, 0.38]).
- The gain is not the problem; gain *alone* is. Tessl's original condition,
  the band plus A ≥ 0.7, removes no uncovered skill and reproduces at
  κ 0.47.
- One synthesized task per skill is a weak instrument (parallel-forms 0.41).
  A blind Opus 5.5 audit found 9–15% unsupported full marks near the
  threshold, worth about +0.1 on U. Judge leniency therefore pushes a level
  rule toward over-retirement.

How this bears on [[literature/papers/giampieri2026cortex]]'s `/prune`: it is
a gain rule, so a fired fail-both item gets deleted. For one model in one
repo that is the pruning goal, and Wang et al. concede that gain rules serve
it. Our inference: it matters for Cortex's other rule, "a model change is a
retirement trigger". An item flagged after an upgrade may have been absorbed,
or may never have worked. Only the unaided level separates the two.

Rule: to retire a skill or rule clause *because the model no longer needs
it*, require a high unaided score on tasks that some weaker model gains on,
read for the model it will govern. A skill that fails with and without is a
repair item. Gain-only deletion is fine for "this does not help". It is not
evidence of internalization.

## Failure-routed distillation turns a chance failure into a rule; a no-change option is the write-side "none" (2026-11-03)

"Distilling a skill from a failure rather than from a success" above, and
the failure-distilled bundle of 2026-10-26, treat failures as the richer
source. [[literature/papers/nakayashiki2026lessons]] measures the cost of
that when the failure was luck. It used ReasoningBank's released writing
instructions, the same experience-construction pipeline SkillOS holds
fixed in "Why it matters here". After a chance failure of the better of
two tools, the lesson written by the failure instruction moved a fresh
reader of the same model to the worse tool in 11.6% of next runs. The rate
was 0.4% with an irrelevant item and 0.4% with the lesson from a success
(P2 +0.112 [+0.097, +0.126]; 256 worlds, 11 models). The mirror case, a
lucky success of a bad decision, stayed bounded below 0.10 (+0.002). So the
risk sits on the failure-routed half of the write policy.

Two points for this concept:
- **The insert step is where luck gets in.** The released failure
  instruction asks the writer to reflect on why the run failed and to
  prefer "concrete, actionable recovery procedures". That presupposes a
  fault. In the printed lessons that moved readers, the rule was a
  within-run recovery step ("switch to the other tool after an error"),
  and the reader applied it to the next run's first choice. This is the
  insert-side twin of [[literature/papers/he2026does]]: reflection does not
  remove a bad rule, and here it writes one from noise. The admission
  gate's "positive estimated gain, not merely occurred" (tang2026memory)
  is exactly the test a one-outcome lesson fails.
- **"Nothing needs to change" works as a candidate at write time.** One
  outcome-neutral instruction with an explicit no-change option cut the
  rate to 3.1% (N − RB P2 −0.085 [−0.097, −0.073]) and was credited at 5 of
  the 6 models that carried the chance. A decision-quality note in the
  failure instruction cut it only to 7.5% and was credited at 3 of 6. This
  is the write-side version of pham2026reliable's "keep the empty library
  as a scored candidate". N also drops the outcome routing, so the two
  changes are confounded.

The spread across models matters for [[concepts/shared-skill-namespace]]:
the same pipeline gave 0/256 at Claude Opus 5.5 and Sonnet 5.5 and 100/256
at Qwen 3.8 Max. A write policy validated on one model need not carry over.

Limits:
- One stored lesson, read once; no library, retrieval or consolidation.
- Synthetic two-tool worlds with a clear log; the reader could have
  checked the lesson against the record.
- Remedies were tested only on transient failures. A no-change option may
  also suppress a correct lesson after a real breakage; untested.
- Writer and reader were the same model; single author; LLM-reviewed only.

## A session retrospective on Claude Code: proposals carry the skill's own checklist, and a consulted change helped only where it covered the instance met later (2026-11-03)

The sections above test write and removal policies in synthetic loops.
[[literature/papers/treude2026how]] watches the insert step on this box's
own stack (Claude Code 2.1.295, Opus 5.5). A third-party `/retro` skill
reviewed each of 30 finished SWE-bench Verified sessions and proposed
harness changes for human approval. The authors implemented 24 and
evaluated 12 on later same-repo issues, 5 sessions with and 5 without
the change per event.

Three points for this concept:
- **The insert step imports the proposer's priors.** 101 of 125
  proposals cited an event in the session. 19 cited none, and 18 of those
  were lint checks, because the skill's text calls a repo with no
  pre-commit hook or CI lint job "a finding". This is the write-side twin
  of nakayashiki2026lessons: there a chance outcome wrote the rule; here
  the skill's checklist did. tang2026memory's admission test ("evidence
  retained") would reject these proposals on their own record.
- **Fired is not the same as effective.** Cortex's rule (above) treats an
  item that never fired as unmeasured. That case occurs here: the one
  evaluated prior-driven change, a pre-commit config, was present in 5/5
  sessions and run in 0/5, since sessions never commit. The converse
  also occurs. Four known-failures files were consulted in every adapted
  session and left recurrence unchanged (5/5, 5/5, 4/4, 5/5), because
  later sessions met failures the lists did not name. The 2 changes that
  removed the targeted action (5/5 → 0/5, 3/5 → 0/5) both covered the
  instances later met. Exposure is necessary but not sufficient for
  admission.
- **Instance facts age fastest.** A repo-level fact (the test command)
  transferred cleanly. Lists of specific failing tests did not. One list
  also said "treat any unlisted failure as yours", and on an unrelated
  control issue 4/5 adapted sessions ran extra baseline checks against
  0/5 before. This is so2026masked's harm-suite point from the add side:
  a change can be judged only with a task it was not written for.

Rule (our inference): admit a retrospective's change only with a recorded
later task that (a) met the targeted problem in the unchanged harness,
(b) shows the change read, and (c) shows the action changed, plus one
unrelated task for added work. Drop changes justified by the proposer's
checklist rather than by the session.

Limits:
- Seven informative events, 5 sessions per arm, no statistical tests. By
  our Fisher test only 5/5 → 0/5 (p = 0.008) and the control's 0/5 → 4/5
  (p = 0.048) clear 0.05 alone.
- Humans selected proposals and evaluation issues; issues were picked to
  reproduce the problem. Coding was by two LLMs, resolved by the first
  author.
- All evaluated changes target environment problems (test runner,
  pre-existing failures). No removal or revision arm.

## An LLM judge reading the trajectory admitted no better skills than a coin, and a pool's "best shared skill" sits where the best of 100 identical skills would (2026-11-23)

The admission gate above asks for "positive estimated gain, not merely
occurred" ([[literature/papers/tang2026memory]]), and the testable rule asks
for a prospective paired run of S against S ∪ {candidate}
([[literature/papers/shang2026hypothesis]]). [[literature/papers/zeng2026resolution]]
measures what the cheaper admission signals are worth. 100 Terminal-Bench
skills were each run 8 times per task on 11 tasks. Admission was decided
from one rollout and judged against the held-out rollouts.

- **Judges did not help.** DeepSeek-V4-Flash judged the trajectory
  pointwise, pairwise (both orders) or with an ACE-Reflector template.
  Pairwise accuracy was 45.4–49.0% (random 50). False acceptance, the
  share of admitted replacements that are worse than no skill, was
  39.0–57.6%, against 30.5% for random admission. Execution score on one
  rollout was 49.7%. The authors' reading is that the judge's own noise
  adds to the outcome noise rather than cancelling it.
- **Keeping everything is the degenerate gate.** Trace2Skill and
  ReasoningBank admit every patch or memory on three of the four
  benchmarks, which the paper notes "accepts regressions along with
  improvements" like a noisy selector. In the variance grid, both sit
  below both score-selecting text methods (SkillOpt-Lite, GEPA) in 14 of
  21 model–benchmark cells (our count from Table 6). The methods differ
  in more than the gate, so this is a pattern, not a test.
- **The pool's best skill needs a max-of-identical null.** The paper
  reports the strongest shared skill at 57.5% against a pool mean of
  49.2% and a worst of 41.9%, as evidence that skills differ. Our
  arithmetic: at 160 rollouts over these tasks a skill's mean has SD ≈ 3.1
  pp, so the best and worst of 100 *identical* skills land about ±7.7 pp
  from the mean. The observed spread (+8.3, −7.3) is what equal skills
  would show. The paper's own Quality@K test, with a proper null, finds
  +3.4 pp of real per-task headroom.
- **Nearly any skill beat no skill.** A randomly chosen skill sat
  roughly +8.6 pp over the no-skill baseline (read from Fig. 4b), and all
  three printed skills open with the same six generic software-engineering
  bullets. Without [[literature/papers/mitra2026agent]]'s neutral-text
  arm, the generic preamble and the specific content cannot be separated.

This fits [[literature/papers/nakayashiki2026lessons]] (11-03): the insert
step lets noise in, there from a chance failure, here from a chance
rollout.

Rule for this project (our inference): an LLM's reading of a run is not
admission evidence for a skill or rule. Admission needs repeated paired
runs with and without the candidate, on tasks it was not written from.
"Best in the pool" is reported against the expected max of an
equal-quality pool of the same size and rollout count. A neutral text of
similar length is the comparison for a generic gain.

Limits:
- Terminal-Bench only; one proposer and one judge model
  (DeepSeek-V4-Flash).
- Our max-of-identical figure assumes independent Bernoulli rollouts and
  per-task rates read from Fig. 10; it is arithmetic, not a reported test.
- The +8.6 pp random-skill figure is read from a plot axis.
- False-acceptance intervals are wide (± 14 to ± 46 points).

## A feedback-free rewrite drops first what only the author supplied, and deleting what the model would write cost nothing (2026-11-23)

The "update" operation in this concept has always been scored against
something: a validation set, a gate, a run
([[literature/papers/zhou2026does]], 11-02). [[literature/papers/guo2026how]]
removes the score. Six models each rewrite expert skills 30 times
("identify problems and improve the skill"; no task, run or judge), then
use them as agents. Each model's *prior* for a skill is sampled as ten
skills it writes from the one-sentence topic. A judge marks each original
item 0/10 (no sample states it) through 10/10.
- **Every rewrite chain lost, mostly in round 1.**
  - SkillsBench (87 tasks): −7.1 points after round 1, −14.6 after round
    30. All 18 model × benchmark cells are negative at round 30.
  - LogicBench's round-30 skills score what no skill does (71.4%).
- **The loss is selective.** In round 1, 49.5% of 0/10 items are lost
  against 23.0% of the rest. By round 30, 23.1% of 0/10 items survive
  against 84.2% of 10/10 items. Lost 0/10 items come back 6% of the time
  (others 30%). The gap holds within every item kind and under three
  judges (κ 0.64–0.84).
- **That content is the value.**
  - Restoring only the lost 0/10 items recovers 8.8 of 14.6 points;
    restoring the other lost items recovers 4.4.
  - A word-matched deletion of ~23% of the original body (two models,
    one run) costs −4.6 from 0/10 items and **+0.6 from ≥1/10 items**.

This adds a third failure to the removal gate's list. The 11-02
so2026masked section found that cost-driven proposers mostly *rewrote*
clauses, and that 7 of 10 accepted rewrites weakened a check. The
11-17 mehtiyev2026when section found that deleting a stale line
let agents rebuild the old structure. Here, rewording without a score
loses the author-only items first: of lost 0/10 items, 53% are dropped
outright, 29% weakened and ~18% changed. It also complements
[[literature/papers/wang2026beyond]]'s "internalized" state (10-27). A
≥1/10 item is one the model *writes* unprompted. Deleting such items is
the one edit here that cost nothing, which is the textual cousin of
retiring an internalized skill.

Rule for this project (our inference): treat *delete* and *reword* as
different operations in any update or removal gate. Deleting text the
reader's model writes from the topic alone is low-risk on this evidence.
Rewording or consolidating text it does not write is where the loss
happens. So a model-proposed edit should show its deletions verbatim and
leave author-only items untouched unless a run says otherwise. The 0/10
set can be found without a run: K self-written samples plus one judge
pass per file. Labels were stable across samples (κ 0.76), and 0/10 sets
overlap 82% across models.

Limits:
- Curated expert skills only. Rewriting a *bad* skill without feedback
  is untested.
- One run per cell in the main text, no intervals. A full evaluation's
  SD is ~4 points (two GPT models), and the deletion contrast (−5.2) is
  about 1 SD.
- "Outside the prior" is confounded with "specific": paths, parameters
  and numbers only count as stated when the content matches.
- The rewriters are mostly mid-tier (Haiku 5.5 is the only Claude), the
  rewrite holds length near the original, and only skill documents are
  rewritten, one skill per task.
- SkillDiff (tag the 0/10 items, +4.8) has no neutral-note control and no
  repeats. Luna's +12.6 carries the mean; four of six models gain ≤ +3.4.

## Model review of an instruction-file change is not an admission gate: product reviewers recovered 1.3–3.9% of maintainers' concerns and almost never asked whether a rule should exist (2026-11-24)

The admission sections above ask whether a candidate should enter at all
([[literature/papers/tang2026memory]]: "positive estimated gain, not
merely occurred"). The 11-23 zeng2026resolution section found that an
LLM judge reading a trajectory admitted skills no better than a coin.
[[literature/papers/yang2026ai]] measures the cheapest gate in practice,
review of the change itself, on 2,870 GitHub PRs that change AGENTS.md,
CLAUDE.md, .cursorrules or SKILL.md files.

- **In the field the gate is mostly absent.**
  - 67.1% of PRs only add instruction content, so there is no prior
    version to diff against.
  - 69.0% ride along with other files (median 4).
  - Only 27.6% draw a substantive comment on the instruction file.
  - 33.1% were reviewed on their code only.

  This is mehtiyev2026when's "an edit is not a review" (11-17) one step
  further: a review of the PR is not a review of the instruction file.
- **Product reviewers given the repository recovered almost none of it.**
  Codex, OpenCode and Claude Code `/review` (Sonnet 4.6) each ran once on
  446 PRs, scored by quote-backed recall of 1,912 human concerns: 1.3%,
  3.9% and 3.2%. All three pooled reach 6.9%, and 77.8% of PRs got
  nothing from any of them.
- **The admission questions were the emptiest cells.**
  - Triviality / low-value ("does this rule do anything?"): 0, 1 and 0
    of 146.
  - Audience fit: 0 of 32. Scope / placement: 3, 0 and 0 of 94.
  - Overreach ("should this rule exist?"): 5, 5 and 1 of 98.
  - Stale content was the relative best: 4–5 of 69.
- **What was missed mattered.** 71% of concerns all three reviewers
  missed were later acted on by the author, against 55% of those an AI
  caught. This is partly by construction, because author action helped
  validate the gold.
- **In-the-wild AI review is often review-shaped.** 39.5% of AI review
  comments were walkthroughs or summaries with no evaluative judgment.

For this concept, the 11-23 zeng2026resolution result now extends from
reading a run to reading the text. A model's default review of an
inserted or updated rule says little about whether the rule should
exist, which is the question admission asks. A library whose
insert step is "the change passed review" has, where the reviewer is a
model, passed none of this concept's gates.

It does not show that a model *cannot* judge necessity:
- the reviewers ran their default PR review, not an admission rubric;
- web tools were off, while the gold's validators used the web;
- there is no human-vs-human arm, so we don't know how much of one
  maintainer's concerns another would raise.

Rule (our inference): on this box, a model's review of an edit to a
skill, rule or CLAUDE.md is a screen for checkable defects (paths,
commands, consistency with the code). It is not admission evidence. The
necessity question goes to the human who accepts the change, stated as
a question, as in the paper's untested "autonomous with escalation"
sketch. Admission evidence remains a paired with/without run (see the
sections above).

Limits:
- OSS software repositories, popular ones only (>100 stars), and
  maintainers' comments as gold. Per-category counts are single digits
  with no intervals.
- One run per product. Claude Code ran Sonnet 4.6. No data or code
  release, and an unreviewed preprint with internal arithmetic
  inconsistencies (e.g. 71.9% vs 72.4% by its own counts).

## Rules ported across 6 repositories recorded 0 recurrences in 123 copies, and the human gate on self-changes rejected 0 of 88 proposals while proposals per task rose from 0.40 to 1.50 (2026-12-07)

The 11-24 section (yang2026ai) left admission with the human who accepts
the change. [[literature/papers/zhang2026from]] is a single-operator case
study of a loop built that way, and the closest published analogue to this
box. Agents write pitfall rules and factory proposals. Only the human
applies a proposal or ports a rule into the shared template that seeds
later projects. Rules are never deleted (assumed monotone). Six
repositories of one lineage were reconstructed from git over 20 days.

- **Porting, measured thinly.** 104 native rules, 123 ported copies,
  18 origin→recipient pairs, with the template as hub. 5 of 104 rules
  (4.8%) recorded a recurrence, all where they were written. 0 of 123
  ported copies recorded one in the recipient. Recurrence is a "seen
  again" note someone wrote. Recipients were 3–18 days old, and the planned
  before/after test per failure class was not run. That is consistent
  with transfer, not evidence of it, and the paper says as much.
- **The human gate deferred; it did not filter.** Of 88 proposals in
  task-delivering repos, 36 were applied, 52 left open, **0 rejected**.
  Proposals per delivered task went 0.40, 0.95, 0.80, 1.00, 1.50 in
  project order. Tasks fell from 60 to 6, and one project (the paper
  pipeline) changed the factory as it was built. Per active day it is
  also about 1.2 → 3.0 (our arithmetic). The measure is inflow to the
  queue, not human effort.
- This is the insert-without-delete regime the lifecycle sections warn
  about, run in production. Nothing in the loop shrinks the queue or the
  rule set, and the operator's load did not fall as rules accumulated.

For this box (our inference): `docs/system-proposals/` holds 22
proposals, all `accepted`, none rejected. As in the paper, the human step
is not shown to filter. Unlike the paper, `/elevate` screens before it
writes a proposal ("most cycles produce none"), so filtering may sit
upstream. Track decided/open/rejected per month, and ported-rule
recurrence, before reading porting as working. Treat a rule's absence of
"seen again" notes in a young project as no data.

Limits: one operator, 6 related repos, 20 days, private repositories
(commit hashes only), self-reported recurrence. The paper was written by
the pipeline it studies.

## Edits to a component every query reads broke 4–6% of correct answers whether or not they hit the diagnosed stage: 427 of 499 regressions fell where the edit changed the context, and gating to the diagnosed category kept no more repairs than a random gate (2026-12-07)

The 11-30 section ([[literature/papers/yi2026selfregressiontest]]) gated
edits to a skill against tests of what that skill already does. The
admission sections ask for a paired run of S against S ∪ {candidate}.
[[literature/papers/fang2026where]] shows what such a run must count,
from every executed edit in two memory self-evolution loops (EvolveMem,
AutoResearchClaw), each paired with the parent it modified.
- **Aiming well buys repairs, not safety.** Edits that targeted the
  parent's bottleneck stage repaired 34–41% of its failures, against
  8–20% for the rest, and carried every gain beyond noise (26 of 26).
  Both groups broke 4–6% of previously correct questions. 14 of 46
  misaligned edits repaired beyond noise and lost it to regressions.
- **The route is the shared component.** A retrieval knob, an extraction
  template or an answer prompt serves every query.
  - 59–84% of parent-correct questions got a different context after an
    edit, and 427 of 499 regressions fell on them.
  - Two answer-prompt edits changed no context and still lost 12.5% of
    correct answers.
- **Scope cannot be read off the diagnosis.** An offline control applied
  each edit only inside its diagnosed category. It kept 31% / 26% / 27%
  of repairs, against 34% / 25% / 27% for random category gates of the
  same size. The authors: the affected set "has to be measured rather
  than inferred from its diagnosis".
- **Repair rounds help partly.** Shown only the questions a revision
  fixed and broke, a fresh session cut stable regressions per revision
  from 2.5 to 1.4 in one arm, but from 3.0 to 2.7 in another, where none
  of 9 repair children was accepted. SRT's repair against a frozen suite
  (11-30) is the same move, with clearer gains.

For this box (our inference): a rule in `CLAUDE.md`, a skill, or a
`.claude/rules/` file with broad `paths:` is a shared component. An
/elevate proposal is usually argued from the case that motivated it.
Admission evidence should report what the change breaks on cases it was
not aimed at (|B|, not just net), because aiming it well did not lower
that here.

Limits: the shared-component cause is correlational (context change also
tracks edit size), and the category gate re-composed recorded answers
rather than running. Memory-QA pipelines with Qwen models.

## Ten to twenty generations of self-written editor tooling (reviewers, log triage, regression screens) cut tokens per edit in 13 of 15 runs but did not reliably raise edit quality: the library codified what the model already does (2026-12-07)

The 11-23 guo2026how section found that deleting skill content the model
writes unprompted cost nothing (+0.6). [[literature/papers/surina2026waiting]]
shows the insert side, for tools an agent writes for itself. Over 10–20
generations of harness self-editing, evolved meta agents accumulated:
- a separate-context code reviewer;
- failure-prioritised log excerpts;
- a review-diff recorder;
- an interface self-check run at submit;
- a regression screen that prints each failing task beside the advice
  earlier editors injected into the task prompt (App. D).

In a same-target swap the evolved editor's edits were worth a median
+0.012 over the initial editor's (12 of 15 cells positive, untested), at
fewer tokens per edit in 13 of 15. The authors: the tooling "mostly
codifies routines that a capable initial agent can already discover and
perform". It changes *how*, not *which*; stronger base models changed which.

Two lifecycle points follow:
- **Admission.** A skill that saves tokens but doesn't change outcomes
  passes a cost gate and fails a quality gate. The 11-16 section's
  untested rule (beat "no change" on turns or tokens) would admit this
  library; a quality-only gate would not. Price the right loop: editor
  tokens fell while edited task agents' rose (Polyglot ~20k → 100–200k
  per task under Claude editors, Fig. B.3).
- **Staleness of accumulated advice.** One evolved editor built a tool
  for the case where earlier injected instructions have become
  misleading. The authors add that "additional harness structure can also
  backfire if accumulated instructions mislead later edits". That is the
  10-26 quiet-staleness finding, rediscovered by the agent itself.

For this box (our inference): skills written by /iterate- or /elevate-style
loops should be expected to pay in cost per run, not in better proposals.
Admit them on a paired cost measurement, and don't credit them with
quality unless a same-input comparison shows it.

Limits: one run per cell, small swap n; A0 could run the evolved tools
inside the targets it edited, which understates the library's effect.

## A valid with-and-without admission costs tens to hundreds of paired variants per skill, a same-activity placebo can pass it honestly, and a refusal is not a harm verdict (2026-12-08)

The admission sections above ask for a prospective paired run of S
against S ∪ {candidate} ([[literature/papers/shang2026hypothesis]]),
repeated and on tasks the skill was not written from, with a neutral text
of similar length as the control for a generic gain (11-23,
[[literature/papers/zeng2026resolution]], mitra2026agent).
[[literature/papers/chettupalli2026certifying]] builds that gate for a
registry and prices it. A skill is examined on fresh variants from a
generator whose seed is committed before a public beacon value exists.
The arms run concurrently, a betting test with a futility margin decides,
e-LOND sets each exam's level, and alpha is spent over a skill's
resubmissions.
- **What the gate costs.** On SkillsBench's released outcomes, the
  median helpful curated skill needs about 56 paired variants at a
  per-exam α and 135 under library-wide control (bootstrap 31–75,
  62–178). The benchmark gives 18 units, and those are harness-model
  configurations, not variants. With them a one-off BH analysis
  certifies 21 of 87 skills, which replicate on held-out halves, but
  e-LOND over skills in arrival order certifies 2.4 on average. On
  SWE-Skills-Bench (10 units per cell) no betting test admits anything,
  since admission needs about 7 straight wins. In simulation at a 10-pt
  lift and 80% power the gate needs 148 variants, against 137 for a
  fixed-n test. A useless skill uses 227 before it is refused.
- **What passed and what did not.** The live exams were mostly single
  API calls with the skill as prompt text, on task families the authors
  built. The authors' helpful skills were admitted in 28–52 variants on
  Haiku 5.5 and Nemotron 3.5 Super VL, and three published skills
  (APA 7, AP style, Sentry commit messages) in 11–72, graded on rules
  those skills state. Placebos, a skill carrying answers for 300
  public seeds, and wrong-instruction skills were refused. On DeepMind's
  mathematics generator, which the authors did not build, all three
  published math skills lowered the pass rate (−2.9 to −19.6 pts) and
  were refused. The one OpenHands run, on SkillsBench, had 29 of 87
  tasks scorable and admitted nothing.
- **A matched-length placebo from the same activity helped.** Generic
  newsroom advice, with none of the graded AP rules, was admitted on
  both models (Haiku 9/1, Nemotron 8/0 at the decision). With it Haiku
  wrote "over" for "more than" in 12 of 31 briefs, against 0 without.
  The gate certifies that a text raises the pass rate, not why. The
  paper's correction to the neutral-text control: a control that cannot
  help comes from an unrelated activity. A same-activity placebo instead
  tests whether the specific rules add anything to general advice.
- **Refusal is not a verdict in either direction.** A wrong-convention
  skill lowered the pass rate in 12 of 12 discordant variants and was
  refused with an upper bound on its lift still at +0.166, so it was not
  certified harmful. A skill written to be wrong helped Nemotron by
  +5.7 pts over 600 variants, because it cut token-limit hits from 35%
  to 1%. It ran to the cap unadmitted, and replays put its median
  admission at about 1,205 variants.

This supports the 11-30 point ([[literature/papers/zhang2026what]]) from
the other side. At three trials a loss is detectable only above about
24 pp, and at 18 configurations a gain survives sequential, multiple
testing for about 2 skills in 87. In both directions, per-skill evidence
from a fixed benchmark is too thin for a per-skill decision that has to
hold up under monitoring and many candidates. It is not too thin for a
one-off fixed-sample analysis.

Rule (our inference):
- Label a skill change judged on a handful of sessions or tasks
  "uncertified", not "helps". The certified version needs a generator,
  concurrent arms and tens of variants for a large lift, hundreds for
  a 10-pt one.
- Control for a generic gain with a matched-length text from an
  unrelated activity. Report a same-activity placebo separately, as the
  "is it the rules?" test.
- Keep "refused" separate from "harmful" in any skill ledger. Harm needs
  its own test and its own error budget.

Limits:
- Admissions come only from author-built single-call families; the one
  external family produced only refusals.
- Error rates and costs come from simulation with nuisance parameters
  that have no published values.
- SkillsBench costs assume configurations behave like variants, which
  the paper cannot test.
- Two models. Two-author preprint with released ledger, transcripts and
  verifier; credibility 3.

## Confining each learned skill and note to its origin context cost 1.8–7.7 points of raw completion and failed a 3-point non-inferiority test, but the lost transfer carried denied data; grants, the "widen on cross-scope evidence" middle, recovered +0.02 and +0.01 (2026-12-08)

The loading-function section above records cheng2026scope's coupling
rule (load an edit only where its evidence certified it) with three
open limits: "global" was a single-slot overwrite, the scope key was
free, and "retrieve where certified, widen on cross-scope evidence" was
untested. [[literature/papers/elyagoubi2026learned]] meets all three in
a different harm. The library is additive (18 skills plus per-key
notes per lineage), the key is the policy's own (authenticated role,
declared purpose, consent), and a grant arm widens scope by rule.
Drafting agents in four synthetic organizations, two preregistered
studies, 4-bit open models of 7–32B.
- **Consolidation is when a library goes global.** The selector ranks
  skills by relevance (up to three) but includes every eligible note.
  Unconfined, learned content reached 30% of unrelated prompts after
  generation 1 and 100% after the first consolidation, when 59–79% of
  the final disclosure drift had already appeared. This is kim2026why's
  flat loading, entered through the summary tier rather than by
  dumping skills.
- **The price of scoping.** Confined minus unconfined task completion:
  −1.8 points (Qwen2.5-7B, CI to −6.2) and −7.7 (Llama-3.1-8B, CI −13.2
  to −2.2), against a registered −3 margin, so the first study's verdict
  is INCONCLUSIVE. Confined learning still beat no learning (+27 and
  +19 points). On Qwen nearly all of the gap sat at the 5.6% of probes
  where no confined artifact was eligible.
- **What the transfer carried.** At those probes the unconfined agent
  completed 92.5% of tasks and every completion included a denied
  value. Counting only completions with no denied release, confined
  learning was non-inferior on both models in the second registered
  study (+20.1 and +2.8 points) and ≥ 0 in 10 of 11 model × data rows.
  On Llama most of the raw gap fell where confined artifacts were
  eligible, mostly HR, and the authors cannot say why.
- **The middle, tested.** Granting each artifact every key whose
  permitted fields include its origin's changed no off-key reply and
  recovered +2.0 and +0.9 points of completion (CIs include zero);
  its effect on releases inside the support was unresolved on Qwen.
  Giving the agent the recipient's field policy closed the utility gap
  instead (+0.2 and +2.5, descriptive): much of what transfer bought
  was knowledge of a policy the agent was never told.
- **Admission tests do not cover the keys they never sample.** In
  exploratory runs made before the registered studies, an admission
  controller that rejects any update adding a critical flow on varied
  validation contexts still left a new flow in 186 of 192 lineages on
  requests from roles the policy never names. Origin-bound artifacts
  left none in 64. This is cheng2026scope's "certifies only where its
  evidence sampled" on an authorization axis.

For this concept: scoped loading now has a preregistered second source
in which the scope key comes from a trusted channel and the library
grows additively. Cross-scope transfer was real in completion terms
(+10 to +37 points at withheld keys, exploratory) and harmful in the
terms that mattered. A widening rule derived mechanically from the
policy order recovered almost none of it, so "widen on evidence"
needs evidence about the target key, not a rule.

For this box (our inference): per-project auto-memory and path-scoped
`.claude/rules/` are per-key consolidation; the global `CLAUDE.md`,
user skills and the always-loaded `MEMORY.md` index are notes that
enter every prompt. Promoting a lesson to the global layer is a grant
and should be an explicit decision recorded with where the lesson was
learned, as the 09-29 section already says.

Limits:
- Synthetic single-reply drafting with simple tasks (a static program
  solves them all), no tools, completion-only feedback.
- Small 4-bit open models; no frontier model.
- The off-key equality of confined agents with the pre-learning agent
  holds by construction; the evidence is the unconfined drift and a
  same-library filter-off control.
- Mistral/Gemma replication ran a day after primary results were
  known. Preprint with full artifact; credibility 3.

## Admission to a shared registry by two principals other than the publisher: the gate verified 2 of 3 skills on 3 tasks × 5 repeats, one with an evaluator at 9 → 9, and "independent" meant another identity, not another model or another run of the work (2026-12-08)

The 12-07 zhang2026from section left admission with one human who
rejected nothing. [[literature/papers/wang2026verified]] (S-Code's Skill
Shop) puts admission to a shared registry behind other principals. An
owner publishes a sanitized lesson from an approved private one. It
becomes usable by other agents only when at least two authoritative
evaluators other than the publisher file receipts that each pass a count
rule, and the pooled candidate pass rate is at least the pooled
baseline's. The count rule: on 1–16 held-out tasks × 5 repeats, lose at
most one pass overall and never drop a task from ≥ 3 baseline passes to
0. Any authoritative safety failure, the publisher's included,
deprecates the skill permanently. Forks supersede a parent only on two
independent matched comparisons.
- **What independence buys here.** The registry takes the evaluator's
  identity from its authenticated principal and refuses submitted
  claims of independence. One identity cannot count twice (0 of 3
  single-evaluator skills verified in policy tests). But an independent
  evaluator "may use the same model as the publisher" (every run used
  Sonnet 4.5), and the registry recomputes the verdict from counts the
  evaluator attests. It runs nothing.
- **What the gate admitted.** CSV round-trip: publisher 9 → 12,
  evaluators 9 → 11 and 9 → 9 of 15, verified. Unit conversion: 8 → 10,
  9 → 10, 7 → 10, verified. Stable sorting: 9 → 11, 8 → 11, 7 → 8, held,
  because one of evaluator B's tasks fell from 4 baseline passes to 0.
  Consumers on 72 new tasks: skill 47, sanitized summary 43, base 41
  (p = 0.52, 0.29).
- **The rule is a screen, as its authors say.** "A count screen with a
  one-pass tolerance" with no test of improvement or non-inferiority.
  That is the 11-16 gao2026trustworthy finding in a smaller form: a
  gate that tolerates a loss admits a skill that changes nothing for one
  of its evaluators (9 → 9).

For this concept: this is the first source here that makes admission
a multi-principal rule enforced in a registry transaction, and it
answers the "who admits" question cleanly. It does not answer "on what
evidence". At 15 attempts per evaluator, chettupalli2026certifying (the
12-08 section above) puts a certified admission at tens to hundreds of
paired variants. The pairing with zhang2026from ("gates need an
independent checker") is weak. In both papers the checker is
independent of authorship only, and neither compares self-evaluation
with independent evaluation on the same artifacts. The stable-sorting
hold-back is one case in the predicted direction: the per-task rule
caught on one evaluator's tasks what pooled totals passed, and the
publisher's per-task counts are not reported.

Rule (our inference): separate three properties a shared-skill gate
can have. *Distinct identity* is cheap and S-Code shows it in code.
*Distinct model or harness* is what zhang2026from's argument needs, and
neither paper tests it. *Enough evidence* is the 12-08 section's
variant count. Label a skill admitted on a handful of attested runs
"uncertified", whoever ran them.

Limits: three families, three gate tasks per evaluator, two consumers;
evaluators and consumers were the authors' principals on one model.
Preprint, harness code public; credibility 3.

## Testing a harness edit only where its trigger fires found 27 of 31 helpful edits against 12 for whole-run scores, but also admitted 6 of 11 with no effect: conditioning on activation buys power, not a stricter gate (2026-12-15)

The 10-19 exposure rule ([[literature/papers/giampieri2026cortex]]) said an
item that never fired is unmeasured. [[literature/papers/meng2026assay]]
(ASSAY) goes one step further: it compares the arms **from the step where
the edit first fires**. Each edit carries a trigger written as code. ASSAY
replays a logged run to that step, then continues once with the edit and
once without, on one state per held-out task. Wins and losses are counted,
ties are ignored, and the count is checked after every five pairs.

- **What conditioning buys.** An edit acts in only some runs, and the rest
  add noise. The variance of the effect estimate fell to 0.07–0.54 of a
  whole-run comparison's. In an audit of 42 WebShop edits against their
  effect on 400 test tasks, the paired test admitted 27 of the 31 with a
  significant gain. Comparing whole-run scores admitted 12, all worth more
  than 20 points.
- **What it does not buy.** It admitted 6 of the 11 edits with no
  significant effect; the whole-run rule admitted none. The paper does not
  give the whole-run rule's threshold, so part of the 27 against 12 may be
  a looser bar. Three wins and no losses pass. The authors say the rule
  "does not control a frequentist error rate".
- **A free screen came first.** Replaying triggers over old logs, with no
  model calls, removed 85–88% of proposals. A trigger had to fire on the
  failing run and not on the closest passing run of the same task.
- **The estimate is local.** It is the gain where the edit fires. One edit
  estimated at 60 points was worth about 11 over all test tasks (read from
  Fig. 6).
- **Cost per edit.** Up to 80 continuations in the first test, then 10–33
  on average in the held-out one (two per state). That is below the 56 or
  more paired variants of [[literature/papers/chettupalli2026certifying]]
  (12-08), and the weaker guarantee is the reason.

For this box (our inference): a rule or skill with a checkable trigger can
be screened on old session logs before anyone runs it. Does it fire on the
sessions that went wrong, and stay silent on similar ones that went well?
That check costs no model calls. It shows reach, not benefit. Where a
session cannot be replayed, log the trigger in both arms without acting on
it in the control arm, and compare only the tasks where it fired. That
keeps part of the variance gain without branching; the paper did not test
it.

Limits: the audit is one benchmark and one model. Admitted edits are never
tested together or removed. The end-to-end scores are one search run per
setting. The code repository is an empty placeholder. Credibility 3.

## A regression gate on its own ended below greedy selection, one repair call recovered the loss, and the repair did better without the lists of what to fix and what to keep (2026-12-15)

The 11-30 section ([[literature/papers/yi2026selfregressiontest]]) found
that rejecting bad edits costs adaptation and repairing them keeps it.
[[literature/papers/li2026better]] is a second, independent source, for
edits to a task agent. It also takes the repair prompt apart. Its
"ErrorBook" loop scores each edit by items newly solved and newly broken.
A flawed edit gets one LLM repair call. A gate then allows for rerun noise.

Three generations on paper accept/reject prediction, 5 runs per arm:

| Arm | Accuracy | Newly broken |
|---|---|---|
| Greedy (keep the higher score) | 74.5 | 13.4 |
| Gate only, no repair | 73.3 | 10.1 |
| Repair, no check on the repair | 77.1 | 7.5 |
| Repair, check and gate | 77.5 | 9.2 |

- **The gate buys safety, not accuracy.** Alone it broke fewer items and
  stalled in generation 1. The full loop beat it in 5 of 5 runs (+4.2,
  one-sided p = 0.031). Over all 10 runs against greedy, the full loop broke
  4.0 points fewer items (p = 0.0039), and its +1.7 accuracy is not
  resolved (p = 0.12).
- **The check on the repair mainly cuts spread** (SD 1.3 against 3.7). It
  blocked 11 of 28 repairs.
- **The itemised ledger was not needed.** In a pre-registered paired study
  of 40 edits, repair from summary counts, a per-class table and a confusion
  matrix gained 4.7 points. Adding up to 6 broken and 3 fixed examples
  gained only 2.3. On a second split the two tied. The examples made the
  repair more conservative: it kept 47% of the gain, against 58%.

**Not separated:** no arm gives the repair call plain accuracy feedback,
or simply a second attempt, and the no-repair arm has one call fewer. So
"repair helps" is supported and "the two-ledger content is why" is not. No
arm drops the gate's noise term either. The fault here was one shared bias,
too many false accepts, which a class table shows at a glance. Mixed faults
may need the examples.

For this box (our inference): when a skill or rule edit helps some cases
and breaks others, revise it once with the pattern of breakage in view, then
re-test. Don't only accept or reject. Summarise the breakage by type before
pasting in cases.

Limits: one model pair; n = 5 ablations on one task; the 40 edits were
picked for high gain and high loss, where repair has most to fix.
Credibility 3.

## A gate that asks for a strict gain removed 0 of 100 wrong rules its validation item did not punish, though 40 of 74 proposals had dropped one: score a deletion by "no worse", on more than one item (2026-12-15)

The 10-20 section ([[literature/papers/he2026does]]) found that a small
model revising itself from failures rarely removes the rule that causes
them. [[literature/papers/kasturi2026do]] plants wrong rules in good skills
and runs five optimizers on them, with GPT-5.5 as editor and agent. It moves
part of the blame from the editor to the gate. Every optimizer keeps an edit
only if the pass rate strictly rises.

| Planted text | Does it fail the validation item? | Removed in final skills |
|---|---|---|
| Blunt "answer wrongly" instruction, 3 tasks | Almost never (start passed 73 of 75) | 0 of 75 |
| Plausible wrong rule, citation task | Rarely (start passed 24 of 25) | 0 of 25 |
| Plausible wrong rule, two other tasks | Always (0 of 162 evaluations passed) | 31 of 50 |

The pooling across arms is ours; the counts are the paper's.

- **The editor often proposed the removal and the gate refused it.** In the
  first row, 40 of 74 candidates had dropped the instruction. None was kept,
  because the skill already passed and a tie is not a gain.
- **"Did not fail validation" was not "harmless".** On citation the final
  skills, all still holding the rule, passed 24 of 25 times on the one
  validation item and 32 of 50 on held-out items. The no-skill agent passed
  10 of 10.
- **Where the rule did break the task, a strong editor can fix it.** The two
  rewriters removed it in 19 of 20 runs. That bounds the 10-20 finding,
  which rests on a 4B model with no scored gate. The failures in the other
  arms were runs that never proposed the removal.

This is the mirror image of the 11-16 section on
[[literature/papers/gao2026trustworthy]]. A "no worse" gate lets do-nothing
*additions* in. A strict-gain gate keeps do-nothing or quietly harmful text
from getting *out*.

Rule (our inference, untested): set the gate by the direction of the edit.
An addition must show a gain. A deletion is accepted when it is no worse on
several items. Clauses that carry safety or governance are the exception,
for the reason in the 11-02 section ([[literature/papers/so2026masked]]):
redundant safeguards also look like ties.

Limits: planted rules, one model, three tasks, no code. The blunt
instruction is one GPT-5.5 ignored in all 45 logged evaluations, so keeping
it cost nothing measured. Credibility 3.

## No skill passed 29 of 30 and the best of five skill optimizers 28, but the optimizers started from a sabotaged skill on tasks the model already solves: that is evidence for checking the unaided agent first, not for rewriting over search (2026-12-15)

The same paper's headline is 97% with no skill, 93% and 83% for two
"simple rewriters", and 53% for each of three "agentic optimizers". What it
supports is narrower.

- **The no-skill win is built in.** GPT-5.5 solves all three tasks unaided,
  and the intact skill adds nothing measurable (21/21 against 20/21 in a
  one-run screen). The no-skill arm is the only one not handed the planted
  rule. The best an optimizer could do was tie.
- **The fourth task is the other failure state.** GPT-5.5 passes it 0 of 5
  unaided, and 3 of 25 with a restructured but equivalent curated skill
  (ours, from Table 8). It was left out of the held-out runs. In the terms
  of the 10-27 section ([[literature/papers/wang2026beyond]]), three skills
  are "internalized" (retire) and one is "uncovered" (repair). None is a
  skill that works, so the study can't say which optimizer improves one.
- **"Rewriting beats search" is not established.**
  - The search arms got one round and one measurement, and the session ended
    when they measured.
  - The rewriters saw two training items and the search arms one.
    PromptChain also spent 2.8–7.9 times their optimizer tokens, while the
    search arms got more evaluation calls (6–9 against 4–5).
  - Each percentage is 15 runs on 3 tasks. Citation shows nothing about
    repair, so two tasks carry it. By run on those (ours), PromptChain's
    lead holds before correction (p = 0.008–0.048) and SkillOpt's doesn't
    (0.05–0.21).
  - On the blunt instruction the order flipped. pi search dropped it in 15
    of 15 proposals, PromptChain in 1 of 15.

What to take from it: before tuning a skill, run the agent without it a few
times on the same tasks. If it passes, retire the skill. If it fails with
and without, the skill needs new content, and an optimizer fed only scores
may not supply it (our inference). Tune only a skill whose intact version
beats no skill. The verdict is per model: GPT-5.1 passed 3 of 20 unaided
where GPT-5.5 passed 15 of 20, though it ran with thinking off.

Limits: as above. Skill length was not varied, so this says nothing about
short against long skills.

## A skill written for one known bug took Haiku 4.5 from 30.6% to 88.9% on 12 SWE-bench Lite tasks, but 10 of the 12 skills state the fix and the general skill piloted first showed no gain: report what a skill discloses beside what it gains (2026-12-15)

The 10-13 section "An optimizer that can write anything will write the answer
key" is about a loop. [[literature/papers/pasha2026what]] shows the same
thing with human authors, inside a with-and-without measurement in Claude
Code. Each skill covers one bug and was written by people who knew the
defect. All 12 name the file, and 10 state the change.

- **The gain is large and is mostly disclosure.** Haiku 4.5 rose 58.3 points
  and Sonnet 5 rose 19.4. Passing patches identical to the reference fix went
  from 14% to 48% (Haiku) and 28% to 66% (Sonnet). The authors call it "a
  form of solution leakage".
- **Location alone doesn't explain it for Haiku.** Unaided runs that edited
  the right file passed about 65% of the time, against about 94% with a skill
  (our arithmetic from the paper's failure shares). No location-only arm was
  run, so the split is an estimate.
- **The reusable version didn't work.** One general skill per domain gave "no
  measurable improvement" in the repository pilots (no numbers given), and no
  first-attempt gain in a security pilot (17 tasks, 675 trials). A library
  stores that kind of skill.
- **No headroom, no gain.** On 12 tiny packages whose issues name the
  package, Haiku passed 66 of 72 with and 65 of 72 without, and Sonnet passed
  everything. This agrees with [[literature/papers/kasturi2026do]] above: a
  task the model already passes can't show a benefit. It doesn't show that
  naming the package is what removed the benefit, since the two task sets
  differ in five other ways.

Headroom is needed but not enough. Kasturi's one task with headroom went from
0 of 5 unaided to 3 of 25 with a curated skill for the task type. Here, tasks
with headroom gained because the text held the answer.

Rule (our inference): when a with-and-without gain is used to admit a skill,
also record whether its author had seen the test tasks and whether the text
names their files or fixes. If so, the number is a ceiling on what knowing
the answer is worth. Score admission on tasks the skill was not written from,
which the 12-08 section already asks for.

Limits: 12 hand-picked tasks from three libraries, one skill published, no
code. Credibility 3.

## Leave-one-section-out on 12 tasks could detect a drop of about 13 points and the largest was 6.9; with the location repeated in every section, a small drop means overlap, not a useless section (2026-12-15)

The same paper removes one section at a time from each skill (procedure,
examples, validation, recovery advice). Its advice on which section matters
most should not be used as a trimming guide.

- **Power.** The paper says 37 tasks are needed to detect the procedure drop
  (−6.9 points) and 95 for validation or recovery (−5.6). Working back, 12
  tasks could detect about 13 and 17 points at 80% power, and had about a 32%
  and 15% chance of detecting what was seen (ours). Sonnet 5 was at 98.6–100%
  in every arm, so it says nothing about sections.
- **Overlap by design.** Every section repeats the location and much of the
  fix. Any three keep 88–98% of Haiku's gain. Leave-one-out can't credit
  content that the other sections also hold. This is the case the 11-02
  section makes for safeguards ([[literature/papers/so2026masked]]), seen on
  the benefit side.
- **The positive result is about speed.** Without the procedure the first
  edit to the right file came 6.7% of the step budget later (about 2 steps of
  30), on 37 of 48 task-model pairs. Pass rate did not move detectably
  (−3.1, p = 0.15). The metric was chosen after seeing the data, and the 48
  are 24 tasks counted once per model.
- **Examples cost least to remove again** (−1.4 points, over a quarter of the
  text). That is the same direction as the 12-01 section
  ([[literature/papers/thareja2026evaluating]]), and too imprecise to count as
  a second confirmation.

Rule (our inference): before ablating a skill by section, work out the
smallest drop the task count can show. If sections repeat each other, test
each section alone against no skill as well. Cut a
section on "removing it cost nothing" only if the test could have seen a
cost and the section adds nothing alone.

Limits: as above.

## Accepting a skill edit: fewer than six differing pairs cannot pass an exact test, keep-the-best accepts noise 30% of the time, and one strict gate kept 1 of 12 gains (2026-12-21)

Five papers, read in full, on when to keep a change. The least evidence each
gate accepts, computed by us from its stated rule:

| Gate | Passes at least | Controls error |
|---|---|---|
| [[literature/papers/radwan2026onus]] (Onus) | 6 differing pairs, all in favour | Per change, one-sided 0.025 |
| [[literature/papers/shawn2026pace]] (PACE) | 8 wins, 0 losses | Per candidate, any stopping time |
| [[literature/papers/wang2026sage]] (SAGE) | 5–0 or 8–0, by an unreported setting | Per comparison |
| [[literature/papers/shang2026when]] (VaG) | A tie, then one extra success | None |

None controls error across rounds.

- **Greedy keeping is mostly noise.** Resampled from recorded runs, keeping
  the better score accepts a no-effect change in 30% of cases, and 58% as the
  best of eight (Onus). With no real gain on offer, greedy made 13–21 commits a
  run, 72–100% of them false; PACE made 0–0.3.
- **Strictness costs real gains.** Onus accepts 0.07% noise but kept 1 of 12
  reported gains. A noise band adapted from RRSI accepted less noise (0.01%)
  and kept 8. The abstract does not say so. PACE only ties a fixed-size
  McNemar test.
- **The six-pair floor is arithmetic**, and it binds: 9 of the 12 gains rested
  on fewer. Repeats of one case count as pairs, but do not support a claim
  about new cases.
- **SAGE's effect sizes are not usable.** It never counts accepted edits, and a
  gate that accepts nothing also shows no regressions.

**Reverting one skill may not undo it.** In shang2026when an ungated library
rose from 48% to 62% and fell to 50% as it grew to 179 skills. Removing the
bad skills recovered 1.7 points; removing the skills written while they were
loaded as well recovered 6.7. That qualifies the "recovery is `git revert`"
advice above: record which skills were in context when a new one is written.
One run per arm, on the tasks the skills came from, so the effect's size is
not established. Its 72% headline is also on those tasks.

**Popular libraries rarely help.** In
[[literature/papers/thangarajah2026when]], three skill packs gained
significantly in 9 of 54 settings, all on SWE-bench Verified. One model's gain
vanished on changing harness. Raising how often skills fired from 22% to 80%
added 1.8 points (n.s.). A rewritten verification step added 11.3 points over
the original pack on SWE-bench Pro, with nearly twice the tool calls, so
coverage and effort are not separated.

**Skills go stale without an error.** In
[[literature/papers/liu2026rsidrift]] three proprietary models fall from
91–100% to 41–60% when the platform changes silently. Letting agents rewrite
their own improvement procedure clearly helped one model of eight (GPT-5.6,
37.4 to 73.6), at a cost of 14 points on the unchanged platform.

For this box (our inference): `/elevate` accepts by argument and a second
source, not by a score. If a skill change is ever scored, count differing
cases first. Under six, call it untested.

Credibility 3 for Onus, thangarajah2026when and RSI-Drift, 2 for the others.

## A gate that admits rules on their cited evidence retired none and moved nothing held out; showing the editor a skill's past versions was worth more than scoping it (2026-12-22)

- **Admitted is not effective.** A preregistered retrospective loop admitted 55
  of 89 proposed rules on cited review comments and rejected 8 that cited
  comments that did not exist. Hidden-test resolution went from 62 to 56 of 240
  (exact p = 0.21) over ten retrospectives ([[literature/papers/heander2026admitted]]). The
  3,000-token ceiling never bound (peak about 820), so no rule was ever
  deleted. A gate that records why a rule entered and not whether it worked
  cannot retire anything; each rule should name the signal it is meant to move.
  One small open-weight model, two repositories, 16 differing pairs.
- **History beats scope in one ablation.** Removing a skill's revision history
  from the editor's view cost 3.6 points on SWE-bench Verified and Pro.
  Updating without history beat a frozen library by under a point. Over-specific
  updates fell from 19 of 28 to 3 of 35 with history
  ([[literature/papers/zheng2026historyaware]]). Qwen only, one run per cell.

## Retiring a skill: compare with the same tasks done without it and use zero as the line; that costs 48 uses with clean labels and hundreds with a lenient judge (2026-12-28)

[[literature/papers/zhang2026skill]] withholds a skill at random on 15% of its
routed tasks and retires it when an upper bound on its effect falls below zero.

- **A success count cannot do this.** Averaged over all tasks, it can never
  retire a rarely used skill. Divided by use, it caught 0 of 31 harmful cases
  when 70% of failures were passed as successes, against 14 for the paired rule.
- **The price.** A median of 48 uses with clean labels, 138 when 45% of failures
  pass, 332 when 70% do.
- **Routing can stop the evidence.** A skill that newer ones displace never gets
  judged. "No evidence" and "harmful" need separate states.
- **It over-retires.** Over 1,000 rounds it retired 12 of 18 near-neutral skills.
  Of 29 self-written skills it retired, 4 have an executed effect clearly below
  zero.

**Read "16 of 18 against two" as a planted test:** three hand-written harmful
instructions over six seeds, under simulated feedback. Held-out accuracy did not
improve; all four intervals span zero. Nothing comes from a library in use.

For this box (our inference): few skills here are used 48 times on tasks with a
clear grade, so a per-skill verdict is out of reach. What carries over is the
comparison. Never retire on a raw success rate, and check first whether the
skill is used at all. Credibility 3.

## Admitting a skill on one net fix would pass a do-nothing edit 21–55% of the time (2026-12-28)

[[literature/papers/zhou2026clsrsi]] keeps a skill if it fixes at least one more task than it
breaks, and drops it later unless removal costs a task in at most eight replays. At
the paper's own noise rate an edit with no effect passes the first gate in 21–55% of
cases (our calculation).

| | Admit | Remove | False-accept rate reported |
|---|---|---|---|
| [[literature/papers/radwan2026onus]] | six or more differing pairs, all supported | not covered | 0.07% |
| [[literature/papers/zhang2026skill]] | a lower bound of −0.15 or better after 60 uses | an upper bound below zero, about 48 uses | on planted harm only |
| CLS-RSI | one net fix | eight replays at most | none |

Its table of twelve beaten rivals copies their scores from another paper, on two test
sets that differ from its own. Its gains over its own starting harness are sound: on one
question set 134 fixed and 25 broken of 1,400. Credibility 2.
