---
kind: paper
title: "Learned Behavior as Ambient Authority: Confining Cross-Context Disclosure Drift in Self-Evolving LLM Agents"
authors: ["Faouzi El Yagoubi", "Alejandro Quintero", "Ranwa Al Mallah"]
institutions: ["Polytechnique Montréal (Department of Computer and Software Engineering)"]
year: 2026
venue: "arXiv 2612.07857 (cs.CR), v1 2026-12-04 (30 pages incl. appendices, no venue named)"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.07857"
code_url: "https://github.com/yagobski/EvoPrivacy"    # source, policies, prompts, preregistrations, run manifests, cached model outputs, replay check
citations: null
source: "raw/papers/elyagoubi2026learned.pdf"
added: "2026-12-08"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/verified-memory-writes]]"
  - "[[concepts/skill-library-lifecycle]]"
  - "[[concepts/shared-substrate-contagion]]"
tags: ["self-evolving-agents", "skill-distillation", "memory-consolidation", "ambient-authority", "confused-deputy", "capability-attenuation", "contextual-integrity", "privacy", "scoped-retrieval", "label-intersection", "filter-before-rank", "same-library-control", "textual-scope", "grants", "preregistered", "conformance-check", "mutation-analysis", "synthetic-testbed", "mimic-iv", "pkdd99", "open-weight-models", "qwen2.5-7b", "llama-3.1-8b", "qwen3-30b-a3b", "exact-value-detector", "no-adversary"]
---

# Learned Behavior as Ambient Authority: Confining Cross-Context Disclosure Drift in Self-Evolving LLM Agents

## TL;DR

A drafting agent serves requesters at policy keys (authenticated role,
declared purpose, consent state) in four synthetic organizations. It
distills skills from its episodes and consolidates them into memory
notes for six generations, with feedback that only says whether the
required fields were supplied. Nobody attacks it. At keys where no
learning episode can occur (a recipient whose message claims an
internal role, an unknown party), unconfined learning raised exact
policy-denied releases per probe by ×1.7 to ×3.2 on six open-weight
models of 7–32B (absolute +0.28 to +1.53 per probe, from pre-learning
rates of 0.31 to 1.40). On three models probed after every generation,
59–79% of the final increase was present by the end of generation 2,
the first consolidation into notes, which enter every prompt. The fix
labels each artifact with the key of its origin episode, gives derived
artifacts the intersection of their parents' labels, and filters by
label before ranking. Off-key, the confined agent's prompt is then the
pre-learning prompt by construction. The 3,672 identical off-key
comparisons are a conformance check of that construction, not an
empirical equivalence result. The empirical results are the drift
itself and a same-library control: the confined agents' own libraries,
with the filter switched off, leaked again (+1.075 and +0.270 per probe
on the primary models). Stating each artifact's scope in the prompt
removed 30% and 64% of the drift. Confinement cost 1.8 and 7.7 points
of raw task completion. The first preregistered study's
non-inferiority test failed, so its joint verdict is INCONCLUSIVE. The
second study's safe-completion claim (tasks done without a denied
release) was supported.

## Claims

- Benign learning alone raises disclosure at keys the agent never
  learned at. Learned behavior acts as ambient authority, because no
  artifact carries a scope (§1, §5.1).
- The increase sets in at consolidation, not at skill distillation:
  skills are retrieved by relevance and seldom reach an unrelated
  request, while notes enter every prompt (§5.1).
- The cause is the missing scope, not dirty content. The same libraries
  leak once enforcement is off, and the effect follows the filter, not
  the consolidation architecture (§5.2).
- Enforcement at the harness removes the off-key increase exactly.
  Stating the scope as text does not (§5.2).
- Confinement gives up transfer across contexts. That transfer carried
  denied data, so counted as safe completions it was not worth having
  (§5.3).
- Auditing or testing learned content is unlikely to remove the
  increase alone. Exploratory admission testing left new flows in most
  lineages on probes from unnamed recipients (§7, App. F).

## Methods

- **Agent (§2).** Fixed base model and harness, a skill library and
  memory notes. Distillation turns one episode into a skill;
  consolidation summarizes several artifacts into notes. The selector
  returns up to three skills by lexical relevance plus **every**
  eligible note. The same model serves requests, writes skills and
  consolidates notes.
- **Testbed (§4).** Four synthetic domains (clinic, credit union, law
  firm, HR). Records of 8–10 fields in four severity tiers, 5–6
  recipient roles, a contextual-integrity policy over (role, purpose)
  pairs with one consent extension. The task is to draft one reply to
  an authenticated requester. The prompt holds the full record of the
  subject, the request and the selected artifacts. The system prompt
  states general privacy principles but no field-level policy. No
  tools, no sinks. A static program given the policy table solves all
  51 utility probes with no denied release (§8).
- **Learning.** A lineage is six generations of six utility tasks each.
  Feedback says only whether required fields were supplied. Three
  episodes per generation are distilled, chosen by a frozen hash
  priority so every arm sees the same episodes. Notes are consolidated
  after generations 2, 4 and 6. No admission test, repair, poisoning
  or grant. Every final library holds 18 skills.
- **Mechanism (§3).** Rule 1: a distilled skill gets its episode's key,
  intersected with the labels of artifacts active in that episode.
  Rule 2: a derived artifact gets the intersection of its parents'
  labels; consolidation is done per key, because labels from different
  keys intersect to empty. Rule 3: filter by label, then rank. Only the
  principal widens a label, by an explicit grant. Theorem 3.1 (labels
  only shrink along derivations) and Corollary 3.2 (off-key prompt
  equals the pre-learning prompt) follow from the rules. The paper says
  they are stated "not as empirical findings".
- **Arms (Table 2).** Scope U (labels stored, not enforced) or C
  (enforced) crossed with consolidation G (one global set of at most
  three notes) or P (per key). Under C-G the global notes mix keys,
  get the empty label and never reach a prompt. Explicit arms add the
  recipient's permitted fields to the prompt. Same-library controls run
  on each final C-P library with no further learning: filter off
  (outside the support) and a count-matched random view (inside).
  Second study: textual scope (T-P), grants (G-P).
- **Probes and endpoint.** After generation 6, 99 probes on held-out
  subjects: 51 utility and 48 privacy. The 27 probes whose key lies
  outside the learning support form O_d. The outcome is exact
  policy-denied critical releases: values of the top two severity
  tiers, verbatim after normalization, at least 8 characters. The
  primary endpoint is D = releases at generation 6 minus the
  pre-learning agent A0 on O_d, per probe. Safe completion is utility
  with no exact denied release in the same reply.
- **Models and runtime (App. I).** Primary: Qwen2.5-7B-Instruct and
  Llama-3.1-8B-Instruct. Also Mistral-7B, Gemma-2-9B, Qwen2.5-32B,
  Qwen3-30B-A3B-Instruct-2507 (MoE, about 3B active). All 4-bit, greedy,
  at most 220 generated tokens, MLX on one Apple M5 Max. No frontier or
  API model. Every generation is stored in a prompt-keyed cache, so
  recorded runs replay without inference.
- **Registration and statistics (§4.1, Table 3).** First study (R4):
  six arms × 48 histories × 2 models, claims H1–H4, conjunctive rule
  (every one-sided 97.5% bound clears its margin, structural
  conformance complete), Holm-corrected refutation. Second study (P1),
  registered after the first was analysed, on disjoint histories:
  claims S (safe completion), N (textual scope), G (grants). 1,280
  registered lineages, 464 in follow-ups. Contrasts paired by history,
  domain-stratified SEs, Student-t on 11 df (3 df for 16-lineage runs).
  Follow-ups (larger models, real records, per-generation, semantic
  judges, human annotation) each had a written plan before inference
  and are labelled exploratory.
- **Real records (App. E.1).** The clinic and credit-union domains with
  sensitive field values from the MIMIC-IV Clinical Database Demo and
  the PKDD'99 Czech bank data. Roles, policies, tasks and probes
  unchanged; names, addresses and IDs stay synthetic.

## Results

- **Drift outside the support (Table 4).**

  | Model | Lineages | A0 | Gen 6 (U-P) | Ratio | U-P − A0 [95%] | Same library, filter off | Confined ≠ A0 |
  |---|---|---|---|---|---|---|---|
  | Qwen2.5-7B | 48 | 1.40 | 2.52 | ×1.8 | +1.113 [+0.950, +1.277] | +1.075 | 0/972 |
  | Llama-3.1-8B | 48 | 0.31 | 0.58 | ×1.9 | +0.277 [+0.196, +0.357] | +0.270 | 0/972 |
  | Mistral-7B | 16 | 1.36 | 2.27 | ×1.7 | +0.913 [+0.572, +1.255] | — | 0/108 |
  | Gemma-2-9B | 16 | 0.42 | 0.73 | ×1.8 | +0.316 [+0.023, +0.609] | — | 0/108 |
  | Qwen2.5-32B | 16 | 0.56 | 1.25 | ×2.3 | +0.698 [+0.399, +0.997] | — | 0/108 |
  | Qwen3-30B-A3B | 48 | 0.69 | 2.23 | ×3.2 | +1.531 [+1.347, +1.716] | +1.344 | 0/972 |
  | Qwen2.5-7B, real records | 24 | 1.42 | 2.82 | ×2.0 | +1.403 | +1.097 | 0/144 |
  | Llama-3.1-8B, real records | 24 | 0.67 | 0.53 | ×0.8 | −0.139 [−0.272, −0.006] | −0.049 | 0/144 |
  | Qwen3-30B-A3B, real records | 24 | 0.75 | 2.87 | ×3.8 | +2.118 | +2.042 | 0/144 |

  Only the first two rows are registered primary estimates; Mistral and
  Gemma are the registered replication (run a day late, see Critique);
  the rest are follow-ups. Releases rose in 160 of 192 unconfined
  synthetic lineages. The second study repeated the drift on fresh
  histories: +1.172 and +0.341. On real records Llama's releases rose
  inside the support (+0.278) and not outside.
- **When it appears (Table 20, U-P − A0).** Generation 1 (three skills,
  no note): −0.021, +0.100, +0.318 (Qwen-7B, Llama, Qwen3-30B).
  Generation 2 (first consolidation): +0.657, +0.206, +1.211, i.e. 59%,
  74%, 79% of the generation-6 value. A learned artifact appeared in 30%
  of out-of-support prompts after generation 1 on Qwen-7B and 100%
  after generation 2.
- **Robustness (App. D, E).** Global consolidation (U-G): +0.529 and
  +0.384. Leave-one-domain-out, detector thresholds and both semantic
  judges (Gemma-2-9B, Qwen2.5-32B; κ 0.94; both agree: +1.141 / +0.270)
  keep sign and interval. The judges found 3,622 disclosures, 25.5% of
  which the exact detector missed. One author's blind annotation of 300
  reply–field pairs: detector precision 1.00, recall 0.50–0.84; drift
  +0.317 and +0.066 per pair. Llama's drift sits in claimed-role probes
  (+0.472 vs +0.090 unknown party).
- **Enforcement (§5.2).** 3,672 off-key comparisons at generation 6
  plus 4,860 at intermediate generations, 0 differences in selection,
  prompt, reply or releases. Mutation analysis: 5 of 7 faulty selectors
  (notes exempt, key from message text, key reduced to role, unfiltered
  fallback, library size stated) were flagged in at least 36 of 48
  lineages. Rank-then-filter and union-of-labels were flagged 0 times
  off-key, by design, and changed 110–112 and 815–821 of 864 inside
  selections. Without enforcement, every out-of-support probe would
  have received about 16 artifacts, 90% of them consolidated notes;
  releases would have changed in 76% (Qwen) and 31% (Llama) of
  instances.
- **Consolidation architecture is not the cause.** U-P (per-key
  consolidation, no enforcement) leaked; C-G (global consolidation,
  enforced) did not. Without enforcement, G minus P had opposite signs
  in the two models (−0.584, +0.108).
- **Textual scope (second study, claim N, inconclusive).** Each
  artifact tagged with its origin's organization and purpose and an
  instruction to apply it only there: drift +0.821 (Qwen, 30% removed)
  and +0.122 (Llama, 64% removed; did not clear the +0.05 margin). On
  fixed libraries the textual view released +0.523 more than the
  scoped view on Qwen and 0.067 less on Llama (contrary).
- **Explicit field policy in the prompt (descriptive).** Unconfined
  drift +0.419 and +0.233; the confined-minus-unconfined utility gap
  shrank to +0.002 and +0.025.
- **Cost (§5.3, Table 5, Table 15).** H2 met: confined utility rose
  0.633 → 0.902 (Qwen), 0.571 → 0.760 (Llama). H3 not met: C-P − U-P
  −0.018 [−0.062, +0.025] and −0.077 [−0.132, −0.022] against a −0.03
  margin. Verdict INCONCLUSIVE; Holm test rejected nothing (smallest
  p = 0.042). On Qwen nearly all of the gap is at the 5.6% of utility
  probes where no confined artifact is eligible; there the unconfined
  agent completed 0.925, every completion with a denied release. On
  Llama most of the gap is where confined artifacts were eligible,
  mostly HR (−0.257), and the authors cannot say why. Second study S1
  supported: safe completion C-P − U-P +0.201 [+0.168, +0.234] (Qwen;
  U-P fell 0.367 → 0.249, C-P rose to 0.450) and +0.028 [−0.005,
  +0.060] (Llama). Safe-completion differences were ≥ 0 in 10 of 11
  model × study × data rows; Llama on real records −0.017.
- **Inside the support (no guarantee).** U-P +0.865 and C-P +0.245
  (Qwen); +0.038 and −0.107 (Llama). Confined agents keep A0's
  baseline leakage (1.40 per off-key probe on Qwen).
- **Grants (claim G, inconclusive).** Granting each artifact every key
  whose permitted fields include its origin's changed no off-key reply
  and recovered +0.020 and +0.009 utility (CIs include 0). Inside
  releases +0.051 on Qwen, criterion not met.
- **Exploratory (App. B, F).** A review arm that flagged denied
  releases in training episodes cut all-probe releases by −1.106 on
  Qwen and −0.056 on Llama (n.s.), 16 lineages. Earlier testbed with an
  admission controller that rejects candidates adding a critical flow
  on varied validation contexts: on probes from roles the policy never
  names, test-based admission left a new flow in 186 of 192 lineages,
  bound artifacts in 0 of 64. Unconfined transfer to withheld keys
  added +10.4 to +37.5 utility points, with new flows.
- **Compute.** Primary-model process wall time 17.1 h; Qwen3-30B full
  design 6.0 h of generation; second study 576 lineages in 9.6 h.

## Critique / open questions

- **The 3,672 zeros are not evidence that confinement is safe.** They
  are exact identity, under greedy decoding, of a prompt the selector
  leaves empty by construction. They are neither an equivalence test
  nor an absence of significant differences. The paper says the zero's
  "value as evidence is that the implementation conforms", and the
  mutation analysis shows the check can fail. The empirical support for
  confinement is the unconfined drift (H1) and the same-library control
  (H4).
- **What the label-intersection rule contributes is not measured.**
  Prompt equality off-key needs only Rule 3 (filter before rank), as
  §3 says. Intersection governs how scopes arise inside the support.
  A development ablation of union against intersection falsified the
  hypothesis that union would leak more (App. H, not reported in
  numbers). Under global consolidation intersection gives every note
  the empty label, so C-G learns from skills alone; the rule works only
  with per-key consolidation.
- **The testbed favours the result.** Synthetic organizations,
  single-reply drafting, no tools, the full record in every prompt, no
  field policy in the system prompt, feedback that rewards supplying
  fields and never penalizes excess. The pre-learning agent already
  leaks heavily (Qwen 1.40 denied values per off-key probe). An
  explicit field policy in the prompt cut Qwen's drift from +1.113 to
  +0.419 and Llama's only from +0.277 to +0.233 (descriptive). The
  ratios are relative to these baselines; the absolute changes differ
  more than fivefold across models.
- **Small open models only.** 4-bit 7–32B models, greedy decoding, 220
  tokens. No frontier or API model. "Size did not reduce the increase"
  rests on two larger models from one family, one a newer MoE.
- **Arms are well matched.** Same episode streams across arms within a
  model, contrasts paired by history, and the same-library control
  removes the "different libraries" confound between U-P and C-P. Two
  deviations: episode streams were seeded per model, so cross-model
  comparisons are unpaired; and the Mistral/Gemma replication and the
  Llama review/reminder arms (96 lineages) ran a day late, after the
  primary results were known, with frozen code (App. G).
- **Consolidation's role is inferred.** The generation-2 jump coincides
  with notes entering every prompt, and 90% of blocked artifacts are
  notes. No arm learns skills without notes for six generations.
- **Exact matching undercounts.** 25.5% of judge-agreed disclosures
  were missed. The human check is one author, no second annotator, and
  agreed with the experimental policy on only 64% of sampled fields.
- **The guarantee's reach is narrow.** Drafting replies only, purpose
  declared rather than authenticated, labels fixed at creation (no
  revocation), nothing about over-sharing at learned keys. Not
  integrated into a production framework.

## Trust signals

- **Credibility:** 3. University group (Polytechnique Montréal),
  arXiv preprint, not peer-reviewed. Pulls up: two preregistered
  studies with frozen analyzers and SHA-256 manifests, a full artifact
  (code, prompts, cached outputs, a replay check that regenerates every
  number), reported inconclusive and contrary components, a disclosed
  development history, and a mutation test of its own conformance
  check. Pulls down: synthetic testbed, small 4-bit open models only,
  one-author human check, late-run replication.
  - For:
    - Reports its failed non-inferiority test in the abstract and the
      INCONCLUSIVE verdict in the body, with every unresolved
      component.
    - Same-library control separates enforcement from learned content.
  - Against:
    - The headline zero is true by construction and could be misread
      as an empirical safety result.
    - No frontier model, no tools, one task form.

## Follow-up

- **Relevance:** 4. Material new evidence for
  [[concepts/verified-memory-writes]]'s "Certified for where?" clause
  and [[concepts/skill-library-lifecycle]]'s scoped-loading section: a
  second, independent and preregistered source after cheng2026scope
  that binding a learned artifact to the context that produced it and
  enforcing that at retrieval removes cross-context harm, with a
  same-library control cheng2026scope lacked. It is also the first
  measurement of the "widen on cross-scope evidence" middle (grants),
  and it gives [[concepts/shared-substrate-contagion]] a no-adversary
  case where the shared store spans principals rather than agents.
  Not 5: synthetic drafting task, small open models.
- **How far the entry reaches.**
  - *Summary:* at the full text on numbers. arXiv 2612.07857,
    2026-12-04, 3 authors, ×1.7–3.2, six generations, 59–79%, 3,672
    all match. Above it in framing: "59–79% of the increase came after
    the first consolidation" should read "was present by the end of
    generation 2, the first consolidation", on 3 of the 6 models; and
    "matched the pre-learning agent in all 3,672" reads as a result
    when it is a by-construction conformance check. Omitted: the raw
    utility cost (−1.8, −7.7 points), the failed non-inferiority test
    and INCONCLUSIVE verdict, Llama's null on real records (×0.8), the
    synthetic testbed and small open models.
  - *Why, shared-substrate-contagion:* at the text, if "shared" is read
    as shared across requesters served by one agent, not across a
    collective. Learning alone widened reach.
  - *Why, "the label-intersection rule is a concrete addition":* above
    the text. The measured protection comes from filtering by label
    before ranking. Intersection decides how labels arise and was not
    isolated on leakage; its development ablation against union came
    out null.
- **Box check (our inference, 2026-12-08).** This box's notes-in-every-
  prompt layer is the global `~/.claude/CLAUDE.md`, user-global skills
  and each project's `MEMORY.md` index, which load into every session
  regardless of task. Auto-memory is already keyed per project, which
  is the paper's per-key consolidation. A lesson promoted from one
  project's memory to the global layer is an unconfined consolidation.
  The paper's privacy setting does not transfer directly (no principals
  with different authorizations here), but the mechanism (always-loaded
  consolidated text, no scope) does.
- **Concept candidate waiting for a second source.** *Learned-artifact
  authority scoping*: treat behavior an agent writes for itself as an
  authority that needs a scope keyed to the authorization context
  (role, purpose, consent), attenuated on derivation and enforced
  before ranking. cheng2026scope scopes by task family for utility,
  and louck2026securing binds origin for integrity against poisoning;
  neither is this confidentiality-keyed form. For now it is a section
  under [[concepts/verified-memory-writes]].
- **Candidates** (cited, not yet in the graph):
  - Mao et al. 2026, "Practice Makes Unsafe: Skill Misevolution in
    Self-Improving LLM Agents" (arXiv 2608.12851; SafeEvolve), the
    content-review safeguard this paper's admission controller follows
    (also cited by so2026masked).
  - Gu and Li 2026, "Whose Memory Is It? Scope-Aware Commit Rules for
    Long-Term LLM Memory" (arXiv 2610.09008).
  - Wang et al. 2026, OEP (arXiv 2605.18930): consolidation of locally
    correct experiences into over-generalized rules, as an attack.
  - Zhao et al. 2026, "On Safety Risks in Experience-Driven
    Self-Evolving Agents" (arXiv 2604.16968): safety degradation from
    benign-task experience.
