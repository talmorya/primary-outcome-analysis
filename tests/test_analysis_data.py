"""Tests for the analysis notebook's data preparation."""

from __future__ import annotations

import unittest

import pandas as pd

from ctgov_pipeline.analysis_plots import round_to_100
from ctgov_pipeline.analysis_data import (
    add_derived_columns,
    back_pain_three_groups_by_year_and_country,
    three_groups_by_year_and_condition,
    PSYCH_GROUP,
    first_listed_outcomes,
    intervention_labels,
    psychological_subtype_labels,
    cohort_summary_table,
    companion_outcome_table,
    companions,
    condition_outcome_table,
    cooccurrence,
    fisher_exact_two_sided,
    outcome_by_group,
    psychological_subtypes,
    subtype_outcome_table,
    wilson_interval,
)


def _tables() -> tuple[pd.DataFrame, pd.DataFrame]:
    base = {
        "eligible_back_pain": False, "eligible_fibromyalgia": False, "eligible_migraine": False, "eligible_headache": False,
        "raw_study_first_post_date": "2020-05-01", "exclusion_detail": None, "exclusion_reason": None,
    }
    rows = [
        {**base, "nct_id": "N1", "cohort_inclusion_status": "included", "intervention_categories": "cognitive_behavioral_skills | physical_rehabilitation",
         "is_multimodal": False, "eligible_back_pain": True},
        {**base, "nct_id": "N2", "cohort_inclusion_status": "included", "intervention_categories": "physical_rehabilitation",
         "is_multimodal": True, "eligible_migraine": True},
        {**base, "nct_id": "N3", "cohort_inclusion_status": "included", "intervention_categories": "", "is_multimodal": False},
        {**base, "nct_id": "N4", "cohort_inclusion_status": "excluded", "intervention_categories": "physical_rehabilitation",
         "is_multimodal": False, "exclusion_reason": "acute", "exclusion_detail": "acute_pain: found"},
    ]
    studies = pd.DataFrame(rows)
    out = pd.DataFrame(
        [
            ("N1", "included", "pain_recovery", "pain_intensity"),
            ("N1", "included", "pain_interference", "disability"),
            ("N1", "included", "other", "not_an_outcome_measure"),
            ("N2", "included", "pain_recovery", "pain_intensity"),
            ("N4", "excluded", "pain_recovery", "pain_intensity"),
        ],
        columns=["nct_id", "cohort_inclusion_status", "outcome_category", "outcome_subcategory"],
    )
    out["outcome_id"] = range(len(out))
    return add_derived_columns(studies, out), out


class AnalysisDataTests(unittest.TestCase):
    def test_summary_counts(self) -> None:
        studies, outcomes = _tables()
        summary = cohort_summary_table(studies, outcomes).set_index("Metric")["Value"]
        self.assertEqual(summary["Master pool (before filtering)"], "4")
        self.assertEqual(summary["Final analytic cohort"], "3")
        self.assertEqual(summary["Excluded"], "1")
        self.assertEqual(summary["Primary outcomes registered (included trials)"], "4")
        self.assertEqual(summary["Primary outcomes analysed"], "4")
        self.assertEqual(summary["Studies with more than one primary outcome"], "1")
        self.assertEqual(summary["Mean primary outcomes per study"], "2.00")
        self.assertEqual(summary["Multimodal intervention trials"], "1")
        self.assertEqual(summary["Included trials with no registered primary outcome"], "1")

    def test_crosstab_counts_each_group_and_drops_not_an_outcome(self) -> None:
        studies, outcomes = _tables()
        ct = outcome_by_group(studies, outcomes)
        # N1 (two categories) feeds both groups; N2 only physical_rehabilitation; not_an_outcome_measure and excluded N4 dropped.
        self.assertEqual(ct.rows.loc["physical_rehabilitation", "pain_recovery"], 2)
        self.assertEqual(ct.rows.loc["cognitive_behavioral_skills", "pain_interference"], 1)
        self.assertEqual(ct.n_rows_total, 3)
        self.assertNotIn("other", ct.rows.columns)
        self.assertEqual(ct.trial_percent().loc["physical_rehabilitation", "pain_recovery"], 100.0)

    def test_first_listed_outcomes_one_row_per_trial(self) -> None:
        out = pd.DataFrame(
            {
                "nct_id": ["N1", "N1", "N2"],
                "primary_outcome_index": [2, 1, 1],
                "outcome_category": ["mood", "pain_recovery", "pain_interference"],
            }
        )
        first = first_listed_outcomes(out)
        self.assertEqual(sorted(first["nct_id"]), ["N1", "N2"])
        self.assertEqual(first.set_index("nct_id").loc["N1", "outcome_category"], "pain_recovery")

    def test_study_filter(self) -> None:
        studies, outcomes = _tables()
        ct = outcome_by_group(studies, outcomes, study_query="is_multimodal == False")
        self.assertEqual(ct.rows.loc["physical_rehabilitation", "pain_recovery"], 1)
        self.assertEqual(ct.n_trials_total, 1)

    def test_condition_group(self) -> None:
        studies, outcomes = _tables()
        ct = outcome_by_group(studies, outcomes, group="condition_list")
        self.assertEqual(set(ct.rows.index), {"Back pain", "Migraine"})

    def test_cooccurrence_and_companions(self) -> None:
        studies, outcomes = _tables()
        counts = cooccurrence(studies)
        self.assertEqual(counts.loc["physical_rehabilitation", "physical_rehabilitation"], 2)  # excluded N4 not counted
        self.assertEqual(counts.loc["physical_rehabilitation", "cognitive_behavioral_skills"], 1)
        self.assertEqual(counts.loc["cognitive_behavioral_skills", "physical_rehabilitation"], 1)
        n_total, comp = companions(studies, "physical_rehabilitation")
        self.assertEqual(n_total, 2)
        self.assertEqual(comp["(none: only this category)"], 1)  # N2 alone
        self.assertEqual(comp["cognitive_behavioral_skills"], 1)

    def test_companion_outcome_table(self) -> None:
        studies, outcomes = _tables()
        table = companion_outcome_table(studies, outcomes, "cognitive_behavioral_skills", min_n=1).set_index("group")
        self.assertNotIn("only_this_category", table.index)  # the only psychological trial also has physical rehab
        self.assertEqual(table.loc["with_any_other_category", "n"], 1)
        self.assertEqual(table.loc["with_any_other_category", "pain_interference"], 1)
        self.assertEqual(table.loc["physical_rehabilitation", "pain_recovery"], 1)

    def test_fisher_and_wilson(self) -> None:
        self.assertAlmostEqual(fisher_exact_two_sided(3, 10, 7, 10), 0.1789, places=3)
        self.assertAlmostEqual(fisher_exact_two_sided(5, 10, 5, 10), 1.0)
        lo, hi = wilson_interval(23, 39)
        self.assertTrue(43 < lo < 44 and 72 < hi < 74)

    def test_condition_outcome_table(self) -> None:
        studies, outcomes = _tables()
        table = condition_outcome_table(studies, outcomes, "cognitive_behavioral_skills").set_index(["condition", "group"])
        self.assertEqual(table.loc[("Back pain", "with_any_other_category"), "n"], 1)  # N1: psychological + physical rehab
        self.assertEqual(table.loc[("Back pain", "with_any_other_category"), "pain_interference"], 1)
        self.assertEqual(table.loc[("Back pain", "only_this_category"), "n"], 0)
        self.assertEqual(table.loc[("Migraine", "other_trials"), "n"], 1)  # N2
        self.assertEqual(table.loc[("Migraine", "other_trials"), "pain_recovery"], 1)

    def test_round_to_100_labels_sum_to_100(self) -> None:
        self.assertEqual(round_to_100([12.5, 62.5, 25.0]).tolist(), [12, 63, 25])
        self.assertEqual(round_to_100([29.4, 41.3, 29.4]).sum(), 100)
        self.assertEqual(round_to_100([100 / 3] * 3).sum(), 100)
        self.assertEqual(round_to_100([0, 0, 0]).tolist(), [0, 0, 0])

    def test_three_groups_by_year_condition_and_country(self) -> None:
        base = {
            "eligible_back_pain": True, "eligible_fibromyalgia": False, "eligible_migraine": False, "eligible_headache": False,
            "raw_study_first_post_date": "2021-05-01", "exclusion_detail": None, "exclusion_reason": None,
            "cohort_inclusion_status": "included", "is_multimodal": False,
        }
        rows = [{**base, "nct_id": f"U{i}", "intervention_categories": "physical_rehabilitation", "raw_countries": "United States"} for i in range(10)]
        rows += [
            {**base, "nct_id": "F", "intervention_categories": "mind_body_integrative", "raw_countries": "France"},
            {**base, "nct_id": "M", "intervention_categories": "acceptance_mindfulness", "raw_countries": "Spain | Italy"},
            {**base, "nct_id": "X", "intervention_categories": "self_management", "raw_countries": "France"},  # not one of the three groups
            {**base, "nct_id": "E", "intervention_categories": "cognitive_behavioral_skills", "raw_countries": None, "eligible_back_pain": False,
             "eligible_migraine": True},
        ]
        outcomes = pd.DataFrame({"nct_id": [r["nct_id"] for r in rows], "primary_outcome_index": 1, "outcome_category": "x", "outcome_subcategory": "x"})
        studies = add_derived_columns(pd.DataFrame(rows), outcomes)
        cond = three_groups_by_year_and_condition(studies, 2021, 2021)
        self.assertEqual(cond.loc[2021, "All conditions"], 13)
        self.assertEqual(cond.loc[2021, "Back pain"], 12)
        self.assertEqual(cond.loc[2021, "Migraine"], 1)
        country = back_pain_three_groups_by_year_and_country(studies, 2021, 2021)
        self.assertEqual(country.loc[2021, "United States"], 10)
        self.assertEqual(country.loc[2021, "Rest of Europe"], 1)  # France
        self.assertEqual(country.loc[2021, "Multiple countries or not reported"], 1)  # Spain + Italy
        self.assertEqual(int(country.loc[2021].sum()), 12)  # every back pain trial of the three groups counted once

    def test_psychological_group_alone_and_combined(self) -> None:
        # two psychological categories together are still "alone"; a category outside the group makes a trial "combined"
        base = {
            "eligible_back_pain": True, "eligible_fibromyalgia": False, "eligible_migraine": False, "eligible_headache": False,
            "raw_study_first_post_date": "2020-05-01", "exclusion_detail": None, "exclusion_reason": None,
            "cohort_inclusion_status": "included", "is_multimodal": False,
        }
        cats = {
            "A": "cognitive_behavioral_skills",
            "B": "acceptance_mindfulness | pain_reattribution_neural_retraining",
            "C": "cognitive_behavioral_skills | physical_rehabilitation",
            "D": "physical_rehabilitation",
        }
        studies = pd.DataFrame([{**base, "nct_id": k, "intervention_categories": v} for k, v in cats.items()])
        outcomes = pd.DataFrame(
            {
                "nct_id": ["A", "B", "C", "D"],
                "cohort_inclusion_status": "included",
                "primary_outcome_index": 1,
                "outcome_category": ["pain_recovery", "pain_recovery", "pain_interference", "pain_recovery"],
                "outcome_subcategory": "x",
            }
        )
        outcomes["outcome_id"] = range(len(outcomes))
        studies = add_derived_columns(studies, outcomes)
        self.assertEqual(studies.set_index("nct_id")["has_psychological_group"].tolist(), [True, True, True, False])
        n_total, comp = companions(studies, PSYCH_GROUP)
        self.assertEqual(n_total, 3)
        self.assertEqual(comp["(none: only this category)"], 2)  # A and B
        self.assertEqual(comp["physical_rehabilitation"], 1)
        table = companion_outcome_table(studies, outcomes, PSYCH_GROUP, min_n=1).set_index("group")
        self.assertEqual(table.loc["only_this_category", "n"], 2)
        self.assertEqual(table.loc["with_any_other_category", "pain_interference"], 1)
        cond = condition_outcome_table(studies, outcomes, PSYCH_GROUP).set_index(["condition", "group"])
        self.assertEqual(cond.loc[("Back pain", "all"), "n"], 3)
        self.assertEqual(cond.loc[("Back pain", "other_trials"), "n"], 1)

        sub = psychological_subtypes(studies).set_index("nct_id")
        labels = psychological_subtype_labels()
        self.assertEqual(int(sub.loc["B", labels].astype(int).sum()), 2)  # categories overlap
        self.assertEqual(sub["n_other_categories"].tolist(), [0, 0, 1])
        pure = subtype_outcome_table(studies, outcomes, pure_only=True).set_index("subtype")
        combined = subtype_outcome_table(studies, outcomes, combined_only=True).set_index("subtype")
        cbt = intervention_labels()["cognitive_behavioral_skills"]
        self.assertEqual(pure.loc[cbt, "trials"], 1)  # A
        self.assertEqual(combined.loc[cbt, "trials"], 1)  # C
        self.assertEqual(combined.loc[cbt, "pain_interference"], 1)


if __name__ == "__main__":
    unittest.main()
