# Results summary

> Auto-generated after every notebook run; do not edit by hand. Numbers are recomputed from `data/processed/`; PDFs of the figures sit next to the PNGs; workings in `analysis/outcome_analysis.ipynb`.

Run `full_20261109_104453`, rules `conditions_field_v3`: 824 included trials, 811 analysed primary outcomes (first listed per trial). Each trial is represented by the primary outcome it lists first, so every trial counts once (trials register on average more outcomes, see section 2). Outcome categories are rule-based aids, not manual coding. Percentages are shares of trials whose first-listed outcome is of the type.

## 1. Psychological & cognitive therapies: interference or recovery?

In the full cohort the category's trials register pain interference more often than pain recovery (36% vs 38% of trials), and the single-category check gives 29% vs 41% (n=90); the order does not reverse.

| Version (share of the category's trials) | Trials | Interference | Recovery |
|---|---|---|---|
| Full cohort | 345 | 36% | 38% |
| Behavioral arms only (no active non-behavioral arm) | 305 | 36% | 37% |
| Psychological categories only (no other intervention category) | 90 | 29% | 41% |

![Intervention category x outcome category, full cohort](figures/fig06_intervention_x_outcome.png)

![Same, trials with exactly one intervention category (per category)](figures/fig06_single_category.png)

### Alone or combined

352 trials carry at least one of the six psychological categories; 91 (26%) carry no category outside them (alone). Most common companions: Physical rehabilitation (43%), Mind-body & integrative (28%), Self-management (26%).

| Group | Trials | Interference (95% CI) | Recovery (95% CI) |
|---|---|---|---|
| Alone | 90 | 29% (21-39%) | 41% (32-51%) |
| Combined | 255 | 38% (33-45%) | 36% (31-43%) |

Alone vs combined: recovery p = 0.450, interference p = 0.125 (Fisher exact, exploratory).
 Recovery is 28-41% in each of the 6 companion groups, below the 'alone' value in all of them (no single partner stands out).

![Companions of Psychological & cognitive therapies and outcomes by what it is combined with](figures/fig15_companions_psychological_group.png)

**Reading.** No clean alone-versus-combined reversal in this run. Caution: the 'alone' group is small (n=90), tests are uncorrected, and outcome categories are rule-based aids.

### By registered condition

*all* = alone + combined (e.g. Back pain: 174 = 39 alone + 135 combined); *other* = behavioral trials of the condition without the category. Trials per condition: Back pain 174, Fibromyalgia 94, Migraine 57, Headache (other types) 51. Full table: `tables/tab16_condition_split_psychological_group.csv`.

![Psychological & cognitive therapies by registered condition (faded bars: fewer than 10 trials)](figures/fig16_condition_split_psychological_group.png)

Alone vs combined within a condition (both groups at least 10 trials):

- Back pain: recovery 51% alone vs 36% combined (p = 0.098); interference 28% vs 42%.
- Fibromyalgia: recovery 43% alone vs 21% combined (p = 0.044); interference 29% vs 45%.
- Migraine: recovery 25% alone vs 56% combined (p = 0.043); interference 19% vs 20%.
- Headache (other types): recovery 33% alone vs 59% combined (p = 0.187); interference 33% vs 23%.

Interference, all Psychological & cognitive therapies trials vs other behavioral trials: Back pain 39% vs 31%; Fibromyalgia 40% vs 29%; Migraine 19% vs 22%; Headache (other types) 25% vs 8% (higher in 3 of 4).

### The six psychological categories

Of 352 trials (a trial can carry several categories, 78 do): 162 Cognitive-behavioral & skills-based, 122 Acceptance & mindfulness-based, 123 Pain neuroscience & patient education, 12 Exposure therapy / graded exposure, 15 Neuroplastic recovery therapies, 13 Other psychological treatments. 91 trials are pure (no category outside the psychological group).

![Psychological categories, alone or combined with other categories](figures/fig17_psychological_subtypes.png)

![Psychological categories, pure trials only](figures/fig18_psychological_subtypes_pure.png)

| Category | Pure n | Pure: interf. / recov. | Combined n | Combined: interf. / recov. | Recovery, pure vs combined |
|---|---|---|---|---|---|
| Cognitive-behavioral & skills-based | 43 | 37% / 42% | 115 | 40% / 29% | p = 0.129 |
| Acceptance & mindfulness-based | 30 | 33% / 23% | 90 | 46% / 28% | p = 0.812 |
| Pain neuroscience & patient education | 16 | 25% / 50% | 106 | 36% / 43% | p = 0.788 |
| Exposure therapy / graded exposure | 2 | 50% / 50% | 10 | 70% / 30% | p = 1.000 |
| Neuroplastic recovery therapies | 7 | 29% / 57% | 8 | 12% / 50% | p = 1.000 |
| Other psychological treatments | 8 | 12% / 50% | 5 | 60% / 20% | p = 0.565 |

Net by category among pure trials (trials whose first-listed outcome is recovery minus those whose first outcome is interference; categories overlap, so these do not add up): Cognitive-behavioral & skills-based +2, Acceptance & mindfulness-based -3, Pain neuroscience & patient education +4, Exposure therapy / graded exposure +0, Neuroplastic recovery therapies +2, Other psychological treatments +3.

### All categories side by side

First-listed outcome in three buckets (recovery, interference, all other), for trials combining the category with another (left) and pure trials (right); the psychological categories are grouped at the top.

![Outcome buckets by intervention category: combined vs pure](figures/fig19_outcome_buckets_combined_vs_pure.png)

![Co-occurrence of intervention categories (row: % of its trials that also carry the column)](figures/fig13_cooccurrence_heatmap.png)

## 2. Overview of the other results

Tables behind every figure: `analysis/tables/`.

### Cohort

| Metric | Value |
|---|---|
| Master pool (before filtering) | 936 |
| Final analytic cohort | 824 |
| Excluded | 112 |
| Primary outcomes registered (included trials) | 1,900 |
| Primary outcomes analysed | 811 |
| Studies with more than one primary outcome | 382 |
| Mean primary outcomes per study | 2.34 |
| Multimodal intervention trials | 101 |
| Included trials with no registered primary outcome | 13 |

First posted 1999-2026; busiest complete year 2025 (97 trials).

![Trials by first-post year](figures/fig01_trials_by_year.png)

### Exclusions

112 of 936 excluded: 74 condition eligibility, 38 pain-character eligibility; most frequent rules: subacute perioperative (26), acute pain (21), short pain window (17).

![Exclusion reasons by stratum](figures/fig03_exclusion_reasons.png)

### Conditions

Back pain 423 (51%), Fibromyalgia 212 (26%), Migraine 139 (17%), Headache (other types) 103 (12%); 51 trials list more than one condition.

![Trials per registered condition](figures/fig04_conditions.png)

### Intervention categories

363 trials (44%) carry one category, 101 (12%) add a non-behavioral arm. Most common companion of each category: Physical rehabilitation with Mind-body & integrative (33%); Mind-body & integrative with Physical rehabilitation (52%); Other behavioral with Physical rehabilitation (23%); Self-management with Physical rehabilitation (50%); Cognitive-behavioral & skills with Physical rehabilitation (39%); Pain neuroscience education with Physical rehabilitation (60%); Acceptance & mindfulness with Physical rehabilitation (47%); Digital health with Physical rehabilitation (39%); Multidisciplinary with Physical rehabilitation (77%); Occupational / RTW with Physical rehabilitation (56%); Experimental paradigm with Mind-body & integrative (24%); Neuroplastic recovery with Physical rehabilitation (33%); Other psychological with Self-management (23%); Exposure therapy with Physical rehabilitation (67%).

![Trials per intervention category and combinations](figures/fig05_interventions.png)

![Most common category combinations](figures/fig14_upset_combinations.png)

### Primary outcomes

First-listed outcome of 809 trials (trials register 2.34 outcomes on average; 47% register more than one). Share of trials whose first outcome is of each type: pain recovery 38%, pain interference 31%, feasibility acceptability 10%, mechanistic 6%, mood 6%, physical performance 5%, associated symptoms 2%, healthcare use cost 1%. Top instruments: Visual Analog Scale (98), Numeric Rating Scale (74), Fibromyalgia Impact Questionnaire (56), Oswestry Disability Index (44), Brief Pain Inventory (35).

![Primary outcomes by category and subcategory](figures/fig07_outcome_overview.png)

### Intervention category x outcome category

Most frequent clinical outcome type per category (share of its trials; feasibility and mechanistic set aside): Physical rehabilitation pain recovery (41%); Mind-body & integrative practice pain recovery (45%); Self-management (habits & lifestyle) pain interference (35%); Other behavioral treatment pain recovery (31%); Cognitive-behavioral & skills-based pain interference (39%); Pain neuroscience & patient education pain recovery (44%); Acceptance & mindfulness-based pain interference (42%); Digital health delivery pain interference (38%); Multidisciplinary / interdisciplinary program pain interference (63%); Occupational ergonomics & return-to-work pain recovery (44%); Experimental / mechanistic research paradigm pain recovery (25%); Neuroplastic recovery therapies pain recovery (53%); Other psychological treatments pain recovery (38%); Exposure therapy / graded exposure pain interference (67%). Figures in section 1.

### Over time

Share of outcomes, up to 2009 to 2020-2026: pain recovery 41% to 39%; pain interference 41% to 28%; feasibility acceptability 4% to 12%; mechanistic 4% to 8%.

![Outcome categories over time](figures/fig08_outcomes_over_time.png)

![Intervention categories over time](figures/fig09_interventions_over_time.png)

#### Trials per intervention category by year

Trials first posted per year: 2020 37, 2021 47, 2022 49, 2023 56, 2024 47, 2025 97, 2026 117 (last year incomplete). Largest year-on-year rise: 2024 to 2025 (+50), carried mostly by Physical rehabilitation (19 to 63), Psychological & cognitive therapies (21 to 48), Mind-body & integrative practice (16 to 32).

![Trials per intervention category by first-post year](figures/fig20_interventions_by_year.png)

#### Physical rehabilitation, psychological and mind-body trials by condition

Trials carrying physical rehabilitation, a psychological category or mind-body & integrative practice: 37 in 2024 to 87 in 2025. By condition: Back pain 19 to 54, Fibromyalgia 11 to 21, Migraine 8 to 10, Headache (other types) 5 to 6.

![Physical rehabilitation, psychological and mind-body trials by condition and year](figures/fig21_three_groups_by_condition.png)

#### Back pain trials of the three groups by country

Back pain trials with physical rehabilitation, a psychological category or mind-body & integrative practice: 19 in 2024 to 54 in 2025. Largest rises by location: Turkey (0 to 15), Rest of Middle East & Africa (0 to 6), Rest of Asia-Pacific (1 to 6).

![Back pain trials of the three groups by country and year](figures/fig22_back_pain_three_groups_by_country.png)

### Condition x outcome category

Recovery / interference share of each condition's trials: Back pain 39% / 34%; Fibromyalgia 28% / 34%; Migraine 45% / 21%; Headache (other types) 55% / 17%.

![Condition x outcome category](figures/fig10_condition_x_outcome.png)

