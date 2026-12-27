# Results summary

> Auto-generated after every notebook run; do not edit by hand. Numbers are recomputed from `data/processed/`; PDFs of the figures sit next to the PNGs; workings in `analysis/outcome_analysis.ipynb`.

Run `chronic_pain_addition_20261125_104716`, rules `conditions_field_v3`: 1307 included trials, 1294 analysed primary outcomes (first listed per trial). Each trial is represented by the primary outcome it lists first, so every trial counts once (trials register on average more outcomes, see section 2). Outcome categories are rule-based aids, not manual coding. Percentages are shares of trials whose first-listed outcome is of the type.

<!-- reproduction:start -->
## Does the main-cohort pattern reproduce with 'chronic pain' added?

Main cohort: trials with a psychological category used alone (no category outside the six) have a first-listed outcome of recovery in 41% and interference in 29% (n=90); combined with other categories 36% and 38%. Trials added by the chronic-pain condition: alone 24% recovery and 34% interference (n=71); combined 24% and 25%. Alone-versus-combined difference in recovery (Fisher exact, exploratory): p = 0.45 in the main cohort, p = 1.00 among the added trials, p = 0.62 in the extended cohort. In the extended cohort the psychological trials register interference more often than other behavioral trials of the same condition in 4 of 5 conditions.

Tables: `comparison_with_main.md`.
<!-- reproduction:end -->

## 1. Psychological & cognitive therapies: interference or recovery?

In the full cohort the category's trials register pain interference more often than pain recovery (32% vs 32% of trials), but in the single-category check the order **reverses** (recovery 34% vs interference 31%, n=161).

| Version (share of the category's trials) | Trials | Interference | Recovery |
|---|---|---|---|
| Full cohort | 614 | 32% | 32% |
| Behavioral arms only (no active non-behavioral arm) | 562 | 32% | 31% |
| Psychological categories only (no other intervention category) | 161 | 31% | 34% |

![Intervention category x outcome category, full cohort](figures/fig06_intervention_x_outcome.png)

![Same, trials with exactly one intervention category (per category)](figures/fig06_single_category.png)

### Alone or combined

621 trials carry at least one of the six psychological categories; 162 (26%) carry no category outside them (alone). Most common companions: Physical rehabilitation (39%), Mind-body & integrative (28%), Self-management (27%).

| Group | Trials | Interference (95% CI) | Recovery (95% CI) |
|---|---|---|---|
| Alone | 161 | 31% (24-39%) | 34% (27-41%) |
| Combined | 453 | 33% (29-37%) | 31% (27-36%) |

Alone vs combined: recovery p = 0.622, interference p = 0.769 (Fisher exact, exploratory).
 Recovery is 27-39% in each of the 7 companion groups, not uniformly below the 'alone' value.

![Companions of Psychological & cognitive therapies and outcomes by what it is combined with](figures/fig15_companions_psychological_group.png)

**Reading.** Most Psychological & cognitive therapies trials are combined, and combined trials register recovery less often; the category may be aimed at recovery when used alone, but this is only suggested by these numbers. Caution: the 'alone' group is small (n=161), tests are uncorrected, and outcome categories are rule-based aids.

### By registered condition

*all* = alone + combined (e.g. Back pain: 174 = 39 alone + 135 combined); *other* = behavioral trials of the condition without the category. Trials per condition: Back pain 174, Fibromyalgia 94, Migraine 57, Headache (other types) 51, Chronic pain 302. Full table: `tables/tab16_condition_split_psychological_group.csv`.

![Psychological & cognitive therapies by registered condition (faded bars: fewer than 10 trials)](figures/fig16_condition_split_psychological_group.png)

Alone vs combined within a condition (both groups at least 10 trials):

- Back pain: recovery 51% alone vs 36% combined (p = 0.098); interference 28% vs 42%.
- Fibromyalgia: recovery 43% alone vs 21% combined (p = 0.044); interference 29% vs 45%.
- Migraine: recovery 25% alone vs 56% combined (p = 0.043); interference 19% vs 20%.
- Headache (other types): recovery 33% alone vs 59% combined (p = 0.187); interference 33% vs 23%.
- Chronic pain: recovery 25% alone vs 25% combined (p = 1.000); interference 36% vs 27%.

Interference, all Psychological & cognitive therapies trials vs other behavioral trials: Back pain 39% vs 30%; Fibromyalgia 40% vs 29%; Migraine 19% vs 22%; Headache (other types) 25% vs 8%; Chronic pain 29% vs 24% (higher in 4 of 5).

### The six psychological categories

Of 621 trials (a trial can carry several categories, 152 do): 276 Cognitive-behavioral & skills-based, 265 Acceptance & mindfulness-based, 197 Pain neuroscience & patient education, 19 Exposure therapy / graded exposure, 20 Neuroplastic recovery therapies, 19 Other psychological treatments. 162 trials are pure (no category outside the psychological group).

![Psychological categories, alone or combined with other categories](figures/fig17_psychological_subtypes.png)

![Psychological categories, pure trials only](figures/fig18_psychological_subtypes_pure.png)

| Category | Pure n | Pure: interf. / recov. | Combined n | Combined: interf. / recov. | Recovery, pure vs combined |
|---|---|---|---|---|---|
| Cognitive-behavioral & skills-based | 71 | 35% / 35% | 201 | 33% / 29% | p = 0.373 |
| Acceptance & mindfulness-based | 70 | 37% / 24% | 193 | 36% / 21% | p = 0.612 |
| Pain neuroscience & patient education | 29 | 24% / 38% | 167 | 29% / 38% | p = 1.000 |
| Exposure therapy / graded exposure | 4 | 25% / 25% | 15 | 60% / 27% | p = 1.000 |
| Neuroplastic recovery therapies | 10 | 20% / 40% | 10 | 10% / 40% | p = 1.000 |
| Other psychological treatments | 11 | 18% / 45% | 8 | 62% / 12% | p = 0.177 |

Net by category among pure trials (trials whose first-listed outcome is recovery minus those whose first outcome is interference; categories overlap, so these do not add up): Cognitive-behavioral & skills-based +0, Acceptance & mindfulness-based -9, Pain neuroscience & patient education +4, Exposure therapy / graded exposure +0, Neuroplastic recovery therapies +2, Other psychological treatments +3.

### All categories side by side

First-listed outcome in three buckets (recovery, interference, all other), for trials combining the category with another (left) and pure trials (right); the psychological categories are grouped at the top.

![Outcome buckets by intervention category: combined vs pure](figures/fig19_outcome_buckets_combined_vs_pure.png)

![Co-occurrence of intervention categories (row: % of its trials that also carry the column)](figures/fig13_cooccurrence_heatmap.png)

## 2. Overview of the other results

Tables behind every figure: `analysis/tables/`.

### Cohort

| Metric | Value |
|---|---|
| Master pool (before filtering) | 1,470 |
| Final analytic cohort | 1,307 |
| Excluded | 163 |
| Primary outcomes registered (included trials) | 3,282 |
| Primary outcomes analysed | 1,294 |
| Studies with more than one primary outcome | 651 |
| Mean primary outcomes per study | 2.54 |
| Multimodal intervention trials | 125 |
| Included trials with no registered primary outcome | 13 |

First posted 1999-2026; busiest complete year 2025 (138 trials).

![Trials by first-post year](figures/fig01_trials_by_year.png)

### Exclusions

163 of 1470 excluded: 111 condition eligibility, 52 pain-character eligibility; most frequent rules: acute pain (31), subacute perioperative (27), not about pain (24).

![Exclusion reasons by stratum](figures/fig03_exclusion_reasons.png)

### Conditions

Chronic pain 546 (42%), Back pain 425 (33%), Fibromyalgia 212 (16%), Migraine 139 (11%), Headache (other types) 103 (8%); 112 trials list more than one condition.

![Trials per registered condition](figures/fig04_conditions.png)

### Intervention categories

567 trials (43%) carry one category, 125 (10%) add a non-behavioral arm. Most common companion of each category: Physical rehabilitation with Mind-body & integrative (34%); Mind-body & integrative with Physical rehabilitation (49%); Other behavioral with Mind-body & integrative (16%); Self-management with Physical rehabilitation (45%); Cognitive-behavioral & skills with Physical rehabilitation (35%); Acceptance & mindfulness with Physical rehabilitation (40%); Pain neuroscience education with Physical rehabilitation (54%); Digital health with Physical rehabilitation (36%); Multidisciplinary with Physical rehabilitation (77%); Occupational / RTW with Physical rehabilitation (58%); Experimental paradigm with Other behavioral (35%); Neuroplastic recovery with Physical rehabilitation (35%); Exposure therapy with Physical rehabilitation (68%); Other psychological with Physical rehabilitation (16%).

![Trials per intervention category and combinations](figures/fig05_interventions.png)

![Most common category combinations](figures/fig14_upset_combinations.png)

### Primary outcomes

First-listed outcome of 1292 trials (trials register 2.54 outcomes on average; 50% register more than one). Share of trials whose first outcome is of each type: pain recovery 33%, pain interference 29%, feasibility acceptability 13%, mechanistic 5%, mood 8%, physical performance 4%, associated symptoms 2%, healthcare use cost 2%. Top instruments: Visual Analog Scale (117), Numeric Rating Scale (113), Brief Pain Inventory (101), Fibromyalgia Impact Questionnaire (57), Oswestry Disability Index (46).

![Primary outcomes by category and subcategory](figures/fig07_outcome_overview.png)

### Intervention category x outcome category

Most frequent clinical outcome type per category (share of its trials; feasibility and mechanistic set aside): Physical rehabilitation pain recovery (35%); Mind-body & integrative practice pain recovery (39%); Other behavioral treatment pain recovery (31%); Self-management (habits & lifestyle) pain interference (33%); Cognitive-behavioral & skills-based pain interference (34%); Acceptance & mindfulness-based pain interference (36%); Pain neuroscience & patient education pain recovery (38%); Digital health delivery pain interference (35%); Multidisciplinary / interdisciplinary program pain interference (60%); Occupational ergonomics & return-to-work pain interference (42%); Experimental / mechanistic research paradigm pain recovery (28%); Neuroplastic recovery therapies pain recovery (40%); Exposure therapy / graded exposure pain interference (53%); Other psychological treatments pain interference (37%). Figures in section 1.

### Over time

Share of outcomes, up to 2009 to 2020-2026: pain recovery 40% to 34%; pain interference 36% to 27%; feasibility acceptability 4% to 16%; mechanistic 6% to 6%.

![Outcome categories over time](figures/fig08_outcomes_over_time.png)

![Intervention categories over time](figures/fig09_interventions_over_time.png)

#### Trials per intervention category by year

Trials first posted per year: 2020 81, 2021 90, 2022 85, 2023 90, 2024 89, 2025 138, 2026 165 (last year incomplete). Largest year-on-year rise: 2024 to 2025 (+49), carried mostly by Physical rehabilitation (26 to 76), Psychological & cognitive therapies (43 to 75), Digital health delivery (8 to 24).

![Trials per intervention category by first-post year](figures/fig20_interventions_by_year.png)

#### Physical rehabilitation, psychological and mind-body trials by condition

Trials carrying physical rehabilitation, a psychological category or mind-body & integrative practice: 65 in 2024 to 121 in 2025. By condition: Back pain 19 to 55, Fibromyalgia 11 to 21, Migraine 8 to 10, Headache (other types) 5 to 6, Chronic pain 31 to 47.

![Physical rehabilitation, psychological and mind-body trials by condition and year](figures/fig21_three_groups_by_condition.png)

#### Back pain trials of the three groups by country

Back pain trials with physical rehabilitation, a psychological category or mind-body & integrative practice: 19 in 2024 to 55 in 2025. Largest rises by location: Turkey (0 to 15), Rest of Middle East & Africa (0 to 6), United States (10 to 15).

![Back pain trials of the three groups by country and year](figures/fig22_back_pain_three_groups_by_country.png)

### Condition x outcome category

Recovery / interference share of each condition's trials: Chronic pain 27% / 27%; Back pain 39% / 34%; Fibromyalgia 28% / 34%; Migraine 45% / 21%; Headache (other types) 55% / 17%.

![Condition x outcome category](figures/fig10_condition_x_outcome.png)

