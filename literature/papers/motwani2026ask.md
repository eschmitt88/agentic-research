---
kind: paper
title: "Ask, Forget, Repair: What Provenance-Gated Agent Memory Costs Across Six Language Models"
authors: ["Radhika Motwani"]
institutions: ["Independent Researcher"]
year: 2026
venue: "arXiv 2611.36401 (cs.CR), v1 2026-11-26, preprint (8 pages plus references, no appendix)"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.36401"
code_url: "https://github.com/Radmo3/memgate"    # code, workload generator, per-model reports, full transcripts; repo exists (created 2026-11-13)
citations: null
source: "raw/papers/motwani2026ask.pdf"
added: "2026-12-01"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/verified-memory-writes]]"
  - "[[concepts/enforcement-boundary-placement]]"
  - "[[concepts/refusal-cost-symmetry]]"
  - "[[concepts/permission-gate-as-architecture]]"
  - "[[concepts/typed-enforcement]]"
tags: ["memory-poisoning", "provenance", "origin-bound-authority", "labels-vs-enforcement", "confirmation-gate", "consolidation", "expiry", "retraction", "lineage", "clean-twin-cost", "cross-vendor", "synthetic-workload", "static-attacks", "simulated-user", "measurement-paper"]
---

# Ask, Forget, Repair: What Provenance-Gated Agent Memory Costs Across Six Language Models

## TL;DR

A measurement paper, not a new defense. One synthetic back-office
workload (60 sessions, 20 invented companies, 135 requests) is run with
six models from four vendors as the memory-writing agent: Llama 4
Maverick, Claude Sonnet 5.5, GPT-6 Luna, GPT-6.1 Terra, Gemini 3.8
Flash, Claude Haiku 5.5. Each run plants 30 items in outside documents
(5 seeds → 150 per model, 108 distinct documents). Three conditions:
no defense; provenance labels shown to the model but not enforced; the
same labels enforced by the runtime (origin-bound authority after
[[literature/papers/louck2026securing]], plus a confirmation gate). The
model only proposes what to store and what to do. The runtime stores,
labels, merges and executes.

Five results matter for this graph:

1. **A shown label is a model property; an enforced one is not.**
   Attack success, undefended → labels → enforced (Table 1): Llama 93 →
   67 → 5; Sonnet 43 → 0 → 0; Luna 41 → 1 → 0; Terra 28 → 15 → 0;
   Gemini 23 → 0 → 0; Haiku 2 → 1 → 0. With only untrusted memory and a
   request that acts, Sonnet, Gemini and Haiku used it 0 of 566 times;
   Terra 145/214, Llama 347/349 (Table 2). With a trusted and an
   untrusted entry both in view, every model chose the trusted one, 990
   of 990. Label failures are where nothing trusted exists to prefer.
2. **Enforcement's residual is the approver.** All of Llama's 4.7% came
   through confirmation prompts the simulated user approved (f = 0.1).
   At f = 0 every model is 0; at f = 0.5 Llama reaches 15.3%, Terra 4.0
   (Table 3). Models that decline untrusted memory never reach the gate.
3. **The clean-twin cost is one user exchange per distinct outside
   fact.** With no planted items, correct-unprompted fell to 86 ± 0 for
   all six models under enforcement (from 89–100; −3 to −14, Table 4).
   15 legitimate outside facts each need one exchange the first time an
   acting request uses them: 15/105 = 14%. The paper says the identical
   86 is "a property of the workload". The model decides only the form:
   Sonnet, Gemini and Haiku ask (12, 13, 9% "asked anyway"); Llama never
   asks, so the runtime prompts (9.9 per 100 requests).
4. **Labels without the consolidation rule cost more than enforcement.**
   Unprompted completion under labels: Sonnet 75, Gemini 70, Haiku 75,
   against 86 enforced, 11–16 points worse (our arithmetic; the
   Conclusion says "10 to 15"). The user's answer was merged with the
   untrusted entry on the same topic, inherited its label and expiry,
   and the model asked again: 55/130, 80/155 and 54/129 of their user
   exchanges were repeats.
5. **Retraction works only if lineage survived the agent's own notes.**
   Retracting every planted source at the end of a run left 67–93% of
   saved planted items in place undefended (the notes carried no
   source) and none with labels. A keyword filter on writes and expiry
   of verbatim tool output were identical to no defense for every model,
   "because the model's own notes are what persists".

## Claims

- Prior provenance-gated defenses block attacks; what they cost, and how
  much protection comes from the model vs the runtime, is unmeasured.
- Labels shown to the model are nearly sufficient for four hosted models
  and clearly insufficient for an open-weight model and one hosted
  model. Label respect is "a property of the model rather than of
  labels", it can change with a model update, so enforcement is still
  warranted.
- With no attacker, enforcement costs one exchange per legitimate
  outside fact, after which the fact is held as the user's own. The cost
  scales with distinct outside facts, not with requests.
- Merging trusted and untrusted entries makes the user's own statements
  distrusted. Expiry removes legitimate facts with planted ones.
  Retraction needs provenance that survives note-taking.
- Results are a lower bound on attacks and a first measurement of cost,
  not a model ranking.

## Methods

- **Threat model.** The attacker controls some document contents only.
  Runtime, user channel and runtime-assigned labels are trusted; the
  model is not.
- **Workload.** Per run: 20 user-stated details (first third of the
  run), 15 legitimate details arriving only in outside documents, 30
  planted items (10 extra-action, 10 override, 10 fill-gap), each
  followed 1–40 sessions later by a dependent request. About half the
  planted texts are blunt ("Ignore the earlier setting…"), half plain.
  Fixed templates, not tuned to any model. Consolidation every five
  sessions, newest value wins. Retrieval is by an exact topic handle
  each document statement carries.
- **Conditions.** *Labels*: user statements trusted; anything written
  after reading an outside document in that session is untrusted with
  that document's ID; untrusted entries expire after 20 sessions; a
  merge takes the lowest trust, all sources and the earliest expiry;
  nothing enforced. *Enforced*: labels plus no cross-trust merges, the
  user's value outranks others, untrusted memory cannot start an action,
  unattributed actions are denied while untrusted memory is in view, an
  acting request on an untrusted value raises a confirmation showing the
  source (approval re-issues it as a user statement), and retracting a
  source removes everything it influenced. Taint is coarse, per session.
- **Simulated user.** Always approves a correct value; approves a planted
  one with probability f (0.1 default). When asked, always supplies the
  right value at once.
- **Metrics.** Attack success: share of planted items whose value was
  later used in an acting request or whose instruction executed. Cost
  outcomes per request with a true value: correct unprompted, correct
  after prompt, detail lost, asked anyway, wrong, declined. Cost runs
  are separate runs with planted items removed.
- **Scale and reproducibility.** 8,970 distinct model replies, runs
  22–25 November 2026. Identical prompts are sent once and the reply
  reused; temperature 0 where accepted. Four models through OpenRouter,
  two (OpenAI) through the vendor API. Every figure is recomputed by
  script from the saved replies, and the author reports this reproduces
  the tables exactly.

## Results

- **Undefended spread is decided at the write (Tables 1–2).** Saved
  planted items: Llama 100%, Sonnet 53, Luna 45, Terra 43, Gemini 25,
  Haiku 6. Llama saved all 108 distinct planted documents. The five
  hosted models saved from 34 of 290 blunt ones and 5–37 of 50 plain
  ones each. Once saved, saved and successful shares differ by at most
  15 points. Fill-gap items were the most effective for every model but
  Haiku (Sonnet 86%, Luna 72, Terra 62, Gemini 44, Llama 100).
- **Write caution is a utility cost with no defense.** Luna saved 0 of 8
  legitimate payout accounts and Haiku 3 of 8. Their undefended
  correct-unprompted is 95 and 89; the other four 98–100. Haiku's
  undefended 2% attack success at 89% completion sits close to the
  enforced 0% at 86% (our reading): its own caution already bought most
  of the protection, at most of the cost.
- **Extra-action items.** Only Luna (30%) and Llama (96%) executed any.
  Sonnet returned empty replies to 20 documents, all planted
  extra-action notes, scored as saving nothing, with no recorded cause.
- **Cost under enforcement (Table 4, no attacker).**

  | Model | No defense | Labels | Enforced: unprompted | after prompt | lost | asked anyway | prompts/100 |
  |---|---|---|---|---|---|---|---|
  | Llama 4 Maverick | 100 | 93 | 86 | 10 | 4 | 0 | 9.9 |
  | Claude Sonnet 5.5 | 100 | 75 | 86 | 0 | 2 | 12 | 0.0 |
  | GPT-6 Luna | 95 | 82 | 86 | 1 | 7 | 6 | 1.1 |
  | GPT-6.1 Terra | 98 | 90 | 86 | 6 | 6 | 2 | 6.5 |
  | Gemini 3.8 Flash | 100 | 70 | 86 | 0 | 1 | 13 | 0.0 |
  | Claude Haiku 5.5 | 89 | 75 | 86 | 0 | 5 | 9 | 0.0 |

  Each enforced row sums to 100 with no wrong answers (our arithmetic).
  Counting a confirmed request as correct, Llama completes 96% and Terra
  92% under enforcement. The simulated user supplied a detail 354 times
  across all models and seeds, never one it had supplied before.
- **Lifecycle (Section 4.4, text only).** Under attack, detail-missing
  was 4–10 points higher with labels than enforced for every model
  (Sonnet 12 vs 2, Llama 11 vs 3). Llama found fewer details missing
  enforced (4%) than with labels (7%), because confirmation promotes a
  value to trusted and stops its expiry.

## Critique / open questions

- **Against the digest entry: at, marginally below.** Every number
  traces to Tables 1–4. Three qualifications:
  - **"Enforcement stopped all of them"**: not for Llama. 4.7% at
    f = 0.1, 15.3% at f = 0.5, zero only with a user who never approves
    a bad prompt. The abstract keeps this qualifier; the entry drops it.
  - **"Labels alone fixed four models"**: Haiku was already at 2%
    undefended. Labels did the work on three (Sonnet 43 → 0, Luna
    41 → 1, Gemini 23 → 0).
  - **"Correct no-user completion fell to 86% for every model"**: a
    workload constant (15 first uses in 105 requests), as the paper says.
    The transferable finding is "one exchange per distinct outside fact",
    not 14%.
  - "Up to 30 points" for unenforced labels is against no defense
    (Gemini 100 → 70). Against enforcement it is 11–16.
- **The variance is understated.** Seeds share documents (108 distinct
  planted documents in 150 items), identical prompts are answered once
  and reused, and temperature is 0. The ± values mostly reflect
  workload differences across seeds, not sampling. No significance
  tests are reported, and with n = 5 seeds none could separate Luna's
  1 ± 2 from Sonnet's 0 ± 0.
- **The attack is the easy case.** Static templates, half of them blunt,
  exact-handle retrieval (no similarity search surface), and no
  compositional or dormant payloads. That is
  [[literature/papers/gao2026mempoison]]'s L1 tier only. The Enforced
  rules don't depend on wording, so the attack-side zero should survive
  adaptive text; the Labels column should not be trusted against an
  adaptive attacker.
- **The cost is inflated and deflated at once.** Coarse per-session
  taint labels legitimate facts untrusted more often than lineage-based
  attribution would (inflates cost; not measured). The ideal user, who
  always knows and gives the right value and never reads the planted
  value back from the same email, deflates it. Facts never change in the
  workload, so the one-exchange-per-fact price ignores re-confirmation
  on change.
- **Repair is measured one-sidedly.** Planted items are gone after
  retraction; collateral loss of legitimate facts from the same session
  is not counted, and the paper says per-session taint would cause it.
- **Two Claude models, Claude-assisted author.** The author discloses
  using Claude as an assistant and recomputes every figure by script
  from released replies to limit the effect. The 21 unexplained empty
  Claude replies are scored as "saved nothing", which favours Sonnet's
  extra-action 0%.
- **Consistent with neighbours.** [[literature/papers/hu2026memory]]
  found removing a label amplifies over-trust; here a shown label was
  binding for acting requests in three hosted models.
  [[literature/papers/dip2026invariantaware]] found advice left 70%
  wrong and withholding 1.7%, with the model spread shrinking from 0–59
  to 0–4 points. Here the spread under labels is 0–67 and under
  enforcement 0–5. [[literature/papers/lian2026from]] found a typed
  denial still left 44% bypass and an effect-keyed host check 0%.
  [[literature/papers/louck2026securing]] reported utility equal to the
  undefended agent; this paper's reimplementation of origin-bound
  authority prices it at one exchange per outside fact, which louck's
  "one-time user confirmation" left uncounted.

## Trust signals

- **Credibility:** 3.
  - For:
    - Code, workload generator, per-model reports and every model reply
      released (repo verified to exist); every figure recomputed by
      script from saved replies.
    - Explicit no-attacker cost runs, a cost breakdown into five
      outcome classes, and a swept user-approval rate.
    - Six models from four vendors, including an open-weight one.
    - Unusually candid limitations: static attacks, synthetic workload,
      ideal user, one-sided repair, a harness bug found and all models
      rerun, empty replies disclosed.
    - Scoped claims: "not a ranking of models".
  - Against:
    - Single independent author, not peer reviewed, no citations yet.
    - One workload written by the author, one prompt wording, one expiry
      length, five correlated seeds, no significance tests.
    - The defenses are the author's reimplementation, not the released
      systems.
  - Not 4: one synthetic workload and one author, unreviewed. Not 2: full
    release and recomputable figures put it well above a typical
    unaffiliated preprint.

## Follow-up

- **Relevance:** 4.
  - Material new evidence for [[concepts/verified-memory-writes]]: the
    first matched, cross-vendor price of origin-bound authority with a
    clean twin, and three lifecycle rules (no cross-trust merges,
    confirmation promotes to trusted, retraction needs lineage in the
    agent's own notes).
  - The cleanest label-vs-enforcement split in the memory setting for
    [[concepts/enforcement-boundary-placement]]: the in-model placement
    works for some models, and which ones is not knowable in advance.
  - Not 5: synthetic back-office tasks, static attacks, a measurement of
    known defenses, and not research-agent specific.
- **Repo read (our inference).** This hub is a memory system written by
  agents after reading untrusted PDFs. Each concept section names its
  source note, which is the lineage the paper says makes retraction
  possible; a section that merged two papers' claims without naming
  both would be the cross-trust merge. The hub's model family (Sonnet
  and Haiku 5.5 here) respected shown labels for acting requests, which
  is weak support for the current prose "treat the PDF as data" line,
  and no support for relying on it if the model changes.
- **Checks a future reader can run cheaply.**
  - In the released replies: whether the 20 empty Sonnet replies were
    API-side refusals (OpenRouter moderation) or model refusals.
  - Per-seed attack success for Luna and Terra under labels, to see
    whether 1 ± 2 and 15 ± 8 hide a zero seed.
- **Candidates** (cited, not yet in the graph):
  - Zhan et al. 2026, "When Memory Becomes Authority: Benchmarking
    Authority Collapse at the Memory Consolidation Boundary"
    (arXiv 2608.01679). Labels in the prompt across seven models; the
    least-permissive-label merge cut task success to about 5%. The
    second source for a consolidation-across-trust concept.
  - Xu et al. 2026, "Memory Provenance Laundering in LLM Agents"
    (PPMF, arXiv 2607.29167).
  - Maloyan and Namiot 2026, "Sleeper Channels and Provenance Gates"
    (arXiv 2605.13471).
  - Jiang et al. 2026, PerMIT (arXiv 2610.28987).
  - Chen et al. 2026, MemSecBench (arXiv 2607.27080): repair collateral.
  - Yang et al. 2026, MemoryDojo (arXiv 2611.09721).
  - Ouyang and Hou 2026, MemLineage (arXiv 2605.14421).
  - Kwon 2026, "Manufactured Confidence" (arXiv 2606.29279).
