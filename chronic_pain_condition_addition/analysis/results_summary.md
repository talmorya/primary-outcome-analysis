# Results summary

> Auto-generated after every notebook run; do not edit by hand. Numbers are recomputed from `data/processed/`; PDFs of the figures sit next to the PNGs; workings in `analysis/outcome_analysis.ipynb`.

Run `chronic_pain_addition_20261227_101036`, rules `conditions_field_v3`: 1454 included trials, 1441 analysed primary outcomes (first listed per trial). Each trial is represented by the primary outcome it lists first, so every trial counts once (trials register on average more outcomes, see section 2). Outcome categories are rule-based aids, not manual coding. Percentages are shares of trials whose first-listed outcome is of the type.

<!-- reproduction:start -->
## Does the main-cohort pattern reproduce with 'chronic pain' added?

Main cohort: trials with a psychological category used alone (no category outside the six) have a first-listed outcome of recovery in 41% and interference in 29% (n=90); combined with other categories 36% and 38%. Trials added by the chronic-pain condition: alone 27% recovery and 32% interference (n=81); combined 27% and 25%. Alone-versus-combined difference in recovery (Fisher exact, exploratory): p = 0.45 in the main cohort, p = 1.00 among the added trials, p = 0.51 in the extended cohort. In the extended cohort the psychological trials register interference more often than other behavioral trials of the same condition in 4 of 5 conditions.

Tables: `comparison_with_main.md`.
<!-- reproduction:end -->

## 1. Psychological & cognitive therapies: interference or recovery?

In the full cohort the category's trials register pain interference more often than pain recovery (31% vs 32% of trials), and the single-category check gives 30% vs 35% (n=171); the order does not reverse.

| Version (share of the category's trials) | Trials | Interference | Recovery |
|---|---|---|---|
| Full cohort | 680 | 31% | 32% |
| Behavioral arms only (no active non-behavioral arm) | 621 | 31% | 31% |
| Psychological categories only (no other intervention category) | 171 | 30% | 35% |

![Intervention category x outcome category, full cohort](figures/fig06_intervention_x_outcome.png)

![Same, trials with exactly one intervention category (per category)](figures/fig06_single_category.png)

### Alone or combined

687 trials carry at least one of the six psychological categories; 172 (25%) carry no category outside them (alone). Most common companions: Physical rehabilitation (40%), Mind-body & integrative (29%), Self-management (28%).

| Group | Trials | Interference (95% CI) | Recovery (95% CI) |
|---|---|---|---|
| Alone | 171 | 30% (24-38%) | 35% (28-42%) |
| Combined | 509 | 32% (28-36%) | 32% (28-36%) |

Alone vs combined: recovery p = 0.509, interference p = 0.776 (Fisher exact, exploratory).
 Recovery is 28-38% in each of the 7 companion groups, not uniformly below the 'alone' value.

![Companions of Psychological & cognitive therapies and outcomes by what it is combined with](figures/fig15_companions_psychological_group.png)

**Reading.** No clean alone-versus-combined reversal in this run. Caution: the 'alone' group is small (n=171), tests are uncorrected, and outcome categories are rule-based aids.

### By registered condition

*all* = alone + combined (e.g. Back pain: 175 = 39 alone + 136 combined); *other* = behavioral trials of the condition without the category. Trials per condition: Back pain 175, Fibromyalgia 95, Migraine 57, Headache (other types) 51, Chronic / nociplastic pain 461. Full table: `tables/tab16_condition_split_psychological_group.csv`.

![Psychological & cognitive therapies by registered condition (faded bars: fewer than 10 trials)](figures/fig16_condition_split_psychological_group.png)

Alone vs combined within a condition (both groups at least 10 trials):

- Back pain: recovery 51% alone vs 37% combined (p = 0.138); interference 28% vs 42%.
- Fibromyalgia: recovery 43% alone vs 21% combined (p = 0.043); interference 29% vs 46%.
- Migraine: recovery 25% alone vs 56% combined (p = 0.043); interference 19% vs 20%.
- Headache (other types): recovery 33% alone vs 59% combined (p = 0.187); interference 33% vs 23%.
- Chronic / nociplastic pain: recovery 32% alone vs 30% combined (p = 0.720); interference 32% vs 30%.

Interference, all Psychological & cognitive therapies trials vs other behavioral trials: Back pain 39% vs 30%; Fibromyalgia 41% vs 29%; Migraine 19% vs 22%; Headache (other types) 25% vs 8%; Chronic / nociplastic pain 30% vs 24% (higher in 4 of 5).

### The six psychological categories

Of 687 trials (a trial can carry several categories, 170 do): 307 Cognitive-behavioral & skills-based, 286 Acceptance & mindfulness-based, 226 Pain neuroscience & patient education, 21 Exposure therapy / graded exposure, 24 Neuroplastic recovery therapies, 20 Other psychological treatments. 172 trials are pure (no category outside the psychological group).

![Psychological categories, alone or combined with other categories](figures/fig17_psychological_subtypes.png)

![Psychological categories, pure trials only](figures/fig18_psychological_subtypes_pure.png)

| Category | Pure n | Pure: interf. / recov. | Combined n | Combined: interf. / recov. | Recovery, pure vs combined |
|---|---|---|---|---|---|
| Cognitive-behavioral & skills-based | 75 | 33% / 36% | 228 | 32% / 31% | p = 0.396 |
| Acceptance & mindfulness-based | 74 | 36% / 26% | 210 | 34% / 21% | p = 0.518 |
| Pain neuroscience & patient education | 31 | 23% / 39% | 194 | 29% / 39% | p = 1.000 |
| Exposure therapy / graded exposure | 4 | 25% / 25% | 17 | 53% / 35% | p = 1.000 |
| Neuroplastic recovery therapies | 12 | 25% / 42% | 12 | 8% / 50% | p = 1.000 |
| Other psychological treatments | 11 | 18% / 45% | 9 | 67% / 11% | p = 0.157 |

Net by category among pure trials (trials whose first-listed outcome is recovery minus those whose first outcome is interference; categories overlap, so these do not add up): Cognitive-behavioral & skills-based +2, Acceptance & mindfulness-based -8, Pain neuroscience & patient education +5, Exposure therapy / graded exposure +0, Neuroplastic recovery therapies +2, Other psychological treatments +3.

### All categories side by side

First-listed outcome in three buckets (recovery, interference, all other), for trials combining the category with another (left) and pure trials (right); the psychological categories are grouped at the top.

![Outcome buckets by intervention category: combined vs pure](figures/fig19_outcome_buckets_combined_vs_pure.png)

![Co-occurrence of intervention categories (row: % of its trials that also carry the column)](figures/fig13_cooccurrence_heatmap.png)

## 2. Overview of the other results

Tables behind every figure: `analysis/tables/`.

### Cohort

| Metric | Value |
|---|---|
| Master pool (before filtering) | 1,664 |
| Final analytic cohort | 1,454 |
| Excluded | 210 |
| Primary outcomes registered (included trials) | 3,606 |
| Primary outcomes analysed | 1,441 |
| Studies with more than one primary outcome | 728 |
| Mean primary outcomes per study | 2.50 |
| Multimodal intervention trials | 141 |
| Included trials with no registered primary outcome | 13 |

First posted 1999-2026; busiest complete year 2025 (159 trials).

![Trials by first-post year](figures/fig01_trials_by_year.png)

### Exclusions

210 of 1664 excluded: 150 condition eligibility, 60 pain-character eligibility; most frequent rules: subacute perioperative (36), acute pain (36), cancer oncology (36).

![Exclusion reasons by stratum](figures/fig03_exclusion_reasons.png)

### Conditions

Chronic / nociplastic pain 894 (61%), Back pain 433 (30%), Fibromyalgia 213 (15%), Migraine 139 (10%), Headache (other types) 103 (7%); 318 trials list more than one condition.

![Trials per registered condition](figures/fig04_conditions.png)

### Intervention categories

621 trials (43%) carry one category, 141 (10%) add a non-behavioral arm. Most common companion of each category: Physical rehabilitation with Mind-body & integrative (35%); Mind-body & integrative with Physical rehabilitation (50%); Other behavioral with Mind-body & integrative (15%); Self-management with Physical rehabilitation (46%); Cognitive-behavioral & skills with Physical rehabilitation (36%); Acceptance & mindfulness with Physical rehabilitation (40%); Pain neuroscience education with Physical rehabilitation (55%); Digital health with Physical rehabilitation (36%); Multidisciplinary with Physical rehabilitation (76%); Occupational / RTW with Physical rehabilitation (58%); Experimental paradigm with Other behavioral (37%); Neuroplastic recovery with Physical rehabilitation (33%); Exposure therapy with Physical rehabilitation (71%); Other psychological with Self-management (20%).

![Trials per intervention category and combinations](figures/fig05_interventions.png)

![Most common category combinations](figures/fig14_upset_combinations.png)

### Primary outcomes

First-listed outcome of 1439 trials (trials register 2.50 outcomes on average; 51% register more than one). Share of trials whose first outcome is of each type: pain recovery 34%, pain interference 29%, feasibility acceptability 13%, mechanistic 5%, mood 8%, physical performance 4%, associated symptoms 2%, healthcare use cost 2%. Top instruments: Numeric Rating Scale (135), Visual Analog Scale (134), Brief Pain Inventory (115), Fibromyalgia Impact Questionnaire (58), PROMIS (49).

![Primary outcomes by category and subcategory](figures/fig07_outcome_overview.png)

### Intervention category x outcome category

Most frequent clinical outcome type per category (share of its trials; feasibility and mechanistic set aside): Physical rehabilitation pain recovery (37%); Mind-body & integrative practice pain recovery (40%); Other behavioral treatment pain recovery (32%); Self-management (habits & lifestyle) pain interference (32%); Cognitive-behavioral & skills-based pain interference (32%); Acceptance & mindfulness-based pain interference (35%); Pain neuroscience & patient education pain recovery (39%); Digital health delivery pain interference (34%); Multidisciplinary / interdisciplinary program pain interference (59%); Occupational ergonomics & return-to-work pain recovery (44%); Experimental / mechanistic research paradigm pain recovery (27%); Neuroplastic recovery therapies pain recovery (46%); Exposure therapy / graded exposure pain interference (48%); Other psychological treatments pain interference (40%). Figures in section 1.

### Over time

Share of outcomes, up to 2009 to 2020-2026: pain recovery 41% to 35%; pain interference 36% to 26%; feasibility acceptability 4% to 16%; mechanistic 6% to 6%.

![Outcome categories over time](figures/fig08_outcomes_over_time.png)

![Intervention categories over time](figures/fig09_interventions_over_time.png)

#### Trials per intervention category by year

Trials first posted per year: 2020 85, 2021 95, 2022 94, 2023 104, 2024 102, 2025 159, 2026 209 (last year incomplete). Largest year-on-year rise: 2024 to 2025 (+57), carried mostly by Physical rehabilitation (34 to 86), Psychological & cognitive therapies (50 to 90), Mind-body & integrative practice (32 to 50).

![Trials per intervention category by first-post year](figures/fig20_interventions_by_year.png)

#### Physical rehabilitation, psychological and mind-body trials by condition

Trials carrying physical rehabilitation, a psychological category or mind-body & integrative practice: 74 in 2024 to 141 in 2025. By condition: Back pain 19 to 55, Fibromyalgia 11 to 21, Migraine 8 to 10, Headache (other types) 5 to 6, Chronic / nociplastic pain 50 to 92.

![Physical rehabilitation, psychological and mind-body trials by condition and year](figures/fig21_three_groups_by_condition.png)

#### Back pain trials of the three groups by country

Back pain trials with physical rehabilitation, a psychological category or mind-body & integrative practice: 19 in 2024 to 55 in 2025. Largest rises by location: Turkey (0 to 15), Rest of Middle East & Africa (0 to 6), United States (10 to 15).

![Back pain trials of the three groups by country and year](figures/fig22_back_pain_three_groups_by_country.png)

### Condition x outcome category

Recovery / interference share of each condition's trials: Chronic / nociplastic pain 32% / 27%; Back pain 39% / 34%; Fibromyalgia 28% / 34%; Migraine 45% / 21%; Headache (other types) 55% / 17%.

![Condition x outcome category](figures/fig10_condition_x_outcome.png)

