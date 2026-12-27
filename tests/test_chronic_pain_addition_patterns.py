"""The side analysis' chronic-pain target matches 'chronic' and 'pain' in either order, and 'nociplastic pain'."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

import yaml

CONFIG = Path(__file__).resolve().parents[1] / "chronic_pain_condition_addition" / "config" / "condition_patterns_cohort.yaml"


class ChronicPainAdditionPatternTests(unittest.TestCase):
    def setUp(self) -> None:
        patterns = yaml.safe_load(CONFIG.read_text(encoding="utf-8"))["targets"]["chronic_pain"]["patterns"]
        self.patterns = [re.compile(p, re.IGNORECASE) for p in patterns]

    def matches(self, condition: str) -> bool:
        return any(p.search(condition) for p in self.patterns)

    def test_matches(self) -> None:
        for condition in (
            "Chronic Pain", "Chronic Widespread Pain", "Chronic Primary Pain", "Chronic Back Pain",
            "Chronic Primary Orofacial Pain (CPOP)", "Chronic Lower Back Pain (CLBP)", "Pain, Chronic",
            "Chronic Musculoskeletal Pain", "Back Pain Lower Back Chronic", "Non-specific Chronic Back Pain",
            "Nociplastic Pain", "nociplastic  pain", "CHRONIC PAIN",
        ):
            self.assertTrue(self.matches(condition), condition)

    def test_non_matches(self) -> None:
        for condition in ("Acute Pain", "Chronic Fatigue Syndrome", "Postoperative Pain", "Depression", "Nociplastic"):
            self.assertFalse(self.matches(condition), condition)


if __name__ == "__main__":
    unittest.main()
