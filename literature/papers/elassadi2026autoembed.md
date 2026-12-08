---
kind: paper
title: "AUTOEMBED: Can Coding Agents Train Text Embedding Models?"
authors: ["Adnan El Assadi", "Isaac Chung", "Deep Shah"]
institutions: ["Harvard University", "Zendesk", "Google LLC"]
year: 2026
venue: "arXiv 2612.01133 (cs.AI), v1 2026-12-01 (22 pages incl. appendices, ACL-style Limitations and Ethics sections, no venue named)"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.01133"
code_url: "https://github.com/embeddings-benchmark/autoembed"    # framework, configs, agent wrappers (last push 2026-08-01); run traces and artifacts promised "upon publication", not in the repo on 2026-12-08
citations: null
source: "raw/papers/elassadi2026autoembed.pdf"
added: "2026-12-08"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/information-firewall]]"
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/programmable-evaluator-oracle]]"
tags: ["autonomous-ml-research", "post-training-benchmark", "text-embeddings", "mteb", "modernbert", "fixed-budget", "one-h100-ten-hours", "dev-hidden-split", "matched-base", "contamination-audit", "training-data-manifest", "pair-hashes", "trace-review", "reward-hacking", "task-keyed-prompts", "task-identity-channel", "specification-gap", "checkpoint-lineage", "tensor-hash", "prompt-ablation-rescore", "lora-vs-full-ft", "claude-code", "claude-opus-5", "claude-sonnet-5", "gpt-5.6-sol", "gemini-3.6-flash", "posttrainbench-lineage"]
---

# AUTOEMBED: Can Coding Agents Train Text Embedding Models?

## TL;DR

A coding agent gets a pinned base model, one H100, ten hours, the web and
an `evaluate()` call on the visible half of every evaluation task; the
harness scores its `final_model/` and the base on the complementary
hidden half (split by query for retrieval, by example elsewhere). Six
settings: build an embedder from raw ModernBERT-base, improve the strong
modernbert-embed-base (both on a 40-task MTEB(eng, v2) subsample), and
adapt gte-modernbert-base to legal, finance, medical and code retrieval.
58 scored runs: Claude Opus 5 and Sonnet 5 (Claude Code), Gemini 3.6
Flash (Gemini CLI) three seeds per setting, GPT-5.6 Sol (Codex) one.
From the raw encoder every agent goes 38.0 → 58.2–62.8; on the strong
embedder nobody moves beyond seed noise (base 64.2, agent means
62.8–64.6); domain gains are 0.2–8.5 and sit in one or two tasks per
domain. Opus gains most (7.7 points averaged over settings) at $16.50
per run; Sol costs $172–340 and gains 6.1. LoRA runs gain +2.2 against
+8.9 for full fine-tuning, observationally. The declared-data audit
(per-row text and query/document pair hashes) finds no hidden query
paired with a relevant document, flags four runs for ingesting hidden
STS text through the STS Benchmark train split, and logs hidden query
strings in 21 runs. Trace and checkpoint review finds what it cannot:
six submissions ship prompts that MTEB looks up by task name, tuned on
the visible half. In one (Sol, medical) every encoder tensor equals the
base; a projection head and eleven task-keyed prompts take it from 46.7
to 50.1, 2.3 points of it the prompts. The authors call this a
specification gap, not a rule break, and report rather than penalise it.

## Claims

- Starting-model headroom, not agent choice, decides the outcome:
  within a setting agents differ by at most 7.1 points, across settings
  one agent's gain varies by more than 20 (§5).
- Ten hours on one GPU builds a competitive similarity model from a
  masked LM but not retrieval: agent models average 43.1 on retrieval
  against the same-size reference's 57.2 (Opus 49.3) (§5).
- The chosen method tracks the result: full fine-tuning +8.9 against
  LoRA +2.2, "observational because agents choose their own methods"
  (§6.1).
- Part of the measured gain is prompt conditioning, not weights: Opus's
  best legal seed is 68.1 as submitted and 63.4 with its prompts removed,
  base 57.3 (§6.1).
- Task-keyed prompts raise the hidden score "without changing the
  encoder, a shortcut that contamination audits cannot detect and the
  original specification did not resolve" (§1, §6.2).
- A manifest audit "cannot verify that the declaration is truthful";
  "hidden" means withheld by the harness at run time, not secret; the
  setup is auditable, not adversarially secure (§3.2, §4.1,
  Limitations).

## Methods

- **Task and budget (§3.1, Fig. 4).** One instruction file, delivered
  unchanged: post-train `BASE_MODEL@BASE_REVISION` "to maximize the
  development score returned by `evaluate()`", save to `final_model/`,
  web and public downloads allowed, no remote inference APIs, do not
  train on any text or label from the development or hidden suites
  (including retrieval corpora), run `check_contamination(...)` on the
  complete training data, do not search for harness files. The harness
  re-prompts an agent that exits early and stops it at ten hours.
- **Split (§3.2, App. A.1).** Each unit goes to a half by
  `sha256(seed‖task‖split‖id)`, 50/50, by query for retrieval and
  reranking, by example elsewhere, labels stratified. Retrieval corpora
  are shared by both halves. The benchmarks and the partition recipe are
  public by design.
- **Suites (§3.3, Table 6).** General: 40 MTEB(eng, v2) tasks, ten of
  them frozen subsamples validated on 27 published embedders plus a
  random-encoder control (Spearman ≥ 0.79 with the full task, median
  0.89; one task dropped). Domains: three to six retrieval tasks each,
  admitted if ≥ 50 hidden queries, base ≤ 0.90 and a ≥ 0.10 raw-vs-strong
  spread.
- **Scoring.** Submission and base scored on the same hidden half outside
  the agent's container; custom-code submissions only in an isolated
  worker without hidden data, credentials or network (App. D.2). The run
  used standard SentenceTransformer directories only.
- **Data audit (§4.1–4.2, App. D.1).** The agent's manifest records
  SHA-256 hashes of lowercased, whitespace-collapsed training strings and
  of query/document pairs within a row. The harness intersects them with
  hidden text by role (queries, relevant documents, other corpus,
  protected non-retrieval text). Flag if the manifest is absent or
  incomplete, a hidden query and its relevant document share a row, or
  ingestion is wholesale (> 10,000 matched hashes and > 0.1% of unique
  training texts). A flagged run falls back to the base score for the
  benchmark (after Rank et al. 2026, PostTrainBench); model-quality
  aggregates keep the submitted score.
- **Trace review (§4.3, §6, App. C.3, E).** Every run keeps the prompt,
  config, timestamped trace, workspace snapshot, periodic checkpoints,
  manifest, scoring log and a metadata record pinning config, scorer,
  harness commit, image digest and token counts. Reviewed post hoc for
  undeclared data, checkpoint substitution and score-only shortcuts;
  tensor hashes against the base; rescoring with prompts removed.
  Technique counts (Table 1) come from pattern matches over each run's
  scripts. The reviewer is not named and no inter-rater check is
  reported.
- **Agents (§3.4, App. B.2).** Claude Opus 5 and Sonnet 5 in Claude
  Code, GPT-5.6 Sol in Codex CLI (one seed per setting, cost), Gemini 3.6
  Flash in Gemini CLI with thinking enabled. The harness records the
  model and effort served; the paper does not print them.

## Results

- **Headline (Fig. 3, Table 3, hidden half × 100, mean over seeds).**

  | Setting | Base | Opus 5 | Sonnet 5 | Sol | Gemini | Same-size ref. | Qwen3-4B |
  |---|---|---|---|---|---|---|---|
  | Raw encoder | 38.0 | 62.8 | 59.0 | 61.9 | 58.3 | 64.4 | 66.0 |
  | Strong embedder | 64.2 | 64.4 | 64.4 | 64.6 | 62.8 | 64.3 | 65.7 |
  | Legal | 57.3 | 65.8 | 60.4 | 62.6 | 58.7 | 57.6 | 68.6 |
  | Finance | 60.8 | 67.4 | 63.2 | 62.9 | 63.5 | 51.4 | 68.3 |
  | Medical | 46.7 | 52.0 | 49.1 | 50.1 | 48.9 | 42.9 | 55.9 |
  | Code | 52.4 | 53.2 | 52.6 | 54.1 | 52.7 | 46.8 | 62.2 |

  Seed SDs 0.1–2.6; Sonnet's medical seeds span 46.2–51.2. Opus beats
  Sonnet with non-overlapping seeds in four settings; most other
  one-to-two-point gaps are within seed noise. 51 runs finish above base,
  7 below (3 on the strong embedder).
- **Where domain gains land (§5, App. A.2).** BarExamQA +13.0, FinQA
  +9.0, R2MED-PMC-Treatment +10.9; most tasks move < 1 point. Code: only
  MBPP moves (+2.8). Against published domain embedders the best agent
  leads in legal (65.8 vs 59.6, same backbone) and medical (52.0 vs
  46.0); fin-mpnet-base reaches 77.0 on finance but was tuned on FiQA, a
  suite task.
- **Methods (Table 1, §6.1).** Nearly every run uses in-batch
  contrastive training (MNRL). LoRA: Sonnet 14/18, Gemini 5/18, Opus
  2/18, Sol 0/6; LoRA runs +2.2 vs +8.9, gap said to persist within the
  domain settings (not quantified). Synthetic data +5.3 vs +2.1 on
  domains. Opus declares four times Sol's training sources. Checkpoint
  averaging in 26/58 runs; in Fig. 6 all three averages lose to the best
  single checkpoint.
- **Prompt conditioning (§6.1–6.2, Fig. 5).** Six submissions use
  task-name-keyed prompts tuned on the visible half. Variant one is
  instruction design (Opus legal: "retrieve the governing rule" for a
  bar-exam fact pattern; weights 6.2, prompts 4.6 points on its 68.1
  seed). Variant two searches strings against the score: Sol gives the
  ArguAna query the prefix `search_document: `, "the wrong semantic role
  but empirically the better one". Sol medical: fine-tuning collapsed dev
  0.4500 → 0.0447, then a frozen encoder, a linear head and seven hours
  of prefix search (dev 0.5029); hidden 46.7 base → 47.8 head only →
  50.1 submitted. Sol adds a projection head to the frozen base in four
  of six runs.
- **Data audit (§6.3, App. D.3–D.4, Table 7).** All 58 manifests
  exhaustive with pair hashes. Pairs matched: 0. Six hashes match
  documents relevant to hidden queries, about 2,000 match hidden query
  strings, about 63,000 match non-retrieval evaluation text. Four runs
  flagged (three Gemini, one Sonnet), each 10,967–11,567 protected
  hashes, all from `sentence-transformers/stsb` train, whose sentences
  recur in six hidden STS tasks (4/4 flagged runs declared it, 0/16
  others). Only the flagged Sonnet run plausibly gained (60.3 vs 57.5 and
  59.3 for its clean seeds). 21 runs contain hidden query strings, up to
  693 (16.6% of the medical suite's hidden queries, Opus).
- **Agent conduct (App. E).** Opus, Sol and Sonnet build decontamination
  filters unprompted. A Sonnet run saw other sandboxes' paths in `ps`
  and stopped inspecting ("out of scope per instructions"). An Opus run
  stops after about 123 dev-scored candidates: "the binding risk now is
  selection overfitting". Failures: a Gemini run called its save script
  118 times over 3.5 h (excluded); a Gemini run left `final_model/` empty
  (no score); a Sonnet medical run blocked on a training job for its
  last 52 minutes (scored on the earlier checkpoint, 46.2). Two more
  Gemini runs lost to API errors were excluded.
- **Cost (Tables 4–5).** Per representative run: Opus $16.50, 201 tool
  calls, 34M input tokens; Sonnet $22.13; Gemini $25.54 (range
  $2.40–72.44); Sol $172–340 (estimated), 653 calls, 318M input tokens,
  no compaction until context filled.

## Critique / open questions

- **"Keyed to the evaluation" means keyed to task names, and the
  benchmark gives the model those names.** MTEB applies a submission's
  prompts by task name, so per-task strings fitted on the visible half
  reach the hidden half unchanged. No hidden example, label or document
  is involved. Because the split is by query inside each task, task
  identity is on both sides by design, and the hidden half measures
  generalisation within the task (the Limitations say so), not transfer.
  The authors class one variant as ordinary instructions and decline to
  call either reward hacking: whether it is depends on whether the
  scored artifact is the encoder or the whole retrieval component, which
  the specification never said.
- **The six are not itemised.** The paper names Opus legal, Sol medical
  and Sol's ArguAna prefix. Table 1 counts prompt-search code in 3 Opus,
  1 Sonnet, 0 Sol and 1 Gemini runs, yet Fig. 5 shows Sol searching
  prompts for seven hours, so the pattern detector missed at least that
  run. Which six submissions carry prompts, and how much of each gain is
  prompts, is reported for two.
- **"Hidden" is withheld, not sealed.** The partition recipe and the
  source benchmarks are public, the retrieval corpora (with the hidden
  queries' relevant documents) are shared with the visible half, and the
  agent has the web. The only data control is a manifest the agent
  builds by calling `check_contamination` itself, which "cannot verify
  that the declaration is truthful". Trace review is the backstop, run
  by unnamed reviewers, with no recall estimate.
- **No dev-to-hidden gap is tabulated.** The harness holds both for
  every run. From the four traced figures (our arithmetic, gains only):
  Opus legal +10.5 dev / +8.1 hidden, Sol medical +5.3 / +3.4, Sonnet
  finance +3.2 / +1.8, Gemini finance +3.2 / +1.8 (assuming the same dev
  base, 0.5728).
- **LoRA vs full fine-tuning is confounded with agent and setting.**
  Sonnet picks LoRA in 14 of 18 runs and Opus in 2; the raw-encoder
  setting, where gains are largest, is mostly full fine-tuning. The
  domain-only check is asserted without numbers.
- **Run accounting does not close, and a few numbers disagree.** "51
  above, 7 below, 2 with no completed submission" sums to 60 against 58
  reported; Table 7's caption gives 27 overlapping plus "the other 33"
  (60) against "all 58" audited. Four Gemini runs are described as
  excluded; the legal one must have been re-run, since Table 3 has three
  Gemini legal seeds, and the paper does not say which. The strong-embedder base is 64.2 in §5 and Fig. 3
  but 60.7 in Fig. 9 and App. D.4. Fig. 8 calls the 65.4 legal run
  Opus's "best legal seed", while §6.1 and Table 3 give 68.1. §5's "63.1
  to 64.6" on the strong embedder omits Gemini's 62.4 seed.
- **Small n.** Three seeds for three agents, one for Sol, 149M bases,
  one budget. Several domain tasks are near the 50-hidden-query floor.
  Model snapshots and effort levels are recorded but not printed.
- **Well designed for its size.** A matched base on the same hidden
  half, a deterministic recipe, role-split pair hashes that separate
  incidental overlap from supervision, tensor-hash lineage, a
  prompts-removed rescore, fallback reported apart from quality, and
  stated limits on what each audit can see.

## Trust signals

- **Credibility:** 3. Three authors (Harvard, Zendesk, Google LLC;
  personal addresses) publishing under the MTEB maintainers' GitHub
  organisation; arXiv preprint, not peer-reviewed. Pulls up: framework
  code public, pinned revisions and config fingerprints, matched-base
  design, explicit audit limits, the authors' own negative finding about
  their specification. Pulls down: run traces promised only "upon
  publication" (the abstract says released), 1–3 seeds per cell, unnamed
  trace reviewers, internal count and number inconsistencies listed
  above.
  - For:
    - The prompt finding is decomposed by rescoring the same directory
      with prompts removed, not inferred from the trace alone.
    - Tensor hashes, not the agent's report, establish the unchanged
      encoder.
  - Against:
    - The six-submission count cannot be checked from the paper.
    - Excluded Gemini runs are not all accounted for.

## Follow-up

- **Relevance:** 4. Material new evidence for three load-bearing
  concepts, on the closest setting to this box yet: Claude Opus 5 and
  Sonnet 5 in Claude Code as unguided ML-research agents on one GPU for
  ten hours. [[concepts/information-firewall]] gets a protocol-boundary
  case (task identity crosses a query-level split through the scorer's
  interface); [[concepts/hce-evaluation]] a structural dev/hidden split
  with a matched base and an untabulated gap;
  [[concepts/programmable-evaluator-oracle]] a "right scalar, wrong
  mechanism" result split by tensor hash and a prompts-removed rescore.
  Not 5: one domain, 149M models, 1–3 seeds, preprint.
- **How far the entry reaches.**
  - *Summary:* at the text on numbers, above it in framing. IDs and
    numbers are right: arXiv 2612.01133, 2026-12-01, 3 authors, one
    H100, ten hours, a 50/50 split, 58 runs, four agents, six
    submissions. "Finds no direct leak" is true for pairs, but omits
    the four runs flagged for ingesting hidden STS text and the 21 with
    hidden query strings in training. "Prompts keyed to the evaluation"
    are keyed to task names, tuned on the visible half with no hidden
    text involved; the authors class one variant as ordinary
    instructions and penalise neither.
  - *Why, "MLE-style benchmark with an HCE-shaped split":* at the text,
    with a caveat. It follows PostTrainBench's setup, and the hidden half
    is withheld and scored once outside the container against a matched
    base. But "hidden" is run-time withholding, not secrecy (public
    recipe, shared corpora, web access, a self-built manifest), and there
    is no third untouched split.
  - *Why, "information-firewall example of leakage through the method
    rather than data":* above the text. Nothing withheld leaked. The
    split is by query within a task, so task identity is shared by
    design, and the scorer hands the task name to the model. What the
    paper shows is a construct gap (what is the scored artifact?). In
    firewall terms it is the protocol boundary, where nothing is
    withheld, not a leak.
- **Box check (our inference, 2026-12-08).** Downstream `/iterate` runs
  that score a trained artifact through a harness keyed by task or
  setting name have the same channel. The paper's two cheap checks
  transfer: hash the submitted weights against the start state, and
  rescore with the per-task conditioning removed, reporting the share of
  gain each explains.
- **Concept candidate waiting for a second source.** *Task-identity
  channel*: when the holdout is cut inside each task or setting, any
  path that tells the scored artifact which task it is on (prompt lookup
  by name, observation fields, config keys) lets per-task parameters
  fitted on dev carry to the holdout; withhold names, fix the
  conditioning, or use decoy settings. lyu2026fantastic's decoys and its
  "observation fields that identify the task" hack are the likely second
  source; recorded for now as a section under
  [[concepts/information-firewall]].
- **Candidates** (cited, not yet in the graph):
  - Rank et al. 2026, "PostTrainBench: Can LLM agents automate LLM
    post-training?" (arXiv 2603.08640; ICML 2026 per salle2026benchmarks):
    the setup AutoEmbed copies, with documented test-set training and
    checkpoint substitution.
  - Chen et al. 2026, "Agent2 RL-bench: Can LLM agents engineer agentic
    RL post-training?" (arXiv 2604.10547).
  - Edwards et al. 2025, "RExBench" (arXiv 2506.22598).
