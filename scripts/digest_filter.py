#!/usr/bin/env python3
"""The arXiv harvest and keyword filter behind the weekly /digest.

Screens a week of arXiv (~3,500 records) down to the titles worth reading.
Ranking happens afterwards, by reading. Change the terms here, by commit, so
what each week screened out can be checked later.

  digest_filter.py harvest 202612110000 202612210700 recs.json
  digest_filter.py filter recs.json --hits hits.json --dropped dropped.tsv

A record passes when it has an agent term, at least three research-loop terms,
no application-domain term in the title, and no entry of its own in this repo yet.

Harness lane: a title naming a harness or scaffold does not need the
research-loop terms, because harness design is in scope on general-agent
evidence (docs/decisions/0003-harness-design-in-scope.md). The other rules
still apply. Titles that pass only by the lane are marked `[harness lane]`.
"""
import argparse
import json
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

CATS = "cs.AI cs.LG cs.CL cs.SE cs.MA cs.HC cs.IR cs.DL cs.CY cs.NE stat.ML".split()

AGENT = re.compile(
    r"\b(agent|agents|agentic|harness|scaffold|claude code|codex|autonomous"
    r"|multi-agent|llm-based system|coding assistant)\b", re.I)

# Substrings, counted once each over title and abstract.
LOOP = [
    "research", "experiment", "evaluat", "benchmark", "memory", "skill", "permission",
    "verif", "reward hack", "overfit", "holdout", "held-out", "budget", "compute",
    "context", "compaction", "delegat", "subagent", "orchestrat", "knowledge graph",
    "literature", "scientific", "discovery", "hypothes", "reproduc", "self-improv",
    "self-evol", "grader", "judge", "audit", "safety", "governance", "policy", "tool",
    "long-horizon", "planning", "search", "kaggle", "mle-bench", "paperbench",
    "ablation", "variance", "seed", "noise", "provenance", "citation", "retriev",
    "trajectory", "failure"]
LOOP_MIN = 3

DOMAIN = re.compile(
    r"\b(medical|clinical|patient|radiolog|drug|molecul|protein|chemis|materials|finance"
    r"|financial|trading|legal|law|autonomous driving|vehicle|robot|traffic|power grid"
    r"|energy|agricultur|education|student|tutor|game|e-commerce|recommend|marketing"
    r"|healthcare|cancer|genom|weather|satellite|wireless|6g|network slicing|manufactur"
    r"|supply chain|cyber|malware|phishing|smart contract|blockchain|mental health"
    r"|emotion)\w*", re.I)

# The noun, inside compounds too (HarnessTax, Meta-Harness), not "harnessing X".
HARNESS = re.compile(r"harness(?!ing|ed)|scaffold", re.I)


def verdict(rec, known=()):
    """(passes, reason) for one record. The reason is why it dropped, or its lane."""
    if rec["id"] in known:
        return False, "already in the repo"
    text = rec["title"] + " " + rec["abstract"]
    if not AGENT.search(text):
        return False, "no agent term"
    if DOMAIN.search(rec["title"]):
        return False, "domain title"
    if sum(t in text.lower() for t in LOOP) >= LOOP_MIN:
        return True, "loop terms"
    if HARNESS.search(rec["title"]):
        return True, "harness lane"
    return False, f"under {LOOP_MIN} loop terms"


def known_ids(root):
    """arXiv IDs with an entry of their own: a literature note, or a line in a
    candidates file. A paper that other notes only cite is still unread, so it
    is not known. (Until 2026-12-16 any mention counted.)"""
    arxiv = r"(2\d{3}\.\d{4,5})"
    own = {"literature": rf"^(?:url|source):.*?{arxiv}",
           "raw/_candidates": rf"^(?:- \*\*URL:\*\* .*?|- \W*|\|[^|]{{0,12}}\|\s*){arxiv}"}
    return {i for d, entry in own.items() for p in (root / d).rglob("*.md")
            for i in re.findall(entry, p.read_text(errors="ignore"), re.M)}


def harvest(start, end):
    ns = {"a": "http://www.w3.org/2005/Atom"}
    recs, missing = {}, []
    for cat in CATS:
        at, total = 0, None
        while total is None or at < total:
            q = urllib.parse.urlencode({
                "search_query": f"cat:{cat} AND submittedDate:[{start} TO {end}]",
                "start": at, "max_results": 1000,
                "sortBy": "submittedDate", "sortOrder": "ascending"})
            for wait in (15, 45, 90, None):
                try:
                    data = urllib.request.urlopen(
                        "https://export.arxiv.org/api/query?" + q, timeout=120).read()
                    break
                except OSError as e:
                    print("retry", cat, at, e, file=sys.stderr)
                    if wait:
                        time.sleep(wait)
            else:
                missing.append(f"{cat} from {at}")
                break
            feed = ET.fromstring(data)
            total = int(feed.findtext("{http://a9.com/-/spec/opensearch/1.1/}totalResults"))
            entries = feed.findall("a:entry", ns)
            for e in entries:
                i = e.findtext("a:id", "", ns).split("/abs/")[-1].split("v")[0]
                recs[i] = {
                    "id": i,
                    "title": " ".join(e.findtext("a:title", "", ns).split()),
                    "abstract": " ".join(e.findtext("a:summary", "", ns).split()),
                    "published": e.findtext("a:published", "", ns),
                    "authors": len(e.findall("a:author", ns)),
                    "comment": " ".join(e.findtext(
                        "{http://arxiv.org/schemas/atom}comment", "").split()),
                    "cats": [c.get("term") for c in e.findall("a:category", ns)]}
            print(cat, at, len(entries), "of", total, file=sys.stderr)
            time.sleep(3)
            if not entries:
                if at < total:
                    missing.append(f"{cat} from {at}")
                break
            at += len(entries)
    return list(recs.values()), missing


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    h = sub.add_parser("harvest")
    h.add_argument("start", help="YYYYMMDDHHMM, UTC")
    h.add_argument("end")
    h.add_argument("out")
    f = sub.add_parser("filter")
    f.add_argument("recs")
    f.add_argument("--hits", help="write the passing records here as JSON")
    f.add_argument("--dropped", help="write id, reason, title of every drop here")
    f.add_argument("--known", help="file of arXiv IDs to skip, for replaying a past week")
    a = ap.parse_args()

    if a.cmd == "harvest":
        recs, missing = harvest(a.start, a.end)
        Path(a.out).write_text(json.dumps(recs))
        print(len(recs), "records")
        if missing:
            sys.exit("INCOMPLETE, missing: " + "; ".join(missing))
        return

    recs = sorted(json.loads(Path(a.recs).read_text()), key=lambda r: r["id"])
    known = (set(Path(a.known).read_text().split()) if a.known
             else known_ids(Path(__file__).resolve().parent.parent))
    out = [(r, *verdict(r, known)) for r in recs]
    hits = [(r, why) for r, ok, why in out if ok]
    for r, why in hits:
        print(r["id"], r["title"], "[harness lane]" if why == "harness lane" else "")
    if a.hits:
        Path(a.hits).write_text(json.dumps([r for r, _ in hits]))
    if a.dropped:
        Path(a.dropped).write_text("".join(
            f"{r['id']}\t{why}\t{r['title']}\n" for r, ok, why in out if not ok))
    counts = Counter(why for _, _, why in out)
    print(f"{len(recs)} records, {len(hits)} hits;",
          ", ".join(f"{k}: {n}" for k, n in counts.most_common()), file=sys.stderr)


if __name__ == "__main__":
    main()
