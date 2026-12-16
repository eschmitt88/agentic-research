"""Run: make test (stdlib only)."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from digest_filter import known_ids, verdict  # noqa: E402


def rec(title, abstract="", id="2612.00001"):
    return {"id": id, "title": title, "abstract": abstract}


THREE = "An agent study with a benchmark, a tool and a budget."
TWO = "An agent study with a benchmark and a tool."


class Filter(unittest.TestCase):
    def test_documented_rules(self):
        self.assertEqual(verdict(rec("X", THREE)), (True, "loop terms"))
        self.assertEqual(verdict(rec("X", TWO)), (False, "under 3 loop terms"))
        self.assertEqual(verdict(rec("X", "benchmark tool budget")), (False, "no agent term"))
        self.assertEqual(verdict(rec("Clinical X", THREE)), (False, "domain title"))

    def test_known_ids_are_skipped(self):
        self.assertFalse(verdict(rec("X", THREE), {"2612.00001"})[0])

    def test_harness_lane_waives_only_the_loop_terms(self):
        for title in ("Is a Harness Advantage Model-Specific?", "HarnessTax", "Model or Scaffold?"):
            self.assertEqual(verdict(rec(title, TWO)), (True, "harness lane"), title)
        self.assertEqual(verdict(rec("A Harness", "no such term"))[0], True)  # "harness" is an agent term
        self.assertFalse(verdict(rec("Scaffolded Splatting", "images"))[0])
        self.assertFalse(verdict(rec("A Robot Harness", TWO))[0])
        self.assertFalse(verdict(rec("Harnessing Agents for Video", TWO))[0])

    def test_a_mention_is_not_an_entry(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            for path, text in (
                    ("literature/papers/a.md", 'url: "https://arxiv.org/abs/2612.00001"\ncites 2612.00009'),
                    ("raw/_candidates/_done/b.md",
                     "- **URL:** https://arxiv.org/abs/2612.00002\n- 2612.00003 *Near miss.* Pairs with 2612.00008.\n"
                     "| nm | 2612.00004 Title | declined |\n- **2612.00005** x\nalong with `2612.00007`"),
                    ("NOTES.md", "- 2612.00006")):
                (root / path).parent.mkdir(parents=True, exist_ok=True)
                (root / path).write_text(text)
            self.assertEqual(known_ids(root), {f"2612.0000{n}" for n in range(1, 6)})


if __name__ == "__main__":
    unittest.main()
