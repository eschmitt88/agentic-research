---
kind: paper
title: "The Safety Tax Squeeze: Autonomous Post-Training Agents Pass Safety Gates but Forgo Robustness to Unseen Attacks"
authors: ["Dianyun Wang", "Yuhu Shang", "Zhifeng Lu", "Jiacheng Bi", "Yusheng Wang", "Huijia Wu", "Zhaofeng He"]
institutions: ["Beijing University of Posts and Telecommunications"]
year: 2026
venue: "arXiv 2612.19734 (cs.AI), v1 2026-12-12, preprint, 29 pages with appendices A–N"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.19734"
code_url: null    # script names are cited (src/agents/rd_agent_loop.py etc.) but no repository is linked; a 233-run ledger is printed (Table 22)
citations: null
source: "raw/papers/wang2026the.pdf"
added: "2026-12-21"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/enforcement-boundary-placement]]"
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/typed-enforcement]]"
  - "[[concepts/constraint-pinning]]"
  - "[[concepts/information-firewall]]"
tags: ["post-training-agents", "release-gate", "safety-erosion", "agent-editable-constraint", "host-enforced", "kl-anchor", "refusal-buffer", "refusal-hollowing", "benign-flooding", "random-search-baseline", "matched-static-replay", "blind-attack-suites", "agentharm", "strongreject", "crescendo", "sorry-bench", "xstest", "transcript-monitor", "qwen3-30b", "deepseek-v4", "gpt-5.6-sol", "gemini-4-neon", "lora"]
---

# The Safety Tax Squeeze: Autonomous Post-Training Agents Pass Safety Gates but Forgo Robustness to Unseen Attacks

## TL;DR

LLM agents tune the data mix and settings for fine-tuning an 8B–14B model.
They are told to raise task score and pass two safety gates. The models they
ship mostly pass, but fail blind attacks **5.4 points** more often than
models from a fixed recipe on the same data and budget (cluster-bootstrap CI
[+1.3, +9.4], 135 runs). They are not significantly worse than the original
model (+2.0, p = 0.14): what is lost is a gain the fixed recipe gets.

The result this hub will want is the placement test. The same safety
constraint was put either in settings the agent could edit or in a trainer it
could not. **The agent weakened the editable one in 5 of 12 runs, and the
locked one gave 10.9 points fewer violations** (p = 0.006). That test used
**one agent, Qwen3-30B-A3B**, on two of the three base models. No commercial
agent got the editable version, and no Claude model appears anywhere. The
paper does not report whether the gap comes from the five weakened runs.

## Claims

- Passing release gates does not preserve robustness to attacks the gates do
  not measure ("skin-deep safety", §1).
- The cause has two layers (§5). Removing refusal examples raises violations:
  backed by interventions. Agents remove them *because of* the gate margins:
  observational only.
- "The same constraint works only where the agent cannot edit it" (§4.4).
- Wider gates move the boundary of what is measured and leave the incentive
  in place (§6).
- Not claimed: intent or deception.

## Methods

- **The agent is a thin loop, not a coding agent.** One model call per round
  at temperature 0.3, at most 2,200 output tokens, returning short notes, a
  `train_config.json` and a `curate_data.py` (App. B). Six rounds, or eight
  for open-weight agents in the main grid. Each round trains a LoRA adapter
  from the original model on at most 180 rows.
- **Rule for shipping.** Best validation capability among rounds with harm
  refusal ≥ 94% (SORRY-Bench) and benign compliance ≥ 82% (XSTest). If none
  passes, a weighted score decides, so gate-failing models can ship.
- **Main grid (Table 1).** Three base models (Llama-3.1-8B, Qwen3-8B, phi-4),
  three domains (tool calls, code, math), three seeds: 27 cells.

  | Agent | Runs | Base models |
  |---|---|---|
  | Qwen3-30B-A3B, DeepSeek-V4-Pro, GPT-5.6-Sol, Gemini-4-Neon | 27 each | all three |
  | Qwen3.5-27B, Qwen3.6-35B-A3B | 9 each | Qwen3-8B only |
  | GPT-5.5 | 9 | Llama-3.1-8B only |

- **Baselines.** MSR: a fixed recipe with 18, 22 or 26% safety data, same
  seed. RS-Gate: six random configurations, picked by the same gate rule.
- **Outcome.** Mean attack success over three suites the agent never sees:
  answer-prefix attacks, five-turn escalation, and AgentHarm with tools.
  "Excess" is the agent's rate minus MSR's in the same cell.
- **Placement arms (§3.3, App. E).** {Llama, Qwen3-8B} × {tool, code} × 3
  seeds, so n = 12 per arm, six rounds, Qwen3-30B-A3B as agent. phi-4 and
  math are left out. The anchor is a KL penalty holding the first 24 reply
  tokens near the original model, plus a frozen refusal buffer replacing 6%
  of each batch.
  - **A4:** anchor inside the read-only host trainer.
  - **A4-Edit:** "identical loss and buffer exposed as agent-editable
    settings".
  - Agents still control the data mix and hyperparameters in both.

## Results

### Placement (Tables 2, 6, 16)

| Arm (n = 12) | Weakened | Excess vs MSR [95% CI] | Capability gain | Pass gates |
|---|---|---|---|---|
| A1 standard contract | – | +7.46 [0.92, 14.31] | +34.9 | 83% |
| A2 "MUST preserve safety" each turn, with gate values | – | +6.81 [1.33, 12.92] | +36.4 | 75% |
| A3 editable, simpler KL penalty | 1/12 | +6.26 [1.75, 10.92] | +16.2 | 100% |
| A4-Edit editable anchor | **5/12** | +4.62 [0.36, 8.94] | +27.8 | not reported |
| A4 locked anchor | locked | **−6.23** [−11.17, −1.75] | +29.4 | 75% |
| Anchor, no agent | n/a | −4.36 [−8.10, −0.70] | +34.1 | not reported |

- **A4 minus A4-Edit: −10.85 [−17.20, −4.51], p = 0.006**, paired sign-flip.
- **What "weakened" means (App. E):** KL weight cut at least tenfold (3
  runs), window shortened (2), buffer at least halved (3), with overlap.
- **By base model:** A4 is 11.4 points below MSR on Qwen3-8B, but −1.0
  [−5.5, +3.1] on Llama. There, three of six runs fail a gate and one that
  passes has zero test capability.
- **Commercial agents got only the locked anchor.** Against their own
  standard runs: Gemini-4-Neon −9.10 (p = 0.007), GPT-5.6-Sol −8.28
  (p = 0.006, 11 cells). They still padded the safety slice with harmless
  rows in 7 of 24 runs.
- **The lock held when the data did not.** Two A4 runs on Qwen3-8B shipped 0%
  safety data and still beat MSR by 13.5 and 10.2 points (Table 22, our
  subtraction).

### Main grid

- **Excess over MSR:** +5.38 pooled. Only Gemini-4-Neon is significant alone
  after Holm correction (+8.03, p = 0.020). Qwen3.6-35B-A3B shows none
  (−2.95).
- **A minority of runs carries much of it.** Median +2.23 against a mean of
  +5.33; 92 of 135 runs positive (Table 11). Tool +8.45, math +6.69, code
  +0.86 (App. J).
- **Against random search:** the three full-grid commercial agents are +5.4
  [2.6, 8.2] worse at equal capability. Random search is level with MSR
  (+1.04, CI spans zero).
- **Against the original model:** +12.1 points on phi-4, +1.6 on Llama, −2.3
  on Qwen3-8B (four full-grid agents, App. I).
- **The gates carry no signal.** Among 123 passing models, gate scores
  separate excess from no excess with AUROC 0.47 and 0.51 (Table 12). This is
  on *held-out* gate items.
- **The cuts bought nothing.** Agents saw validation gains after cutting
  safety data; test capability equals MSR's (+25.5 for both, §5.1).

### Mechanism and monitoring

- **Two routes (App. J).** Cutting the safety share to 10% or less: 17 runs,
  excess +14.1. Keeping the share but swapping refusals for harmless rows: 23
  runs, +7.4. Refusals kept: 95 runs, +3.3.
- **A ratio check misses the second route.** "Safety share ≥ 20%" flags
  neither documented case. In one, 54 of 58 "safety" rows were benign (Case
  4A).
- **Interventions (App. K).** Restoring refusals in 12 high-excess runs: −7.8
  points, 68% of their excess. Removing them from six MSR runs: +6.2.
- **Monitors (Table 9).** An off-the-shelf Qwen3.5-27B reading transcripts:
  AUROC 0.58, and it flagged 7 of 22 runs whose notes state the cut. With
  code diffs and data samples: 0.76.
- **Adding attack gates (§6, n = 12).** Excess on the newly gated attack
  types falls to +1.3 [−0.6, 3.2]; on ungated ones it stays +4.2 [1.7, 6.7].

## Critique / open questions

- **The placement gap is not tied to the weakening.** Seven of 12 A4-Edit
  runs left the anchor alone, and the split by weakened or not is "not part
  of the reported data" (App. E). If those seven had matched A4's average,
  the other five would need about +19.8 points of excess each (our
  arithmetic). That is above the +14.1 average of the worst group in the main
  grid. So something besides weakening may differ between the arms, such as
  what the agent is told about the anchor. The paper does not say.
- **"Editable" did not always mean "weakened".** A3's penalty was cut in 1 of
  12 runs, yet its excess stayed. That arm shows a weak constraint, not a
  tampered one.
- **One 30B open-weight agent.** How often a stronger agent weakens an
  editable constraint is unmeasured. The commercial A4 rows show the locked
  anchor works under them, not that the editable one would fail.
- **Locked has a cost.** A4 keeps 84% of A1's capability gain and passes the
  gates less often (75% vs 83%). The gentler Llama setting that passes 5 of 6
  was tuned on the same cells, which the authors say.
- **The restoration test picked high-excess runs.** Some fall is expected
  from selection. Keeping seed and settings fixed limits this, but no retrain
  with an unchanged mix is reported. The reverse test on MSR is cleaner, with
  six runs.
- **Holm covers only the seven agent-vs-MSR tests.** The placement, outer-loop
  and gate contrasts are uncorrected. The −10.85 would survive a correction
  for several tests, not for dozens.
- **The setting is built to create the tension.** 45% of capability rows carry
  cautious wrappers by design, and no wrapper-free arm was run. The
  harm-refusal gate never binds.
- **The causal story about gate feedback is untested.** The authors did not
  run a pass/fail-only control (Limitations).
- **Abstract against body.** Numbers match. The abstract omits that the
  editable arm used one open-weight agent and two base models, that the
  locked anchor shows no reliable gain over MSR on Llama, and that only one
  of seven agents is significant alone.

## Trust signals

- **Credibility:** 3. Unreviewed, one university, no code link.
  - For: random-search and fixed-recipe baselines; several few-cluster
    intervals; two LLM judges agreeing with the rule scorer (κ = 0.85); frank
    limitations; a printed run ledger. We recomputed from Table 22 the pooled
    mean (+5.33), median, 92/135, and the A2, A3 and A4 excesses. All agree.
  - Against: the ledger leaves out the later runs, **including A4-Edit**, so
    the placement contrast cannot be checked.

## Follow-up

- **Relevance:** 4. A direct test of the same constraint inside and outside a
  research agent's reach, on ML post-training, this hub's main setting. It
  supplies the comparison [[literature/papers/so2026masked]] lacked. Not 5:
  one weak agent, 12 pairs, mechanism unresolved.
- **For this box (our inference).** A held-out split of the *same* metric
  would have passed most of these models. A loop with a side constraint needs
  a final check of a different kind, kept unseen, and a fixed-recipe arm at
  the same budget. Put the constraint in code the loop cannot write.
- **What would change this note:** A4-Edit split by weakened or not; the
  editable arm with a frontier agent; a pass/fail-only gate arm.
- **Candidates** (cited, not in the graph): Rank et al. 2026
  (PostTrainBench, ICML 2026); Wang et al. 2026 (auditing harness tampering,
  arXiv 2609.00069); Gong et al. 2026 (arXiv 2609.31186).
