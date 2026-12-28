---
kind: concept
name: "evolutionary-expansion"
status: experimental
added: "2026-04-24"
source_papers:
  - li2025fm
  - nam2025mle
  - novikov2025alphaevolve
  - romeraparedes2024funsearch
  - qu2026coral
  - fang2026where
  - surina2026waiting
  - tran2026economics
  - li2026better
  - li2026herbench
sources:
  - "[[literature/papers/ning2026lucky]]"
  - "[[literature/papers/wen2026recursive]]"
  - "[[literature/papers/zhang2026feedback]]"
  - "[[literature/papers/yang2026do]]"
  - "[[literature/papers/jia2026when]]"
  - "[[literature/papers/darzi2026winners]]"
  - "[[literature/papers/fu2026evidencedriven]]"
  - "[[literature/papers/wu2026rules]]"
  - "[[literature/papers/zhao2026scienceflow]]"
  - "[[literature/papers/tang2026polyphonic]]"
  - "[[literature/papers/guo2026guiding]]"
  - "[[literature/papers/pandit2026premortem]]"
  - "[[literature/papers/zhu2026bad]]"
  - "[[literature/papers/assumpcao2025codeevolve]]"
  - "[[literature/papers/du2026cvevolve]]"
  - "[[literature/papers/du2026mlevolve]]"
  - "[[literature/papers/li2026apex]]"
  - "[[literature/papers/liu2026oragent]]"
  - "[[literature/papers/pelleriti2026evolutionary]]"
  - "[[literature/papers/pepe2026agentic]]"
  - "[[literature/papers/ye2026evolutionary]]"
  - "[[literature/papers/li2025fm]]"
  - "[[literature/papers/nam2025mle]]"
  - "[[literature/papers/novikov2025alphaevolve]]"
  - "[[literature/papers/romeraparedes2024funsearch]]"
  - "[[literature/papers/qu2026coral]]"
  - "[[literature/papers/jin2026toward]]"
  - "[[literature/papers/liu2026evolvemem]]"
  - "[[literature/papers/gurkan2026mutation]]"
  - "[[literature/papers/xing2026compute]]"
  - "[[literature/papers/yoon2026arcticswarm]]"
  - "[[literature/papers/li2026autorecsys]]"
  - "[[literature/papers/min2026autonomous]]"
  - "[[literature/papers/srikanth2026recursive]]"
  - "[[literature/papers/wang2026rethinking]]"
  - "[[literature/papers/bobadillasuarez2026audit]]"
  - "[[literature/papers/xu2026conflictguide]]"
  - "[[literature/papers/hu2026winners]]"
  - "[[literature/papers/he2026does]]"
  - "[[literature/papers/oved2026llm]]"
  - "[[literature/papers/chen2026auditing]]"
  - "[[literature/papers/chen2026cads]]"
  - "[[literature/papers/kim2026elicitation]]"
  - "[[literature/papers/wang2026rsihub]]"
  - "[[literature/papers/ren2026coral]]"
  - "[[literature/papers/ellington2026automatic]]"
  - "[[literature/papers/chen2026autoresearch]]"
  - "[[literature/papers/kanke2026rtaste]]"
  - "[[literature/papers/wang2026paretorsigym]]"
  - "[[literature/papers/wang2026beneath]]"
  - "[[literature/papers/zeng2026resolution]]"
  - "[[literature/papers/wang2026between]]"
  - "[[literature/papers/du2026critic]]"
  - "[[literature/papers/dumitrescu2026simplicity]]"
  - "[[literature/papers/deng2026autoalphabench]]"
  - "[[literature/papers/fang2026where]]"
  - "[[literature/papers/surina2026waiting]]"
  - "[[literature/papers/tran2026economics]]"
  - "[[literature/papers/li2026better]]"
  - "[[literature/papers/li2026herbench]]"
  - "[[literature/papers/brilliantov2026how]]"
used_by: []
related_concepts:
  - "[[concepts/budget-as-ceiling]]"
  - "[[concepts/pass-at-k]]"
related_experiments: []
tags: [search, evolution, mcts, proposals, expansion]
---

# evolutionary-expansion

## Definition

Proposal-space search that maintains a population of candidate
experiments, scores them by fitness, selects the strongest, and
mutates them to produce the next generation. Variants include MCTS
over an experiment tree and islands-based evolutionary sampling. The
unifying move is: do not pick one idea and commit; grow many in
parallel and let the fitness signal winnow them.

## Why it matters

FM Agent ([[literature/papers/li2025fm]]) builds its entire
autonomous pipeline around evolutionary sampling and reports
43.56% on MLE-bench (plus strong results in operations research,
GPU kernels, mathematics) with the same recipe across domains — the
generic search plus a swapped domain evaluator is what generalizes.

MLE-STAR ([[literature/papers/nam2025mle]]) achieves a related effect
via ablation-guided targeted refinement: rather than mutating whole
solutions, it identifies which component carries the most signal and
explores variants within that component. Same principle at finer
grain.

In both cases the losing alternative is flat single-proposal search
— commit to one design, run it, iterate linearly. The evolutionary
move expands the frontier earlier, so bad trajectories are cheaper
to abandon.

AlphaEvolve ([[literature/papers/novikov2025alphaevolve]]) is the
canonical attestation of this pattern outside ML engineering: an
evolutionary loop with Gemini Flash + Pro as the mutation operators,
a programs database as the population manager, and user-supplied
evaluators as the fitness signal. Same recipe, applied to pure
mathematics (Strassen-beating matrix multiplication), datacenter
scheduling, GPU kernels, and Verilog hardware design. The agent
architecture is domain-agnostic; the evaluator carries the domain.
This generalizes the FM Agent observation — evolutionary sampling
plus a swapped evaluator is the unit of cross-domain transfer.

FunSearch ([[literature/papers/romeraparedes2024funsearch]]) is the
foundational ancestor of this lineage (Nature 2024): the first
LLM-driven evolutionary program-search system, with an islands-based
programs database for diversity, function-grain mutation, and an
evaluator that doubles as the hallucination filter. The four-subsystem
architecture (programs database, prompt sampler, LLM, evaluator) that
AlphaEvolve later scales to whole-file evolution originates here.
The lineage shows the search pattern is robust across model
generations — PaLM 2 (FunSearch) through Gemini Pro (AlphaEvolve)
through Opus-class agents (FM Agent), the same architecture
produces the same kind of result.

A caution on where the diversity actually comes from:
[[literature/papers/gurkan2026mutation]] shows the LLM mutation
operator alone converges into attractors (selection-free chains
revisit a handful of structural templates; classical GP mutation
does not), so the population machinery — islands, MAP-Elites,
novelty archives — is what supplies the variation the operator
doesn't. Expansion breadth N is only real breadth if the N children
escape the operator's attractor; phrasing the expansion prompt for
diversity, and checking the children actually differ structurally,
is load-bearing.

The archive machinery can also run in the *other* direction.
[[literature/papers/zhu2026bad]] maintains an archive that **prunes** the
population rather than diversifying it: each entry is a validity-checked
adversarial test, and a candidate is struck out if it loses more than a
tolerance of its advantage over the starting point under any archived test.
The trade is measured. After one test entered the archive, all three
round-two candidates — at +15.31%, +9.18% and +15.31% search-set gain —
became infeasible and the search fell back to its starting harness; round
three adopted a candidate worth only +4.08%. That eleven-point sacrifice is
what transferred: on a separate corpus the constrained system "scores 30.37%,
compared with 26.30% for HarnessCompass" and 27.04% for the unoptimized
baseline. The adversary cost 2.47x as many search attempts and 2.43x as many
tokens.

This bears on any loop here that selects proposals against a fitness signal —
including `/elevate`, which ranks proposals with nothing sealed and no
adversary generating constraints.

## Implementation guidance

1. **`/expand` is the natural entry point.** Given a proposal,
   produce N child proposals that share the hypothesis but differ
   in approach (architecture, training regime, feature plan,
   evaluation strategy). Each child records `parent:` in
   frontmatter so the tree is reconstructable.

2. **Fitness = validation metric, not final metric.** Evolutionary
   search is inside the HCE search loop; selection signal is
   `metrics.json`, never `final_metrics.json`.

3. **Cap the branching factor per level.** N=3 is a reasonable
   default for `/expand`; above N=5 the context cost of evaluating
   children exceeds the diversity payoff for most budgets.

4. **Mutation operators are explicit.** A child proposal states
   what it changed from the parent and why in its `rationale:`
   field. Opaque mutation ("try a different approach") is not
   useful signal later.

5. **Pruning cadence.** After each generation, lock in the top-k
   children (by validation metric) and discard the rest rather
   than hedging — the search budget for later generations needs
   the headroom.

6. **Allocation is its own lever — treat it as a design choice, not
   a leftover.** [[literature/papers/xing2026compute]] holds model,
   prompt, and evaluator fixed and gets +12.3% mean fitness purely by
   changing how a fixed budget of LLM calls is distributed: "not a
   model improvement, nor a prompt improvement, but an allocation
   improvement." Under a fixed budget `C = T·N`, the depth–breadth
   split is the only remaining degree of freedom, and where it lands
   on the fitness surface is task-dependent — their bilinear fit
   `log(1−V) = β₀ + a·log T + b·log N + c·log T·log N` has an
   interaction term `c` that alone decides the regime: |c|≈0 means the
   optimum sits at the all-depth corner (refine one line deeply),
   large negative `c` means a balanced interior optimum with plateau
   half-width ∝ 1/√|c|. Guidance 3's "N=3, above N=5 the payoff
   fades" is a corner-regime default; it is wrong for interior-ridge
   tasks, and nothing tells you which you have in advance.

7. **Allocate *between* trajectories, not just within one.** The
   sharper finding is that fixed within-run allocation cannot remove
   cross-run heterogeneity: identical configurations produce a
   *distribution*, with some seeds stagnating at low fitness forever.
   xing2026compute's BaSE treats K parallel trajectories as bandit
   arms and routes each next call to the most promising, which
   decomposes cleanly into a **pool effect** (run K trajectories,
   keep the best) and an **allocation effect** (adaptively route
   budget) — both measured to survive independently. Gains concentrate
   exactly where guidance 5's greedy pruning is most dangerous: on
   hard, high-variance tasks. On Heilbronn Triangle, UCB clears
   fitness 0.70 within 60 generations while greedy and two island
   protocols never reach it at all inside 512 calls. Moderate pools
   (K ∈ {5,10,20}) win; K=50 dilutes refinement.

   Caveat before importing: their arms share a seed program and never
   exchange information, so this is not a replacement for island
   migration — it is a scheduler on top of whatever protocol runs
   inside each arm, and the paper shows it composes with OpenEvolve,
   CodeEvolve, and ShinkaEvolve parent sampling rather than replacing
   them.

8. **Allocation cannot manufacture signal.** The same paper's negative
   result is the boundary condition: model capability and prompt
   jointly set a ceiling, and allocation only governs how efficiently
   a run approaches it. On Llama-3.1-8B/HT the best allocator reaches
   0.4387 while Qwen3-8B reaches 0.8736 on the same task — an order of
   magnitude of headroom that no scheduler recovers. Where a model
   fails to cross the capability threshold, depth gains are
   statistically indistinguishable from selection noise. Fix
   capability first, then spend effort on allocation.

## Pointed at the searcher itself: what the loop converges on (2026-09-29)

[[literature/papers/srikanth2026recursive]] (AIDE²) makes the population
member a whole research agent. An outer loop proposes rewrites of the
agent's harness code, grades each rewrite by running it under a fixed dollar
budget on a task suite, and keeps the argmax. Over 100 nodes it accepted
seven rewrites. Two results bear on this concept.

- **Evolution over search policies re-derives guidance 7 and FML-Bench's
  stall rule.** The final agent runs UCB1 over five drafting-strategy arms
  and forks the global best under a new arm every five steps. The first is
  xing2026compute's bandit allocation. The second is close to
  zou2026fmlbench's AdaptiveSearch (greedy until a stall, then widen).
  Independent convergence from a blind search is weak but real evidence that
  these are the right defaults. It also means little here is new.
- **A negative list, graded under a fixed budget.** Among rejected proposals
  (pooled over three runs), island migration scored −0.021, pairwise
  LLM-judge tournaments −0.090 and majority-vote ensembles up to −0.031.
  Ensembling "was explored … but never retained", and the loop's own analyses
  noted it "consumes budget that could otherwise fund additional search
  steps." That backs guidance 5 and 6: at a fixed budget, depth-buying
  changes beat breadth-for-robustness changes.

**The recursive claim is unproven.** When a discovered agent drives the
outer loop (the "ignition test"), endpoints are 0.780 vs 0.782 for the
human-built driver over 3 seeds, which the authors call "inconclusive." And
the argmax keep rule has no noise band. In this setting a false accept does
more than crown the wrong champion. It becomes the code every later proposal
edits, so noise compounds down the lineage (see the noise-floor discussion
in [[concepts/budget-as-ceiling]]).

**The missing arm in AIDE².** [[literature/papers/wang2026rethinking]] says the
comparator for any harness-level search is the same budget spent re-running
the seed harness. On Terminal-Bench, neither per-task nor cross-task harness
evolution beat that arm by more than noise, and its held-out gain was exactly
+0.0. Per-task "Harness Scaling" does win on long-horizon games (ARC-AGI-3
RHAE 43.3 → 77.5), but there the edits are test-time adaptation scored
best-so-far on the same instance, not a reusable artifact. AIDE²'s
0.703 → 0.778 has no matched re-run arm.

[[literature/papers/bobadillasuarez2026audit]] names the regime AIDE² occupies.
Rewriting the harness with frozen weights can grow the reachable edit set,
while the weights cap the eventual ceiling, so the loop should saturate with
jumps along the way. Both halves are assumptions, not measurements. The
governance point: in a scaffold-rewriting loop, log whether the tool or
verifier set grew, not just whether the weights changed.

**The cost of a G > 0 keep rule, seen at formal scale (2026-10-06).** In
[[literature/papers/xu2026conflictguide]] the scalar-only AutoResearch arm
keeps any proxy improvement with G > 0, from a single proxy evaluation.
On SNGP its retrained winners were worse than the unmodified reference in
2 of 3 rounds: CIFAR-100 NLL 1.0578 and 1.1777 vs 1.0434. This is the
lineage-compounding false accept described above, observed rather than
argued. The competing arm keeps directly only when G > 1e-3, and needs
probe corroboration below that. It did better, though the thresholded
rule was never tested without the probes.

## A population selected on validation inflates beyond the single-step curse (2026-10-12)

[[literature/papers/hu2026winners]] instruments GEPA (reflective
evolutionary prompt search with a Pareto pool) and MIPROv2 on a held-out
set the optimizers never see. The validation score GEPA selects on
overstated the returned program's held-out gain heavily at 16 validation
items: +38.8 vs +19.2 on TREC, and +18.8 vs +1.2 on Banking77, at 1000
metric calls. From a strong start, it reported +25.0 on both tasks for
real gains of 1.6 and 4.1. The single-step winner's-curse model
under-predicts GEPA's overstatement by a factor of 1.1–1.9. The authors
attribute the gap to the pool itself being selected on the validation
set, so selection compounds across the archive and not only at the final
pick.

The budget trade is the import for this concept. A small validation set
made each evaluation cheap: about 10× more reflections and a pool of 91
programs against 9. GEPA's held-out gain still did not grow with
n_val. MIPROv2, which mostly holds its proposal pool fixed, doubled its
TREC held-out gain going from 16 to 256 items (11.4 vs 5.8). Spending the
budget on more candidates per noisy evaluation bought archive size, not
transfer. A population method's reported best should be re-scored on
items outside its selection set before it is credited (see
[[concepts/hce-evaluation]]). Caveat: Qwen3.5-4B task model, 5 seeds, two
tasks, and the GEPA reported-gain measure was added after eight runs had
been seen.

## In DGM's logs, edits are not aimed at the failure shown, and selection over zero-mean edits reproduces the curves (2026-10-20)

[[literature/papers/he2026does]] tests the premise every self-modifying
population here relies on: that an edit written after seeing a failure is
aimed at that failure. DGM draws the failure shown at random from the
parent's failures, so the target and the parent's other failures are
exchangeable under the null, and an e-value stays valid however the archive
adapts. Over 145 eligible modifications in the six public DGM runs, 12
repaired their target against 16.4 expected (8.3% vs 11.6%; e-value 0.15,
where 20 is needed at 5%). Five of six runs point the wrong way. Power is
0.72 for a 6-point directed boost, so small effects are not excluded.

Two further results change how a population's rising best should be read:
- **Selection over zero-mean edits is sufficient for DGM's curves.** A
  simulation with mean-zero edit effects, each run's measured edit spread
  (about 6.4 points for DGM), its viability and DGM's own parent-sampling
  and archive rules gives a median best of 0.51 (5–95%: 0.37–0.65) against
  0.50 observed, 0.44 vs 0.39 for the fixed editor, and 0.24 vs 0.23 with
  no archive. This is a sufficiency check calibrated on the same runs, not
  proof that the edits had zero mean.
- **The editor's measurable contribution is viability, not repair.** Edit
  gain did not grow with parent quality (slope −0.15, CI −0.35 to +0.02)
  and fell 2.1 points per 10 generations. What separated self-editing from
  a fixed editor was how often an edit yielded a working agent: 49% vs 33%
  on SWE-bench, 75% vs 23% on Polyglot (interaction z = 4.2).

This is the population-level counterpart of hu2026winners' per-decision
winner's curse, and it gives srikanth2026recursive's inconclusive ignition
test a mechanism: in the one system with public logs, "self-improvement
compounding" is a survival-rate effect. Before crediting an evolved best to
directed search, compare it with a zero-mean-edit simulation under the same
selection rule, and log per edit whether the failure shown was repaired
against the parent's other failures.

Caveats:
- One system (o1 proposer, Claude 3.5 Sonnet implementer that never sees the
  failure), 80 iterations per run, single evaluations per agent.
- In the paper's controlled studies, where the editor sees the failed
  question and its answer, edits *were* directed (+24.5 points on a clean
  playbook). The null is about this pipeline, not about feedback in general.

## Against fresh sampling at equal tokens, evolution paid on one of five tasks for one model and on all three for another (2026-10-26)

The definition's "losing alternative" is flat single-proposal search. The
cheapest version of it is independent sampling: draw programs from the
task description alone, with no archive, and keep the best.
[[literature/papers/oved2026llm]] compares OpenEvolve, EvoX and AdaEvolve
with that baseline at equal tokens: 40 seeds × 200 iterations per cell,
exact order statistics, and exploited winners removed by re-execution.

On gpt-5-mini, only Heilbronn rewards search, and it does so for all three
strategies (equal-token ratio 1.23–1.28, CI lower bounds ≥ 1.17). Circle
packing, Cloudcast and transaction scheduling sit at 0.99–1.05, and all
three PRISM pairs are at 1.00. Haiku 4.5 on the two math tasks gives the
same ordering (Heilbronn 1.17–1.26, circle packing 1.01–1.07). On
gemini-2.5-flash, the three systems tasks all reward search: Cloudcast
1.53–1.59, transaction scheduling 1.15–1.25, PRISM 1.06–1.15. So whether
the population machinery pays depends on the task, as
[[literature/papers/zou2026fmlbench]] found for topology, and the size of
the payoff depends on the model. The authors' advice, "check whether a
task rewards search before choosing a searcher", has a cheap form: a
fresh-sample arm at the same token budget, priced from the run's own logs.

This bears on guidance 6–7. [[literature/papers/xing2026compute]] budgets
C = T·N in LLM calls. Here a call costs 12.4k–28.1k tokens, and the cost
rises with the archive carried in the prompt. A depth-heavy split is
therefore dearer per call than a breadth-heavy one, so a call-budget
optimum may shift once it is priced in tokens (our inference).

Caveats:
- The window is capped at about a fifth of each evolution run's tokens
  (28–48M), and evolution is still rising at the cap. The margins are
  lower bounds on what full runs would show.
- Ratios are of raw scores. On circle packing, a ratio of 1.037 is the gap
  between OpenEvolve and past the human record in
  [[literature/papers/ishibashi2026effective]].
- The operators are stateless single-call proposals. Search scores only,
  with no held-out workload.

## An evolving-vs-frozen arm cannot show the improver got better; a same-start swap can, and 4 of 26 RSI papers ran one (2026-10-26)

he2026does found, in DGM's logs, that the self-edit vs fixed-editor gap
is a viability effect. [[literature/papers/chen2026auditing]] gives the
design reason a gap of that kind could not show more.

- **Proposition 3, diagonal non-identification.** Suppose the improver is
  a function of the solver state it acts on, as when a loop edits its
  improver only through its own retained changes. Then any number of runs,
  from any starting states, observes each state with only one improver.
  The data are equally well explained by a kernel in which the improver
  has no effect, so "the later improver is better" is not identified.
- **A two-state example.** Two states both score zero. Any improver gains
  0.1 from A and 0.8 from B. An earlier improver seen at A and a later one
  seen at B differ by 0.7, while the true improver contrast is 0 at each
  state. Matching scores does not match states.
- **What identifies the gain.** An off-diagonal observation, most directly
  a swap test. Run the earlier and the later improver from *identical
  starting artifacts* (or paired over a declared set of starts), at the
  same budget, and audit the successors.
- **Evolving-vs-frozen answers a different question.** It compares a run
  where the improver may change with one where it is fixed, as in DGM and
  Hyperagents. Its arms visit different states, so it measures the value
  of letting the improver change over a run. It does not show that a
  later improver beats an earlier one.

The census counts how often the design is used. Of 26 strong-label studies
claiming a better improver:
- 23 report some related comparison, and 22 of those favour the proposal;
- 4 are same-start at a matched budget (STOP, MetaRSI, Sivia, MASS);
- 3 are same-start without a stated budget match;
- 7 are evolving-vs-frozen; 9 other; 3 none.

A strict rule moved two comparisons out of same-start, because their arms
carried solver artifacts across: SwarmRSI's inherited research state, and
Hyperagents' transfer, which moves the task agent with the meta agent.
Results depend on conditions: STOP's improved improver helps with GPT-4
but not GPT-3.5 or Mixtral.

For this concept's own sources:
- srikanth2026recursive's ignition test is coded same-start and matched,
  one of the four correctly designed tests in the census. It returned
  0.780 vs 0.782, inconclusive.
- The paper's null-loop proposition gives the acceptance count to expect
  from noise alone. With no true gain, i.i.d. errors and accept-if-better,
  N proposals yield Σ_{i=2}^{N+1} 1/i acceptances: 2.9 at N = 25, 4.2 at
  N = 99. AIDE² accepted 7 rewrites in 100 nodes. Its argmax-on-mean rule
  does not meet those assumptions, so this is a scale reference, not a
  test (our arithmetic).

Rule: an evolving-vs-frozen win may be reported as "letting the improver
change helped this run". "The improver improved" needs a same-start swap
at matched budget, with successors audited on held-out tasks and the
contrast's sign and uncertainty reported. An inconclusive swap is a tested
claim, not a missing one.

Caveats:
- Prop. 3 assumes a deterministic, separable improver. Random updates or
  different histories that reach the same state supply some overlap.
- Census counts come from an independent blind coder, but the claimant
  group is small (4/26, CI 6–34%).

## The baseline to beat is a competent non-LLM prior, and a random fallback both flatters the LLM and is displaced by it (2026-10-27)

oved2026llm's fresh-sample arm asks whether a task rewards *search*.
[[literature/papers/chen2026cads]] asks the matching question about the
*proposer*: is it worth more than a cheap non-LLM rule in the same loop?
The setting is a simulated gene screen with 12 rounds of 40 reads, 7–8B
open-weight proposers and 20 paired seeds. Results are certified true hits
per campaign:

| Proposer | Certified hits (20 seeds) | Net over random fill |
|---|---|---|
| Random fill | 2.60 | – |
| LLMs | 2.95–5.65 | +0.35 to +3.05 |
| Pan-essentiality prior | 12.65 | +10.05 [8.69, 11.41] |

The prior is each gene's mean effect across other cell lines, fixed before
any read. On 50 fresh seeds at a matched quota, it certified 16.12 against
the best LLM row's 5.08.

Two consequences for the losing-alternative arm in the definition:
- **Random is the floor, not the baseline.** Every LLM arm beat random
  fill at matched quota (+1.84 to +2.70, unadjusted). A report that
  compared only with random would have credited the LLM. A domain
  heuristic of the kind a practitioner would write first beat all of them
  by about 3×. The concurrent Gupta et al. 2025 result, which the paper
  cites, reaches the same conclusion for LLM-guided Bayesian optimization.
- **An LLM that fills some slots displaces the fallback that fills the
  rest.** With the thin prompt, Qwen filled 58 of 260 slots and originated
  2.15 hits. The fallback, squeezed to 202 slots, found 0.80 instead of
  2.60. Counting "LLM-originated winners" in an archive therefore
  overstates the LLM by whatever the mutation or random-restart path would
  have found in those slots.

Our inference: in an ML-research search, the analogue of the prior is the
obvious strong default, such as a tuned GBDT, the published recipe, or
the last champion re-run with a standard sweep. It belongs in the
comparison next to oved2026llm's fresh-sample arm, at equal reads or
tokens.

Caveats:
- Semi-synthetic, one simulator, small open models.
- Pretraining leakage is untested. A frontier model's proposals here could
  be recall of the same essentiality that the prior encodes.
- The prior uses other cell lines from the same reference resource. It is
  truth-isolated for the target line, not domain-naive.

## Fitness on validation pass@1 selects reliability, and re-weighting the task mixture did not buy reach (2026-10-27)

Guidance 2 and 5 rank candidates on the validation metric.
[[literature/papers/kim2026elicitation]] shows what that metric selects
when it is pass@1. The setting is Meta-Harness with an Opus 5 proposer,
20 iterations × ≤2 proposals, and solver weights fixed.
- **All 40 candidates of one HotpotQA run (Qwen3-8B)** stay below the
  Qwen3-32B baseline on hard questions at every k up to 128. The selected
  harness has the best hard pass@1 of the 40 but not the best hard
  pass@128.
- **Re-optimizing on a hard-focused task mixture** raised hard pass@1 from
  56.88% to 59.28%, against 32B's 59.51%. Hard pass@128 stayed at 73.17%
  (30/41 questions), against 78.05% for 32B. It was one run.
- **Static tasks.** The gain concentrates where the baseline already
  succeeds: 84% of LawBench's pass@1 gain is on tasks H0 already reached.
  The authors liken this to RL's Matthew effect.
- **Interactive tasks** did gain reach over the initial harness: AppWorld
  hard went from 52/63 to 56–58/63 at k = 128. So the loop is not purely
  eliciting. It just did not pass the stronger reference's reach.

For a population loop whose purpose is reach, a pass@1 fitness is the
wrong selection target. The paper proposes rewarding "validated successes
on previously uncovered hard tasks" and retaining "candidates with
complementary successes", but does not test either. Our inference: the
cheap version is a selection score that counts validation tasks a
candidate solves which no archived candidate solves, at a stated k. That is
a coverage-novelty term next to the mean, as in quality-diversity
archives. It has no measured evidence in this graph yet.

Caveats:
- One optimizer, two solver families.
- The main runs were selected under scorers the paper later replaced. The
  aligned-scorer rerun keeps the hard-task pattern.
- Hard-subset gaps are 1–2 questions with no intervals.
- QA, classification and app tasks, not ML-research loops.

## Four evolution policies from one seed under one evaluator: no ranking holds across agent or benchmark, at one run per cell (2026-10-27)

[[literature/papers/wang2026rsihub]] writes AHE, Hyperagents, A-Evolve and
GEPA as recipes over shared operators. The seed artifact, target and
mutator model (GPT-5.4), evaluator, splits and generation cap (≤10, one
child per generation) are all held fixed. That makes it a same-start
comparison of *methods*. [[literature/papers/chen2026auditing]]'s swap
test compares earlier and later *improvers*, which is a different
question, but it needs the same infrastructure.

- The best method changes in every cell. On Terminal Bench 2 it is
  Hyperagents and A-Evolve for MiniSWE (+13.5 overall) and AHE for Codex
  (+2.2). On τ³ Banking it is Hyperagents for MiniSWE (+5.2, with a sealed
  regression) and AHE for Codex (+9.3).
- The only cell where all four methods clearly gain held-out is TB2
  MiniSWE, at +4 to +5 sealed tasks of 20. There the seed draw is near its
  own mean. Codex TB2 sealed moves 0 to +2.
- Budget is matched by generation count only. GEPA adds a minibatch
  Validate, Mutate may trial on train tasks, and no token or dollar totals
  are reported. By [[literature/papers/oved2026llm]]'s standard the arms
  are not compute-matched. There is also no fresh-sampling arm on the seed
  ([[literature/papers/wang2026rethinking]]).

Our inference: with one run per cell and a single-draw baseline (see
[[concepts/hce-evaluation]]), "rankings vary" cannot be separated from
"the cells are inside the noise". The value here is the harness: a
one-operator swap at a fixed seed and evaluator is a config change. The
evidence about which policy expands better is close to nil.

Caveats:
- The four recipes are adaptations of "selected policies", not
  reproductions of the original systems.
- The agent-driven mode (an outer agent rewriting the recipe) is described
  but not evaluated.

## Diversity at the level of mechanism, with a priced option to open a new one: four clear leads, two losses, no ablation (2026-11-03)

The Why-it-matters section says the population machinery (islands,
MAP-Elites, novelty archives) supplies the variation the LLM operator does
not. [[literature/papers/ren2026coral]] (Coral Discovery) moves that
machinery into an autonomous multi-agent loop and changes the unit. Four
Opus 4.6 agents choose their own parents. Instead of a behaviour
descriptor, an LLM verifier labels every candidate with a **direction**
(the mechanism that earns the score). A board then treats directions as
bandit arms: windowed yield, a UCB bonus, and a NEW arm valued from past
openings' first 3 evals. The comparison is against MIT CORAL
([[literature/papers/qu2026coral]]) re-run under the same conditions and
eval cap, best of 3 runs each:
- **Clear leads on four tasks:** Kernel 1095 vs 1138 cycles, Polyominoes
  91.78 vs 80.55, Signal 0.7904 vs 0.7718, and Erdős 0.380984 vs 0.381264.
- **Effective ties on three:** Circle-Pack +6e-6, EPLB +3e-6 (the authors
  call this noise), and Cloudcast tied.
- **Losses on two**, both to the single agent: LLM-SQL and Txn Sched.
- **More agents alone did not help.** The 4-agent leaderboard arm beat
  the 1-agent arm on only 3 of 9 tasks.

What carries over for this concept:
- **Breadth bought by labelling, not by sampling.** The gain shows up as
  directions opened (68 vs 41) and kept alive. Lagging lines set local
  records that the late champions borrowed from. This is the
  islands/archive effect, implemented with a mechanism label and a credit
  rule instead of a fixed topology.
- **The cost is explicit.** On LLM-SQL, 15% of evals went to directions
  that never set a record (1% for the baseline). The board's own credit
  rule kept agents in a low-headroom line. When one direction decides a
  task (Txn Sched), the single agent that held the whole line won.

Limits:
- No component ablation. The verifier, board, NEW arm, credit rule and the
  binding ≤2-per-direction cap are tested together.
- Best of 3, no spread. The budget is an eval cap, not tokens, and it
  excludes the verifier's per-eval calls.
- Deterministic graders on program-search tasks. Only Signal has a
  held-out split, and its score is visible to the agents.

## One 30-minute shot reached 91.5% of a five-hour iterative budget on 9 science tasks, and the round-picking judge only tied validation (2026-11-03)

The 10-27 section above says the baseline to beat is a competent prior,
and oved2026llm's fresh-sample arm asks whether a task rewards search at
all. [[literature/papers/ellington2026automatic]] adds a same-agent version
of that question on real supervised science tasks: does iterating beat one
unsearched shot?

Setting: 9 tasks, Claude Opus 5 at high effort, CPU only, no pretrained
weights. Mean simple-baseline strength (0 = trivial floor, 1 = published DL
method), test fold:

| Arm | Reps | Mean SBS |
|---|---|---|
| Single attempt, 30 min | 5 | 0.88 |
| Single attempt, 150 min | 3 | 0.88 |
| Best of 5, picked by validation | – | 0.90 |
| Ten rounds + judge | 3 | 0.92 |
| Five hours (≤ 50 rounds) + judge | 2 | 0.96 |

No arm differs from the single attempt (paired Wilcoxon, Holm; smallest
adjusted p = 0.16). Over 45 iterative runs, the judge's pick and the
best-validation round both averaged 0.94, against 0.95 for the hindsight
best.

What this adds:
- **A one-shot arm belongs next to every search arm.** On the 36-task main
  cohort the same single shot recovered a median 95.5% of the published gain
  and matched it on 12 tasks. A search loop that reports gains over its own
  seed, and not over an unsearched shot at a few CPU-minutes, can credit
  itself with ground a single draw already covers.
- **A longer single run is not search.** Raising the cap from 30 to 150
  minutes changed nothing (0.88 → 0.88). What gain there is came from more
  rounds, not more wall-clock per script.
- **The judge is a selector and added nothing over validation** (0.94 vs
  0.94). This matches the pass-at-k point that selection is the scarce
  resource.

Limits:
- 9 tasks chosen from earlier single-attempt results, 2–5 replicates per
  arm. The 0.88 → 0.96 trend may be real and underpowered.
- Confounded: the single and best-of-5 arms ran on builds that hid the task
  docs; the iterative arms could read the published score, and two
  five-hour attempts used it to estimate their own test score.
- Rounds are revise-and-rerun of one script, not a population. No
  tree or evolutionary arm was run.

## A one-incumbent loop ranked second against evolutionary, tree and archive harnesses on an LM-pretraining benchmark, at one run per cell (2026-11-03)

[[literature/papers/chen2026autoresearch]] (Auto-Research Arena) runs
GEAR (evolutionary), Arbor ([[literature/papers/jin2026toward]], hypothesis
tree), Heuresis (diversity-preserving archive), AutoScientists
(multi-agent), and the authors' Beam Search (4 programs × 2 children) and
Sequential Search (one incumbent, keep on strict gain). The setting is nine
constrained LM-pretraining tracks, 100 charged launches each. Elo across
tracks:

| Model | 1st | 2nd | 3rd | 4th | 5th | 6th |
|---|---|---|---|---|---|---|
| Opus 5 | AutoSci 1729 | **Sequential 1688** | Arbor 1632 | GEAR 1622 | Beam 1439 | Heuresis 1350 |
| GPT-6 | GEAR 1835 | **Sequential 1702** | Arbor 1460 | Beam 1423 | AutoSci 1299 | Heuresis 1281 |

What this adds to the losing-alternative arm:
- **The population machinery did not pay reliably here.** The archive
  harness was last under both models. Beam, the authors' own breadth
  variant of Sequential with the same proposer and reviewer, lost to it by
  about 250–280 Elo. This matches [[literature/papers/zou2026fmlbench]]
  (greedy ties the best tree search) in a new domain.
- **The ranking flips with the model.** AutoScientists is first under
  Opus 5 and fifth under GPT-6. GEAR is fourth and first. This matches
  [[literature/papers/wang2026rsihub]]: no policy ranking holds across
  agents at one run per cell.
- **Cross-harness reuse, not a single lineage.** An idea library pooled
  from all searches seeded a quality search whose final design drew on
  four harnesses and four objectives. Ideas did not combine additively
  (one reuse step scored worse than the reference). This is the
  islands/archive migration effect, done by hand between independent
  runs.

How far to trust "simple wins":
- Sequential is second, not first. It wins 3 of 9 tracks under Opus 5 and
  2 of 9 under GPT-6.
- Realized budgets differ. Under GPT-6, Arbor and AutoScientists used 14.7
  and 30.2 of 100 launches (see [[concepts/budget-as-ceiling]]). The clean
  Opus 5 losses are GEAR and Heuresis, which used all 100. The gaps to
  Arbor and GEAR are 55 and 65 Elo, from one run each.
- Sequential is the authors' baseline, with a reviewer, tie-break rules
  and a quality-attempt allowance. The integrations of the other harnesses
  are not described in detail.

Limits:
- One search per harness × track × model at seed 42. No CIs.
- No token, dollar or wall-clock matching ([[literature/papers/oved2026llm]]'s standard is not
  met).
- No fresh-sampling or non-LLM prior arm beyond TPE, which cannot reach
  most tracks' architectural changes.

## Before execution, a proposer's ranking of its own five experiments tracked write order and pass likelihood, not value (2026-11-03)

This concept's move is "grow many in parallel and let the fitness signal
winnow them". `/propose --expand` emits N siblings, and guidance 5 prunes
after a generation. Neither says whether the proposer's own pre-execution
ranking is a usable pruner when not every sibling can run.
[[literature/papers/kanke2026rtaste]] measures that ranking against executed
outcomes. Six models each proposed five minimum viable experiments (MVEs) on
seven NLP papers, 415 MVEs in all. Every MVE ran regardless of rank, and three
LLM auditors judged the results.
- **Rank ≈ write order.** The agent's first choice was the auditors' most
  valued MVE in 38% of conditions (random: 20%). It beat the MVE written
  first by only +3 pp (95% CI −8 to +15). It *was* the one written first in
  47% of conditions.
- **Write order ≈ obviousness.** The first-written MVE was on a model-written
  list of obvious follow-ups in 61% of conditions, against 35% for the fifth.
  On one seed paper, all eight conditions of the four larger models wrote
  the same check first. This is [[literature/papers/gurkan2026mutation]]'s attractor at the
  proposal level: the operator's first sample is its most typical one.
- **Rank favours passing.** The first choice's event occurred in 47% of
  conditions, the last choice's in 29%. Fresh same-model judges ranked
  the same way. Their first choices were beyond-paper and non-obvious
  *less* often than a random pick.

For this concept: when proposals are cheap to execute (here about $3 each including the proposing calls,
under a 45-minute machine cap), run the population and let the measured result select.
If a budget forces pre-execution pruning, a random or diversity-based cut is
no worse on this evidence, and the proposer's rank selects for the
predictable siblings that an MVE is meant to avoid. The breadth is real:
194 of 415 MVEs were judged sound, valuable and new.

Limits:
- The ranking never decided what ran. The paper notes an agent whose rank
  is binding "may rank with more reasoning". No such arm exists.
- One run per condition. CIs are across seven seed papers. The +3 pp null
  does not exclude a 15-point advantage.
- All labels are from models (two of the three auditors are also
  executors). Auditors saw outcomes and ranked event-occurred MVEs higher,
  so "most valued" partly rewards passing.
- Five siblings per batch, one generation. Nothing on later generations.

## In a five-round data-curation loop with a checkpoint archive, the last checkpoint trailed the proxy-best one, agents rarely branched back, and new sources dried up (2026-11-03)

[[literature/papers/wang2026paretorsigym]] (ParetoRSI-Gym) gives the agent
an archive: every round's checkpoint stays in a model pool, and the next
round may train from any of them or from the base. The fitness signal is a
five-domain proxy vector. Three agents × three base models, five rounds,
three seeds for two of the agents. Four observations bear on this concept:
- **Return the best, not the last.** In 7 of 9 configurations the
  proxy-best round is not the final one. On held-out scores, returning the
  proxy-best round instead of the final one moves the 15-cell mean from
  +1.0 to +2.3 for Claude Code and from +0.3 to +0.6 for Codex (our
  arithmetic from Table 3). This is the cheapest selection rule in the
  concept, and it uses only the feedback split.
- **The archive is barely used as an archive.** Claude Code trains 46% of
  later rounds from the previous one, 36% from the base and 18% from an
  older round. CheetahClaw restarts from the base in 67% and never branches
  back. The one run where branching back mattered (Ministral: round 3
  rebuilt on round 1 after round 2 lost 7.8 on medicine) produced that
  run's only round at or above the base on every domain. One run, no arm.
- **Diversity collapses on its own.** New datasets entering the pool fall
  from about 5–6 in round 1 to about 0 in round 5 for all three agents.
  Pools are agent-specific: Jaccard 0.24 between runs of one agent and 0.07
  across agents, with no rise when the base model is shared (0.23 vs 0.25).
  The mutation distribution is the agent's habit, not a response to the
  target. Loosely, this echoes the DGM section above: edits not aimed at
  what the feedback shows.
- **Pareto in name, scalar at selection.** The agent is told to push the
  whole vector, and sees the non-dominated set. But t* is the argmax of the
  proxy mean, and in 43 of 45 domain cells the best round for that domain
  is a different one. A multi-objective loop that hands back one model
  needs a stated scalarization, or an archive that hands back the front.

What it does not show: that iteration beats one round. In the fixed-
backbone harness ablation, the two stronger harnesses peaked at round 1.
No one-round or non-agent curation arm is run at the same 15M-token budget
(cf. ellington2026automatic's one-shot arm above).

Limits:
- No CIs. Seed SDs (Qwen3-4B only) are 1–3 points per domain, up to 6.9.
- The final-vs-best gap includes the 2 of 9 configurations where they
  coincide. The per-run t* is not tabulated.
- Restart shares and dataset counts are averaged over runs, and the run
  count is stated inconsistently (9, ~21, or 10 logged runs).

## Re-scored at eight passes, the four-policy grid's single-draw gains mostly shrink; the best-scoring parent was never the best to expand, and a noisy regression cap dropped the best candidate in 9 pools (2026-11-17)

[[literature/papers/wang2026beneath]] is the RSIHub group's follow-up
on the grid in the "Four evolution policies" section above (AHE,
HyperAgents, A-Evolve, GEPA × MiniSWE/Codex × TB2/τ³, GPT-5.4). There is
one lineage per cell, up to 20 generations. Each Champion and Seed is
re-scored over 8 full passes.
- **The single-draw headlines shrink.** The Seeds' pass-1 scores equal
  [[literature/papers/wang2026rsihub]]'s single-run seeds exactly (our
  cross-check). A-Evolve on TB2 MiniSWE goes from +13.5 to +2.1 Avg@8 and
  0.0 Pass@8. On τ³ Codex, A-Evolve goes from +4.2 to −2.2 and GEPA from
  +8.3 to −0.8. That TB2 Seed averages 65.9 over 8 passes, against the
  single draw of 56.2. So the section above's "seed draw near its mean"
  was wrong for that cell. Its "inside the noise" verdict stands, and is
  stronger.
- **Score is not improvement potential.** Each pool holds 4 Champions as
  Parents, with 3 children each through one fixed mutate. In all 4 pools
  the top-scoring Parent was not the one whose children gained most.
  The native select rules hit the best Parent 8.8–17.5% of the time on τ³
  (random: 25%) and 55.7–59.5% on TB2.
- **Changes interfere.** Two HyperAgents Champions show significant
  negative interaction between their two change groups: −6.3 [−11.7,
  −1.2] and −6.6 [−12.6, −0.6] Avg@8 points. In TB2 Codex, both parts
  alone fall below Seed but the whole gains +2.7.
- **The gate replay.** Strict gain plus mean regression ≤ 0.05, decided on
  2 passes × ~20 tasks, kept the reporting-panel best in 6 of 16 frozen
  pools; the original rules kept it in 15.
- **AGE** (A-Evolve plus a regression-count select tie-break, a
  mechanism-stated mutate and a cost tie-break gate) beat all four
  recipes on Avg@8 in all four cells, e.g. τ³ Codex +7.9 vs −2.2.

Rule (our inference): score selection and admission on repeated draws
(k ≥ 4 for both incumbent and candidate) before reading a method or
parent ranking. A regression cap is only as good as the per-task n behind
it: at 2 passes, one task dropping 2/2 → 1/2 already costs half the
0.05 budget. Select on child gains, not parent scores, where a cheap
sibling-branch probe is affordable.

Limits:
- One lineage per cell. AGE was designed on the same benchmarks and run
  once, with no transfer test or matched-spend sampling arm.
- Select study: 4 pools × 4 Parents, 20–27 task Test panels.

## On a frozen pool, one-rollout selection picked the better skill 49.7% of the time; in-loop gains of 6.9–9.0 pp re-scored at +0.4 to −3.2, and 16 rollouts per candidate was the one fix tested (2026-11-23)

The 11-17 section re-scored one lineage per cell at eight passes and
found that the native select rules hit the best parent at or below chance
on τ³ ([[literature/papers/wang2026beneath]]). [[literature/papers/zeng2026resolution]]
isolates the select step on a frozen pool, so proposal and selection are
measured apart. 100 skills written from Terminal-Bench and DeepSWE
trajectories run 8 times on each of 11 Terminal-Bench tasks. Each
selector sees one rollout (two for the native rules), and quality is the
posterior on the rollouts it did not see.

- **Every selector is at chance.** Pairwise accuracy: execution score
  49.7 ± 1.9%, native SkillOpt-Lite and GEPA 48.6 ± 2.6, three
  DeepSeek-V4-Flash trajectory judges 45.4–49.0 (random 50). A single
  execution score correlates 0.054 with posterior quality. Regressions
  are 30.5% of the pool and 62.1% of execution-accepted replacements
  (± 42.9, so possibly no worse than random). An oracle reaches every
  selector's K = 100 quality within K < 5. More candidates bought
  nothing, which is [[literature/papers/chen2026auditing]]'s Prop. 1 (see
  [[concepts/evolutionary-search-grain]], 10-26) from the selector's side.
- **Proposals did carry headroom, but small.** On a separate pool, the
  best of K skills per task beats an equal-quality null by +3.3 to +3.4 pp
  at K = 100 (+2.2, intervals overlapping, under a tighter prior). That
  is per-task routing, not one shared skill.
- **In-loop gains are the winner's curse.** Eight SkillOpt-Lite and eight
  GEPA runs × two models report in-loop gains of 6.9–9.0 pp on the 18
  validation tasks. Re-run at eight rollouts, the same artifacts sit at
  +0.4 to −3.2 pp. This is [[literature/papers/hu2026winners]]'s inflation
  on an agentic benchmark.
- **Repeated validation was the one intervention.** 16 validation
  rollouts per candidate instead of 1 (SkillOpt-Lite, 16 runs, ≤ 8 rounds)
  raised mean final test 61.4% → 64.4% and the best run 64.8% → 72.7%.
  With one rollout, a lucky incumbent (e.g. 80% on validation) blocked
  every later candidate and the loop stalled within four rounds.

The run-to-run picture is less clean than the paper's P3 chain. On the
validation tasks, noise-corrected τ̂² grows from 0 to 4.2–24.5 pp². On the
53 held-out test tasks, the same method–model pairs show τ̂ of 0.0–1.5 pp,
except GEPA-Luna (6.0) (our comparison of Fig. 6 with Table 6). Runs
drift apart on the tasks they were selected on, and most of that drift
does not transfer. Ranking flips on Terminal-Bench test come mainly from
σ (3.5–4.0 pp), the final evaluation's own noise.

Rule for this project (our inference): this confirms the 11-17 rule
(score incumbent and candidate on k ≥ 4 draws before a keep decision), and
on this evidence k = 16 is the only tested setting that helped. Do not
replace repeated draws with an LLM judge of the trajectory. A judge added
noise rather than resolution here. A selector is credited only on a
frozen pool with held-out rollouts as ground truth, by pairwise accuracy
against 50% and by false acceptance against the pool's regression share.

Limits:
- Terminal-Bench v2.1 only; proposer and judge are both
  DeepSeek-V4-Flash. Six of 11 Selection Pool tasks are the skills' source
  tasks.
- About half of the 11 tasks sit above 96% or below 6% (read from Fig. 12
  axes), which pulls pairwise accuracy toward 50% mechanically.
- The 16-rollout result has no interval, model or benchmark stated, and no
  matched-compute arm (16× the candidates at one rollout).
- No statistical gate (TRUST, PACE) was tested as a selector.

## A one-incumbent LLM loop beat repeated restarts on 2 of 2 tasks and a same-model idea-evolution system on 3 of 3, at one run each and about ten times that system's executions (2026-11-24)

The 11-03 section found a one-incumbent loop ranked second among search
harnesses ([[literature/papers/chen2026autoresearch]]).
[[literature/papers/wang2026between]] (BRED) has no population, tree or
score. It keeps one Champion, replaced only on strict improvement, and a
round log, and one LLM call per round picks restart, extend, refine or
stop.
- **Against repeated restarts at matched candidates.** In the
  "no-history" arm every round restarts from the baseline, with the same
  10 rounds and 3–4 candidates per round. This is close to a
  fresh-sampling arm, except that the idea generator still reads the
  ledger of tried directions. Best verified result, one run each:
  - ETTh1 MAE **0.4299** vs **0.4172** for the full loop. The no-history
    arm makes no gain after R4.
  - CIFAR-100 **83.71** vs **84.63**.
- **Against InternAgent re-run with the same models and coding agent:**
  0.4245 vs 0.4172, 92.78 vs 95.07, 83.44 vs 84.63. InternAgent iterates
  on ideas before execution and then **runs three**. BRED runs 24–40
  candidates. The restart arm loses to that re-run on ETTh1, so the
  margin there is not just more executions. On CIFAR-100 the restart arm
  beats it, so there it may be.

What this adds: a second ML-task data point that an incumbent-plus-log
loop is competitive without population machinery. It is also the
cheapest form of [[literature/papers/oved2026llm]]'s question (does the
task reward building on earlier candidates at all?), answered yes on two
tasks at n = 1. The gains over the restart arm are small (2.95% MAE, 0.92
points). Part of the CIFAR-100 gap is the refine-only end phase, which
the restart arm cannot use.

Limits:
- One run per cell, selected and reported on the same evaluation for
  three of four tasks, with no held-out re-score. Compare the 6.9–9.0 pp
  in-loop gains that re-scored near zero in the 11-23 section.
- No token, dollar or wall-clock totals, so nothing is compute-matched.
- No population or tree arm under the same models, so this is not a test
  of evolution against one incumbent.

## On a saturated tabular menu, a Llama-3.1-8B selector fell below same-budget random search on 7 of 8 datasets; stronger critics tied it, and none gained more than 0.006 (2026-11-24)

The 10-27 section ([[literature/papers/chen2026cads]]) said random is the
floor, not the baseline: every small LLM proposer cleared it, and a domain
prior beat them all. [[literature/papers/du2026critic]] shows the floor can
bind from below. One LLM call per round reads the history (configuration
names and validation AUCs) and the untried menu, critiques, and names the
next pick. Keep-best on validation. The menu is 96 cached tabular
configurations, T = 8, and the control is uniform random over the same menu
at the same budget.
- **Below the floor, unevenly.** Llama-3.1-8B: ADULT −0.245 AUC (CI −0.27 to
  −0.22), JM1 −0.080, ELECTRICITY −0.072, KC1 −0.028, and three under 0.01.
  CREDIT-G +0.006. Suite sign-flip p < 0.05.
- **Not "8B critics".** Ministral-3-8B (2025) sits within −0.012 to +0.001
  on six datasets. Llama-3.3-70B is mildly negative on 5 of 6 (to −0.031).
  Haiku 4.5 is within ±0.006 everywhere: no harm and no help.
- **The setting decides the sign.** With 250 configurations and T = 20 the
  same 8B goes −0.245 → +0.0003 on ADULT (size and horizon confounded). On
  five non-tabular or in-domain settings it is neutral or slightly positive.
- **The fallback pulls a weak selector toward the floor.** CREDIT-G had the
  most parse failures (18 of 64 rounds, each a uniform draw) and was the one
  dataset not harmed. ADULT had none. This is chen2026cads's displacement
  point seen from the other side: whatever share of slots the random path
  fills sets how close to random the loop scores.

What it adds here:
- **The random arm is a test, not a formality**, when the search space is
  enumerable (a sweep grid, a fixed recipe menu). A loop that reports gains
  only over its seed cannot see a selector that is worse than uniform.
- **Keep-best protects the incumbent, not the budget.** In the one trajectory
  shown, the 8B praised LightGBM every round while picking worse
  configurations, 0.930 → 0.651. The incumbent held. The cost is the
  configurations a uniform draw would have reached in those rounds.
- **Breadth as a hedge, modeled only.** Under a modeled adversarial critic
  (privileged argmin picks), parallel k-wide search fell below floor on 1 of
  12 datasets against 9 of 12 for sequential, UCB1 tree and multi-agent. k
  and evaluation matching are not stated.

What it does not show: that a frontier proposer on an open-ended ML-research
space can go below random. The only frontier-class critic tied the floor, on
menus where the oracle beats random by just 0.0013–0.0077.

Limits:
- Critique and pick are one call, so critique content and selection are not
  separated. The "random feedback" arm is a second random search, not a
  shuffled-critique placebo.
- The headroom is under 0.01 AUC and random search needs only 1–3 good rounds
  of 8. The bounded upside and the large downside ratio follow from that.
- 8 seeds per cell. The ladder's six datasets were chosen partly on the 8B's
  result. No artifacts released yet.

## Open questions

- Mutation operators for ML-engineering proposals are underspecified
  in both source papers. The right set probably depends on task —
  feature-heavy tasks need feature-mutation operators; architecture-
  heavy tasks need layer-swap operators.
- Whether MCTS over experiment trees meaningfully outperforms flat
  evolutionary sampling at realistic compute budgets is an open
  empirical question — candidate for a downstream experiment.


## One ReAct lineage tied GEPA's Pareto pool on held-out prompt benchmarks at 2.5–7.8× fewer configured rollouts and won 3 of 4 budget-matched agent tasks; the pool won where an early edit had to be undone (2026-12-01)

The 11-03 and 11-24 sections found one-incumbent loops competitive with
population harnesses, at one run per cell, scored on the selection
signal. [[literature/papers/dumitrescu2026simplicity]] (ReAPO) brings the
comparison to prompt optimization, with held-out test splits and five
test evaluations per cell. ReAPO keeps one prompt lineage. A ReAct agent
reads traces, edits and keeps or reverts for R = 5 rounds, and code
returns the best round on train. GEPA keeps a Pareto pool selected on
validation.
- **Ties, then wins with a stronger proposer.** With GPT-4.1 Mini as
  optimizer, all six public-benchmark intervals overlap with GEPA's.
  With GPT-5, ReAPO wins HoVer (59.1 vs 54.6), AIME (54.0 vs 44.7) and
  PUPA (93.1 vs 91.1) and ties three. Over all 29 head-to-heads in
  Tables 1–5: 11 ReAPO wins, 2 GEPA wins, 16 overlaps (our arithmetic).
- **The saving is a budget ratio.** GEPA's published budget (train plus
  validation) against ReAPO's 6×train: 23,619 vs 4,512 rollouts,
  $64.5 vs $17.4, 20.5 h vs 5.3 h. No run lowers GEPA's budget. On five
  enterprise tool agents the budgets are about matched (5× vs 6×train).
  There ReAPO won Meeting Management (+15.9), Product Questions (+19.3)
  and SQL (+4.1), and lost Claim History (−10.1). Neither method could
  improve the fifth task.
- **Where the pool paid (App. I).** Claim History: a round-1 "return
  JSON" edit kept episodes from ending through the required submit tool.
  Every later round inherited it, and GEPA's pool routed around it. A
  harness change that forces the final tool call took the same ReAPO
  prompt from 80.2 to 94.4, past GEPA's 89.6. PUPA: rounds solved
  partly disjoint examples, and one lineage could not keep both. These
  are the two failure modes a population exists for: lock-in after an
  early error, and losing complementary candidates.

For this concept: a population is not the default. A strong proposer that
reads traces and keeps one incumbent matched it here at about a quarter
of the cost. The population earned its cost when an early accepted edit
was wrong in a way the proposer could not see. Here that was an
interface contract missing from its feedback. Our inference: the cheaper
fix is to put that contract in the harness or the feedback, not to keep
a pool.

Limits:
- One optimizer run per cell for both methods. The intervals cover
  evaluation noise only (5 test evaluations of one prompt). The GPT-4.1
  Mini GEPA cell is the prompt GEPA's authors released.
- Information channels differ by design: GEPA has hand-written
  feedback functions, ReAPO has traces and gold solutions.
- Prompt optimization of fixed pipelines, not research loops. Industry
  authors, partly on their own tasks. Code and prompts are released.


## Showing prior proposals raised diversity and lowered mean held-out quality in all eight paired models, and the composite rose in only four: avoiding repeats is not allocation (2026-12-01)

This concept's move is "grow many in parallel and let fitness winnow". It
leaves open whether proposers should see each other's earlier attempts.
[[literature/papers/deng2026autoalphabench]] compares two conditions on
nine models: Directed (independent picks under per-direction quotas) and
Sequential (tasks in order, earlier proposals visible). Each task is
one factor hypothesis, ≤ 5 development backtests and one sealed held-out
score.
- **History visible: near-zero repetition, lower quality.** Distinct idea
  names went to 98–100 per 100. The diversity statistic D rose for all 8
  paired models (Opus 21.88 → 58.90). Mean held-out Q fell for all 8
  (Opus 29.95 → 21.70; Astra 32.27 → 16.25). S = Q·√(D/100) rose for only
  4.
- **Repeating can be the productive move.** The best free selector,
  Step 5 Preview, "repeated [a] realized-skewness family with high average
  Q" (Undirected Q 34.37, 6 zeros). The paper ends on this: "the most
  useful next question is not whether agents repeat ideas, but whether
  they allocate research opportunities to hypotheses with high expected
  incremental value."
- **Opus 5.5 did best here.** Sequential is where Opus ranks #1 on S
  (16.66). Its Q (21.70) is the highest of the eight, though below its own
  Directed Q.

For this concept: history shown to a proposer acts as a novelty pressure,
not a value signal. It pushes sibling proposals apart whether or not the
earlier family was paying. A population that is to "let fitness winnow"
needs the fitness of earlier siblings in view, not only their names. This
paper never shows whether the Sequential history carried scores. It says
"previous idea information". That fits [[literature/papers/he2026beneath]]:
lexical or name-level diversity is not mechanism diversity. Here the
diversity rose and the value fell.

Limits:
- Sequential also changes task order and organization. The paper calls the
  result "an association rather than an isolated effect of historical
  information".
- What the history contained is not specified. No history-consultation
  statistics are reported, although the introduction promises them.
- One batch per cell. D is an evaluator output the authors could not
  recompute. Finance, one undated test window.

## In one-incumbent loops that accept on one evaluation, 44–96% of accepted steps sat inside 2σ of re-evaluation noise, late revisions broke at least as many questions as they repaired in 16 of 18 settings, and selecting on a two-evaluation mean did not help (2026-12-07)

The 11-23 section ([[literature/papers/zeng2026resolution]]) found
one-rollout selection at chance on a frozen skill pool, and 16 rollouts
per candidate as the one fix tested. [[literature/papers/fang2026where]]
looks inside the keep-if-better loops of EvolveMem
([[literature/papers/liu2026evolvemem]]), MemPro, AutoResearchClaw and
GEPA. Each revision is split into repairs F (wrong → right), regressions
B (right → wrong) and the flips an unchanged version makes.
- **Most accepted steps are unresolvable.** Of the accepted steps, 50–96%
  per loop on LoCoMo and 44–83% on LongMemEval change the score by less
  than 2σ of re-evaluating an unchanged version. The authors: such gains
  "need not be spurious", but one evaluation cannot tell them from noise.
- **The gain is one early step.** Every score-raising aligned edit in
  EvolveMem and ARC closed/r0 came before semantic retrieval was enabled.
  On a fixed 12-recipe menu, a proposer that took the next item for the
  bottleneck stage reached +12.3 pts, against +7.9 (LLM) and +8.3
  (random orders). +10.5 of its +12.3 came in round 1.
- **Then regressions win.** Repair volume fell from the early to the late
  half in 18 of 18 method × dataset settings. Late revisions broke at
  least as many questions as they repaired in 16 of 18. After subtracting
  no-edit flips, ARC closed/r0's late net is [−1.26, −0.54] pp.
- **More draws averaged did not help, but pairing may have.** In 5-run
  matched controls:
  - unmodified MemPro gained +3.24 ± 1.40 pp held-out;
  - evaluating twice and selecting by the mean gained +2.59 ± 2.12;
  - paired acceptance gained +4.76 ± 0.84 (Welch p = 0.08). It counts
    stable repairs and regressions per question, excludes fragile
    questions, and adds repair rounds.
  This differs from 11-23, where more rollouts per candidate was the
  helpful change. Two draws averaged is far from 16. What carried the
  (non-significant) edge here was per-question pairing, at about 2.8×
  the agent tokens.

For this box (our inference): `/iterate` with `band=none` accepts any
strictly positive single-run delta, which is the rule these loops use.
Where an experiment writes per-example predictions, logging |F| and |B|
against the seed experiment beside Δ costs no extra run. A late-chain
"improvement" with B ≥ F is the pattern this paper found at the plateau.

Limits: memory-QA pipelines, binary outcomes (nonzero F1 or a judge), a
154-question selection set for the arms, and 1–5 runs per arm.

## A same-start swap at scale: over 15 model × benchmark runs, an evolved editor beat the initial one on shared targets by a median +0.012 (−0.047 to +0.057, 3 × 3 edits per editor), and one prompt sentence shrank Hyperagents' fixed-editor gap (2026-12-07)

The 10-26 chen2026auditing section's rule: "the improver improved"
needs a same-start swap at matched budget (4 of 26 RSI papers ran one).
[[literature/papers/surina2026waiting]] makes it the main experiment
(*editor advantage*). After 10–20 generations of harness self-editing on
five models × three benchmarks, the evolved editor A_k and the initial A0
each make 3 edits of the same 3 archive targets, same history, 6 h cap.
- **Task reward rose in every run; editing ability barely did.**
  Best-so-far validation reward climbed in all 15 cells. ē(A_k − A0)
  was positive in 12: median +0.012, range −0.047 to +0.057, no test
  (Fig. 4). A sign test over cells gives p ≈ 0.035 (our arithmetic), so
  read "not consistently better", not "no effect".
- **What evolved was cheaper editing.** Tokens per edit fell in 13 of
  15 cells (Kimi-K3.1-Pro Polyglot ~53k → ~7k).
- **The evolving-vs-frozen gap moved with the prompt.** The paper reruns
  Hyperagents' fixed-editor ablation (5 seeds, median best joint score).
  Original prompt: ~0.71 vs ~0.13. Plus one sentence naming the eval-log
  path: ~0.78 vs ~0.64. Plus the objective: ~0.73 vs ~0.76 (see
  [[concepts/intent-level-briefing]]).

After the 10-20 he2026does section (DGM's gap was viability), this is the
second published evolving-vs-frozen gap that shrinks or closes on inspection,
here through prompt information alone. chen2026auditing's Prop. 3 said
such a gap cannot show a better improver; these two show what it measured.

For this box (our inference): an /iterate- or /elevate-style loop that
edits its own skills should not expect to get better at proposing. Expect
it to get cheaper per proposal. Credit improver gains only from a
same-target swap against the current, well-briefed starting version, and
put the effort into the starting brief first.

Limits: one run and one A_k per cell, chosen by descendant reward (which
mixes headroom back in); rewards are on the selection set (see
[[concepts/hce-evaluation]]); wall-clock, not token, budgets; harness
edits only.

## At equal net tokens no archive system clearly beat a one-parent greedy loop in 18 pairings, and that loop clearly beat fresh sampling for two of three model families (2026-12-07)

The 10-26 section ([[literature/papers/oved2026llm]]) found evolution
barely beat fresh sampling at equal tokens on four of five tasks.
[[literature/papers/tran2026economics]] (Meta) separates building on an
earlier program from the archive machinery on top of it. It runs
OpenEvolve, ShinkaEvolve and CodeEvolve from their released code against
Independent Sampling, Random-Parent, Greedy (build on the best) and
Parallel Greedy (four greedy chains). The grid is 6 headroom tasks ×
9 models in three families × 5 seeds, 300 attempts per run.
- **The machinery bought nothing clear.** At equal net tokens, in 18
  pairings (two greedy methods × three systems × three families), a
  greedy method is clearly ahead in 10 and level in 8. Per attempt,
  ShinkaEvolve is +0.022 ± 0.019 of the task range above Greedy, but it
  needs 2.37× the net tokens to reach Parallel Greedy's final score.
  OpenEvolve never reaches either greedy method's final score.
- **Search did pay over sampling, which disagrees with the 10-26
  section.** Greedy beats Independent Sampling clearly for Claude
  (net win +0.43 ± 0.17 per net token) and Codex (+0.47 ± 0.20). Qwen is
  level (+0.18 ± 0.47).
- **Half the usual benchmarks cannot rank methods.** A headroom rule
  fixed in advance classes 10 of 20 tasks as saturated, circle packing
  among them. On those, a Friedman test separates models but no methods.

The papers are independent (different authors, systems and tasks; this
one cites the Oved group's companion 2609.19799, not 2610.23977). They
make a two-source finding that the population machinery does not pay at
equal tokens. They conflict on "evolution ≈ sampling". The result
extends the one-incumbent run above (11-03, 11-24, 12-01) to three
families, five seeds and token matching.

For this box (our inference): `/iterate`'s one-incumbent shape is this
paper's best method. A population needs a matched-token arm before it
earns a place, on a task first screened for headroom.

Limits:
- Selection scores, no exploit audit. Expensive arms are read at the
  cheapest run's total (ShinkaEvolve at a median 107–111 of 300).
- Claude ran with thinking off at low effort. Shallow attempts (about
  15k net tokens, our arithmetic), CPU-scale tasks, no artifacts.

## A second HyperAgents audit: fixing the seed's broken output format cut the evolved-vs-initial gap from 55.8 to 5.6 points, and from a working seed both meta agents ended below where they started (2026-12-15)

The 12-07 section ([[literature/papers/surina2026waiting]]) found that one
prompt sentence shrank HyperAgents' fixed-editor gap.
[[literature/papers/li2026better]] audits the same system independently, on
olympiad proof grading. It gives the evolved and the initial meta agent
the same starting task agent: 50 generations, 5 runs per cell.
- **Most of the gap was the broken start.** The original seed scores 0.0%
  because its output cannot be parsed. From it the evolved meta agent gains
  55.8 points and the initial one 0.0. From the same seed with the format
  fixed (62.7%), the difference is **+5.6, CI [+2.4, +8.8]**, one-sided
  p = 0.016.
- **Neither improved a working agent.** Held-out change was −3.9 for the
  evolved meta agent and −9.5 for the initial one, with 0 of 5 runs above
  the seed for either. The evolved one's *validation* gain was +15.0, about
  half of which the paper attributes to selection noise.
- **What evolution added is better gains, not fewer breakages.** Patches
  were re-run on 157 unseen items. Newly solved items were 16.3% against
  10.5%. Newly broken ones were 17.8% against 20.1% (p = 0.10). A rerun of
  the unchanged agent breaks 13.0%.

**Where the two audits agree:** the published gap is mostly a baseline that
could not get started, as [[literature/papers/he2026does]] found for DGM.
What remains on shared starts is small. Editors can harm a target that
already works.

**What stays open:** whether anything real remains. This audit says +5.6.
Surina's fullest prompt leaves none (~0.73 evolved, ~0.76 fixed). One
repaired the target, the other the editor's prompt, and neither did both.
The tasks differ too.

Rule (our inference): before crediting an evolved improver, check that the
starting target runs and the starting improver knows where its evidence is.
Report the swap with both repaired. Include the plain "change against the
seed", since a better improver can still make things worse.

Limits: one task and one model pair; 5 runs per cell; one-sided tests. The
paper's own tests on HyperAgents' public logs were inconclusive. Scripts
released, no logs.

## Agents that wrote and revised a research harness rose from 0.54 to 2.08 of 4 on held-out papers, and 86% of it came in the first revision, when missing output files got fixed; two builders run to nine rounds gained nothing clear after the second (2026-12-15)

Two audits above ([[literature/papers/surina2026waiting]],
[[literature/papers/li2026better]]) found that a baseline that could not get
started made most of a self-improvement gap.
[[literature/papers/li2026herbench]] shows the same thing inside a single
lineage, on research tasks. Seven builder agents write a harness for a fixed
executor model without seeing a task or calling the executor. They then
revise it for four rounds.

| Held-out mean, 7 builders | H0 | H1 | H2 | H3 | H4 | Chosen |
|---|---|---|---|---|---|---|
| Score of 4 | 0.54 | 1.87 | 1.94 | 1.94 | 2.01 | 2.08 |

- **The first versions mostly left nothing to grade.** Six of seven scored
  zero on 62–100% of held-out tasks, mostly for missing files. Typical
  causes were tool names listed without arguments, or a budget field the
  executor misread.
- **Sizing the repair (our arithmetic).** The first revision brings 1.33 of
  1.54 points. Cells that scored 0.00 at the start supply 70% of the rise.
  Adding one builder's late repair to the first revision gives 92%, and
  leaves 0.12 points per builder.
- **After repair the curve is flat.** The one builder with a mostly working
  start gained +0.48 in round one and +0.02 after. To H9, two builders moved
  by +0.03 and −0.03 from H2 to their best later version, while one's
  development score rose from 2.77 to 2.96.

**What differs from the two audits.** They compared an evolved improver with
a fixed one, so the broken start spoiled the comparison. Here the same
builder breaks and fixes its own work, and the authors name the cause. The
gain is real, but it measures first contact with a real run more than search
over designs. It fits [[literature/papers/wang2026rethinking]], where
evolving an already working harness gained 0.0 on held-out tasks.

Rule (our inference): report a loop's gain from the **first version that
delivers output on most tasks**, and the repair before it as a separate
number. Give the builder one real end-to-end call before counting round one.
A plateau after two rounds is the expected shape, so a longer chain needs a
reason.

Limits: one run per builder, one judgment per task, no intervals. The first
revision may include design changes. No human-written harness, no resampled
H0 and no equal-budget arm. The judge is unvalidated. Credibility 3.

## Once each attempt is a coding agent, four search policies were level on MLE-bench, and one self-directed session beat all four on medals; with the weakest model, tree search won (2026-12-17)

The 12-07 section ([[literature/papers/tran2026economics]]) found archive
machinery bought nothing over a greedy loop at equal tokens.
[[literature/papers/brilliantov2026how]] tests the same question on ML
engineering, at equal wall-clock: 29 MLE-bench tasks, 24 hours, GLM 5.2.

- **The policy made no detectable difference.** Best-of-N, Greedy, UCB1 and
  Chain over six-hour agent attempts: the largest gap is 2.7 percentile points
  [−1.4, +6.6].
- **Dropping the outer loop did better.** One 24-hour session that decides for
  itself when to explore beat all four on medals (+6.6 to +11.9 points), and
  Best-of-N and Chain on percentile.
- **Independent attempts lose more at selection.** Best-of-N's chosen
  submission sits 6.8 percentile points below its best one, against 1.9 for
  the single session. The authors' untested reading is that separate attempts
  each design their own validation split, so their scores cannot be ranked
  against each other.
- **It depends on the model.** With Gemma 4 31B, Best-of-N beat the single
  session by 4.0 percentile points, and MLEvolve's tree search beat it by
  10.5. Gemma also has the smaller context window, so this may be a limit of
  long sessions.

**Against tran2026economics:** there, building on the best clearly beat
independent sampling for Claude and Codex. Here Greedy and Best-of-N are
level (−2.0 [−5.9, +1.9] for Best-of-N). The attempts differ in size: about
15k net tokens there, up to six hours of agent work here.

Rule (our inference): with a strong model, spend on one long session before
building a search layer. If attempts must be separate, fix one validation
split for all of them first.

Limits: one model for the policy ablation, 3–4 seeds, the authors' own
harness, wall-clock and not token matching. Credibility 3.

## Screening ideas before running them: a same-model reviewer picked the better sibling 67.5% of the time, but ranking five full plans more than doubled the cost per gain (2026-12-21)

**Choosing what to run.** [[literature/papers/pandit2026premortem]] asks
judges to predict 448 changes that agents had already measured. 28% were
gains.

- **There is some signal.** Between ideas proposed together from one starting
  code, 11 of 12 judges reading the plans beat chance (0.594–0.736). The
  agent's own reviewer, reading only the ideas, scored 0.675. The proposer's
  stated confidence was at chance.
- **It has to be cheap.** Agent minutes per gain were 117 picking at random,
  112 ranking ideas, 265 ranking plans and 275 ranking diffs.
- **Judges prefer later changes**, even when an earlier one was better. Those
  pairs were built so that the later change is always the regression, so the
  rate in a live loop is unknown.

This qualifies "a random or diversity-based cut is no worse on this evidence":
rank at the idea stage or not at all. No judge was tested inside a loop.

**Writing down the expected effect.** In
[[literature/papers/guo2026guiding]] the agent predicts what an edit will
change besides the score, then checks. Against a control with the same design
sweep and extra calls the lead was 0.0065 bits per byte [0.0007, 0.0123] on
Autoresearch, three runs, on the validation score being searched. The
abstract's larger gap is against a baseline without that sweep. On MLE-bench
Lite with Opus 5, gold medals rose from about 37 to 43 of 66 and all medals
from 51 to 52 (our count).

**How many lines to grow.**
- [[literature/papers/tang2026polyphonic]]: exchange between tracks gained
  10.7% when each had its own direction and 1.4% when not. Over one good agent
  the median gain was about 5%. Details in
  [[concepts/evolutionary-search-grain]].
- [[literature/papers/zhao2026scienceflow]] keeps an archive of states to
  return to, but went on from the live one in 469 of 561 decisions. The
  archive works as insurance, not as a population. Its 70.22% on MLE-bench
  used up to two GPUs. Its own one-GPU estimate is 63.56%, below MLEvolve's
  65.30%, and [[literature/papers/brilliantov2026how]] had it last of four
  harnesses on GLM 5.2.

Credibility 3, 2, 3 and 3. All unreviewed.

## An LLM choosing operation and parent together, and rules for the pool evolved between rounds, each gave a faster rise more than a higher ceiling (2026-12-22)

- **Choosing the parent.** Letting the model pick operation and source together
  beat a numeric router 72.73% to 69.70% medals under the same action limits
  and doubled the share of attempts that beat the current best
  ([[literature/papers/fu2026evidencedriven]]). Three runs each, open models, no significance
  tests.
- **Evolving the pool's rules.** Updating allocation, reward, disclosure and
  credit rules between rounds beat the same multi-agent pool by 1.73 AUC points
  at 72 executions on KuaiRec, but the gap was about 0.3 points by round 24.
  Equal-quota allocation was the costliest ablation ([[literature/papers/wu2026rules]]).

## Who runs the loop mattered more than the loop: a greedy search run by an Opus session won all five tasks against the same search in fixed code, and one with Sonnet (2026-12-28)

[[literature/papers/jia2026when]] compares eleven harnesses on five tasks (maths
constructions, GPU kernels, nanoGPT) at $60 a run.

- **Opus 4.6.** The greedy session beat four archive systems (OpenEvolve,
  ShinkaEvolve, AdaEvolve, GEPA) on mean score in 18 of 20 comparisons (our
  count).
- **Sonnet 4.5.** The same session won 6 of 20, and fell from first of eleven to
  tenth in our ranking by mean.

This agrees with the 12-07 and 12-17 sections above for a strong model only.
Greedy is the baseline to beat when the model runs the loop well. Limits: two
older Claude models, at most three runs per cell, and only one replicated
session-against-code comparison separates completely.

**More candidates per step hurt a naive accept rule.** Raising K from 2 to 16
took greedy's held-out gain from +4.0 to −1.7 points, and rules that score each
winner on the other half from about +4 to +8 (our average of four settings;
[[literature/papers/darzi2026winners]], credibility 2).

## Judging ideas before they run: 70.3% on pairs and 36% for the best of ten; "pick the bolder" beats the judges only where the two differ clearly in boldness (2026-12-28)

[[literature/papers/yang2026do]] asks sixteen models which of two finished attempts
at an ML task scored higher, from descriptions without results.

- **A modest, real signal.** The best judge gets 70.3% on agent attempts, and names
  the best of ten 36.0% [25.5, 47.0] of the time against 10% by chance. This is in
  line with 0.736 on sibling pairs in [[literature/papers/pandit2026premortem]].
- **The bold rule is a subset result.** It covers 1,127 of 1,842 pairs in one of
  four corpora, those that two raters placed at least half a point apart. Over all
  of them it scores 67.1%, behind four judges.
- **Interim evidence helps most and misleads most.** It added 12.4 points for one
  judge. Where it pointed the wrong way, 14 of 15 judges fell to 23–45%.
- **Whether it pays is a separate question.** Candidates here already exist, so
  choosing looks free. Where writing full plans was charged for, ranking five more
  than doubled the cost per gain (12-21 section).

Whether the bold rule was fixed before the results were seen isn't stated.
Credibility 3.

## In a noisy experimental loop, 19 of 84 harness edits were kept, and screening by replay cost no new runs (2026-12-28)

[[literature/papers/wen2026recursive]] evolves a harness for experimental campaigns.
Replay scored 43 of 45 modelling edits without a new run. Of 30 edits that reached
confirmation runs, 11 were rejected. Edits to planning raised the stage they aimed
at in 13 of 15 cases and edits to modelling in 25 of 45.

**Rich feedback can narrow a search.** See the 12-28 section of
[[concepts/programmable-evaluator-oracle]] on diagnostics
([[literature/papers/zhang2026feedback]]). Credibility 4 and 3.

## Whether a second evaluation helps a whole search is still open: it did in one small study and not in two larger ones (2026-12-28)

[[literature/papers/ning2026lucky]] finds that evaluating each change again raised test
accuracy, by 4.2 and 3.3 points, with three searches per arm on one model.
[[literature/papers/fang2026where]] (five runs) and [[literature/papers/hu2026winners]]
(32 pairs) found no gain over a whole search. The larger studies count for more. All
three agree that a second evaluation makes the *reported* number honest. Credibility 3.
