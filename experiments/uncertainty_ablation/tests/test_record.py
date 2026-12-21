"""Keep the saved plan and the paired results traceable from the reading guide."""
import csv
import hashlib
import json
from pathlib import Path
from statistics import mean
import unittest

HERE = Path(__file__).resolve().parents[1]


class PublishedRecordTests(unittest.TestCase):
    def test_plan_matches_the_recorded_run(self):
        metadata = json.loads((HERE / "results" / "run_metadata.json").read_text(encoding="utf-8"))
        actual = hashlib.sha256((HERE / "PLAN.md").read_bytes()).hexdigest()
        self.assertEqual(actual, metadata["plan_sha256"])

    def test_guide_reports_the_archived_seed_contrasts(self):
        guide = (HERE / "README.md").read_text(encoding="utf-8")
        with (HERE / "results" / "distance_benefit_contrast.csv").open(newline="") as stream:
            rows = list(csv.DictReader(stream))
        self.assertCountEqual([row["seed"] for row in rows], ["11", "29", "47", "83"])
        keys = ("local_benefit", "distant_benefit", "distant_minus_local_benefit")
        for row in rows:
            seed = row["seed"]
            line, = [line for line in guide.splitlines() if line.startswith(f"| [{seed}](")]
            self.assertIn(f"sample={seed})", line)
            values = [f"{float(row[key]):+.4f}".replace("-", "−") for key in keys]
            self.assertTrue(line.endswith(" | ".join(values) + " |"), seed)
        difference = mean(float(row[keys[-1]]) for row in rows)
        self.assertIn(f"**{difference:.4f}**".replace("-", "−"), guide)
