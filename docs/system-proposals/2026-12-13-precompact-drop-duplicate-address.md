---
kind: system-proposal
slug: precompact-drop-duplicate-address
added: "2026-12-13"
target: "claude/hooks/pre-compact.sh"
change_type: removal
adds_surface_area: false
evidence_citekeys: [fan2026empirical, salle2026benchmarks, busch2026ctxagent]
evidence_strength: "code-released (salle2026benchmarks, busch2026ctxagent); 3 independent groups; credibility ~3.3 (4/3/3); plus box transcripts"
status: proposed            # proposed | accepted | rejected | superseded
recommendation: adopt
---

# PreCompact: drop the transcript-address block, which Claude Code already supplies

This reverses `precompact-addressable-offload` (proposed 08-16, applied
10-11). That proposal said to watch "whether the address ever actually
gets dereferenced". This is that check. The principle it rested on (a
summary should carry the address of what it replaced) still holds. The
harness was already meeting it, and the proposal missed that.

## The change

In `claude/hooks/pre-compact.sh`, delete the final block:

```bash
if [ -n "$transcript" ]; then
  cat <<EOF

The full pre-compaction transcript stays on disk at:
  $transcript

Compaction demotes detail; it does not delete it. Write the address with
whatever you persist — cite this path (and the file + heading you wrote to)
so a later turn can recover the exact original instead of trusting the
summary. If after compaction the summary looks like it dropped something,
read this file rather than reconstructing from memory.
EOF
fi
```

and replace the payload parsing that only fed it:

```bash
# transcript_path is a common hook-input field (token_logger.sh and
# status_emit.sh read it the same way). Bounded read, as in session-end.sh.
payload="$(timeout 2 cat || true)"
transcript="$(printf '%s' "$payload" | jq -r '.transcript_path // empty' 2>/dev/null || true)"
```

with:

```bash
# Drain the payload; no field is needed. Claude Code appends the transcript
# path to every compaction summary itself.
timeout 2 cat > /dev/null || true
```

The three bullets, including the 11-14 chat-only-instructions bullet, are
untouched. I ran the edited script on a scratch copy: it exits 0, and its
output differs from today's only by the missing block.

## Why (logical case)

**The harness already says it.** Claude Code ends each summary with: "If
you need specific details from before compaction (like exact code
snippets, error messages, or content you generated), read the full
transcript at: `<path>`". I scanned every session transcript still on this
box. The line is in all 62 compaction summaries, from v2.1.233 (08-15) to
v2.1.336 (12-11), for automatic and manual compaction, in main sessions
and subagents.

**The hook's text goes to the summarizer, not to the agent that resumes.**
Claude Code's own hook help says PreCompact stdout is "appended as custom
compact instructions". So the block can only act by getting the summarizer
to write a second copy of the path. It does: 17 of the 19 summaries since
10-11 carry the path in their body, against 0 of 43 before. The harness's
line then follows with the same path.

**The second copy has not been used.**

| | compactions | transcript read afterwards |
|---|---|---|
| Before 10-11 (harness line only) | 43 | 4 |
| Since 10-11, path also in the body | 17 | 0 |
| Since 10-11, harness line only | 2 | 1 |

The counts are too small and too clustered to show that the block hurts.
They give no sign that it helps.

**The second copy can be wrong.** In a subagent compaction on 11-09 the
body named the *parent* session's transcript as the "full pre-compaction
transcript", and the harness's line named the subagent's own file. The
summary gave two addresses, and the hook's was the wrong one.

## Why (reputable evidence)

No source tests a duplicated address. What they show is that an offered
address is rarely the binding constraint when work lives in files, so
there is little for a second copy to add.

- **fan2026empirical** (cred 4, no code). The matched test of an address:
  same eviction, with and without a recall handle. Mean difference −0.36
  points over 32 comparisons, and 36 of 64 recall-enabled settings never
  used the handle.
- **salle2026benchmarks** (cred 3, code). The closest design: the summary
  states the path of the full serialized history. Near baseline for two
  models on PaperBench, lower for a third, no change on ProgramBench. The
  paper does not report whether agents opened the file.
- **busch2026ctxagent** (cred 3, code). A recall handle on every evicted
  tool result was called 3 times by Opus 5.5 over three sessions of 100+
  turns, and never by five of the seven models.

Not counted towards the gate: `srivastava2026you` (cred 2, no code) ran an
arm with the transcript path and a shell, but no added instruction. It
scored 73–78% on recall, against 22–23% for the summary alone. That is
evidence that *an* address matters, and the harness's line keeps one.

Gate 1 passes on released code (two sources). The case for removal rests
mainly on the box measurement, as it did for `instruction-ablation-program`.

## Simplicity assessment

Pure removal: 41 lines to 26, one `jq` call and one conditional gone, and
the hook no longer depends on a payload field.

**Net word change: −89** (291 → 202 for the file). The text sent to the
summarizer at each compaction drops by 68 words, from 164 to 96.

Alternatives considered:
- **Keep the block and fix the subagent path.** More code to maintain a
  copy of something the harness gets right.
- **Keep only "cite this path in what you persist".** This is the block's
  one unique request. See the first risk.

## Risks & what could make this wrong

- **One behaviour is lost.** The block also asks for the path to be cited
  in whatever is persisted. That followed 3 of the 19 compactions: two in
  `NOTES.md`, one in a scratch file. I found no later use, but did not
  search other sessions for one. The SessionEnd hook already writes the
  session id to `journal/`, and the transcript's filename is that id.
- **It relies on an undocumented harness line.** If Claude Code drops it,
  summaries lose their address with no error. The line was present across
  four months of versions. To re-check, grep a recent compacted session
  for "read the full transcript at".
- **The usage comparison is weak.** 42 of the 43 earlier compactions come
  from one long session, as do all 4 reads. The argument for removal is
  redundancy, not the read rate.
- **Evidence transfer.** The three sources compare an address with none.
  Read carelessly, they argue against the harness's line too. This
  proposal makes no such claim.

## Recommendation

**Adopt.** The address stays available after every compaction, the hook
gets shorter, and one source of wrong paths goes away. If the citation
habit matters to you, the place for it is `/wrap`, whose reader can act on
it.

## Update 2026-12-27: the read count has changed

Four more compactions carried the path in the summary body, and two of them
were followed by a read of that transcript: 12-21 (`chemrage-research`,
eight seconds later) and 12-26. So "path also in the body" is now 2 reads in
21, not 0 in 17. "The second copy has not been used" can no longer be
claimed. The two copies give the same path, so nobody can tell which one
prompted the read.

The main argument is unaffected. Claude Code's own line was in all four
summaries too (v2.1.346 and v2.1.355). **Still adopt**, on redundancy and the
wrong subagent path, not on lack of use.
