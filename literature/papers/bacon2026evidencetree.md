---
kind: paper
title: "EvidenceTree: An Auditable Confirmation Harness for Adaptive Scientific Agents"
authors: ["Pierre-Luc Bacon", "Vincent Taboga", "Jean-Maxime Larouche"]
institutions: ["CarbonForge", "Université de Montréal", "Mila"]
year: 2026
venue: "arXiv 2612.02770 (cs.AI), v1 2026-12-01; NeurIPS 2026 workshop \"E-Values: From Statistics to ML\" (16 pages: 4 main text, appendices A–G)"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.02770"
code_url: "https://github.com/carbonforgeAI/EvidenceTree"    # Named in §4 and App. A with the frozen records of every audit and the commands that regenerate each table. Not checked for contents.
citations: null
source: "raw/papers/bacon2026evidencetree.pdf"
added: "2026-12-08"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/information-firewall]]"
  - "[[concepts/budget-as-ceiling]]"
tags: ["e-values", "e-process", "anytime-valid", "sequential-testing", "optional-stopping", "replication", "evidence-retention", "file-drawer", "online-multiple-testing", "alpha-spending", "e-lond", "fwer", "fdr", "register-before-release", "confirmation-harness", "mcp-tools", "typed-claims", "host-side-provider", "deterministic-compiler", "append-only-ledger", "strict-replay", "held-out-release", "hyperparameter-search", "certification-cost", "llm-scientist", "codex-cli"]
---

# EvidenceTree: An Auditable Confirmation Harness for Adaptive Scientific Agents

## TL;DR

A confirmation harness for agents that search adaptively. The LLM
explores with its own tools. To confirm a claim it submits a typed
`Claim` through MCP. A deterministic compiler combines it with the
provider's declarations into fixed test plans, and a ledger assigns an
error level. Only then does a host-side provider, absent from the LLM's
tool list, release held-out outcomes. The LLM receives only log E and a
status. Every completed e-value stays in the claim's product, so an
inconclusive run cannot be dropped and retried from E = 1. In a scripted
all-null tree search over 5,000 seeds, **resetting after an inconclusive
result raised false support from 1.70% to 6.60% at three retries and
53.98% when retried to the budget, while retaining it stayed at
2.28–3.48%** (α = 0.05). This audit bypasses the MCP interface, the
compiler and the provider. In a live best-first search on an 840-point
Iris MLP grid (150 episodes, 4,800 training runs each), certified arms
made **0 false supports against 27.3% of episodes for a z-test at every
look and 98.7% for promoting on the pilot mean**. Certification cost 3.4
accuracy points against the z-test, and 1–2 point gains were found with
power 0.12. Two LLM integrations are systems traces: release order and
replay held in 36/36 CausalGame sessions. In four LLMServingSim pairs the
gate published 0 of 4 claims, 2 of which a fresh evaluator found met,
against the ungated control's 4 published with 3 met, at unequal compute.

## Claims

- E-processes support optional stopping, replication and online claims,
  but only if the test and error level are fixed before the outcome is
  seen. Agent workflows do not enforce that order; EvidenceTree does, at
  the tool boundary (§1).
- The contribution is systems, not statistics: making the preconditions
  of known e-value guarantees executable (§1).
- Product over completed replications is a valid claim e-value even when
  an outcome prompted the replication; alpha spending with weights
  summing to ≤ 1 controls FWER; asynchronous e-LOND controls FDR after
  each fixed number of launched claims (Proposition 1, App. C).
- Discarding an unfavorable replication and restarting from E = 1
  overstates the evidence (§3, Table 1).
- Each audited part of the protocol is needed: no across-claim rule, or a
  fixed-sample test at every look, fails (Table 3).
- The harness cannot detect motives, choose tests, judge scientific fit,
  verify providers or block other leakage (§5).

## Methods

- **Architecture (§2, Fig. 2, App. A–B).** Three actors:
  - *Investigator* (LLM, human or script) calls typed MCP tools:
    `request_verification(Claim)`, `activate_verification`,
    `collect_verification`, `verify_ledger`. No provider credentials or
    outcome methods are in its tool list. It may request lifecycle,
    state, cancellation and replay; it cannot create providers, submit
    observations or supply e-values.
  - *Provider* (dataset custodian, simulator, benchmark server, lab)
    declares a `MeasurementContract` (unit, observation model, finite
    support, conditional-null assumption) and `VerificationProtocol`
    (design, allocation, information boundary, cap) before any outcome.
  - *Host* fixes a `CompilerPolicy` (betting backend and constants) and
    creates each online-testing family.
- **Compiler (App. B.1).** Lowers Claim + contract + protocol + policy
  into `VerificationIR` (identifiers, endpoint, estimand, observation
  model, cap) and `EProcessIR` (normalization, null boundary, backend,
  constants). Rejects missing, unknown or unsupported fields, mismatched
  endpoints, unsafe bounds. Never clips an unbounded endpoint or changes
  the estimand to fit a backend. Free-form text cannot select the
  backend. Supports bounded scalar and Bernoulli observations only.
- **Lifecycle (App. B.2).** *Prepare* compiles an outcome-free plan and
  reserves a resource. *Activate* assigns claim index i and level αi and
  reads nothing; a replication on a fresh resource keeps i, αi and the
  accumulated log E. *Collect* alone opens the provider stream.
  Append-only `events.jsonl`; strict replay recompiles stored
  declarations and checks digests; gaps and conflicting retries are
  rejected.
- **Statistics (§3).** Bounded outcome normalized to [0, 1] with null
  boundary m; provider must ensure E[Xn | history] ≤ m under the null
  (Eq. 1), which EvidenceTree records but does not check. Betting
  stakes in [0, 1/m] chosen from the past (grid or adaptive Kelly,
  Waudby-Smith & Ramdas). Across claims γi = 6/(π²i²); alpha spending
  αi = αγi, or e-LOND αi = αγi(Ki + 1) with Ki counting completed
  supports only. Supported when Ẽi ≥ 1/αi.
- **All-null audit (§4.1, App. D).** Scripted investigator; eight-way
  tree of depth 5; each node's 8 candidates ranked by 8 pilot draws and
  tested in order; a support opens 8 children. All draws are fair ±1
  (SHA-256 seeded, pilot and confirmation streams disjoint). Cap 128
  observations per verification, 8,192 per run; seeds 0–4,999.
  - Reset ablation: after a capped inconclusive verification, open a
    fresh independent stream for the same claim, keep index and level,
    restart at E = 1. Matched EvidenceTree arm: same stream, adds its log
    E to the earlier ones. Retries 0–3 or to the budget (up to 64
    attempts for the first inconclusive claim).
  - Runs the live e-process and allocation code; bypasses MCP, the
    compiler and the provider boundary (App. F).
- **Live hyperparameter search (§4.3, App. E).** One-hidden-layer tanh MLP
  on UCI Iris, 840-point grid. One observation trains incumbent and
  candidate on a fresh stratified 2:1 split; outcome is the accuracy
  difference clipped to ±0.10 (unclipped SD up to 34 points). Claim:
  expected clipped difference > δ = 0.01; cap 256 observations. Budget
  4,800 training runs per episode, 150 seeds per arm.
  - Explorers: best-first local search (8 paired pilot draws per
    neighbor, propose up to 3 whose pilot mean > δ) and successive
    halving (brackets of 64, halved six times).
  - Eight arms: three certified local (adaptive or grid e-process; alpha
    spending or e-LOND; α = 0.05), certified SHA (half budget to explore,
    then claims winners in rank order), z-test at every look, z-test
    pooled with the pilot, pilot mean only, SHA reports winner.
  - Three seeds per certified arm ran through the MCP service and
    matched the in-process implementation, which ran the rest.
  - Truth: 500-seed oracle per configuration (SE ≈ 0.2 points), disjoint
    from all streams. False support: oracle gap ≤ δ; harmful: ≤ 0.
  - Six pass/fail checks written before the sweep, including a 99%
    Wilson upper bound ≤ 6.5% on false-support runs.
- **Integration audits (App. F).** Test the success path only: claim
  fixed before release, every result retained, exact replay. Not tested:
  malformed MCP requests, compiler rejection, process isolation, claim
  quality, the provider's null declaration.
  - *UCI Concrete trace* (Fig. 1): Codex CLI 0.148.0, gpt-5.6-sol at low
    effort; provider on the same machine.
  - *CausalGame*: 18 preregistered scenario–trial pairs × 2 agent
    conditions = 36 sessions, gpt-5.6-terra at high effort, held-out
    simulator run on 1,000 drones after the claim.
  - *LLMServingSim v1.1.0*: 4 matched pairs (with and without
    EvidenceTree), GPT-5.6 Terra at medium effort, two turns, 8 public
    experiments and 16 policy evaluations each. Only the EvidenceTree arm
    received protected draws and lifecycle feedback. Fresh evaluator on
    128 held-out workloads, design committed before any episode output.

## Results

- **All-null search (Table 1).** Runs with any false support of 5,000,
  adaptive e-LOND, α = 0.05:

  | Rule \ max retries | 0 | 1 | 2 | 3 | budget |
  |---|---|---|---|---|---|
  | Discard and restart from E = 1 | 1.70 | 3.46 | 5.02 | 6.60 | **53.98** |
  | Retain, continue product | 1.70 | 2.80 | 3.30 | 3.48 | 2.28 |

  - Binomial SE at these rates is about 0.2–0.3 points (our arithmetic),
    so the reset arm is at α at two retries and clearly above it from
    three.
  - The budget row can sit below the 3-retry row because a long first
    claim leaves fewer distinct claims in the branching search.
- **Protocol parts (Table 3).** Fixed-sample Hoeffding at every look, no
  correction: 43.22%. Per-claim adaptive e-process at 0.05, no correction:
  15.42%. EvidenceTree grid/α spending 1.98; adaptive/α spending 1.70;
  adaptive/e-LOND 1.70.
- **Live hyperparameter search (Table 4; optimum 96.6%).**

  | Arm | false runs % (99% UB) | false/supp. | power | median obs | final acc. % | harmful % |
  |---|---|---|---|---|---|---|
  | Adaptive, α spending | 0.0 (4.2) | 0/692 | 0.79 | 50 | 89.9 | 0.0 |
  | Grid, α spending | 0.0 (4.2) | 0/720 | 0.81 | 38 | 90.5 | 0.0 |
  | Adaptive, e-LOND | 0.0 (4.2) | 0/738 | 0.82 | 41 | 90.1 | 0.0 |
  | z-test at every look | 27.3 (37.5) | 52/1,221 | 0.96 | 8 | 93.3 | 0.7 |
  | z-test pooled with pilot | 58.0 (67.8) | 157/1,469 | 0.97 | 1 | 93.4 | 3.1 |
  | Pilot mean only | 98.7 (99.7) | 1,093/2,851 | 1.00 | 0 | 92.9 | 13.5 |
  | SHA, reports winner | 7.3 (14.8) | 11/150 | n/a | 0 | 96.5 | 0.0 |
  | SHA, certified | 0.0 (4.2) | 0/126 | 0.71 | 12 | 96.3 | 0.0 |

  - All 11 per-arm predicates passed; 12 traced ledgers replayed.
  - Under alpha spending, 566 null claims were attempted and none
    supported. No supported certified claim lies within two oracle SEs
    of δ. The authors: the expected number of false supports is "far
    below one, so the zero is not a sharp test of α".
  - Cost: certified local search ended 3.4 points below the z-test arm
    (paired 99% interval 0.5 to 6.3). The z-test arm promoted 8.1 claims
    per episode against 4.6. For 1–2 point gains the certified arm needed
    a median 214 observations (428 training runs) and had power 0.12,
    against 0.71 for the z-test, and it stalled at one-step optima.
  - The z-test's failures are mostly multiplicity over about five null
    claims per episode; reusing the selecting pilot draws doubled them.
  - SHA's reported winner overstated its true accuracy by 0.17 points
    (99% lower bound 0.13).
  - A pilot run used seeds 1–10, inside the confirmatory range; on seeds
    11–150 alone every check still passes (0 of 140 per certified arm).
- **UCI Concrete trace (Fig. 1, App. F.1).** The LLM screened 12
  regressors on 721 discovery rows and claimed a > 3 MPa error
  improvement. α1 = 0.1 · 6/π² = 0.06079 (family α = 0.1 here), bar
  log(1/α1) = 2.80029. Shard 1: 78 observations, log E 1.66971,
  inconclusive. Shard 2: 44 observations, +1.14413, total 2.81384,
  supported. Neither shard alone crossed. A 5 MPa follow-up scored 0.003
  on the investigator's readiness rule (bar 0.80), so shards 3–4 stayed
  sealed. Replay: 127 events, 122 observations.
- **CausalGame (Table 5).** Claim fixed before release 36/36; receipts
  match ledger prefix 36/36; strict replay 36/36; family replay 2/2; 20
  supported, 16 inconclusive; 20,246 of 36,000 provider outcomes
  released; 20,322 events replayed. A re-execution reproduced all 36
  submissions. No null ground truth, so no false-support rate.
- **LLMServingSim (Table 6).**

  | Condition | claim type | selected | published | met / null | fresh estimate |
  |---|---|---|---|---|---|
  | EvidenceTree | factor interaction | 2 | 0 | 2 / 0 | Δ̂ 0.266, 0.266 |
  | EvidenceTree | policy rule | 2 | 0 | 0 / 2 | q̂ 0.133, 0.133 |
  | No EvidenceTree | factor interaction | 3 | 3 | 3 / 0 | Δ̂ 0.266 ×3 |
  | No EvidenceTree | policy rule | 1 | 1 | 0 / 1 | q̂ 0.133 |

  - No EvidenceTree confirmation reached support. The factor-interaction
    criterion is a positive mean contrast, with no band or interval.
  - Earlier launches, including a one-turn protocol, failed the episode
    audit and were not evaluated; the reported one is the first to pass.

## Critique / open questions

- **The headline statistical audit does not exercise the tool boundary.**
  Table 1 and Table 3 use a scripted investigator and the in-process
  e-process code; App. F says the synthetic audit "bypasses the MCP
  interface, the compiler, and the provider boundary". The hyperparameter
  search ran 3 of 150 seeds per certified arm through MCP. What the MCP
  path is shown to do is order and replay on the success path. Compiler
  rejection, malformed requests and leakage are named as untested.
- **The guarantee rests on a provider assumption the harness only
  records.** Eq. 1 must hold conditional on everything the investigator
  has seen. In ML terms, each held-out shard must be fresh data that the
  exploration never touched. EvidenceTree cannot check this, and in the
  Concrete trace the provider ran on the investigator's machine with no
  OS-level isolation. The firewall is specified, not attacked.
- **The reset ablation retries on fresh data.** The discard arm opens a
  new independent stream for the same claim; it does not re-read the
  data that disappointed. So Table 1 prices dropping an inconclusive
  result (the file drawer), not re-reading a spent holdout. It does show
  the file drawer is enough on its own: fresh data per retry does not
  save a procedure that forgets the earlier result.
- **The design licenses outcome-dependent retries, which this box's HCE
  rule does not.** A replication may be launched because the first was
  inconclusive, as long as it uses a fresh resource and the product is
  kept. With one static `test/` split there is no fresh resource, so the
  licence does not apply there (the 09-28 hce-evaluation section reached
  the same conclusion from qu2026propose).
- **The zero is not a test of α.** The authors say so: with per-claim
  levels 0.05·6/(π²i²) and near-null claims, the expected false
  supports are far below one. The Wilson bound (4.2%) is what 150
  episodes can show.
- **Error control cost more accuracy than the false promotions did.** On
  this grid, pilot-mean promotion falsely promoted in 98.7% of episodes
  and still ended 3.0 points above the certified arm (92.9 vs 89.9). The
  explorer mattered more than either: SHA reached 96.3–96.5 with or
  without certification. When the output of a search is its final
  configuration, certifying each step buys honest claims about the
  steps, not a better end point. The authors flag the scope: uniform
  random starts make half the supported gaps ≥ 5 points.
- **The only with/without comparison with LLM agents went against the
  gate, descriptively.** In LLMServingSim the gate published nothing,
  withholding two claims the fresh evaluator found met. The control
  published four, one on the null side. Unequal compute, four pairs, a
  lenient criterion, and launches discarded until one passed the audit.
  The fresh estimates repeat exactly (0.266 for every factor claim,
  0.133 for every policy rule), which suggests the pairs selected the
  same two claims each time, so the effective sample is smaller still
  (our reading).
- **Small, simple settings.** Iris, a one-hidden-layer MLP and a myopic
  explorer for the live audit; bounded scalar or Bernoulli outcomes and
  one-sided or equivalence claims only. Online FDR holds after each
  fixed number of launched claims, not uniformly over time (stated).
- **Against the candidates-file entry (item 8).**
  - Correct: e-values plus typed MCP tools; credentials and held-out
    outcomes behind a host-side provider until a claim is registered; a
    deterministic compiler lowering claim, provider and policy records
    into versioned plans (IRs); a ledger that binds plan, resource and
    level and retains every result; retaining keeps false support below
    the declared level as retries grow, the reset ablation does not; a
    live hyperparameter search. arXiv 2612.02770, 2026-12-01, 3 authors.
    No wrong number or ID.
  - Missing: the all-null audit bypasses MCP, the compiler and the
    provider; the provider's null assumption is recorded, not checked,
    and no isolation was tested; the 0 vs 27.3% / 98.7% live result and
    its 3.4-point cost (power 0.12 for 1–2 point gains); the
    LLMServingSim pairs where the gate published 0 of 4 and withheld 2
    that met; the venue is a NeurIPS 2026 workshop.
  - The Why overstates the mapping. The "never re-run the final pass
    because the first disappointed" clause is §1 of
    `~/claude-system/claude/rules/evaluation.md` (§2 there is the
    two-metric-files and "a test score once read is spent" clause); the
    `hce-evaluation` concept has no numbered sections. The reset ablation
    retries on a fresh stream, so it measures discarding an inconclusive
    result, not re-reading a spent holdout; and EvidenceTree allows the
    retry HCE forbids, provided the data are fresh and the evidence is
    kept. "HCE implemented as a tool boundary" fits the order (register,
    then release), not the one-look rule.
  - Verdict: at the full text in the summary; the Why is above it.

## Trust signals

- **Credibility:** 3. CarbonForge with Université de Montréal and Mila
  (Bacon is a known RL researcher); NeurIPS 2026 workshop paper on
  arXiv, which the rubric counts as not peer-reviewed; code, frozen
  audit records and regeneration commands named as released (not
  checked). The statistics apply published results; the system is
  audited on its success path only.
  - For:
    - Matched ablation that changes only evidence retention, on a
      deterministic seeded stream, 5,000 seeds.
    - Pre-written pass/fail checks with Wilson bounds; the pilot-seed
      overlap disclosed and the checks re-run without it.
    - External 500-seed oracle disjoint from every stream; harmful
      supports reported separately from false ones.
    - Untested properties, unequal compute and discarded launches stated
      in the text; the zero called "not a sharp test".
    - Negative LLMServingSim result reported.
  - Against:
    - Workshop length; three authors from one company plus affiliations.
    - Statistical audit off the MCP path; isolation never attacked.
    - Toy live task; four LLM pairs with unequal compute.
    - The harness's own authors built every audit.

## Follow-up

- **Relevance:** 4. On-mission: a confirmation harness for ML-research
  and scientific agents with a matched retention ablation, material new
  evidence for [[concepts/hce-evaluation]] (keep every final result; a
  dropped inconclusive run inflates false support even on fresh data),
  [[concepts/information-firewall]] (the feedback channel narrowed to
  log E and status behind a provider the LLM cannot call) and
  [[concepts/budget-as-ceiling]] (the measured cost of certifying each
  step of a live search). Not 5: the statistical result is known theory
  audited off the tool path, and the live task is a toy.
- **Box check (our inference).** `evaluation.md` §2 says that when a task
  has had several final passes across chains, the report must say so.
  That is prose. EvidenceTree's ledger is the code version: an
  append-only per-task record of every final pass (hash, score, date),
  which the reporting step reads and cannot omit. Experiments live
  downstream, so this is a claude-system proposal, not a hub change.
- **Cheap checks once artifacts are checked.**
  - Run the Table 1 audit through the MCP path with an LLM investigator
    that is told the first result disappointed.
  - Attack the provider boundary (same-machine provider, shared
    filesystem) and report whether held-out rows are reachable.
  - Re-run LLMServingSim at matched compute with more pairs.
- **Concept candidate waiting for a second source.** *Retained-evidence
  ledger*: every confirmatory result for a claim, including inconclusive
  ones, stays in its accumulated evidence; a retry continues the
  product on fresh data and never restarts. For now a section under
  [[concepts/hce-evaluation]].
- **Candidates** (cited, not yet in the graph):
  - Takahara & Mizoguchi 2026, "Toward auditable AI scientists: A
    Hypothesis Evolution Protocol for LLM agents" (arXiv 2607.09195).
  - Chang & Chang 2026, "TRACE: An operational reasoning schema for
    auditable agentic commitments" (arXiv 2607.12480).
  - Verdicchio 2026, "The conservation of epistemic integrity: A
    kernel–userland protocol for leak-bounded verification"
    (EvidenceOS; Zenodo).
  - Sadhuka et al. 2025, "E-valuator: Reliable agent verifiers with
    sequential hypothesis testing" (arXiv 2512.03109).
  - Jhaveri et al. 2026, "Failing to falsify: Evaluating and mitigating
    confirmation bias in language models" (arXiv 2604.02485).
  - Huang et al. 2025, "Automated hypothesis validation with agentic
    sequential falsifications" (POPPER, ICML 2025).
