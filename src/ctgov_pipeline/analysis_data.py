"""Data preparation for the outcome analysis notebook (analysis/outcome_analysis.ipynb).

Reads the two analytic tables (data/processed/studies.csv, primary_outcomes.csv), adds a few
derived columns that are handy for plotting and for filtering, and builds the intervention x
outcome cross-tabs. Nothing here changes the analytic tables.
"""

from __future__ import annotations

import math
import re
from dataclasses import dataclass

import pandas as pd

from .category_mapping_report import INTERVENTION_CONFIG, OUTCOME_ORDER
from .config_loader import WORKSPACE_ROOT, load_yaml

PROCESSED_DIR = WORKSPACE_ROOT / "data" / "processed"
ANALYSIS_DIR = WORKSPACE_ROOT / "analysis"
FIGURES_DIR = ANALYSIS_DIR / "figures"
TABLES_DIR = ANALYSIS_DIR / "tables"

CONDITION_LABELS = {
    "back_pain": "Back pain",
    "fibromyalgia": "Fibromyalgia",
    "migraine": "Migraine",
    "headache": "Headache (other types)",
}
EXCLUSION_STRATUM = {
    "condition": "Condition eligibility",
    "acute": "Pain-character eligibility",
}
PERIOD_BINS = [0, 2009, 2014, 2019, 3000]
PERIOD_LABELS = ["up to 2009", "2010-2014", "2015-2019", "2020-2026"]
# Analysis choice: each trial is represented by the primary outcome it lists first (the CT.gov data tables keep all).
FIRST_LISTED_ONLY = True
CROSSTAB_DROP_SUBCATEGORIES = ("not_an_outcome_measure",)
# The six psychological categories of the taxonomy, analysed together as one focus group ("psychological_group").
PSYCH_CATEGORIES = (
    "cognitive_behavioral_skills",
    "acceptance_mindfulness",
    "pain_neuroscience_education",
    "exposure_therapy",
    "neuroplastic_recovery_therapies",
    "other_psychological_treatments",
)
PSYCH_GROUP = "psychological_group"
PSYCH_GROUP_LABEL = "Psychological & cognitive therapies"
SHORT_LABELS = {
    "cognitive_behavioral_skills": "Cognitive-behavioral & skills",
    "acceptance_mindfulness": "Acceptance & mindfulness",
    "pain_neuroscience_education": "Pain neuroscience education",
    "exposure_therapy": "Exposure therapy",
    "neuroplastic_recovery_therapies": "Neuroplastic recovery",
    "other_psychological_treatments": "Other psychological",
    "mind_body_integrative": "Mind-body & integrative",
    "self_management": "Self-management",
    "physical_rehabilitation": "Physical rehabilitation",
    "occupational_ergonomics_rtw": "Occupational / RTW",
    "multidisciplinary_interdisciplinary": "Multidisciplinary",
    "experimental_research_paradigm": "Experimental paradigm",
    "digital_health_delivery": "Digital health",
    "other_behavioral_treatment": "Other behavioral",
}


def condition_labels(columns=None) -> dict[str, str]:
    """Condition key -> label: the four main conditions plus any extra target of the active configuration."""
    labels = dict(CONDITION_LABELS)
    targets = load_yaml("condition_patterns_cohort.yaml").get("targets", {})
    for key, spec in targets.items():
        if key not in labels and (columns is None or f"eligible_{key}" in columns):
            labels[key] = spec.get("label", key)
    return labels


def _split(value: object) -> list[str]:
    if pd.isna(value):
        return []
    return [part.strip() for part in str(value).split("|") if part.strip()]


def intervention_labels() -> dict[str, str]:
    config = load_yaml(INTERVENTION_CONFIG)
    labels = {key: spec.get("label", key) for key, spec in config["categories"].items()}
    labels["other_behavioral_treatment"] = "Other behavioral treatment"
    return labels


def first_listed_outcomes(outcomes: pd.DataFrame) -> pd.DataFrame:
    """One row per trial: the primary outcome listed first in the registration (`primary_outcome_index == 1`)."""
    return outcomes[outcomes["primary_outcome_index"] == 1].reset_index(drop=True)


def load_tables(first_listed_only: bool = FIRST_LISTED_ONLY) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Return (studies, outcomes) with derived columns added (see the notebook for the list).

    Analysis choice: `outcomes` keeps only the first-listed primary outcome of each trial, so every trial counts once
    and no share is inflated by trials that register many outcomes. `studies["n_primary_outcomes"]` still holds the
    number of outcomes registered. `primary_outcomes.csv` itself always keeps every outcome.
    """
    studies = pd.read_csv(PROCESSED_DIR / "studies.csv")
    outcomes = pd.read_csv(PROCESSED_DIR / "primary_outcomes.csv")
    studies = add_derived_columns(studies, outcomes)
    return studies, first_listed_outcomes(outcomes) if first_listed_only else outcomes


def add_derived_columns(studies: pd.DataFrame, outcomes: pd.DataFrame) -> pd.DataFrame:
    studies = studies.copy()
    studies["first_post_year"] = pd.to_datetime(studies["raw_study_first_post_date"], errors="coerce").dt.year
    studies["period"] = pd.cut(studies["first_post_year"], bins=PERIOD_BINS, labels=PERIOD_LABELS).astype(object)

    studies["intervention_list"] = studies["intervention_categories"].apply(_split)
    studies["n_intervention_categories"] = studies["intervention_list"].str.len()
    for cat in intervention_labels():
        studies[f"has_{cat}"] = studies["intervention_list"].apply(lambda cats, c=cat: c in cats)
    # the six psychological categories as one group; "outside" = intervention categories not in the group
    studies[f"has_{PSYCH_GROUP}"] = studies["intervention_list"].apply(lambda cats: bool(set(PSYCH_CATEGORIES) & set(cats)))
    studies["n_outside_psychological"] = studies["intervention_list"].apply(lambda cats: len(set(cats) - set(PSYCH_CATEGORIES)))
    studies["psychological_group_list"] = studies[f"has_{PSYCH_GROUP}"].apply(lambda has: [PSYCH_GROUP] if has else [])

    cond_labels = condition_labels(studies.columns)
    studies["condition_list"] = studies.apply(
        lambda row: [label for key, label in cond_labels.items() if row[f"eligible_{key}"]], axis=1
    )
    studies["n_conditions"] = studies["condition_list"].str.len()

    studies["exclusion_rule"] = studies["exclusion_detail"].str.split(":").str[0]
    studies["exclusion_stratum"] = studies["exclusion_reason"].map(EXCLUSION_STRATUM)

    counts = outcomes.groupby("nct_id").size()
    studies["n_primary_outcomes"] = studies["nct_id"].map(counts).fillna(0).astype(int)
    return studies


def focus_members(category: str) -> tuple[str, ...]:
    """Taxonomy keys behind a focus category: the six psychological ones for `psychological_group`, else the key itself."""
    return PSYCH_CATEGORIES if category == PSYCH_GROUP else (category,)


def _focus_masks(inc: pd.DataFrame, category: str) -> tuple[pd.Series, pd.Series]:
    """(carries the focus category, number of its intervention categories outside the focus category)."""
    members = set(focus_members(category))
    has = inc["intervention_list"].apply(lambda cats: bool(members & set(cats)))
    outside = inc["intervention_list"].apply(lambda cats: len(set(cats) - members))
    return has, outside


def included(studies: pd.DataFrame) -> pd.DataFrame:
    return studies[studies["cohort_inclusion_status"] == "included"]


def cohort_summary_table(studies: pd.DataFrame, outcomes: pd.DataFrame) -> pd.DataFrame:
    inc = included(studies)
    inc_outcomes = outcomes[outcomes["cohort_inclusion_status"] == "included"]
    with_outcomes = inc[inc["n_primary_outcomes"] > 0]
    n_registered = int(inc["n_primary_outcomes"].sum())
    n_inc = len(inc)
    multi = int((with_outcomes["n_primary_outcomes"] > 1).sum())
    multimodal = int(inc["is_multimodal"].astype(bool).sum())
    rows = [
        ("Master pool (before filtering)", f"{len(studies):,}", "all trials retrieved from CT.gov"),
        ("Final analytic cohort", f"{n_inc:,}", f"{n_inc / len(studies):.1%} of the pool"),
        ("Excluded", f"{len(studies) - n_inc:,}", f"{(len(studies) - n_inc) / len(studies):.1%} of the pool"),
        ("Primary outcomes registered (included trials)", f"{n_registered:,}", "rows in primary_outcomes.csv"),
        (
            "Primary outcomes analysed",
            f"{len(inc_outcomes):,}",
            "the first-listed outcome of each trial" if len(inc_outcomes) < n_registered else "all registered outcomes",
        ),
        (
            "Studies with more than one primary outcome",
            f"{multi:,}",
            f"{multi / len(with_outcomes):.1%} of the {len(with_outcomes)} included trials with a registered primary outcome",
        ),
        (
            "Mean primary outcomes per study",
            f"{n_registered / len(with_outcomes):.2f}",
            f"over the {len(with_outcomes)} included trials with a registered primary outcome",
        ),
        ("Multimodal intervention trials", f"{multimodal:,}", f"{multimodal / n_inc:.1%} of included (behavioral + an active non-behavioral arm)"),
        (
            "Included trials with no registered primary outcome",
            f"{n_inc - len(with_outcomes):,}",
            "no row in primary_outcomes.csv",
        ),
    ]
    return pd.DataFrame(rows, columns=["Metric", "Value", "Note"])


@dataclass
class CrossTab:
    rows: pd.DataFrame  # group x outcome category: number of outcome rows
    trials: pd.DataFrame  # group x outcome category: number of trials with >= 1 such outcome
    n_trials: pd.Series  # trials per group (with >= 1 outcome after filtering)
    n_rows: pd.Series  # outcome rows per group
    n_trials_total: int
    n_rows_total: int

    def row_percent(self) -> pd.DataFrame:
        """Share of each group's outcome rows that fall in each outcome category (rows sum to 100)."""
        return self.rows.div(self.rows.sum(axis=1), axis=0) * 100

    def trial_percent(self) -> pd.DataFrame:
        """Share of each group's trials that registered at least one outcome of the category."""
        return self.trials.div(self.n_trials, axis=0) * 100


def outcome_by_group(
    studies: pd.DataFrame,
    outcomes: pd.DataFrame,
    *,
    group: str = "intervention_list",
    labels: dict[str, str] | None = None,
    study_query: str | None = None,
    outcome_query: str | None = None,
    drop_subcategories: tuple[str, ...] = CROSSTAB_DROP_SUBCATEGORIES,
) -> CrossTab:
    """Cross-tab of a list-valued study column (intervention categories, conditions) by outcome category.

    Included trials only. A trial with several groups contributes its outcomes to each group.
    `study_query` filters trials (pandas query on `studies` columns, e.g. "is_multimodal == False");
    `outcome_query` filters outcome rows (pandas query on `outcomes` columns).
    """
    inc = included(studies)
    if study_query:
        inc = inc.query(study_query)
    sub = outcomes[outcomes["cohort_inclusion_status"] == "included"]
    sub = sub[sub["nct_id"].isin(inc["nct_id"]) & ~sub["outcome_subcategory"].isin(drop_subcategories)]
    if outcome_query:
        sub = sub.query(outcome_query)

    merged = sub.merge(inc[["nct_id", group]], on="nct_id").explode(group).dropna(subset=[group])
    columns = [c for c in OUTCOME_ORDER if c in set(merged["outcome_category"])]
    rows = pd.crosstab(merged[group], merged["outcome_category"]).reindex(columns=columns, fill_value=0)
    per_trial = merged.drop_duplicates(["nct_id", group, "outcome_category"])
    trials = pd.crosstab(per_trial[group], per_trial["outcome_category"]).reindex(columns=columns, fill_value=0)
    n_trials = merged.drop_duplicates(["nct_id", group]).groupby(group).size()

    order = n_trials.sort_values(ascending=False).index
    rows, trials, n_trials = rows.reindex(order), trials.reindex(order), n_trials.reindex(order)
    n_rows = rows.sum(axis=1)
    if labels:
        rename = lambda idx: [labels.get(key, key) for key in idx]  # noqa: E731
        rows.index, trials.index, n_trials.index, n_rows.index = (rename(x.index) for x in (rows, trials, n_trials, n_rows))
    return CrossTab(rows, trials, n_trials, n_rows, int(merged["nct_id"].nunique()), len(sub))


def category_display_order(studies: pd.DataFrame) -> list[str]:
    """Taxonomy order for side-by-side comparisons: the six psychological categories first, then the rest as configured."""
    present = [key for key in intervention_labels() if key in studies.columns.str.removeprefix("has_")]
    rest = [key for key in present if key not in PSYCH_CATEGORIES]
    return list(PSYCH_CATEGORIES) + rest


def outcome_buckets_by_category(studies: pd.DataFrame, outcomes: pd.DataFrame, *, pure: bool) -> pd.DataFrame:
    """Per intervention category (taxonomy order, psychological six first): trials and how many have a first-listed outcome
    in each bucket: pain recovery, pain interference, everything else. `pure`: trials with exactly one intervention category;
    otherwise trials that carry the category together with at least one other."""
    query = "n_intervention_categories == 1" if pure else "n_intervention_categories > 1"
    ct = outcome_by_group(studies, outcomes, study_query=query)
    rows = ct.rows.reindex(columns=[c for c in ("pain_recovery", "pain_interference")], fill_value=0)
    table = pd.DataFrame(index=category_display_order(studies))
    table["n"] = ct.n_trials.reindex(table.index).fillna(0).astype(int)
    table["pain_recovery"] = rows["pain_recovery"].reindex(table.index).fillna(0).astype(int)
    table["pain_interference"] = rows["pain_interference"].reindex(table.index).fillna(0).astype(int)
    table["other"] = ct.rows.sum(axis=1).reindex(table.index).fillna(0).astype(int) - table["pain_recovery"] - table["pain_interference"]
    return table


def interventions_by_year(studies: pd.DataFrame, first_year: int = 2020, last_year: int = 2026) -> pd.DataFrame:
    """Per first-post year: included trials and how many carry each intervention group (the six psychological categories united
    into one group, then the other categories in taxonomy order). A trial counts once in every group it carries."""
    inc = included(studies)
    inc = inc[inc["first_post_year"].between(first_year, last_year)]
    labels = intervention_labels()
    table = pd.DataFrame({"trials": inc.groupby("first_post_year").size()})
    table[PSYCH_GROUP_LABEL] = inc.groupby("first_post_year")[f"has_{PSYCH_GROUP}"].sum()
    for key in labels:
        if key not in PSYCH_CATEGORIES:
            table[labels[key]] = inc.groupby("first_post_year")[f"has_{key}"].sum()
    return table.reindex(range(first_year, last_year + 1)).fillna(0).astype(int)


def _three_group_trials(studies: pd.DataFrame, first_year: int, last_year: int) -> pd.DataFrame:
    """Included trials first posted in the window that carry physical rehabilitation, a psychological category or mind-body &
    integrative practice."""
    inc = included(studies)
    inc = inc[inc["first_post_year"].between(first_year, last_year)]
    keys = {"physical_rehabilitation", "mind_body_integrative", *PSYCH_CATEGORIES}
    return inc[inc["intervention_list"].apply(lambda cats: bool(keys & set(cats)))]


def three_groups_by_year_and_condition(studies: pd.DataFrame, first_year: int = 2020, last_year: int = 2026) -> pd.DataFrame:
    """Per first-post year: included trials carrying at least one of physical rehabilitation, the six psychological categories
    or mind-body & integrative practice (column "All conditions"), and the same count per registered condition (a trial
    listing several conditions counts in each)."""
    inc = _three_group_trials(studies, first_year, last_year)
    table = pd.DataFrame({"All conditions": inc.groupby("first_post_year").size()})
    for label in condition_labels(inc.columns).values():
        table[label] = inc[inc["condition_list"].apply(lambda conds, l=label: l in conds)].groupby("first_post_year").size()
    return table.reindex(range(first_year, last_year + 1)).fillna(0).astype(int)


MULTIPLE_COUNTRIES = "Multiple countries or not reported"


def back_pain_three_groups_by_year_and_country(
    studies: pd.DataFrame, first_year: int = 2020, last_year: int = 2026, min_trials: int = 10
) -> pd.DataFrame:
    """Back pain trials of the three groups (see `three_groups_by_year_and_condition`) per first-post year and location.

    A trial is placed where all its registered locations are (`raw_countries`); trials with locations in several countries or none
    go to "Multiple countries or not reported". Countries with at least `min_trials` trials in the window get their own column,
    the others are pooled into "Rest of <region>" (regions: `config/country_regions.yaml`). Every trial is counted once, so the
    columns add up to the number of trials."""
    config = load_yaml("country_regions.yaml")
    names = config.get("display_names", {})
    region_of = {country: region for region, countries in config["regions"].items() for country in countries}
    inc = _three_group_trials(studies, first_year, last_year)
    inc = inc[inc["eligible_back_pain"].astype(bool)]
    countries = inc["raw_countries"].apply(_split)
    single = countries.apply(lambda c: c[0] if len(c) == 1 else None)
    named = single.value_counts()
    named = list(named[named >= min_trials].index)

    def place(country: str | None) -> str:
        if country is None:
            return MULTIPLE_COUNTRIES
        if country in named:
            return names.get(country, country)
        return f"Rest of {region_of[country]}" if country in region_of else "Rest of other regions"

    where = single.apply(place)
    table = pd.crosstab(inc["first_post_year"], where).reindex(range(first_year, last_year + 1)).fillna(0).astype(int)
    order = [names.get(c, c) for c in named] + [f"Rest of {r}" for r in config["regions"]] + ["Rest of other regions", MULTIPLE_COUNTRIES]
    return table[[c for c in order if c in table.columns]]


def intervention_keys_by_size(studies: pd.DataFrame) -> list[str]:
    """Intervention category keys present among included trials, most frequent first."""
    inc = included(studies)
    sizes = {key: int(inc[f"has_{key}"].sum()) for key in intervention_labels()}
    return [key for key, n in sorted(sizes.items(), key=lambda kv: -kv[1]) if n > 0]


def cooccurrence(studies: pd.DataFrame) -> pd.DataFrame:
    """Matrix [A, B] = number of included trials carrying both category A and category B (diagonal = trials with A)."""
    inc = included(studies)
    keys = intervention_keys_by_size(studies)
    data = {b: {a: int((inc[f"has_{a}"] & inc[f"has_{b}"]).sum()) for a in keys} for b in keys}
    return pd.DataFrame(data).loc[keys, keys]


def companions(studies: pd.DataFrame, category: str) -> tuple[int, pd.Series]:
    """Trials carrying `category`, and how many of them also carry each other category.

    The first entry of the series, "(none: only this category)", counts trials with no category outside the focus category.
    """
    inc = included(studies)
    has, outside = _focus_masks(inc, category)
    inc, outside = inc[has], outside[has]
    counts = {"(none: only this category)": int((outside == 0).sum())}
    for key in intervention_keys_by_size(studies):
        if key not in focus_members(category):
            counts[key] = int(inc[f"has_{key}"].sum())
    series = pd.Series(counts)
    return len(inc), pd.concat([series.iloc[:1], series.iloc[1:].sort_values(ascending=False)])


def companion_outcome_table(
    studies: pd.DataFrame,
    outcomes: pd.DataFrame,
    category: str,
    outcome_categories: tuple[str, ...] = ("pain_interference", "pain_recovery"),
    *,
    min_n: int = 10,
) -> pd.DataFrame:
    """For trials carrying `category`: how many register at least one outcome of each given outcome category,
    overall by companion group (only this category / with any other / with each other category; groups overlap).
    Only trials with at least one primary outcome (excluding `not_an_outcome_measure`) are counted.
    """
    inc = included(studies).copy()
    has, inc["_outside"] = _focus_masks(inc, category)
    inc = inc[has]
    sub = outcomes[(outcomes["cohort_inclusion_status"] == "included") & ~outcomes["outcome_subcategory"].isin(CROSSTAB_DROP_SUBCATEGORIES)]
    registered = sub.groupby("nct_id")["outcome_category"].agg(set)
    inc = inc[inc["nct_id"].isin(registered.index)].copy()
    for oc in outcome_categories:
        inc[oc] = inc["nct_id"].map(lambda nct, c=oc: c in registered[nct])
    groups = [
        ("only_this_category", inc["_outside"] == 0),
        ("with_any_other_category", inc["_outside"] > 0),
    ]
    groups += [
        (key, inc[f"has_{key}"])
        for key in intervention_keys_by_size(studies)
        if key not in focus_members(category) and inc[f"has_{key}"].sum() >= min_n
    ]
    rows = [{"group": name, "n": int(mask.sum()), **{oc: int(inc.loc[mask, oc].sum()) for oc in outcome_categories}} for name, mask in groups if mask.sum() > 0]
    return pd.DataFrame(rows)


def wilson_interval(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson confidence interval (in %) for k successes out of n."""
    p = k / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return 100 * (centre - half), 100 * (centre + half)


def fisher_exact_two_sided(k1: int, n1: int, k2: int, n2: int) -> float:
    """Two-sided Fisher exact p-value for k1/n1 versus k2/n2 (no scipy needed)."""
    total, successes = n1 + n2, k1 + k2
    denom = math.comb(total, n1)

    def prob(x: int) -> float:
        return math.comb(successes, x) * math.comb(total - successes, n1 - x) / denom

    observed = prob(k1)
    low, high = max(0, n1 - (total - successes)), min(n1, successes)
    return min(1.0, sum(p for x in range(low, high + 1) if (p := prob(x)) <= observed * (1 + 1e-9)))


def condition_outcome_table(
    studies: pd.DataFrame,
    outcomes: pd.DataFrame,
    category: str,
    outcome_categories: tuple[str, ...] = ("pain_interference", "pain_recovery", "mood"),
) -> pd.DataFrame:
    """Per registered condition: trials of `category` (all / alone / combined) and all other trials, with the number
    that register at least one outcome of each given type. A trial with several conditions counts in each.
    Only trials with at least one primary outcome (excluding `not_an_outcome_measure`) are counted.
    """
    inc = included(studies)
    sub = outcomes[(outcomes["cohort_inclusion_status"] == "included") & ~outcomes["outcome_subcategory"].isin(CROSSTAB_DROP_SUBCATEGORIES)]
    registered = sub.groupby("nct_id")["outcome_category"].agg(set)
    inc = inc[inc["nct_id"].isin(registered.index)].copy()
    for oc in outcome_categories:
        inc[oc] = inc["nct_id"].map(lambda nct, c=oc: c in registered[nct])
    has, outside = _focus_masks(inc, category)
    groups = [
        ("all", has),
        ("only_this_category", has & (outside == 0)),
        ("with_any_other_category", has & (outside > 0)),
        ("other_trials", ~has),
    ]
    rows = []
    for key, label in condition_labels(inc.columns).items():
        in_condition = inc[f"eligible_{key}"].astype(bool)
        for group, mask in groups:
            part = inc[in_condition & mask]
            rows.append({"condition": label, "group": group, "n": len(part), **{oc: int(part[oc].sum()) for oc in outcome_categories}})
    return pd.DataFrame(rows)


def psychological_subtypes(studies: pd.DataFrame) -> pd.DataFrame:
    """One row per included trial carrying any of the six psychological categories: an overlapping True/False flag per
    category (column = category label) and `n_other_categories` (intervention categories outside the psychological group)."""
    inc = included(studies)
    labels = intervention_labels()
    has, outside = _focus_masks(inc, PSYCH_GROUP)
    inc, outside = inc[has], outside[has]
    out = pd.DataFrame({"nct_id": inc["nct_id"].values})
    for key in PSYCH_CATEGORIES:
        out[labels[key]] = inc[f"has_{key}"].values
    out["n_other_categories"] = outside.values
    return out


def psychological_subtype_labels() -> list[str]:
    labels = intervention_labels()
    return [labels[key] for key in PSYCH_CATEGORIES]


def subtype_outcome_table(
    studies: pd.DataFrame,
    outcomes: pd.DataFrame,
    outcome_categories: tuple[str, ...] = ("pain_interference", "pain_recovery"),
    *,
    pure_only: bool = False,
    combined_only: bool = False,
) -> pd.DataFrame:
    """Per psychological category: trials, trials with a registered outcome, and how many have a first-listed outcome of
    each type. Categories overlap (a trial can carry several).
    `pure_only` keeps only trials with no intervention category outside the psychological group;
    `combined_only` keeps only trials that also carry at least one category outside it."""
    sub = psychological_subtypes(studies)
    if pure_only:
        sub = sub[sub["n_other_categories"] == 0]
    if combined_only:
        sub = sub[sub["n_other_categories"] > 0]
    kept = outcomes[(outcomes["cohort_inclusion_status"] == "included") & ~outcomes["outcome_subcategory"].isin(CROSSTAB_DROP_SUBCATEGORIES)]
    registered = kept.groupby("nct_id")["outcome_category"].agg(set)
    with_outcomes = sub[sub["nct_id"].isin(registered.index)].copy()
    for oc in outcome_categories:
        with_outcomes[oc] = with_outcomes["nct_id"].map(lambda nct, c=oc: c in registered[nct])
    groups = [(name, sub[name]) for name in psychological_subtype_labels()]
    rows = []
    for name, mask in groups:
        ids = set(sub.loc[mask, "nct_id"])
        part = with_outcomes[with_outcomes["nct_id"].isin(ids)]
        rows.append({"subtype": name, "trials": int(mask.sum()), "n": len(part), **{oc: int(part[oc].sum()) for oc in outcome_categories}})
    return pd.DataFrame(rows)
