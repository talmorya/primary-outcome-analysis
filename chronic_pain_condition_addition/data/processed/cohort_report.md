# Analytic cohort statistics

**Run ID:** `cohort_conditions_field_v3`
**Generated:** 2026-12-27 10:11 UTC

Auto-generated from `data/processed/studies.csv` on each `finalize_cohort` run.
Inclusion rules: `docs/COHORT_FILTERING_RULES.md`. Column definitions: `docs/DATA_COLUMNS.md`.

---

## Cohort size

| Metric | Count |
|---|---:|
| Master pool (API retrieval) | 1664 |
| Included | **1454** |
| Excluded | 210 |
| Primary outcome rows (included studies) | 3606 |
| Studies with ≥1 primary outcome | 1441 |
| Mean primary outcomes per study | 2.5 |

## Condition exclusions

- **Excluded at condition stage:** 210

### By general reason (`exclusion_reason`)

- `condition`: 150
- `acute`: 60

### By specific rule (start of `exclusion_detail`)

- `subacute_perioperative`: 36
- `acute_pain`: 36
- `cancer_oncology`: 36
- `not_about_pain`: 30
- `short_pain_window`: 24
- `pregnancy_related`: 21
- `no_target_match`: 16
- `pathology_other`: 11

## Studies by condition

Flags are non-mutually-exclusive.

| Condition flag | Studies |
|---|---:|
| Back pain | 433 |
| Fibromyalgia | 213 |
| Migraine | 139 |
| Primary headache (non-migraine) | 103 |
| Chronic pain | 894 |

## Intervention categories

Pipe-joined; study counts may sum to > cohort size.

| Category | Studies |
|---|---:|
| `physical_rehabilitation` | 603 |
| `mind_body_integrative` | 427 |
| `other_behavioral_treatment` | 351 |
| `self_management` | 340 |
| `cognitive_behavioral_skills` | 307 |
| `acceptance_mindfulness` | 286 |
| `pain_neuroscience_education` | 226 |
| `digital_health_delivery` | 149 |
| `multidisciplinary_interdisciplinary` | 46 |
| `occupational_ergonomics_rtw` | 36 |
| `experimental_research_paradigm` | 27 |
| `neuroplastic_recovery_therapies` | 24 |
| `exposure_therapy` | 21 |
| `other_psychological_treatments` | 20 |

### Multimodal vs not multimodal

| Type | Studies |
|---|---:|
| Not multimodal | 1313 |
| Multimodal | 141 |

## Primary outcome categories

| `outcome_category` | Outcome rows |
|---|---:|
| `pain_interference` | 896 |
| `pain_recovery` | 866 |
| `feasibility_acceptability` | 697 |
| `mood` | 317 |
| `other` | 256 |
| `mechanistic` | 247 |
| `physical_performance` | 170 |
| `associated_symptoms` | 83 |
| `healthcare_use_cost` | 74 |

### Top outcome subcategories

| Category → subcategory | Outcome rows |
|---|---:|
| `pain_interference` → `disability` | 465 |
| `pain_recovery` → `pain_intensity` | 449 |
| `pain_recovery` → `general_pain` | 325 |
| `other` → `other` | 249 |
| `feasibility_acceptability` → `feasibility_recruitment` | 247 |
| `feasibility_acceptability` → `acceptability_satisfaction` | 205 |
| `pain_interference` → `quality_of_life` | 169 |
| `feasibility_acceptability` → `adherence_fidelity` | 136 |
| `pain_interference` → `coping_adaptation` | 134 |
| `mood` → `distress_stress` | 109 |
| `pain_interference` → `interference` | 104 |
| `mood` → `anxiety` | 101 |
| `mechanistic` → `sensory_qst` | 89 |
| `physical_performance` → `mobility_balance_gait` | 87 |
| `feasibility_acceptability` → `other_feasibility` | 79 |

## Trial status and phase

### `overall_status`

| Status | Studies |
|---|---:|
| COMPLETED | 852 |
| RECRUITING | 210 |
| UNKNOWN | 140 |
| NOT_YET_RECRUITING | 107 |
| ACTIVE_NOT_RECRUITING | 55 |
| TERMINATED | 40 |
| ENROLLING_BY_INVITATION | 25 |
| WITHDRAWN | 23 |
| SUSPENDED | 2 |

## Registration year (`study_first_post_date`)

| Year | Studies |
|---|---:|
| 1999 | 4 |
| 2001 | 1 |
| 2003 | 3 |
| 2004 | 3 |
| 2005 | 15 |
| 2006 | 17 |
| 2007 | 20 |
| 2008 | 21 |
| 2009 | 25 |
| 2010 | 21 |
| 2011 | 31 |
| 2012 | 30 |
| 2013 | 32 |
| 2014 | 40 |
| 2015 | 41 |
| 2016 | 50 |
| 2017 | 67 |
| 2018 | 83 |
| 2019 | 102 |
| 2020 | 85 |
| 2021 | 95 |
| 2022 | 94 |
| 2023 | 104 |
| 2024 | 102 |
| 2025 | 159 |
| 2026 | 209 |
