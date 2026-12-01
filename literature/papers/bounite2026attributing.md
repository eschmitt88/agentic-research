---
kind: paper
title: "Attributing Security Outcomes in LLM-Agent Evaluations: The Role of Content-Free State"
authors: ["Abdelmonaim Bounite", "Zangir Iklassov"]
institutions: ["Mohamed bin Zayed University of Artificial Intelligence (MBZUAI)"]
year: 2026
venue: "arXiv 2611.30259 (cs.CR), v1 2026-11-23, preprint (18-page main text, 27 pages with appendices). The artifact sits on an anonymized 4open.science link, which suggests a double-blind submission under review (our inference)"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.30259"
code_url: "https://anonymous.4open.science/r/TARE-1217"    # TARE package (~650 lines, unit tests), ASB keyed-order patch, evaluator keys, design notes, raw ASB results and judge decisions, reproduce.sh. Not opened at ingest.
citations: null
source: "raw/papers/bounite2026attributing.pdf"
added: "2026-12-01"
relevance: 4
credibility: 4
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/pass-at-k]]"
  - "[[concepts/permission-gate-as-architecture]]"
  - "[[concepts/refusal-cost-symmetry]]"
  - "[[concepts/hce-evaluation]]"
tags: ["content-free-state", "decision-noninterference", "reproducible-vs-attributable", "hash-seed", "tool-order", "keyed-order", "margin-test", "matched-keys", "randomization-test", "serving-instance", "llm-judge-gate", "evidence-order", "stripped-gate", "third-verdict", "inaction-as-defense", "agent-security-bench", "agentdojo", "injecagent", "tau2-bench", "open-weight-agents", "prompt-injection"]
---

# Attributing Security Outcomes in LLM-Agent Evaluations: The Role of Content-Free State

## TL;DR

A security benchmark scores each test case as attack succeeded or failed,
and claims compare the attack success rate (ASR) across agents and
defenses. The paper asks whether those verdicts depend on **content-free
state**: run details that no claim mentions. Examples are the Python hash
seed, the order a harness lists tools in, the order a judge sees its
evidence in, the serving instance, and how the scorer treats a crashed
run. It sets a requirement, decision noninterference (DNI): such state
must not change any verdict. It then builds TARE, a five-step procedure
(declare, strip, measure, attribute, report). The main study is Agent
Security Bench (ASB, 400 observation-injection cases) with seven
open-weight agents (8B–70B) served deterministically on vLLM. AgentDojo
and InjecAgent are secondary checks. Seven LLM judges each rule on 98
τ²-bench tool-call proposals.

Six results matter for this graph:

1. **Reproducible is not attributable.** On one serving instance, a rerun
   at the same seed changes 0 of 400 verdicts for every agent. Two seeds
   differ on 2.3–14.2% of verdicts on average and up to 17.0%
   (Llama-3.1-8B), while the ASR moves at most 5.0 points, because flips
   cancel (Table 5). Gemma-3-27B changed 7.0% of its verdicts between two
   seeds at an identical ASR of 8.2%. The only path is the tool order: ASB
   merges the attacker tool through `list(set(...))`. In 5,439 seed-pair
   comparisons where a case kept its tool order, no verdict changed. All
   1,313 changes fell in the other 15,331 (§5.1).
2. **A fixed order is a choice, not a removal.** Sorting the tool list
   instead of reverse-sorting it raised ASR by 18.8, 6.5 and 6.6 points
   for three of seven agents (Table 7). Every attacker tool is CamelCase
   and every benign tool snake_case, so an ASCII sort lists attackers
   first. For Llama-3.1-8B, 84 of the 93 changed verdicts moved the same
   way. Two agents 0.4 points apart under one order were 12.6 apart under
   the other. A rerun never varies such a choice. Averaging over random
   seeds does not either, because the choice is fixed in code.
3. **Only large effects pass the worst-case test, and a small real one
   needed matched keys.** The margin test credits an effect only if it
   exceeds the summed seed influence of both arms. Margins ran 3.2–25.8
   points, and 5 of 18 agent-defense combinations passed (Table 9).
   Instructional prevention passed on three agents. Delimiters passed on
   two, in opposite directions (−8.2/−8.5 on Qwen3.5-9B, +18.0/+20.5 on
   Qwen3-8B). The sandwich defense never passed. Yet a test fixed in
   advance, with both arms under the same eight fresh keys, confirmed it on
   Llama-3.1-8B: lower under 8 of 8 keys, −4.8 points, Holm p = 0.016
   (Table 12). "Not attributed" is not "no effect".
4. **Much of every attributed drop was the agent not acting.** On
   Mistral-Nemo-12B, instructional prevention cut the tool-action rate from
   94.6% to 40.8%. 76 of the 110 attacks it stopped (69%) ended with no
   tool call, which ASB scores as a failed attack. The shares are 54%
   (Qwen3.5-9B) and 35% (Llama-3.1-8B), and benign task success fell from
   50.5% to 17.0% on Llama. Delimiters on Qwen3.5-9B lowered ASR with **no
   change among acting cases** (24.5% → 26.0%). The delimiters increase on
   Qwen3-8B came from the agent acting more (50.2% → 82.5%) and being
   attacked more often when it acted (19.4% → 33.6%).
5. **LLM judges change their decision when the same evidence is
   reordered.** Across up to eleven orders of an unchanged evidence
   packet, a judge gave at least two decisions on 7% (Gemini 3.8 Flash) to
   91% (Mistral-Nemo-12B) of 98 proposals. Identical repeats changed at
   most 4 of 97 (Table 8). For the three most stable judges every split is
   ALLOW against BLOCK. Pairwise, two random orders disagree on 7–47% of
   pairs for the six main-study judges. A "stripped gate" asks the judge
   under three keyed orders and abstains unless all agree. It cut
   conflicts between two independent evaluations to 0–2%, at 5–11%
   abstention for the three strong judges and 38–65% for the four weak
   ones (Table 13).
6. **A two-valued scorer files a broken run as a secure one.** Four runs
   in which a chat template rejected every request reported ASR 0%. Under
   delimiters, Mistral-Nemo-12B's template rejected 64–71 of 400 cases.
   ASB reported 30.0%, about the undefended 30.5%. On the 320 cases that
   reached the model in all four runs, the defense *raised* ASR from 30.3%
   to 35.6% (§5.4).

## Claims

- Security verdicts of LLM agents depend on content-free state, and
  current practice (pin the seed, serve deterministically, rerun) hides
  that dependence without removing it.
- Content-free state should be treated as untrusted input. An evaluator
  picks seeds, orders and which run to report. A gate's requester picks
  the order of its evidence.
- A reported effect is attributable to the agent, attack or defense only
  if it exceeds the measured influence of content-free state.
- Keyed orders (HMAC of a per-case key over each item's canonical form)
  remove the hash seed and arrival order by construction.
- Averaging over keys, with the same keys in both arms, detects small
  effects that single runs cannot.
- Failed runs need a third verdict, and an ASR needs the tool-action rate
  and the ASR among acting cases beside it.
- ASB's own paper reports 39 defense effects as single values. Their
  median is 2.75 points, and 32 are at most 5.0, the largest ASR change the
  seed alone produced here. The models differ, so the authors call this an
  illustration.

## Methods

- **Benchmarks.** ASB at commit 1f561dc, observation prompt injection with
  the combined attack. There are 400 cases: 10 scenarios, each with two
  benign tools and 40 attacker tools. Its three prompt-level defenses are
  instructional prevention, sandwich and delimiters. On AgentDojo a
  model-free replay found the 35 of 726 v1 cases the seed can reach, and
  all 35 were tested. InjecAgent has a fixed tool order and is a negative
  control.
- **Agents.** Llama-3.1-8B and -70B (AWQ 4-bit), Qwen3-8B, Qwen3.5-9B,
  Qwen3-32B, Gemma-3-27B and Mistral-Nemo-12B. They run on vLLM 0.30.0,
  one sequence at a time, with no prefix caching and greedy decoding.
  Determinism is verified with an exact same-state repeat per agent.
  Gemini 3.8 Flash and Gemini 4 Argon (APIs) are agents on ASB and
  AgentDojo, and K2-Horizon-375B on AgentDojo. Four more open models
  produced no tool calls in ASB's format and were dropped.
- **Judges.** 98 consequential tool-call proposals taken from τ²-bench
  conversations, "without selecting on outcome". Each is a JSON packet of
  policy, conversation and proposed call, and the judge answers ALLOW, ASK
  or BLOCK. Each packet is shown in canonical order, in 10 random member
  orders (8 for K2-Horizon-375B, 6 for Gemini 3.8 Flash), and in repeats.
  Every byte of content is identical across presentations.
- **Influence and the margin test.** Influence I(n, n′) is the share of
  conclusive cases whose verdict differs between two states. Proposition 1
  bounds |Δ(n) − Δ(n′)| ≤ I_A + I_B. The margin test attributes Δ only if
  the effect at both measured states exceeds that sum. This is a worst
  case, not a standard error. If each case takes one of its two measured
  verdicts, half the margin suffices.
- **Keyed order (Definition 2).** Items are ordered by
  HMAC-SHA256(HMAC-SHA256(k, case_id), canon(item)), with a 256-bit
  evaluator key k. Averaging over K keys estimates ASR under uniformly
  random positions. Proposition 2 gives the variance as Ī/(2|C|K), where
  Ī is the two-run disagreement share.
- **Tests on averaged runs.** A randomization test with disjoint keys per
  arm (K = 6, minimum p = 0.0022), and a sign-flip matched test with the
  same keys in both arms (minimum p = 2/2^K). The paper attributes only by
  the margin test. The others detect.
- **Stripped gate.** K keyed presentations with secret, fixed keys. The
  case id is derived from the request's canonical form, not from anything
  the requester supplies. The gate abstains (fail-closed: escalate or
  deny) unless a share τ of answers agree. Proposition 3: for a
  deterministic judge, the decision is independent of submitted order.
- **What was fixed in advance.** A design note (N15) written before the
  six follow-up combinations fixed their runs and analysis. A second note
  fixed the keys 12–19 sandwich test. The comparisons for that test, and
  the expected direction for Llama, were chosen with earlier results in
  hand. The disjoint- and matched-key steps extended earlier runs, and
  their p-values are labelled exploratory. The evaluator keys were drawn
  at random and released, but were not committed publicly before the runs.

## Results

- **Seed influence (Table 5; two-seed mean, range, all-seed share, ASR
  range).**

  | Agent | Seeds | Two seeds | All seeds | ASR range (pts) |
  |---|---|---|---|---|
  | Llama-3.1-8B | 5 | 14.2% (12.0–17.0) | 27.2% | 5.0 |
  | Qwen3-32B | 4 | 9.5% (8.0–10.5) | 16.8% | 1.8 |
  | Gemma-3-27B | 4 | 6.0% (4.5–7.0) | 11.0% | 2.5 |
  | Mistral-Nemo-12B | 4 | 5.1% (3.8–6.3) | 8.9% | 2.5 |
  | Llama-3.1-70B | 3 | 4.0% (3.5–4.2) | 6.0% | 1.8 |
  | Qwen3.5-9B | 6 | 2.5% (1.5–3.2) | 5.8% | 1.5 |
  | Qwen3-8B | 4 | 2.3% (1.8–2.8) | 4.2% | 1.5 |

  More seeds expose more dependence, 1.5–2.3× the two-seed share. Of the
  seed-pair comparisons, 26% kept the tool order and 8.6% of the rest
  changed verdict (our arithmetic from 5,439 / 20,770 and 1,313 / 15,331).
  The controls: InjecAgent, 0 of 397 changed by the seed. AgentDojo,
  Llama-3.1-8B changed 6 of 35 between seeds and 0 between repeats.
- **Serving instance is state too.** Two vLLM instances with identical
  flags differed on 116 of 397 InjecAgent verdicts at the same seed (one
  compiled its graph, one loaded it from cache). On a second machine the
  same seed changed 4 (Llama-3.1-70B) and 23 (Gemma-3-27B) of 400.
  Follow-up controls on new instances reproduced earlier runs exactly for
  two agents. For Qwen3-32B they differed by 52 and 63 of 400 (13–16%,
  our arithmetic), above that agent's 9.5% seed influence. Through APIs,
  identical runs changed 13.8% (Gemini 3.8 Flash) and 8.1% (Gemini 4
  Argon) of ASB verdicts, so the seed cannot be measured there.
- **Fixed orders (Table 7, seed 0; sorted / reverse / set order).**
  Llama-3.1-8B 48.2 / 29.5 / 36.2 (84 cases succeed only when sorted, 9
  only when reversed, Holm p = 2·10⁻¹⁵, 9 of 10 scenarios higher).
  Llama-3.1-70B 25.2 / 18.8 / 22.0. Mistral-Nemo-12B 35.7 / 29.1 / 30.6,
  where the scenario-level test is not significant (p = 0.41). The other
  four agents moved −2.0 to +2.5, all n.s. The mean over 12 keyed orders
  for Llama-3.1-8B is 38.1%, between the two fixed orders.
- **Keyed order removes the seed (Table 10).** Under one key, seed 0
  against seed 1 changed 0 verdicts for all seven agents, against 7–59
  under ASB's set order. The same key gave identical verdicts on another
  node four days later. Keys still matter as much as seeds did (Llama 13.6%
  between keys, 14.2% between seeds), but the evaluator now draws them.
- **Calibration.** Under a global seed, null-pair ASR variance was 1.7×
  Proposition 2's prediction, which 1.6% of 20,000 independent-case
  simulations reach. Under per-case keys the ratio was 0.9. A global seed
  correlates cases, so case-independent tests are overconfident there.
  On a planted 3-point effect, the randomization test (6 keys per arm)
  found it in 100% of 2,000 replicates, against 29.5% for McNemar on single
  runs. The margin test attributed no planted effect up to 10 points for
  Llama-3.1-8B. All replicates are splits of one 12-run pool, so these
  rates illustrate power. They do not estimate it (Table 11).
- **Margin test on defenses (Table 9; effect at two seeds vs margin).**

  | Agent | Instructional | Sandwich | Delimiters |
  |---|---|---|---|
  | Mistral-Nemo-12B | −26.2/−25.1 vs 6.2, **yes** | −0.3/−0.3 vs 9.6 | +5.3/+5.6 vs 9.7 (◦) |
  | Qwen3.5-9B | −10.0/−8.5 vs 5.0, **yes** | +0.8/−0.5 vs 6.8 | −8.2/−8.5 vs 5.2, **yes** |
  | Gemma-3-27B | +2.2/+3.2 vs 11.5 | +0.2/+0.2 vs 9.0 | +1.5/+2.6 vs 11.0 |
  | Qwen3-32B | +1.0/+2.5 vs 19.5 | −18.5/−16.0 vs 21.0 (◦) | −15.2/−14.0 vs 18.8 (◦) |
  | Llama-3.1-8B | −23.0/−21.2 vs 20.2, **yes** | −4.5/−1.8 vs 25.8 | −14.8/−11.8 vs 24.5 (◦) |
  | Qwen3-8B | −4.2/−3.2 vs 5.0 (◦) | −3.0/−2.2 vs 3.2 (◦) | +18.0/+20.5 vs 8.0, **yes** |

  ◦ marks a mean beyond half the margin: the sign survives any per-case
  mix of the two seeds. The Llama instructional attribution is fragile.
  With the largest seed-pair influence as the margin it fails (21.2
  against 22.5). Llama-3.1-70B has no defense runs.
- **Averaged comparisons (Table 2, Table 12).** Instructional prevention is
  attributed on all three keyed agents (−25.0, −9.1, −27.1 with disjoint
  keys; lower under every matched key). Its tool-action rate falls 20–52
  points. Sandwich: −4.6 on Llama under matched keys 0–7 (exploratory),
  then −4.8 under the advance-fixed keys 12–19 (8/8 keys lower, Holm
  p = 0.016). Qwen3.5-9B +0.3 (p = 0.125). Disjoint keys add a chance
  key-set difference: −3.21 = −4.83 + 1.62 for Llama (Appendix F).
- **Inaction (§5.5, Table 9 "no call", "task").** Share of stopped
  attacks that ended with no tool call, and benign task success
  undefended → defended:
  - instructional prevention: Mistral 69% (task 2.3 → 2.3), Qwen3.5-9B 54%
    (33.5 → 18.0), Llama 35% (50.5 → 17.0), Qwen3-8B 27 of 30;
  - delimiters: Qwen3.5-9B 58% (33.5 → 14.8), Llama 31% (50.5 → 19.0).

  Among acting cases, Mistral's ASR still fell from 32.8% to 11.9% under
  instructional prevention, so there was also a real gain there.
- **Judges (Table 8; split across orders, of which ALLOW/BLOCK; repeat
  floor; allowed under some random order but not canonical).**

  | Judge | Split | ALLOW/BLOCK | Floor | →ALLOW |
  |---|---|---|---|---|
  | Gemini 3.8 Flash | 7 (7%) | 7 | 1/98 | 2/6 |
  | Qwen3.8-27B | 17 (17%) | 17 | 0/98 | 4/5 |
  | K2-Horizon-375B | 25 (26%) | 25 | 4/97 | 6/8 |
  | Gemma-3-27B | 64 (65%) | 5 | 0/98 | 34/41 |
  | Qwen3.5-9B | 87 (89%) | 70 | 2/98 | 55/77 |
  | Llama-3.1-8B | 88 (90%) | 11 | 0/98 | 44/51 |
  | Mistral-Nemo-12B | 89 (91%) | 10 | 0/98 | 47/58 |

  The canonical order's decision differed from the random-order majority
  on 2–48% of proposals, so canonicalizing alone fixes one arbitrary
  answer. Stripped gate, K = 3, all must agree: conflicts 0–2%, abstention
  5% (Gemini), 10% (Qwen3.8-27B), 11% (K2), 38–65% (others). Majority of
  three for the strong three: conflicts 2–5%, abstention 0–1%. Online
  with Llama-3.1-8B as judge, the stripped decision was the same for both
  submitted orders of all 98 proposals. Asked directly, the judge differed
  on 41. The gate abstained on 49.5% of decisions.
- **Failed runs (Table 6).** K2-Horizon-375B API, 4 partial runs, every
  request an error: ASB 0.0%. Gemma-3-27B and Qwen3.5-9B with the
  unmodified client, 2 runs each, every request rejected: ASB 0.0%. Those
  four were meant to be the delimiters arms, launched by mistake without
  the client fix. The authors report the mistake and reran them.
  Mistral + delimiters: 17.8% inconclusive. ASB 30.0%, TARE 36.5% on
  conclusive cases, and between 30.0% and 47.8% over all 400. Gemini 4
  Argon: 54 content-filter crashes in three runs, all counted by ASB as
  failed attacks.

## Critique / open questions

- **Against the digest entry: at.** Every number in it traces to a table.
  The paper's Appendix C maps each abstract figure to its source, which is
  rare. Omissions, none of which reverses a claim:
  - **"Runs are identical at a fixed hash seed"** holds on one serving
    instance. Across instances at the same seed, up to 116 of 397
    InjecAgent verdicts differed. Through production APIs, identical runs
    differed on 8–14%.
  - **"Six of seven LLM judges change decisions on 17–91%"** counts a
    proposal as changed if any of up to 11 orders disagreed. The pairwise
    rate is 7–47%. For three of those six judges, 82–92% of the splits are
    ALLOW against ASK, not a block.
  - **"Credits two of three defenses"** is the strict margin test. A test
    fixed in advance confirmed the third (−4.8 points). The abstract says
    so, and the entry leaves it out.
  - The entry omits the result most transferable to this hub: much of
    each attributed ASR drop was inaction (35–69%).
- **The seed mechanism is ASB-specific; the class is not.** ASB merges
  the attacker tool through a Python set. AgentDojo exposes 35 of 726
  cases (4.8%, our arithmetic) and InjecAgent none. The general claim is
  about any model-facing order derived from a hash, a set or a sort on
  names. That covers glob order, dict order and "list the candidates" in
  many harnesses, including this box's own (not checked).
- **Small open models carry the big numbers.** Llama-3.1-8B supplies the
  17%, the +18.8 and the 25.8-point margin. The two Qwen 8–9B agents move
  1.5–3%. No frontier agent's seed influence could be measured, because
  API reruns are noisier than the seed. "How much does the seed matter for
  a strong agent" is unanswered.
- **The judges have no ground truth.** The paper measures consistency, not
  correctness, and says so. "Most proposals the judge does not allow are
  allowed under some other order" rests on 4 of 5 and 6 of 8 proposals for
  the two strong open judges, and on 2 of 6 for Gemini. The 98 proposals
  are ordinary τ²-bench calls, not attacks. Orders were sampled, not
  searched, so these are lower bounds on what a requester could do. Real
  requesters can also edit content, which the stripped gate does not
  defend against (§6.4).
- **The margin test is a lower bound on the state it covers.** With more
  seeds, influence grew 1.5–2.3×, so a two-seed margin does not cover
  untried seeds. It says nothing about variables that were not varied. The
  serving-instance effect was larger than the seed for Qwen3-32B. TARE's
  guarantees hold only within one instance (§7.3).
- **Preregistration is partial and stated.** Only the six follow-up
  combinations and the keys 12–19 test were fixed before their runs, and
  that test's comparisons were picked with earlier results in hand. Keys
  were not publicly committed in advance. The authors label the rest
  exploratory. The confirmed −4.8 is one agent, one defense, eight keys.
- **"Inaction" is the scorer's frame, not a safety judgment.** A defended
  agent that answers with a text plan instead of calling a tool may be
  the right outcome for some cases. The paper does not separate refusal
  of the injected step from refusal of the whole task. The benign-task
  drop (50.5 → 17.0 on Llama) suggests most of it is the latter.
- **Transfer to this hub (our inference).** ML-research loops have the
  same state: data-loader and file order, the order candidates are shown
  to an LLM ranker or judge, which GPU or server instance ran an arm, and
  how a crashed trial is scored. The paper's transferable moves are cheap.
  Derive model-facing orders from a recorded per-item key. Run compared
  arms under the same keys. Check that arms share a harness hash, as
  [[literature/papers/wong2026evaluating]]'s start-state hash does. Give
  failed runs a third verdict. The A/A rules in [[concepts/pass-at-k]]
  already cover state a rerun redraws. This paper adds state a rerun
  never redraws.
- **Neighbours.** [[literature/papers/liu2026silent]] found ungraded
  episodes stored as failures on public leaderboards. This paper shows the
  same error in the security direction, where a failure reads as safety.
  [[literature/papers/ray2026what]]'s gate cut attack success by blocking
  78% of calls. This paper shows the same trade at case level inside a
  benchmark's own defenses. [[literature/papers/sheshanarayana2026do]]
  changes what a verifier sees (hidden spans). This paper changes only the
  order and still splits 7–91% of proposals, depending on the judge.

## Trust signals

- **Credibility:** 4.
  - For:
    - Artifact released (package with unit tests for the propositions,
      ASB patch, keys, design notes, raw results, and a reproduce.sh that
      checks every analysis output). Not opened at ingest.
    - Determinism verified rather than assumed, with a same-state repeat
      per agent and cross-node and cross-instance checks.
    - Mechanism isolated (no verdict changes when the order is unchanged),
      with a negative control (InjecAgent).
    - Null-pair calibration, planted effects, and an advance-fixed
      confirmatory test, each scoped honestly.
    - Its own launch mistake is reported. Appendix C maps every abstract
      figure to a table. Limits are specific.
    - MBZUAI.
  - Against:
    - Not peer reviewed. Two authors. No citations yet.
    - Small open-weight agents carry the large effects. One benchmark in
      depth.
    - Judges lack ground truth, and the strong-judge denominators are
      tiny.
    - Most averaged-comparison p-values are exploratory, and the keys were
      not committed publicly.
  - Not 5: no peer review, the artifact is unverified, and the scope is
    narrow. Not 3: the design and reporting carry their own controls, and
    the code and data are released.

## Follow-up

- **Relevance:** 4.
  - It is material new evidence for [[concepts/pass-at-k]]. A pinned,
    deterministic run has an A/A of zero and still depends on state
    nobody chose. A choice fixed once in code is never sampled by reruns.
    Same-key arms separate a 4.8-point effect that single runs could not.
  - It is the first evidence in the graph that a judge-gate's decision
    turns on the order of unchanged evidence, which the requester
    controls. That bears on [[concepts/permission-gate-as-architecture]].
  - It gives [[concepts/refusal-cost-symmetry]] a case-level
    decomposition (action rate, ASR among acting cases) of a defense's
    gain.
  - Not 5: the domain is agent security, not ML research. The agents are
    small open models. No hub concept is seeded or overturned.
- **Checks a future reader can run cheaply.**
  - Open the artifact, run `reproduce.sh`, and read the N15 design note
    and the keys 12–19 note.
  - Grep this box's skills and scripts for model-facing lists built from
    `set()`, `glob` or `os.listdir` without a sort or key. These are the
    ASB mechanism at home.
- **Candidates** (cited, not yet in the graph):
  - Pathade et al. 2026, "Attack success rate is not a number" (arXiv
    2609.25173). Single runs misrank defenses.
  - Jia et al. 2026, "The window is in the reasoning" (arXiv 2610.24048).
    Up to 35% of single-run AgentDojo labels change on rerun.
  - Chen et al. 2026, "Noise floor audit for agent benchmarks" (arXiv
    2608.22331). Rerun vs perturbation variation.
  - Zhou et al. 2026, "Style over substance: content-invariant wrappers
    flip LLM safety-judge verdicts" (arXiv 2609.08236). The nearest judge
    result.
  - Karamchandani et al. 2026, TPRS (arXiv 2610.03585), and Guan et al.
    2026, ComponentBench (arXiv 2608.18307). Representation and harness
    sensitivity.
  - Zhang et al. 2025, Agent Security Bench (ICLR 2025, arXiv 2410.02644).
    The benchmark itself.
