# NOTES

Running log of work sessions. `/wrap` appends a new dated section at the
end of each session with **Did / Findings / Next** subsections. The
SessionEnd hook backstops this if you forget.

<!-- entries go below this line, newest at bottom -->

## 2026-04-24 — Phase 4 scaffold

### Did

- Scaffolded `agentic-research` via `/new-project`; GitHub remote
  `eschmitt88/agentic-research` (private) created and pushed on `main`.
- Added the project's Role and Import contract sections to `CLAUDE.md`
  (trimmed to 70 lines to honor the 80-line rule); set
  `budget.yaml.git.auto_push: true` (aspirational — no skill reads it yet).
- Seeded 6 core papers in `literature/papers/`: MLE-STAR, MLE-bench,
  FM Agent, Kosmos, AIRA_2, AIBuildAI.
- Wrote 10 concept notes in `concepts/` plus `concepts/_README.md`
  documenting the import contract (`source_papers:`, `used_by:`,
  `status: active|experimental|retired`).
- Derived 4 seed proposals in `experiments/_proposals/` from the
  highest-signal lit notes.
- Updated `~/.claude/skills/ingest/SKILL.md` with the
  cross-project `@import` back-reference sub-contract (idempotent
  `used_by:` appends, retired-status warnings). Takes effect on
  next session start.
- Installed a weekly `/digest` cron job.
- Ran a seed `/digest` — 3 April-2026 arXiv candidates in-window,
  `_meta/last_digest` populated.
- Ran `/lint` inline: caught one dead wikilink
  (`concepts/ablation-guided-refinement` → folded into
  `evolutionary-expansion`) and fixed it.

### Findings

- Two literature notes (`chan2024mle`, `li2025fm`) are orphans under
  `/lint` check #1 (no `related_experiments:`). Expected by design —
  the setup doc asked for 3-5 proposals from 6 seed papers, so 1-3
  orphans are structural. Graduate them when an experiment actually
  uses them.
- The `@import` contract test (verification step 3) requires session
  restart before `/ingest` picks up the new sub-contract. The
  `_scratch/CLAUDE.md` `@import` line is in place; after restart,
  running `/ingest` on any file in `_scratch/raw/` should trigger
  the back-reference to `concepts/hce-evaluation.md` and also warn
  if the target's `status:` is `retired`.
- `snap`'s `yq` can't read files under `/mnt/projects` — used Python
  `yaml.safe_load` for the frontmatter validation step. If a CI check
  ever needs `yq`, install the binary outside the snap confinement.
- PDFs in `raw/papers/` are in git (~31 MB total), following the
  `/fetch-paper` skill's existing convention. If this grows, move
  to DVC.

### Next

- **Restart Claude** and run the import-contract verification
  (step 3): `/ingest` on `_scratch/raw/<anything>` and confirm
  `concepts/hce-evaluation.md`'s `used_by:` gains
  `{project_slug: _scratch, imported_on: 2026-04-24}`. Re-run to
  confirm idempotency.
- No `/implement` calls on the 4 seed proposals — Phase 4 stays in
  design space.
- Phase 5 (`setup_smoke_test.md`) is the next planned milestone.
- Curation cadence: Monday `/digest` drops candidates into
  `raw/_candidates/`; skim and promote to `/fetch-paper` as warranted.

## 2026-05-12

### Did

- Diagnosed and fixed a three-layer cron failure that had silently
  prevented `/digest` from running since installation:
  Fixed the headless cron invocation (PATH resolution and
  permission configuration) so `/digest` and `/discover` run
  unattended. (Details redacted from the public repo.)
- Re-ran `/digest` manually end-to-end. Produced 6 in-window
  arXiv candidates in `raw/_candidates/2026-05-11-digest.md`;
  `_meta/last_digest` updated to 2026-05-11T20:26:13Z.
- Triaged the 6 candidates against the project's CLAUDE.md scope
  plus the user's expanded interest in *knowledge organization
  for research agents in practice*. Ingested 5 of 6:
  - `kamelhar2026gsar` (GSAR, relevance 5) — typed claim partition
    + tiered recovery as a control signal for grounding.
  - `zhao2026expweaver` (ExpWeaver, relevance 5) — uncertainty-gated
    `[Retrieve]` trigger as decision-time read-side policy.
  - `ouyang2026skillos` (SkillOS, relevance 5) — RL-trained skill
    curator over a markdown skill library; Skill1
    ([arXiv 2605.06130](https://arxiv.org/abs/2605.06130)) folded
    in as architectural-alternative reference, not separate note.
  - `cho2026skillret` (SkillRet, relevance 4) — 17.8K-skill
    retrieval benchmark; empirical scale anchor.
  - `xiong2026autoresearchbench` (AutoResearchBench, relevance 4) —
    1,000-query literature-discovery benchmark with SOTA at ~9%.
- Seeded 3 new concepts (one per architectural layer surfaced by
  the batch):
  - `concepts/typed-claim-partition.md` (write-side: typed
    grounding + tiered recovery, from GSAR).
  - `concepts/selective-memory-retrieval.md` (read-side:
    uncertainty-gated retrieval, from ExpWeaver).
  - `concepts/skill-library-lifecycle.md` (curation policy:
    insert/update/delete as learned operations, from SkillOS).
- Updated 6 existing concepts with new `source_papers:`,
  `related_concepts:`, and body extensions:
  `citation-anchoring`, `hce-evaluation`, `budget-as-ceiling`,
  `agent-native-memory`, `hybrid-model-backends`,
  `web-grounded-literature`.
- Promoted the cluster to `mocs/knowledge-organization-for-research-agents.md` —
  the project's first MoC. Ties 8 concepts across substrate /
  write-side / read-side layers; includes a paper-by-layer table
  showing no batch paper covers all three. `_meta/index.md`
  updated to point to the MoC.

### Findings

- **Stacked silent failures in the cron pipeline.** Three
  independent gating issues (PATH, permissions, write-mode) each
  individually plausible; together they explain weeks of "running"
  cron with zero output. The diagnostic value of running the
  script manually in an `env -i` cron-like environment was high —
  the failure was invisible from the cron logs alone.
- **The May-11 batch papers cluster cleanly into a 3-layer
  architecture** (substrate / write-side / read-side of agent
  memory). This emerged from reading them together, not from any
  individual paper's framing. None of the five papers attacks more
  than one layer — combining a trained write-side curator (SkillOS)
  with a trained read-side gate (ExpWeaver) over an agent-native
  substrate is the natural next research direction and shows up
  in none of the published work.
- **"Good curation is reader-specific"** (SkillOS's strongest
  finding: an 8B trained curator beats Gemini-2.5-Pro used directly
  as curator on the same executor) is the most generalizable single
  insight from the batch. For research-memory projects this implies
  notes should be calibrated to *what future-Claude consulting the
  graph actually retrieves and uses*, not to what looks clean to a
  current human reader. The project's `relevance:` and
  `related_concepts:` frontmatter are the current calibration
  mechanism; making them empirically-driven (which notes do future
  sessions actually pull?) is an open question.
- **AutoResearchBench validates the curator-in-the-loop pattern.**
  Frontier models max out at ~9% on autonomous literature
  discovery; full automation isn't credible at current SOTA. The
  project's design — automated recall (digest), human precision
  verification (user triage + `/fetch-paper`) — matches what the
  evidence supports.
- **Skill1 (2605.06130) is concurrent with SkillOS** (both
  2026-05-07) and takes the inverse architectural bet: unified RL
  policy over selection/application/extraction vs. decoupled
  curator/executor. Neither paper cites the other. A direct
  head-to-head doesn't exist in the literature yet.
- **MoC threshold was already met implicitly before this batch** —
  agent-native-memory, citation-anchoring, web-grounded-literature,
  file-as-bus, structured-world-model are already 5 concepts on
  the knowledge-org theme. The batch added 3 more and made the
  thematic coherence undeniable, which is what made this the right
  moment to promote.

### Next

- **Monday 2026-05-18 7am cron `/digest` validation.** The manual
  run works; cron path *should* work (env-stripped manual
  invocation succeeded), but worth a glance at
  `_meta/digest.log` and `_meta/last_digest` Monday morning.
- **Three high-leverage read-side tweaks for `/digest` and
  `/iterate`** (the highest-leverage improvement frontier per the
  MoC's cross-layer analysis):
  1. Revise `/digest`'s query synthesis to produce longer,
     scenario-rich queries (AutoResearchBench finding: short
     keyword queries degrade scientific search).
  2. Investigate swapping `/digest`'s WebSearch backend for
     arxiv-specialized full-text retrieval (AutoResearchBench
     finding: DeepXiv beats Jina open-web by 1.45pp Deep /
     2.55pp Wide). Natural follow-up read is the DeepXiv-SDK
     paper (`qian2026deepxiv`, arXiv 2603.00084).
  3. Add an explicit `[Retrieve]` trigger mechanism to sub-agents
     in `/iterate` and `/implement` — emit when proposals stall or
     when reasoning entropy spikes, rather than always loading
     top-5 related lit notes upfront (ExpWeaver finding).
- **`/lint` extension** to track insert/update/delete operation
  ratio over time as a knowledge-graph health metric (SkillOS
  finding: a library that's always insert-dominant signals
  under-pruning). Today's `/lint` catches structural defects
  (orphans, dead wikilinks); doesn't characterize lifecycle
  health.
- **No `/implement` calls** on any of the 4 seed proposals —
  Phase 4 of project setup remains in design space, per
  CLAUDE.md ("No `/implement` or `/iterate` in this project").
- **Curation cadence unchanged.** Monday `/digest` → skim
  candidates → promote to `/fetch-paper` as warranted.

## 2026-05-15

### Did

- **`/discover` on agent harnesses.** Wrote
  `raw/_candidates/2026-05-15-agent-harnesses.md` — 10 ranked
  entries covering Claude Code (leaked), OpenClaw, Hermes,
  OpenHarness, Claw Code, plus synthesis writeups. Triage commit
  `6a6e874`. Primary sources (Hermes / OpenHarness GitHub + the
  Paddo leak walkthrough) tagged top-tier; synthesis pieces
  ranked below them.
- **Fetched 3 of the 10 candidates** — the two open-source primary
  repos plus the best public account of the Claude Code leak.
  Skipped the seven synthesis/comparison/profile pieces as
  redundant once primary sources were in `literature/`.
- **Ingested all 3** into the knowledge graph. Three new seedling
  concepts: `scripted-tool-pipelines`, `shared-skill-namespace`,
  `context-eviction-policy`. Five existing concepts gained
  sources: `agent-native-memory`, `skill-library-lifecycle` (with
  a new "execution-time curation" subsection per the Hermes
  evidence), `hierarchical-delegation`, `hybrid-model-backends`,
  `selective-memory-retrieval`.
- **Commit chain:** `6a6e874` (discover) → `1250ca3` /
  `14bac19` (Hermes fetch + ingest) → `5c1452c` / `73b3508`
  (OpenHarness) → `0f271c2` / `5a18fed` (Paddo).

### Findings

- **`context-eviction-policy` is the missing fourth memory axis.**
  The project had `agent-native-memory` (where memory lives),
  `skill-library-lifecycle` (when to write), and
  `selective-memory-retrieval` (when to read). What was missing
  was *what stays in the prompt when the working set overflows*.
  Attested in all four harnesses surveyed today (Claude Code per
  Paddo, OpenHarness auto-compact, Hermes `/compress` + v0.1.6
  release note, ByteRover hierarchical store as the destination).
  Four independent attestations = consensus, not coincidence.
- **`shared-skill-namespace` is real and the project is already
  in it.** OpenHarness reads skills from `~/.claude/skills/`,
  `~/.agents/skills/`, and `~/.openharness/skills/` (and the
  project-level equivalents). Hermes declares agentskills.io
  compatibility. The project's own skills under `~/.claude/skills/`
  are portable across harnesses *by accident* — by virtue of
  following the SKILL.md schema and the canonical layout. This is
  inherited architecture worth being explicit about.
- **Typed-tools vs dynamic-registry is a stable design axis.**
  Claude Code (typed `Tool` interface, Zod) and OpenHarness
  (Pydantic + JSON Schema) sit on one side; Hermes (dynamic
  registry with lambda handlers) on the other. Both ship and pass
  tests — the choice is design philosophy, not capability. Worth
  flagging when the project considers its own tool surface
  evolution.
- **Permission-gate-as-architecture is 3-of-4 attested.** Claude
  Code (19 permission-gated tools), OpenHarness (three permission
  modes + PreToolUse/PostToolUse hooks), Bara's writeup framing
  it as "first-class architecture not bolt-on safety." Held off
  seeding as a concept — one more direct attestation and it's
  worth promoting.
- **Hermes's "trajectory compression for next-gen training" is a
  meta-feedback dynamic** I hadn't seen named: the harness's
  runs *become training data for the next harness model*. If this
  generalizes, the harness's behavioral biases get baked into
  successor models, and the curator/executor split blurs over
  generations. Worth tracking but not actionable here.
- **The harness-architecture cluster is at 3 concepts**
  (`scripted-tool-pipelines`, `shared-skill-namespace`,
  `context-eviction-policy`). Two short of the MoC threshold.
  If/when claw-code or the Claude Code architecture docs get
  fetched, expect a fourth or fifth concept to crystallize and
  trigger MoC promotion.

### Next

- **Test the `shared-skill-namespace` claim empirically.** Drop a
  no-op SKILL.md in `~/.claude/skills/` and verify it loads under
  OpenHarness. If true at the path level, downstream projects can
  rely on one canonical skill directory. If false, the concept
  needs a softer framing.
- **Watch for KAIROS.** Paddo flags 150+ source references to an
  unreleased Claude Code daemon mode. If/when it ships, re-examine
  this project's cron-based `/digest` cadence — KAIROS may be the
  right substrate for what's currently glued together with cron +
  manual session resumption.
- **Defer claw-code fetch.** It's the architecturally most
  substantive of the remaining 7 candidates (clean-room Rust+Python
  rewrite of Claude Code), but the DMCA status is uncertain. Check
  whether the repo is still up before fetching; if it is, the
  fourth concept seed likely lives there.
- **One more attestation and `permission-gate-as-architecture`
  promotes.** Most likely path: read claw-code's permission system
  or the Claude Code MCP transport list more carefully.
- **Items from prior wraps still standing:** Monday 2026-05-18 7am
  cron `/digest` validation; three read-side tweaks to `/digest` +
  `/iterate` (longer queries, arxiv-specialized retrieval,
  `[Retrieve]` triggers); `/lint` extension for insert/update/delete
  ratio. None addressed today.

## 2026-06-03

### Did

- Backfilled trust-signal frontmatter (institutions, peer_reviewed,
  code_url, credibility) on all 16 pre-existing `literature/papers/`
  notes, pulling affiliations from the source PDFs.
- Opted the repo into `agency: max` (`budget.yaml`).
- Ran `/digest`: wrote `raw/_candidates/2026-06-03-digest.md` (10
  candidates), then auto-advanced the top 5 under a GO/high headroom
  verdict — ingested yang2026graph, wu2026gam, du2026memory,
  qu2026coral, starace2025paperbench with trust signals + concept links.
- Auto-promoted `mocs/agent-architecture.md` (substrate / orchestration
  / execution; 5 concepts) via the new `/promote-moc` skill.
- Drained the candidate backlog with `/curate`: all 6 candidate files
  moved to `raw/_candidates/_done/`; 26 notes ingested (24 papers, 1
  repo, 2 OpenClaw posts); claw-code declined (DMCA) and the
  Claude-Code-leak hot-takes declined with reasons; 72 note->concept
  back-links added across 15 concepts.
- Net graph growth: papers 21->44, posts 1->3, MoCs 1->2; uncurated
  candidates 6->0.

### Findings

- The memory tag-cluster is NOT MoC-ripe (3 concepts, 2 already in the
  knowledge-organization MoC); `agent-architecture` was (5 concepts, 3
  un-mapped). `/promote-moc` correctly declined memory + evaluation
  (subsumed) and promoted agent-architecture.
- Two concept seeds now have enough attestations to crystallize:
  `multi-granularity-memory` (yu2026hmem + sun2026rethinking +
  wu2026memory) and `permission-gate-as-architecture` (liu2026dive +
  wang2026reframing — the 4th attestation prior NOTES were waiting on).
- `assumpcao2025codeevolve` `code_url` left null — the abstract's "this
  https URL" could not be resolved confidently from the abs page.
- Backlog contained several peer-reviewed venues (ACL: edwards2025rexbench,
  pham2026memorai; MDPI: calboreanu2026iterative) — set peer_reviewed: true.

### Next

- Seed `multi-granularity-memory` and `permission-gate-as-architecture`
  concepts; with the former, re-check whether the memory cluster reaches
  MoC-ripeness.
- Resolve and fill `assumpcao2025codeevolve` `code_url`.
- Consider widening `agency: max` to the other literature repos and a
  nightly `/curate` + `/promote-moc` sweep.

## 2026-06-23

### Did

- Diagnosed why `agency: max` had left 3 candidate files uncurated since
  2026-06-03: each `/digest` auto-advances only ~3 items under a
  slow/normal cap and *defers the rest, leaving the file in place*; nothing
  ran a follow-up `/curate` to drain the deferrals, so they piled up.
- Ran `/curate` over the full backlog under a GO/high verdict. Ingested all
  7 deferred keepers (fetch + parallel-subagent read/draft, main-agent graph
  wiring): kerestecioglu2026human, jia2026finharness, wang2026act (AARRI),
  pu2026skillops, liu2026evolvemem, lodha2026less, xu2026single (MemGAS,
  ICLR 2026 — peer-reviewed). 0 declines.
- Seeded the two concepts the prior NOTES "Next" flagged:
  `multi-granularity-memory` (6 attestations) and
  `permission-gate-as-architecture` (5 attestations, FinHarness the
  4th-domain anchor). Wired the 7 new notes into 8 existing concepts.
- Reconstructed the missing 2026-06-15 `/curate` log (that digest ingested
  its top 3 in git but never wrote its curation section), and archived all
  3 files to `raw/_candidates/_done/`. Uncurated candidates 3 → 0.
- `/promote-moc`: added `multi-granularity-memory` to the
  knowledge-organization MoC (8 → 9 concepts) rather than spawning a
  redundant memory MoC; declined a new agent-memory MoC and a safety MoC.
- Two commits pushed (1672700 curate batch, 7ae8835 MoC); plus index/log fixes.
- Set up a **scheduled `/curate` + `/promote-moc` cron sweep**
  to drain deferred digest
  items automatically — closes the structural leak. Recorded in
  `docs/decisions/0001-nightly-curate-sweep.md`.
- Removed 4 stale day-1 (2026-04-24) experiment proposals from
  `experiments/_proposals/` — they contradicted the repo charter (no
  experiments in the meta project) and `/lint` flagged them stale. Ideas
  preserved in the concept notes; not relocated, per user.
- Built **`/elevate`** (`~/claude-system/claude/skills/elevate/`): periodically
  evaluates whether well-evidenced ideas in the graph should be adopted into
  claude-system (skills/hooks/rules). Two gates — reputable evidence
  (peer-reviewed / code / >=3 attestations, credibility >=3) AND simplicity
  (prefer remove/consolidate; net-new surface area must justify itself).
  Writes proposals to `docs/system-proposals/` for **human review** only;
  never edits claude-system. Runs on a weekly cron. ADR 0002.

### Findings

- Root cause is structural, not a one-off: `/digest`'s per-run auto-advance
  cap + "defer and leave in place" + no scheduled `/curate` = a slow leak of
  deferred items. The agency.md `/curate` contract ("drain the standing
  backlog") only fires when invoked; it was last run 2026-06-03.
- MoC-ripeness re-check (prior NOTES asked): the memory cluster is still
  *not* ripe for its own MoC — only 4 memory-tagged concepts, and half
  (agent-native-memory, selective-memory-retrieval) are already mapped in
  knowledge-organization. Enrich-existing was the correct move.
- xu2026single (MemGAS) is the strongest of the batch (rel 4 / cred 4 —
  peer-reviewed ICLR 2026 + code): canonical anchor for
  multi-granularity-memory (entropy-routed multi-grain retrieval).

### Next

- **Prevent recurrence**: set up the nightly `/curate` + `/promote-moc`
  sweep the prior NOTES already flagged (cron/schedule), so deferred digest
  items are drained automatically instead of accumulating. Alternatively,
  raise `/digest`'s auto-advance cap under a GO/high verdict so it defers
  less in the first place.
- Resolve and fill `assumpcao2025codeevolve` `code_url` (still open).
- Consider widening `agency: max` to the other literature repos.

## 2026-07-20

### Did
- Cleaned up morning session leftovers: committed the dangling
  `_meta/digest.log` hook-failure line and pushed the unpushed
  session commit.
- Drained the 2026-07-20 digest backlog via `/curate` under a GO/high
  verdict (re-checked mid-burst): **7 ingested, 1 declined** —
  `louck2026securing` (TMA-NM origin-bound memory authority),
  `wang2026naturebench`, `lupidi2026airsbench`, `khan2026token`
  (budget-overrun incident catalog), `cao2026agentsk1`, `yu2026knows`,
  `alzahrani2026persistent`; declined Harness-MU (2606.21856) as a
  marginal 12th source for permission-gate-as-architecture. File
  archived to `raw/_candidates/_done/`. Six of the seven ran as
  sequential subagents (last two on Sonnet per new fan-out policy).
- Concept updates across the batch: verified-memory-writes (5th
  attestation, formal), permission-gate-as-architecture (11th source,
  authority-as-data axis), budget-as-ceiling (first empirical anchor),
  hce-evaluation, programmable-evaluator-oracle, pass-at-k (×2),
  llm-wiki-pattern, structured-world-model, typed-claim-partition,
  file-as-bus (×2), agent-native-memory, context-eviction-policy;
  seeded **concepts/information-firewall.md** (NatureBench's
  method-withholding boundary).
- `/promote-moc`: no un-mapped cluster ripe (memory 5/5, evaluation 7/7
  already covered); folded information-firewall into
  `mocs/evaluation-integrity.md` (now 7 concepts) instead.
- Repaired a pre-existing corruption in
  `concepts/permission-gate-as-architecture.md`: the zhao2026agenticos
  attestation bullet had lost its opening line, leaving an orphaned
  fragment.
- Resolved the open `assumpcao2025codeevolve` `code_url` →
  https://github.com/inter-co/science-codeevolve (verified 200).
- Updated `_meta/index.md` (evaluation-integrity count, 3 new
  highlight papers).

### Findings
- khan2026token is the batch's standout (rel 5): 63 real budget-overrun
  incidents, none prevented before a user paid — converts
  budget-as-ceiling from design stance to empirically-motivated, and
  its evidence clears /elevate's bar (flagged in the note's Follow-up:
  pre-flight spend reservation vs our halt-after-cycle counters).
- louck2026securing sharpens the memory-write story: content- and
  lineage-based write gates are *provably* launderable (TLA+-checked);
  only channel-authenticated origin binding holds. SENTINEL-style
  forensics (karamchandani2026your) is quality layer, not security
  layer — the two papers ingested today+this morning form a clean
  attack/impossibility/construction arc on verified-memory-writes.
- A typed-enforcement thread is accumulating across khan2026token,
  zhao2026agenticos, louck2026securing, madatha2026deterministic
  (flagged in khan note) — watch for concept-promotion ripeness.
- The scheduled curate sweep would have drained today's backlog
  anyway; this session mainly pulled that work forward under an idle
  GO/high window and validated the sequential-subagent ingest pattern.

### Next
- `/elevate` next weekly run should evaluate khan2026token's
  pre-flight spend-reservation idea against the coordinator's current
  halt-after-cycle ceilings.
- Watch information-firewall (single-source seedling) for a second
  attestation; watch the typed-enforcement thread (3+ sources) for
  concept ripeness.
- Still open from prior sessions: consider widening `agency: max` to
  the other literature repos.

## 2026-08-01

### Did
- Applied the full instruction-ablation-program (system-proposal
  2026-07-31, accepted): five phases as five claude-system commits
  (d8be0f7, f934124, dc323da, 4b85862, d7521bd).
- Phase 1 deleted the coordinator admission layer (/plan, job/plan
  CLIs, policy.py, jobs/decisions/session_caps tables incl. live DB,
  pretooluse_cap.sh, dashboard /queue). Telemetry untouched.
- Phase 2 single-sourced the drifted contracts (root-detection
  boilerplate, HCE restatements, Diagnostics key drift, agency batch
  scale).
- Phase 3 compiled prose-programs to scripts/kg_lint.py,
  chain_budget.py, new_project.sh with a 22-assertion smoke suite.
- Phase 4 added the Confirmation principle to agency.md (artifact
  writes auto-commit; hypothesis selection confirms under standard,
  auto-advances under max); propose/derive-experiment now branch on
  agency instead of hard-coding confirm.
- Phase 5 scoped rule loading per-project (@imports; global
  ~/.claude/rules link removed) and made the candidates backlog an
  obligation only in agency: max repos. Migrated 16 project repos and
  pushed all.

### Findings
- Live instruction corpus 18.4k → 16.4k words (-11%): dedup was offset
  by new principle/script-contract text. The bigger wins are
  structural: ~1.6k words of rules no longer load on non-research
  sessions, and lint/halting arithmetic now runs as tested code
  instead of prose executed at inference time.
- Dashboard survived the admission-layer removal cleanly (/ 200,
  /queue 404); status + agency CLIs verified.

### Next
- Watch /propose's agency-branch behavior in the max repos — the first
  autonomous proposal write is the real test of phase 4.
- Deeper prose cuts remain available in ingest/digest if the corpus
  number matters; deferred as conservative-by-default.
- The elevate 2026-06-28/07-19 "already enacted" holds cited the now-
  deleted PreToolUse cap + admission gate; re-examine those holds on
  the next /elevate run.

## 2026-09-04

Catch-up rollup for 2026-08-02 → 09-04 (autonomous-period activity lived
only in journal/ + _meta/log.md; a weekly rollup now runs from the Monday
digest cron so NOTES.md doesn't go stale again).

### Did
- Five weekly digest→auto-ingest→curate cycles (08-03..08-31): papers
  103 → 151. Highlight: tang2026wikiskill (Google Research, arXiv 08-27)
  caught by the 08-31 digest and ingested 09-01 at rel 5 / cred 4 —
  5-day paper-to-graph lag, no intervention.
- Concepts 33 → 34: `enforcement-boundary-placement` seeded 09-01,
  mapped into two existing MoCs (no new MoC ripened; 8 MoCs, 0 orphans).
- /elevate raised two proposals (08-16 precompact-addressable-offload,
  08-23 elevate-paired-control); 08-30 run correctly produced zero.
- Ops hardening (09-04, this session + claude-system@0fa249e): nightly
  /promote-moc now gated on a concept-set change (13 consecutive paid
  no-op declines 08-22..09-03); claude_chain filters the SessionEnd
  "Hook cancelled" leak from tracked logs; decline-logging capped to one
  line; elevate ntfy fails silent without NTFY_TOPIC; sweep heartbeat.

### Findings
- The 08-01 watch items resolved themselves: information-firewall got its
  second attestation (wang2026search, seedling → growing), and the
  06-28/07-19 "already enacted" elevate holds were re-examined post-
  ablation by the 08-23 run — closed with "the machinery should stay
  deleted" (docs/system-proposals/_index.md). Nothing left to do there.

### Next
- Five proposals sit `proposed`/undecided (3× 08-02, 08-16, 08-23) —
  human review queue; one later hold is explicitly blocked behind it.
- Still watching /propose's agency-branch first autonomous write.
- Deeper ingest/digest prose cuts remain available; still deferred.

## 2026-09-07

Weekly rollup for 2026-09-05 → 09-07 (sourced from journal/ + _meta/log.md).

### Did
- 09-06 /elevate: 1 proposal from 7 considered — `session-start-limit-first-
  reading` (four echo lines in `hooks/session-start.sh`, on nakayashiki2026when
  + 3 in-graph attestations, Zenodo artifact). Held starharness and ai4ai on
  blocked targets, evomal on Gate 1 + inapplicable threat model, wikiskill as
  already enacted, the enforcement-boundary trio as closed 08-23.
- 09-07 digest → auto-ingest (verdict go/high): 20 candidates, top 6 fetched
  and ingested unattended. Papers 151 → 157, concepts 34 → 36 (15 existing
  concepts updated). 14 candidates left uncurated, file kept in `_candidates/`.
- Seeded `shared-substrate-contagion` (paglieri2026case, wu2026evomal,
  he2026stored, kassis2026scientific). 09-07 /promote-moc declined a 9th MoC —
  one seedling is not a cluster — and mapped it into `capability-layer` and
  `knowledge-organization-for-research-agents`, with prose corrections rather
  than list appends. Still 8 MoCs, 0 orphans.

### Findings
- The 09-01..09-03 watch condition resolved: `enforcement-boundary-placement`
  went 7 → 11 sources with marsden/zheng/ding all on the placement axis, and
  moved seedling → growing. It gained a temporal dimension (a check valid at
  authorization is stale at consumption) and a cost column.
- paglieri2026case lands on this repo directly: `concepts/` is agent-written,
  `/ingest` commits without a gate, and the `@import` contract is also a
  contagion channel. With he2026stored's point that source *count* isn't source
  *independence*, a concept with 11 sources tracing to one misread paper passes
  every check `/lint` runs. Recorded as open questions on the concept, not acted on.

### Next
- Six proposals now sit undecided (3× 08-02, 08-16, 08-23, 09-06) — human
  review queue; two later holds are blocked behind it. Candidate item 20
  (instruction duplication: placement-sensitive, neutral on final accuracy)
  should reach the 09-06 proposal's reviewer before they decide.
- New watch axis: does `shared-substrate-contagion` accumulate ~4 siblings?
  The 09-07 near-misses sit on the lifecycle axis, not the contagion one.
- Still open from 09-04: /propose's agency-branch first autonomous write;
  deeper ingest/digest prose cuts (still deferred).

## 2026-09-14

Weekly rollup for 2026-09-08 → 09-14 (sourced from journal/ + _meta/log.md).

### Did
- 09-08 /curate closed the 09-07 backlog: 16 items → 11 ingested, 5 declined
  with reasons. Papers 157 → 168, concepts held at 35 on purpose (bar: change a
  concept or decline). Repo-To-Skill (MLE-bench +134.3%) went in at relevance 5.
  `shared-substrate-contagion` and `constraint-pinning` both seedling → growing.
- 09-13 /elevate: 0 proposals from 7 considered. Closest miss was running
  kg_lint as a done-gate on /ingest, /curate and /promote-moc (credibility ≈2.6,
  and the concept's own gate is unmet). Added a reviewer note to the 09-06 proposal.
- 09-14 digest → auto-ingest (go/high): arXiv API returned 429, so it fell back
  to OAI-PMH (a complete list, now the default). Top 6 of 20 ingested, papers
  168 → 174, 22 concepts updated, no new concept (declined `harness-supply-chain`).
- /promote-moc declined 09-08 and 09-14: graph unchanged, 35/35 concepts mapped.

### Findings
- goyal2026does applies to this repo: under a writer swap, frontmatter moved
  +0.0004 but prose bodies moved ±13pp. lavrenko2026instruction weakens the
  09-06 proposal: accuracy unchanged, earlier commitment, failed its own audit.
- zheng2026engineering is the first measurement that source independence beats
  model diversity (−40.9 vs −11.3 pts). shen2026revoked: revoked memories
  still drive the unsafe action 43.1% of the time.
- Process slips on 09-14: the digest put the user's email in an arXiv
  User-Agent and ran Workflow without authorization. The 09-08 "kg_lint.py
  missing" flag was wrong: the script lives in `~/claude-system/scripts/`.

### Next
- Six proposals still undecided (3× 08-02, 08-16, 08-23, 09-06), human review queue.
- Check whether downstream `@import ~/...` lines load at all (Claude Code syntax
  is `@<path>`). If not, `used_by:` overstates reach. Run `/memory` in mle-bench.
- Auto-push failed on 09-09 and again on 09-14 ("access rights"). Check the remote auth.
- Curate the 14 leftover candidates in `raw/_candidates/2026-09-14-digest.md`.
  Fix the chen2026fresh and he2026swegate notes, which describe /lint wrongly.
- Still open: `shared-substrate-contagion` sibling watch; /propose's first
  autonomous agency-branch write; deferred ingest/digest prose cuts.

## 2026-09-21

Weekly rollup for 2026-09-15 → 09-21 (sourced from journal/ + _meta/log.md).

### Did
- 09-15 /curate closed the 09-14 backlog: 14 items → 11 ingested, 3 declined.
  Papers 174 → 185, concepts held at 35; 23 gained sources, 21 got prose
  (largest: `hce-evaluation`, `budget-as-ceiling`, `enforcement-boundary-placement`).
- 09-20 /elevate: 2 proposals from 12 considered — `framework-rule-imports-dead`,
  `concept-import-contract-inert` — both resting on a direct measurement of the
  harness rather than a reading of the literature.
- 09-21 digest → auto-ingest (go/high): 1,005 unique in-window arXiv records, 0
  overlap with the graph's 368 IDs, top 6 of 20 ingested. Papers 185 → 191, 18
  concepts touched, count still 35. /curate resolved those 6; 14 stay uncurated.
- /promote-moc declined 09-15 and 09-21 (concept set byte-identical to `67d5f3f`,
  35/35 mapped). Auto-push works again, carrying two stranded 09-20 commits.

### Findings
- A project `CLAUDE.md` `@` import resolves **only inside the project tree** —
  `@~/...`, absolute out-of-tree, in-tree symlink and `--add-dir` all fail. So the
  HCE and agency rules have been in no project session's context since 08-01, this
  one included, and `used_by:` records a declaration, not a read (4 concepts, 1
  downstream repo). Closes the 09-14 open item; re-spelling the directive cannot
  fix it, which corrects the `kapner2026scanning` note's diagnosis.
- Full PDFs overturned the 09-21 digest's own abstract-based rankings four times
  (Agora supplies no worked countermeasure; only the chat half of `shao2026language`
  is contagion; `fan2026empirical` hits `lossless-context-offload` with a
  domain-confounded null; `evidence-gated-completion`'s hold narrows, not clears).
- `max_consecutive_no_improvement: 3` has no tolerance term — a bare `>` against a
  noisy metric resets the stall clock indefinitely (Agora: 5 days chasing 1e-5 bpb
  under 1.3e-3 noise). Recorded in `budget-as-ceiling`; config unchanged.
- Two exposures from SaltBench/Ludwig: the file-read tool sat outside the sandbox in
  every scored Claude Code episode, and a worktree shares its repo's branches, so
  `git log --all` inside one lists sibling experiments.

### Next
- Eight proposals undecided (3× 08-02, 08-16, 08-23, 09-06, 2× 09-20). The queue,
  not the evidence supply, is the binding constraint — fourth cycle running.
- Curate the 14 leftover items in `raw/_candidates/2026-09-21-digest.md`.
- Decide the tolerance term for `max_consecutive_no_improvement`; check downstream
  projects for the worktree `git log --all` exposure.
- Still open: `shared-substrate-contagion` sibling watch; /propose's first
  autonomous agency-branch write; deferred ingest/digest prose cuts.

## 2026-09-28

Weekly rollup for 2026-09-22 → 09-28 (sourced from journal/ + _meta/log.md).

### Did
- 09-22 /curate closed the 09-21 backlog: 15 items (14 leftovers + 1 near-miss) →
  9 ingested, 6 declined, file archived to `_done/`. Papers 191 → 200, 13 concepts touched.
- 09-27 /elevate: 1 proposal from 12 considered — `iterate-no-improvement-noise-band`,
  moving the tolerance-term idea from `budget.yaml` (blocked since 08-02) to
  `/iterate`, where the no-improvement counter is actually computed. 11 held.
- 09-28 digest → auto-ingest (go/high): arXiv search API returned 406, so the harvest
  used OAI-PMH (4,982 in-window cs records, 7 already in graph). 20 candidates; top 6
  ingested. Papers 200 → 206, 13 concepts edited, count still 35.
- /promote-moc declined 09-22 and 09-28 (no concept added, 35/35 mapped).

### Findings
- Abstracts overstate. It is now the expected outcome: 9/9 PDFs on 09-22 and 6/6 on 09-28 read at or below
  their digest ranking. Treat digest framing as a hypothesis. AgentGuard has no
  conditional-vs-always-on ablation, so path-scoped `.claude/rules/` stays unsupported.
- `qu2026propose` does not answer the tolerance question. Its safe referee can't
  certify at `/iterate` sample sizes (1 run never passes; a 1σ gain needs ~6), but it
  adds a rule to the proposal: don't keep adding seeds until the band clears.
- The `@~/` import still fails on Claude Code 2.1.283 (was 2.1.275 on 09-20). This
  is one observation, not a full rerun of the eight-way test.
- Third different arXiv API failure in three runs. OAI-PMH gives a complete week
  instead of top-k per keyword query.

### Next
- Nine proposals undecided (3× 08-02, 08-16, 08-23, 09-06, 2× 09-20, 09-27). The
  09-27 noise-band proposal supersedes the open tolerance-term decision.
- Curate items 7–20 in `raw/_candidates/2026-09-28-digest.md`.
- Make OAI-PMH the default harvester in /digest.
- Still open: downstream worktree `git log --all` check; `shared-substrate-contagion`
  sibling watch; /propose's first autonomous agency-branch write; deferred prose cuts.

## 2026-10-05

Weekly rollup for 2026-09-29 → 10-05 (sourced from journal/ + _meta/log.md).

### Did
- 09-29 /curate closed the 09-28 backlog: 21 items (items 7–20 + 7 near-misses) →
  10 ingested, 11 declined, file archived to `_done/`. Papers 206 → 216, 18 concept edits.
- 10-04 /elevate: 0 proposals from 11 considered. Closest miss was redirect-before-halt
  in `/iterate` step 3. It cleared the evidence bar but was held because the 09-27
  noise-band proposal for the same file is still undecided (no-stacking rule).
- 10-05 digest → auto-ingest (go/high), via OAI-PMH straight away (12,149 cs records,
  no errors). 20 candidates; top 6 ingested. Papers 216 → 222, 17 concept edits.
- /promote-moc declined 09-29 and 10-05. Concept count held at 35 all week, 35/35 mapped.

### Findings
- Abstracts overstate: 31/31 PDFs since 09-22 read at or below their digest entry.
  The usual cause is a headline number taken from the most favourable cut.
- The 09-27 noise-band proposal now has reviewer input. `hu2026analyzing`: rerun the
  baseline 3× once and set the band from that spread, though a 3-run spread is itself
  noisy. `wiedmann2026agents`: build it from re-implementation noise, not seed noise.
  `park2026when`: aim for P(keep | Δ ≤ 0) → 0.
- Redirect-before-halt has support from four systems (one peer-reviewed, three with
  code), and `yan2026traceml` supports it as a controller move, not a prompt line.
  But no paper yet runs redirect against halt.
- `qin2026llm`: agents can edit or delete the transcripts that token counts come from.
  This holds only with permissions bypassed; auto mode cut deletion to 0–20%.

### Next
- Nine proposals undecided (3× 08-02, 08-16, 08-23, 09-06, 2× 09-20, 09-27). Deciding
  09-27 also unblocks redirect-before-halt.
- Curate items 7–20 in `raw/_candidates/2026-10-05-digest.md`.
- Make OAI-PMH the documented default in /digest. It has been used four runs in a row,
  but the skill text still says WebSearch.
- Still open: downstream worktree `git log --all` check; `shared-substrate-contagion`
  sibling watch; /propose's first autonomous agency-branch write; deferred prose cuts.

## 2026-10-12

Weekly rollup for 2026-10-06 → 10-12 (sourced from journal/ + _meta/log.md).

### Did
- 10-06 /curate closed the 10-05 backlog: 26 items (items 7–20 + 12 near-misses) →
  11 ingested, 15 declined, archived to `_done/`. Papers 222 → 233, 23 concept edits.
- 10-11 /elevate: 0 proposals from 8 considered. Redirect-before-halt was the closest
  miss again and was held a second time behind the 09-27 noise-band proposal.
- 10-11 (human): all 9 pending proposals accepted and applied to claude-system (`60f9f4c`).
  CLAUDE.md now reads framework rules by path, because `@~/` imports are still dead on 2.1.296.
- 10-12 digest → auto-ingest (go/high), the fifth OAI-PMH run in a row (10,123 cs records).
  20 candidates; top 6 ingested. Papers 233 → 239, 23 edits across 15 concepts.
- /promote-moc declined 10-06 and 10-12. Concepts held at 35, 35/35 mapped.

### Findings
- Abstracts overstate: 46/48 PDFs since 09-22 read at or below their digest entry.
  `hu2026winners` and `waks2026what` are the first two that matched. (The 10-12 record says
  "35 of 37", but that count leaves out the eleven papers from 10-06.)
- Redirect-before-halt now has controller-level support at matched compute
  (`cai2026forkandflush`). It also has a third harness-beats-prompt result
  (`zhang2026judged`), but still no comparison of redirect against halt.
- The noise band has to come before redirect. In Fork-and-Flush, the stall trigger never fired in 15/25 runs
  because sub-noise gains kept resetting the counter. `hu2026winners` scopes the band to the
  no-improvement counter, not best-version selection, and shows that the seed spread on fixed val items understates noise.

### Next
- Re-run /elevate on redirect-before-halt. The noise band it was waiting on was accepted 10-11.
- Curate items 7–20 + near-misses in `raw/_candidates/2026-10-12-digest.md`.
- Make OAI-PMH the documented default in /digest. The skill text still says WebSearch.
- Still open: downstream worktree `git log --all` check; `shared-substrate-contagion`
  sibling watch; /propose's first autonomous agency-branch write; deferred prose cuts.

## 2026-10-19

Weekly rollup for 2026-10-13 → 10-19 (sourced from journal/ + _meta/log.md).

### Did
- 10-13 /curate closed the 10-12 backlog: 25 items (7–20 + 11 near-misses) → 17 ingested
  (4 near-misses promoted), 8 declined, archived to `_done/`. Papers 239 → 256, 54 edits / 24 concepts.
- 10-18 /elevate: 1 proposal from 7 considered, control passed. **iterate-redirect-before-halt**
  (at counter = ceiling − 1, force an axis change; `redirect=<axis>` log field). Held: `gomez2026can`
  escalation field, re-implementation band, `he2026beneath` entropy trigger.
- 10-19 digest → auto-ingest (go/high). OAI-PMH 503'd on every call, so the harvest fell back to
  arXiv listing pages (new submissions only, six cs categories). 20 candidates; top 6 ingested.
  Papers 256 → 262, 18 edits / 9 concepts.
- /promote-moc declined 10-13 and 10-19. Concepts held at 35, 35/35 mapped.

### Findings
- Abstracts still overstate: 71 PDFs since 09-22, 64 below their digest entry, 7 at, none above.
  (The 10-19 record's "52/54" doesn't reconcile with 46/48 + 17 + 6.)
- Redirect-before-halt: still no redirect-vs-halt arm. `sun2026scipivot` is the first measurement
  of the pivot choice: agents keep their own plan, which supports forcing it in the controller,
  but a forced axis change can pick the wrong axis. `he2026beneath`: edit-type collapse while the
  metric rises is invisible to a stall counter, so the trigger may need a diversity signal.
- Noise band: `ning2026implementation` puts implementation SD at ~2× seed SD. `ding2026harnessdelta`:
  a gain can clear the band and still be a validation-split artifact. The band rules out noise only.
- `mcmillan2026instruction` is null on file size, so the 80-line CLAUDE.md cap is a readability
  rule, not an adherence one. `giampieri2026cortex`: always-on skills were opened 0/198 times.

### Next
- Decide the 10-18 redirect-before-halt proposal (the only one pending).
- Curate items 7–20 + near-misses in `raw/_candidates/2026-10-19-digest.md`.
- Document the /digest harvest order: OAI-PMH, then listing-page fallback. SKILL.md still says WebSearch.
- Still open: downstream worktree `git log --all` check; `shared-substrate-contagion`
  sibling watch; /propose's first autonomous agency-branch write; deferred prose cuts.

## 2026-10-26

Weekly rollup for 2026-10-20 → 10-26 (sourced from journal/ + _meta/log.md).

### Did
- 10-20 /curate closed the 10-19 backlog: 27 items (7–20 + 13 near-misses) → 17 ingested
  (4 near-misses promoted, 3 of them outside the window), 10 declined, archived to `_done/`.
  Papers 262 → 279, 40 edits / 14 concepts.
- 10-25 /elevate: 1 proposal from 7 considered, control passed. **hce-known-bad-preflight**
  (evaluation.md §4: score a do-nothing submission at chain start; above the floor means the
  evaluator is wrong). Held 6, incl. skill-listing scope, /wrap fields, billed-vs-raw tokens.
- 10-26 digest → auto-ingest (go/high). OAI-PMH answered this time. 20 candidates; top 6
  ingested, 24 edits / 13 concepts. Papers 279 → 285.
- /promote-moc declined 10-20 and 10-26. Concepts held at 35, 35/35 mapped.

### Findings
- Abstracts still overstate: 94 PDFs since 09-22, 82 below their digest entry, 12 at, none above.
- Redirect-before-halt: still no redirect-vs-halt arm. `vats2026good` (advisory redirect at a
  controller stall trigger bought nothing) and `zhong2026automating` (a prompt checklist didn't
  hold over 3 days) both say the redirect has to be enforced, not suggested. `oved2026llm`:
  "compute-neutral" should mean equal tokens, not equal cycles. `zhou2026athanor`: don't judge
  a pivot against the chain's best after one round.
- Evaluator integrity: `chen2026when` and `lange2026agentic` show an unchanged evaluator can
  still be wrong or get bypassed, the basis for the preflight proposal. `chen2026auditing`: ~41–45%
  of self-improvement papers use held-out evaluation (human-coded), the base rate for Gate 1 evidence.
- `xu2026stale`: "code wins over a stale CLAUDE.md" holds, but only the stale-file case was
  tested. A conditional /elevate input.

### Next
- Decide the two pending proposals: 10-18 redirect-before-halt (fold in this week's points:
  the redirect is enforced, compute is matched on tokens) and 10-25 hce-known-bad-preflight.
- Curate items 7–20 + near-misses in `raw/_candidates/2026-10-26-digest.md`.
- Document the /digest harvest order (OAI-PMH, then listing-page fallback); SKILL.md says WebSearch.
- Still open: downstream worktree `git log --all` check; `shared-substrate-contagion`
  sibling watch; /propose's first autonomous agency-branch write; deferred prose cuts.

## 2026-11-02

Weekly rollup for 2026-10-27 → 11-02 (sourced from journal/ + _meta/log.md).

### Did
- 10-27 /curate closed the 10-26 backlog: 29 items (7–20 + near-misses) → 16 ingested (2 near-misses
  promoted: `lehmann2026can`, `shao2026do`), 13 declined, archived to `_done/`. Papers 285 → 301,
  51 edits / 21 concepts.
- 11-01 /elevate: 1 proposal from 9 considered, control passed. **precompact-chat-only-constraints**
  (one bullet in `hooks/pre-compact.sh`: quote chat-only process/scope instructions verbatim in the
  compaction summary). Gate 1: `salle2026benchmarks`, `chen2026governance`, `lencevicius2026when`, +1. Held 8.
- 11-02 digest → auto-ingest (go/high). OAI-PMH 503'd again; arXiv API by date + listing fallback.
  20 candidates; top 6 ingested, 21 edits / 13 concepts. Papers 301 → 307.
- /promote-moc declined 10-27 and 11-02 (concepts held at 35, all mapped).

### Findings
- Abstracts still overstate: 116 PDFs since 09-22, 98 below their digest entry, 18 at, none above.
  (The 11-02 digest log says 100/86/14 because it left out the 10-27 batch of 16.)
- Redirect-before-halt: still no redirect-vs-halt arm. `lyu2026where`, `karim2026explore`,
  `chen2026knowing` weakly support an enforced pivot. `srinivasan2026continue` gives the test
  design (stall trigger vs random trigger at a matched rate vs just continuing). A cold restart
  lost in every setting, so a forced pivot should keep the chain's state.
- Known-bad preflight: `shao2026do` supports it (one trace). `kim2026elicitation` (scorers failing
  correct answers) argues for restoring the dropped known-good check. `zhu2026who`: score the do-nothing
  submission from the task's real start state. `zhou2026does`: also compare a gain to best-of-N unchanged.
- `zhu2026precedent` half-closes the `xu2026stale` gap. `busch2026ctxagent` retention probes hit
  the ceiling, so they're neutral on the precompact proposal.

### Next
- Decide the three pending proposals: 10-18 redirect-before-halt, 10-25 hce-known-bad-preflight
  (fold in the known-good check and real start state), 11-01 precompact-chat-only-constraints.
- Curate items 7–20 + near-misses in `raw/_candidates/2026-11-02-digest.md`.
- Document the /digest harvest order (OAI-PMH → arXiv API by date → listing pages); SKILL.md says WebSearch.
- Still open: downstream worktree `git log --all` check; `shared-substrate-contagion`
  sibling watch; /propose's first autonomous agency-branch write; deferred prose cuts.

## 2026-11-16

Rollup for 2026-11-03 → 11-16, two weeks because 11-09 had no entry (sourced from journal/ + _meta/log.md).

### Did
- 11-03 /curate closed the 11-02 backlog: 17 ingested (3 near-misses promoted), 12 declined → `_done/`. Papers 307 → 324.
- 11-08 /elevate: 0 proposals of 10, control `experiment-loop-skill-scoping` passed (marginal). The LLM-judge
  model-ID pin was held (no downstream HCE metric uses a judge) and routed into the 10-25 proposal.
- 11-13 seeded `intent-level-briefing` (downstream `intent-briefing`, ADR 0003). Concepts 35 → 36.
- 11-14 user-directed system review: **all three pending proposals accepted** (10-18, 10-25, 11-01) plus
  measured fixes (Stop hook over-count ~2.4x, `applies_to:` rules never scoped, stage-by-path). Same-day
  trim cut the instruction corpus 18.6k → 9.8k words and added a text budget to /elevate.
- 11-15 /elevate: 0 proposals of 8. Control `hce-evaluator-integrity` failed on the new text budget alone. The user
  settled it in claude-system@88b2253: state the net word change and name an offset; pre-11-14 controls are exempt.
- 11-16 digest (first real run of the trimmed /digest, window 11-02 → now): 20 candidates, top 6 ingested
  (go/high), 17 edits / 10 concepts. Papers 324 → 330. /promote-moc: no new cluster; `governance-by-architecture`
  took `intent-level-briefing` (9 concepts). /promote-moc declined 11-03.

### Findings
- The 11-09 digest failed: cron's login hit its time limit (`claude_chain` failed on opus and sonnet).
  `~/.claude/.env` still has no `CLAUDE_CODE_OAUTH_TOKEN`, so it can happen again.
- arXiv harvest: `export.arxiv.org/oai2` redirects to `oaipmh.arxiv.org/oai`. Its `<created>` field is the
  latest version's date, so new papers were selected by the `2611.` ID prefix instead.
- Abstract vs full text, 11-16 batch: 2 below, 4 at, none above. `zha2026do`: the 2x compaction-violation figure
  holds for only one summarizer, and the closest one to our PreCompact bullet comes in below the full-history rate.
  `chu2026when`: a summary that invents *permission* is the costlier failure, and the bullet doesn't cover it (draft amendment in Curation).
- Commit aa1145e says concepts 36 → 37; the real count is 36 (logged, history not rewritten).

### Next
- Curate items 7–20 + 8 near-misses in `raw/_candidates/2026-11-16-digest.md`; decide the 5 suggested concepts.
- Give cron a long-lived token (`claude setup-token` → `CLAUDE_CODE_OAUTH_TOKEN` in `~/.claude/.env`).
- Document the /digest harvest (OAI-PMH at the new host, select by ID prefix; arXiv API / listing fallback). Step 3 now says only "Search".
- Route the `chu2026when` permission-invention amendment to /elevate (watch the text budget).
- Still open: downstream worktree `git log --all` check; `shared-substrate-contagion` sibling watch;
  /propose's first autonomous agency-branch write.

## 2026-11-23

Weekly rollup for 11-17 → 11-23, all autonomous (sourced from journal/ + _meta/log.md).

### Did
- 11-17 /curate closed the 11-16 digest: 18 ingested (items 7–20 + 5 near-misses), 4 declined → `_done/`.
  43 sections across 20 concepts, insert-only. Papers 330 → 348. /promote-moc declined (36/36 mapped).
- 11-22 /elevate: **1 proposal of 7**, `hce-score-coverage-count` (HCE §4: report `n_scored` of
  `n_attempted`; ungraded ≠ zero; from `liu2026silent`). Control `token-metering-cumulative-double-count`
  passed. Held: `chu2026when` permission amendment (fit), `mehtiyev2026when` dead-path lint (live scan clean),
  `liang2026memory` action gate, `lee2026unfinishedbench`, `gui2026coding` (cred 2); `tsuchida2026do` → intent-briefing.
- 11-23 digest (window 11-16 →): 20 candidates, top 6 ingested (go/high, 13% → 14% weekly), 15 sections /
  10 concepts. Papers 348 → 354; concepts held at 36. /promote-moc declined again.

### Findings
- Abstracts keep overstating: 11-17 batch 8 of 18 below their digest entry, 11-23 batch 3 of 6, none above
  in either. Overstatement clusters where the headline is the best cell or holds by construction.
- `wong2026evaluating` only partly supports the 11-22 proposal (dropped failures push acceptance *up*, unlike
  `liu2026silent`'s zeros); its usable result is that a start-state hash caught non-independent replicates.
- `dhuri2026markdown` is **not** evidence that gates beat prose (script error removed the contrast).
  `guo2026how` App. B.6 supports the 11-14 trim's keep criterion; offsets should be verbatim deletions.
- Ingest commits overstate the concept count as 37 (counts `_README.md`): aa1145e and d6ed063. Fix it in /ingest.
- 11-20 auto-push failed on DNS (github.com unresolvable); later pushes caught up. Cron digests ran on time
  both weeks, but `~/.claude/.env` still has no `CLAUDE_CODE_OAUTH_TOKEN`.
- 12 reader-suggested concepts now wait for a second source (10 from 11-17, 2 from 11-23); none created.

### Next
- Decide proposal 11-22 `hce-score-coverage-count`; weigh the `wong2026evaluating` caveat.
- Curate items 7–20 + near-misses in `raw/_candidates/2026-11-23-digest.md` (held 16th section included).
- Route the 11-23 /elevate candidates: start-state-hash HCE rule, single-run-margin caution, verbatim offsets.
- Give cron a long-lived token (`claude setup-token` → `CLAUDE_CODE_OAUTH_TOKEN` in `~/.claude/.env`).
- Document the /digest harvest (OAI-PMH new host, select by ID prefix); SKILL.md still doesn't.
- Still open: downstream worktree `git log --all` check; `shared-substrate-contagion` sibling watch;
  /propose's first autonomous agency-branch write.

## 2026-11-30

Weekly rollup for 11-24 → 11-30, all autonomous (sourced from journal/ + _meta/log.md).

### Did
- 11-24 /curate closed the 11-23 digest: 20 ingested (items 7–20 + 6 near misses), 2 declined → `_done/`.
  Verdict fell go/high → slow/low mid-run (GPU job), so the rest went in pairs with a re-check between each.
  56 sections across 27 concepts, insert-only. Papers 354 → 374. /promote-moc declined (36/36 mapped).
- 11-29 /elevate: **1 proposal of 6**, `elevate-offsets-quoted-deletions` (text-budget offsets are quoted
  cuts, not rewordings; from `guo2026how`). Control `instruction-ablation-program` passed. Held: single-run
  margins (one chain on the box), start-state hash (one source), `srivastava2026appscibench` validation floor,
  `weston2026sciresearcheval` effort (no target); `ghosh2026truthgate` → intent-briefing.
- 11-30 digest (window 11-23 →, arXiv API only, 2,271 records): 20 candidates, top 6 ingested (go/high,
  30% → 31% weekly), 17 sections / 14 concepts. Papers 374 → 380; concepts held at 36. /promote-moc declined.

### Findings
- Abstracts still overstate: 11-24 batch 5 below / 13 at / **2 above** (first "above", both near misses);
  11-30 batch 4 below / 2 at. Every digest rel-5 came in at 4.
- `zhang2026what` is the second source for the single-run-margin caution: "keep the higher score" lost
  out of sample. `fei2026when`: non-managed Claude Code deny rules can be removed via a permission prompt.
  `fei2026llm`: a verbatim quote in a compaction summary can't be trusted for *grants*.
- Sibling watch closed: `vaid2026causal` is the randomized sibling to `paglieri2026case` for
  `shared-substrate-contagion` (doesn't cover the persistent-library case).
- 15 more reader-suggested concepts wait for a second source (9 from 11-24, 6 from 11-30); none created.
- No concept-count slips in this week's ingest commits, but /ingest SKILL.md is unchanged.

### Next
- Decide proposals 11-22 `hce-score-coverage-count` (add `wang2026harness` budget-hit counts) and 11-29.
- Curate items 7–20 + 10 near misses in `raw/_candidates/2026-11-30-digest.md`.
- Route to /elevate: single-run re-score rule (2 sources now), deny-rule location check, PreCompact grants.
- Give cron a long-lived token (`~/.claude/.env` still has no `CLAUDE_CODE_OAUTH_TOKEN`).
- Document the /digest harvest (arXiv API `submittedDate` query; OAI-PMH fallback); SKILL.md still says "Search".
- Still open: downstream worktree `git log --all` check; /propose's first autonomous agency-branch write.

## 2026-12-01

### Did
- /curate closed `raw/_candidates/2026-11-30-digest.md` → `_done/` (`00641af`): 20 ingested (items 7–20
  + 6 near misses), 4 near misses declined with reasons. Verdict went slow/low (mech-interp GPU job) → go/high
  after item 14, so the batches went 4 pairs, then two batches of 6. 64 sections across 24 concepts,
  insert-only (+3474 −0). Papers 380 → 400; concepts held at 36. /promote-moc declined (unchanged since 86756f6).
- All 24 open IDs checked against the arXiv API before fetching; all matched.

### Findings
- Abstracts still overstate: 9 below / 10 at / 1 above (`shen2026how`: Opus 5.5 medium effort = high on a
  preregistered review gate). Both digest rel-5 items came in at 4 again.
- **`dumitrescu2026simplicity` is not a single-run-margin source** (its "runs" are re-evaluations of one prompt).
- **The box has no deny rules**: `~/.claude/settings.json` has none and no PreToolUse hook; no managed
  settings. The `fei2026when` / `lian2026from` risks apply only once one is added.
- Second source for a GPU-hours-held line in `budget.yaml` (`wang2026humansteered` with `pakhomov2026computewise`).
- `ma2026detour` points at a real gap: nothing says what to do when the agency-verdict call itself fails.
- `beece9e`'s message overstates the paper count (390 → 391; actual 388 → 389), corrected in `79a523d`.
- 19 more reader-suggested concepts wait for a second source; none created.

### Next
- Route to /elevate: fail-closed verdict (no verdict = hold); GPU-hours-held budget line (2 sources);
  evaluation.md matched-budget arm for fan-out gains, split grain, pristine-evaluator ownership,
  reference-free known-good preflight; gate effort floor (never low; no evidence for Opus above medium).
- Decide proposals 11-22 `hce-score-coverage-count` and 11-29 `elevate-offsets-quoted-deletions`.
- Next digest: start `submittedDate` at 202611270000 (the 11-30 method note).
- Still open: cron long-lived token; /digest SKILL.md harvest docs; downstream worktree `git log --all`
  check; /propose's first autonomous agency-branch write.

## 2026-12-07 — weekly rollup (12-01 → 12-07, autonomous + voice decisions)

### Did
- 12-04: proposals 11-22 `hce-score-coverage-count` and 11-29 `elevate-offsets-quoted-deletions` accepted
  (by voice), applied verbatim to claude-system@25b5cc2 (smoke 39/39). /discover `kg-construction-gaps` (20);
  scope widened to agent-built knowledge structures; seeded `write-time-structure-commitment` (rec 1) into
  `mocs/knowledge-organization-for-research-agents`. Concepts 36 → 37.
- 12-05: /curate closed the kg file → `_done/` (`feb15bb`): 4 seeds + 13 items + EDC lead ingested, 6 declined.
  Papers 400 → 418, 28 sections / 11 concepts.
- 12-06: /elevate proposals=0, considered=9; control `hce-retrieval-boundary` passed.
- 12-07: /digest 20 candidates (arXiv API, 3,655 records); autoingest items 1–6 at go/high, papers 418 → 424,
  23 sections / 14 concepts. /promote-moc declined 12-05 and 12-07 (37/37 mapped).

### Findings
- Entries still overstate: kg sweep 6 weaker / 5 match / 2 stronger / 1 mixed (14 read); 12-07 batch 1 above /
  3 at / 2 below. ZenDB saves 30×, not 30% (arXiv metadata error copied into the entry).
- kg-construction-gaps' three questions stay open; the one matched-corpus graph-vs-flat study shows the gap
  vanishing, so corpus, not structure, likely drove the 20–30-point multi-hop wins.
- Fail-closed verdict gap confirmed and still unfixed: `agency_cli.py` has no handler around `verdict()`, and
  /digest step 5 ("On hold, stop. Otherwise …") reads a failed call as permission.
- `fang2026where` reruns unchanged systems: a real source for the single-run-margin caution. `zhang2026from`
  can't test "rules that must hold go in code" (both arms are prose).
- 12 reader-suggested concepts held for a second source (7 kg, 5 digest); nearest: `document-native-segmentation`,
  `navigable-plain-text-index`. 12-04 auto-push failed on DNS during a restart; pushed by hand (`ef431cc`).

### Next
- **Cron token, urgent:** `_meta/elevate.log` warns the CLI sign-in expires 12-05→12-08; `~/.claude/.env` still
  has no `CLAUDE_CODE_OAUTH_TOKEN` (`claude setup-token`).
- Fail-closed verdict: ~4-line catch in `agency_cli.py` emitting `hold` + /digest step-5 wording (bug fix, not proposal).
- Curate items 7–20 + 12 near misses in `raw/_candidates/2026-12-07-digest.md`. Next digest starts at 202612040000.
- Decide kg-construction-gaps recs 2–3 (harvest side-pass, cs.DB; held), and whether >10 MB PDFs move to DVC
  (12 tracked under `raw/`, `lyu2026fantastic` the latest). Next /elevate control: `budget-ceiling-reserve`.
- Still open: /digest SKILL.md harvest docs; downstream worktree `git log --all` check; /propose's first
  autonomous agency-branch write.

## 2026-12-08

### Did
- /curate closed `raw/_candidates/2026-12-07-digest.md` → `_done/` (`453b2b3`). Items 1–6 were already in the graph
  (12-07 autoingest). Items 7–20 were fetched (`a2c56d6`) and ingested one at a time by subagents at verdict
  slow/low, with the verdict re-checked every two items: `30b4c95`…`6838446`, papers 424 → 438, 3–4 concept
  sections each. 14 near misses and 2 out-of-window leads (Skill-V, AutoCompact) were declined with reasons.
- /promote-moc declined (concept set unchanged since 9dd647c, 37/37 mapped). It was logged only.

### Findings
- Entries still overstate. Summaries: 5 at, 9 above, 0 below. The Why lines ran above the text in nearly every
  item. Two numbers were wrong: PaperAnchor's "≤3/100" (actually −3.26) and yang2026explicit's "132 of 143
  misses" (out-of-scope actions; 119 misses).
- The local "2.7% flip on an RTX 5080" (ronan2026where) is one unregistered WSL2/Qwen3-4B setup, and smaller
  output limits flipped 0%. No project here serves through vLLM, so it doesn't set an /iterate noise floor.
- yang2026explicit: with scope stated in the request, the agent took 0 out-of-scope actions in 384 reruns. That
  is the result that applies to this box's prompt-scoped unattended runs, more than the checker numbers.
- chen2026what reaches fixed-field handoff advice, not intent-level briefing (brief style never varied, no
  Claude model). LaunderBench's "Haiku/Sonnet launder" comes from the neutral-origin arm only; on weak origins
  they launder 2 and 0 of 100.
- 14 reader-suggested concepts are held for a second source. The nearest is a "task-identity channel"
  (elassadi2026autoembed + likely lyu2026fantastic).

### Next
- Route to /elevate: the rule for runs that hit their budget (bhatti2026same plus the hce-score-coverage-count
  proposal, now two sources, not in `evaluation.md`). The PreCompact hook uses the conditional search trigger
  srivastava2026you found fails without an explicit instruction.
- Still urgent from 12-07: cron `CLAUDE_CODE_OAUTH_TOKEN`; the fail-closed verdict catch in `agency_cli.py`.
- Next digest starts at 202612040000. Check whether lyu2026fantastic is the second source for "task-identity
  channel".

## 2026-12-14

### Did
- /digest wrote `raw/_candidates/2026-12-14-digest.md`: 20 candidates from 3,450 arXiv records (12-04 → 12-11).
  cs.MA hit 429s four times and needed a separate refetch, or the week would have been missing it.
- Autoingested items 1–6 at verdict go/high, one reader per paper, sections applied serially: `097bccf`, `62e34a5`,
  `8cde0d9`, `74bca2c`, `080860d`, `2b47a8a`. Papers 438 → 444. /promote-moc declined (37/37 mapped).

### Findings
- Against full text, summaries ran 5 at / 1 above; Why lines 4 above / 2 below.
- `/iterate` with one seed passes about half of neutral candidates. In our simulation the multi-seed band passes 17%,
  11% and 5% at 2, 3 and 5 seeds, so it only approaches a 5% test at 5. jalaian2026your didn't test a std band.
- Claude Code ran the tool call after six of seven injected hook faults (xiao2026when, 2.1.337, DeepSeek model);
  only exit 2 blocked. It must be re-tested on this box's version before any PreToolUse hook is trusted.
- The fail-closed verdict fix is wider than planned: a handler inside `agency_cli.py` misses a missing `.venv`
  interpreter or an import error, so the skills must also treat anything but a parsed `go`/`slow` as `hold`.
- harizam2026i's 38% AGENTS-file violation rate doesn't carry to CLAUDE.md (one open model, seat confounded). The
  direction does: repeat a costly rule in the prompt at the step it guards.
- ye2026rsiexam's "repeat noise 0.08" fails on its own per-task data (SE about 0.55–0.65). Estimate a suite mean's
  noise from per-item differences, not from the SD of two or three means.

### Next
- /curate items 7–20 and 14 near misses in `raw/_candidates/2026-12-14-digest.md`. Next digest starts at 202612110000.
- Route to /elevate: `evaluation.md` clause 4 says an ungraded item "sits at the floor", and xiao2026when shows
  unexecuted runs scored as successes. Also bhatti2026same's budget-hit rule, still open from 12-08.
- Fail-closed verdict fix: still not done, scope as above.
- Held for a second source: what an "RSI" benchmark varies, the artifact or the agent (ye2026rsiexam).
- `raw/papers/ye2026rsiexam.pdf` is 14 MB, one more for the open >10 MB → DVC decision.
- The arXiv harvest script still lives only in /tmp and transcripts; a tracked copy would save rebuilding it weekly.

## 2026-12-14 — weekly rollup (12-08 → 12-14, all autonomous)

Covers the week since the 12-07 rollup, from journal/, `_meta/log.md`, the run logs and git. The 12-08 curate and
12-14 digest have their own entries above, so only their totals are repeated here.

### Did
- Week's totals: papers 424 → 444 (14 from the 12-08 curate, 6 from the 12-14 autoingest), 61 new concept sections.
  Concepts held at 37; /promote-moc declined both times it ran.
- 12-13: /elevate raised 1 proposal from 9 ideas considered (`5e0a7a5`): `precompact-drop-duplicate-address`. It
  removes the transcript-path block from `hooks/pre-compact.sh` (−89 words) and reverses
  `precompact-addressable-offload`, applied 10-11. Control `budget-ceiling-reserve` passed.
- 12-09: one read-only session (framework review for a separate engineering-agent design); no repo changes.

### Findings
- Claude Code already adds the transcript path to every compaction summary (62 of 62 on this box). The hook's copy
  was in 17 summaries, with no transcript read after any of them, and it named the wrong file in one subagent compaction.
- PreCompact text reaches the summarizer, not the agent that resumes. That makes the hook the wrong place for
  srivastava2026you's "search first" rule, which /elevate held (one source, cred 2, no code).
- **Corrects the entry above:** bhatti2026same's budget-hit rule is not waiting for /elevate. It was held on 12-13
  because nothing on the box compares budget-stopped runs; the wording is saved in `docs/system-proposals/_index.md`.
- The cron sign-in did not lapse on 12-05 → 12-08 as feared: the 12-13 and 12-14 jobs ran. The stored login now
  expires 2027-01-09.

### Next
- Decide `precompact-drop-duplicate-address` (/elevate recommends adopt), the only proposal pending.
- Before 2027-01-09: run `claude setup-token` and put `CLAUDE_CODE_OAUTH_TOKEN` in `~/.claude/.env` (still missing).
- The 12-14 entry's Next list stands, minus the bhatti2026same item. Next /elevate control: `lint-rule-consistency-pass`.
- Still open from earlier: lyu2026fantastic as second source for "task-identity channel"; kg-construction-gaps
  recs 2–3; downstream worktree `git log --all` check; /propose's first autonomous agency-branch write.

## 2026-12-15 — /curate closed the 12-14 digest

### Did
- /curate on `2026-12-14-digest.md`: 14 ingested (items 7–20), 19 declined (14 near misses, 5 out-of-window leads),
  6 already in the graph. Papers 444 → 458; concepts stay at 37. The candidate queue is empty.
- The verdict was slow/low throughout (other jobs had the CPU), so papers went one at a time, one reader each.
- /promote-moc declined (concept set unchanged). Dispositions are in the file's `## Curation` section.

### Findings
- Against full text, summaries ran 6 at / 7 above / 1 below; Why lines 3 at / 11 above. Treat a digest Why as a
  guess. The usual fault is scope: two experiments joined into one claim, or a pilot called the study.
- **The box's cost meter misprices new models** (found while ingesting reischl2026six). `coordinator/transcripts.py`
  matches prices by name prefix, so Fable 5.2 gets Fable 5's cache-read rate ($1.00 against $0.20 per million) and
  Haiku 5.5 costs $0. One calibration week was over-priced by about 45%. Not fixed.
- "No skill beats optimized skills" (kasturi2026do) is 29/30 against 28/30, with optimizers started from a planted
  fault. "Skills raise resolution to 88.9%" (pasha2026what) used skills of which 10 of 12 state the fix.
- Mini-Frontier-Lab's 3.4% is 2 of 58 trials, and agents found its "expert bar". It doesn't counter lyu2026fantastic.
- An agent kept following its own silently edited record in 23 of 30 cases, under a prompt that said to check it when
  needed (wang2026remembering). So the NOTES.md reading rule is sensible but isn't a safeguard.

### Next
- Fix the price table in claude-system (exact model names, warn on unpriced models), then refit calibration with
  `--force`.
- For /elevate, from this batch: a "did the change act?" check in `/iterate` (meng2026assay); `/iterate` and
  `/propose` losing ideas that failed for non-idea reasons (he2026deconfounded); the unchanged baseline as an
  allowed final submission (zhu2026minifrontierlab); search wording in `pre-compact.sh` (chen2026catch).
- Fail-closed verdict fix: still not done. The item 18 reader reports that `research-curate-sweep.sh` also proceeds
  when the verdict is unreadable.
- Leads to fetch: Gloaguen et al. 2602.11988 (does AGENTS.md help?), 2610.15710 (memory-retirement gates).
- Still open from 12-14: the `precompact-drop-duplicate-address` decision, the sign-in token before 2027-01-09, and
  the >10 MB PDF → DVC decision. Next digest starts at 202612110000.

## 2026-12-15 — harness design in scope; the cluster declined on 12-08 is ingested

Directed session, run beside the nightly `/curate` in a worktree.

### Did
- Scope: harness design is now in scope (`CLAUDE.md`, `README.md`, `docs/decisions/0003-harness-design-in-scope.md`).
- Read in full and ingested zeng2026freehand (rel 4, cred 3), pan2026harnesstax (4, 4) and bulut2026model (3, 3).
- Seeded `concepts/harness-prescription.md`, mapped it into `mocs/agent-architecture.md`, and added evidence to
  context-eviction-policy, hierarchical-delegation, intent-level-briefing, context-proprioception and
  spend-forecast-calibration.
- Amended the 12-07 digest's curation record; the original lines are kept.
- Filed `docs/system-proposals/2026-12-15-curation-mentions-and-clusters.md`, with three parts for Eric to decide.

### Findings
- The three agree that the model decides most of what gets solved and the harness much of the cost. Only Freehand
  tests model strength: first-party harnesses win on Sonnet 5.5, GPT-6 Sol and DeepSeek V4.1 Flash, and lose on
  Opus 5.5, GPT-6-astra and Gemini 4 Carbon. Its authors evaluate their own harness, and nobody has rerun it.
- With Opus 5.5 on TB-Science, Claude Code tied Freehand (54.3 vs 55.2). None of the three tests an always-on system.
- On Claude Code with Opus 5.5, compacting at 65K cost 24 points, and never compacting at 1M showed no detectable
  loss (15 tasks). This box already sets a 1M auto-compact window.
- Claude Code stops jobs started as background tasks when the agent exits (HarnessTax, TB2). Detach anything that
  must outlive a session.
- Freehand was not lost to the keyword filter. The digest fetched its abstract, wrote it up as a name in another
  paper's line, and `/curate` judged the line. The filter did cut one on-theme paper (2612.00693).

### Next
- **Next digest: harness design is a front.** Keep a paper with "harness" or "scaffold" in its title even if it has
  fewer than three research-loop terms, and give every paper named in the file its own line with its own finding.
- Fetch first: arXiv 2609.40303 (*How Much of a Harness Does a Strong Agent Need for Autonomous ML Engineering?*).
  Then 2610.00917, 2609.32459, 2609.11987 and 2612.00693. Abstracts read only; none is in the graph.
- Eric to decide: the three parts of `curation-mentions-and-clusters`, and `precompact-drop-duplicate-address`.

## 2026-12-16 — curation fixes applied; the digest filter is a tracked script

### Did
- Applied all three parts of `curation-mentions-and-clusters` on Eric's go-ahead: claude-system@198bf07 for the
  `/curate` and `/digest` text, and `scripts/digest_filter.py` here (harvest, filter, harness lane), with tests.
- Queued arXiv 2609.40303 in `raw/_candidates/2026-12-16-harness-lead.md`. It had been only a line in this file,
  which no job reads as a queue.

### Findings
- The script reproduces 602 of 605 hits for 12-07 and 511 of 513 for 12-14. The other five were revised on arXiv
  since. The harness lane adds 2 and 1.
- The old dedupe counted a paper as known when any note cited it. Three "graph items" in the 12-07 method note
  have no note: 2606.08106 (PACE, cited by five notes), 2609.36043 (SAGE) and 2608.05810.

### Next
- **Next digest: use `scripts/digest_filter.py` for both the harvest and the filter.** This replaces the 12-15
  instruction to keep harness titles by hand. The range still starts at 202612110000.
- Leads without a note, for a curate or a digest: PACE, SAGE and 2608.05810 above; 2610.00917, 2609.32459,
  2609.11987 and 2612.00693 from 12-15.
- Eric to decide: `precompact-drop-duplicate-address`, the only proposal still pending.

## 2026-12-17 — curate: the ML-engineering harness paper is in the graph

### Did
- `/curate` closed `2026-12-16-harness-lead.md`: brilliantov2026how ingested (rel 5, cred 3), read in full.
- New sections in `harness-prescription`, `context-proprioception` and `evolutionary-expansion`; shorter additions in
  `context-eviction-policy` and `file-as-bus`. `/promote-moc` declined, since no concept was added.

### Findings
- On 30 MLE-bench tasks at equal time, one plain agent session matched or beat AiScientist, Arbor, MLEvolve and
  ScienceFlow on Kimi K3 and GLM 5.2. On Gemma 4 31B it lost to MLEvolve by 10.5 percentile points, which the
  abstract omits. Open-weight models only, the authors' own harness, no code named.
- Scheduled time reminders and low-utilisation reminders lowered scores (GLM 5.2 only). This qualifies
  wang2026clock, where pushing the clock improved adherence to a short budget.

### Next
- The leads listed on 12-16 still have no note and are still only in this file: 2606.08106, 2609.36043, 2608.05810,
  2610.00917, 2609.32459, 2609.11987, 2612.00693. Add 2608.14354 (ScienceFlow) and 2607.03691.
- **Next digest: use `scripts/digest_filter.py`**, range from 202612110000.
- Untested here: one long session against an `/experiment` chain at equal time.
- Eric to decide: `precompact-drop-duplicate-address`.

## 2026-12-21 — digest: 30 papers ingested, two stopped by a safety classifier

### Did
- `/digest` wrote `raw/_candidates/2026-12-21-digest.md` (20 of 542 filter hits). The nine leads carried in this file,
  plus seven from the web searches, went into a second file, now closed: 12 ingested, 4 declined.
- Ingested 18 digest items and 12 leads (papers 462 → 492). Subagents read and wrote the notes; key figures were
  spot-checked against the text, and 25 concept pages were edited in two passes.

### Findings
- **Separate contexts stop paying on newer models.** On Sonnet 5 and Gemini 3.8 Flash the same roles in one context
  did as well outside document search (luyten2026what). `hierarchical-delegation` gave isolation as the reason to split.
- **The harness claim has a counter-case.** On repository builds the fuller harness helped the strongest models
  (hu2026beyond). `harness-prescription` now says so.
- **Six differing pairs is the least an exact paired test can pass at one-sided 0.025** (radwan2026onus).
- **Unseen data and a multiplicity correction are both needed**: each alone left up to about half of claims false
  (liu2026controlling).
- Claude Code's docs list a hook setting, `onFailure: "block"` (v2.1.295+). Not tested here.

### Next
- **Eric to decide:** whether to read 2612.21278 and 2612.24873 (akhavan2026notes, jin2026memory). A safety classifier
  stopped the subagent that had both, with no reason given. Don't retry them unattended.
- Next digest: `scripts/digest_filter.py`, range from 202612180000. It dropped yang2026did (under three loop terms),
  which was worth ingesting; the dropped titles are still worth a skim.
- The digest file stays open for its 16 near misses and 2611.29727.
- Untested here: one long session against an `/experiment` chain at equal time.
- Eric to decide: `precompact-drop-duplicate-address`.

## 2026-12-21 — weekly rollup (12-15 → 12-21, scheduled runs + two directed sessions)

Covers the week since the 12-14 rollup, from journal/, `_meta/log.md`, the run logs and git. The curates, the digest
and the harness sessions have their own entries above, so only totals and what those entries lack are here.

### Did
- Week's totals: papers 444 → 492 (12-15 curate 14, harness cluster 3, 12-17 curate 1, today 30). Concepts 37 → 38
  (`harness-prescription`). /promote-moc declined at each of its four runs.
- 12-20: /elevate raised nothing from 10 ideas considered (`8afadd0`); control `lint-rule-consistency-pass` passed.
  This run had no entry here. One proposal was filed all week, `curation-mentions-and-clusters`, at Eric's direction.

### Findings
- /elevate found the box already does most of what the harness papers recommend: late compaction, rules re-read when
  a skill runs, no mid-session reminders. It held "fewer subagents in `/experiment`" because the papers test
  splitting up a task, not keeping the tester separate from whoever had the idea.
- **Three items carried above are closed.** The price table was fixed on 12-15 (claude-system@db79179). The fail-closed
  verdict fix is off: Eric chose on 12-15 that a broken checker alerts and work carries on (`agency.md`). The `/iterate`
  and `/propose` ideas lost their target when `/experiment` replaced both skills (4bb6259).

### Next
- Today's Next list above stands, including the `precompact-drop-duplicate-address` decision.
- Before 2027-01-09: run `claude setup-token` and put `CLAUDE_CODE_OAUTH_TOKEN` in `~/.claude/.env` (still missing).
- Eric to decide: mark `iterate-redirect-before-halt` and `iterate-no-improvement-noise-band` as superseded in the
  proposal index (both still read accepted), and whether PDFs over 10 MB move to DVC (14 now, `jin2026memory` at 27 MB).
- For /elevate: `evaluation.md` says an ungraded item "sits at the floor", but xiao2026when shows unexecuted runs scored
  as successes. The 12-20 run didn't take it up. Next control: `precompact-addressable-offload`.
- Leads in no open candidates file: 2602.11988 (does AGENTS.md help?) and 2610.15710 (memory-retirement gates).

## 2026-12-27 — /elevate (scheduled)

### Did
- /elevate raised 1 proposal from 11 ideas considered: `hce-ungraded-default-direction`. It corrects one sentence of
  `evaluation.md` §4 (+6 words). Control `precompact-addressable-offload` passed.
- Added a dated update to the pending `precompact-drop-duplicate-address`. Its read count went from 0 of 17 to 2 of 21.
  It still recommends adopt, on redundancy alone.

### Findings
- §4 says an ungraded item "sits at the floor". Under a loss, a stored zero is the best score, and `chemrage-research`
  reports log loss. It leaves unscored matches out, so no number there is wrong.
- The gates check evidence and simplicity, not whether the claimed gap exists. The control passed on a premise that
  turned out to be false.

### Next
- **Eric to decide:** `hce-ungraded-default-direction` and `precompact-drop-duplicate-address`.
- Still open from 12-21: marking the two dropped `/iterate` proposals as superseded.
- For intent-briefing: `yang2026did`'s wording that names four kinds of deviation to report.
- Next /elevate control: `elevate-paired-control`.

## 2026-12-28 — digest: 32 papers ingested, both of the day's files closed

### Did
- `/digest` read 210 abstracts out of 511 filter hits and listed 20. All 20 were ingested, plus four older leads and
  the eight strongest near misses (papers 499 → 531). The other 20 near misses were declined with reasons.
- Subagents read each paper in full, one at a time. Key figures were checked against the PDFs, and 25 concept pages
  got dated sections. `/promote-moc` declined: no new concept.
- Corrected `mcmillan2026instruction`, which said context files "reduce task success". That was v1's wording, and
  no drop is significant (gloaguen2026evaluating).

### Findings
- **A compiled wiki did not beat an agent searching the raw files on recall.** It halved the tokens for
  multi-document questions, and its authors credit pages of about 2,100 tokens (switzer2026rag). Our concept pages
  average about 17,000, and `hce-evaluation.md` is near 89,000, because each ingest adds a section and none is folded back.
- **Who runs the research loop depends on the model.** The same greedy loop won all five tasks when an Opus 4.6
  session ran it, and one of five with Sonnet 4.5 (jia2026when). Jobs here that fall back to Sonnet are exposed.
- **Five-run tests don't protect a chain.** Over 100 null decisions, a Welch test accepts something false in 53% of
  loops. Report a chain's gain from fresh runs of the final state (jalaian2026measure).
- **A time-boxed training run measures its neighbours too.** On a shared node, unchanged code moved by 3.7 times the gain
  the loop was told to look for (jalaian2026measure). Fix steps, not minutes, on this GPU.
- **A visible rule can lose to learned memory**: broken in 64 of 72 trials on one model build, 5 of 72 on a later one
  (lu2026when).
- Abstracts overstate: 18 of the 32 stood clearly above their own full text. Two entries in this digest repeated
  such a claim and are corrected in its Curation section.

### Next
- **Eric to decide:** whether to split or condense the largest concept pages. `hce-evaluation.md` is the obvious
  first one. The evidence is one study on business documents, and the page sizes are measured.
- Still held for Eric: 2612.21278 and 2612.24873 in the 12-21 digest file. Not retried.
- For /elevate: "report a chain's gain from fresh runs of the final state" and "fix steps, not minutes, on a shared
  GPU" are not in `evaluation.md` or `/experiment`.
- Next digest: range from 202612240000. The filter dropped three listed papers for having under three loop terms, so
  the dropped titles are still worth reading.
- Re-check when `enforcement-boundary-placement` is revised: 2612.39844 and 2612.38902.

## 2026-12-28 — weekly rollup (12-22 → 12-28, all scheduled runs)

Covers the week since the 12-21 rollup, from journal/, `_meta/log.md`, the run logs and git. The 12-27 /elevate and
today's digest have their own entries above, so only totals and what those entries lack are here.

### Did
- Week's totals: papers 492 → 531 (12-22 curate 7, today 32). Concepts stay at 38, with 29 of them edited.
  /promote-moc declined both times it ran. One proposal was raised, `hce-ungraded-default-direction`.
- 12-22: /curate worked through the 12-21 digest's near misses, 7 ingested and 10 declined (`aec4fbb`). It had no
  entry here.
- 12-23 → 12-28: all six nightly /curate runs did nothing. The only open file holds just the two papers waiting on Eric.

### Findings (from the 12-22 papers)
- **Citing evidence for a learned rule doesn't show that it works.** A gate admitted 55 of 89 proposed rules, and
  held-out results did not move. The null is weak: only 16 pairs differed (heander2026admitted).
- **Disagreement among scorers doesn't flag bad winners.** 35–45% of the picked attempts that the agent called done
  failed the real tests. The spread of four reward models was near chance (AUROC 0.51–0.57), while one strong LLM
  judge reading the patch reached 0.78–0.83 (morante2026auditing).
- **Clearing old tool results at every step wastes the prompt cache**: 1.7–3.1 times the best schedule's cost at a
  12.5× price ratio (jia2026mark).
- All seven papers read weaker in full than in their abstracts, the same pattern as today's 32.
- Concept pages took 1,134 new lines this week and lost 2, which bears on the split-or-condense decision above.

### Next
- Today's Next list above stands. So do the two proposal decisions and the `yang2026did` item from 12-27.
- **Eric, before 2027-01-09:** run `claude setup-token` and put `CLAUDE_CODE_OAUTH_TOKEN` in `~/.claude/.env`. It is
  still missing, and the stored login expires that day.
- **Eric to decide:** read or decline the two held papers. Until then the nightly /curate has nothing to do between digests.
- Eric to decide: the two superseded `/iterate` proposals (index still says accepted), and whether the 14 PDFs over
  10 MB move to DVC.
- Untested here: one long session against an `/experiment` chain at equal time.
