# Results summary

> Auto-generated after every notebook run; do not edit by hand. Numbers are recomputed from `data/processed/`; PDFs of the figures sit next to the PNGs; workings in `analysis/outcome_analysis.ipynb`.

Run `full_20261109_104453`, rules `conditions_field_v3`: 824 included trials, 811 analysed primary outcomes (first listed per trial). Each trial is represented by the primary outcome it lists first, so every trial counts once (trials register on average more outcomes, see section 2). Outcome categories are rule-based aids, not manual coding. Percentages are shares of trials whose first-listed outcome is of the type.

## 1. Psychological & cognitive therapy: interference or recovery?

In the full cohort the category's trials register pain interference more often than pain recovery (39% vs 30% of trials), but in the single-category check the order **reverses** (recovery 38% vs interference 29%, n=63).

| Version (share of the category's trials) | Trials | Interference | Recovery |
|---|---|---|---|
| Full cohort | 251 | 39% | 30% |
| Behavioral arms only (no active non-behavioral arm) | 221 | 39% | 29% |
| Single intervention category only (purity check) | 63 | 29% | 38% |

![Intervention category x outcome category, full cohort](figures/fig06_intervention_x_outcome.png)

![Same, single-category trials only](figures/fig06_single_category.png)

### Alone or combined

255 trials carry the category, only 64 (25%) alone. Most common companions: Physical rehabilitation (38%), Education & self-mgmt (37%), Mind-body & integrative (29%).

| Group | Trials | Interference (95% CI) | Recovery (95% CI) |
|---|---|---|---|
| Alone | 63 | 29% (19-41%) | 38% (27-50%) |
| Combined | 188 | 42% (35-49%) | 28% (22-34%) |

Alone vs combined: recovery p = 0.153, interference p = 0.073 (Fisher exact, exploratory).
 Recovery is 17-30% in each of the 7 companion groups, below the 'alone' value in all of them (no single partner stands out).

![Companions of Psychological & cognitive therapy and outcomes by what it is combined with](figures/fig15_companions_psychological_cognitive.png)

**Reading.** Most Psychological & cognitive therapy trials are combined, and combined trials register recovery less often; the category may be aimed at recovery when used alone, but this is only suggested by these numbers. Caution: the 'alone' group is small (n=63), tests are uncorrected, and outcome categories are rule-based aids.

### By registered condition

*all* = alone + combined (e.g. Back pain: 111 = 23 alone + 88 combined); *other* = behavioral trials of the condition without the category. Trials per condition: Back pain 111, Fibromyalgia 78, Migraine 44, Headache (other types) 39. Full table: `tables/tab16_condition_split_psychological_cognitive.csv`.

![Psychological & cognitive therapy by registered condition (faded bars: fewer than 10 trials)](figures/fig16_condition_split_psychological_cognitive.png)

Alone vs combined within a condition (both groups at least 10 trials):

- Back pain: recovery 48% alone vs 28% combined (p = 0.086); interference 26% vs 47%.
- Fibromyalgia: recovery 38% alone vs 14% combined (p = 0.028); interference 33% vs 49%.
- Migraine: recovery 29% alone vs 47% combined (p = 0.333); interference 14% vs 23%.

Interference, all Psychological & cognitive therapy trials vs other behavioral trials: Back pain 42% vs 31%; Fibromyalgia 45% vs 27%; Migraine 20% vs 22%; Headache (other types) 26% vs 11% (higher in 3 of 4).

### Therapy subtypes within Psychological & cognitive therapy

Of 255 trials (active-arm text; a trial can name several, 57 do): 112 CBT, 22 ACT, 111 Mindfulness-based (MBSR, MBCT), 31 Psychotherapy, 10 Cognitive functional therapy, 12 Motivational interviewing, 24 Behavioral activation / therapy, 0 No named subtype. 64 trials are pure (no other category).

![Psychological & cognitive therapy: therapy subtypes, alone or combined](figures/fig17_psychological_subtypes.png)

![Psychological & cognitive therapy: therapy subtypes, pure trials only](figures/fig18_psychological_subtypes_pure.png)

| Subtype | Pure n | Pure: interf. / recov. | Combined n | Combined: interf. / recov. | Recovery, pure vs combined |
|---|---|---|---|---|---|
| CBT | 26 | 35% / 46% | 84 | 45% / 30% | p = 0.155 |
| ACT | 4 | 50% / 0% | 18 | 39% / 33% | p = 0.541 |
| Mindfulness-based (MBSR, MBCT) | 24 | 29% / 25% | 85 | 44% / 27% | p = 1.000 |
| Psychotherapy | 14 | 14% / 50% | 16 | 38% / 31% | p = 0.457 |
| Cognitive functional therapy | 0 | - / - | 10 | 50% / 40% | - |
| Motivational interviewing | 4 | 25% / 25% | 8 | 0% / 0% | p = 0.333 |
| Behavioral activation / therapy | 4 | 25% / 25% | 20 | 40% / 10% | p = 0.437 |
| No named subtype | 0 | - / - | 0 | - / - | - |

Net by subtype among pure trials (trials whose first-listed outcome is recovery minus those whose first outcome is interference; subtypes overlap, so these do not add up): CBT +3, ACT -2, Mindfulness-based (MBSR, MBCT) -1, Psychotherapy +5, Motivational interviewing +0, Behavioral activation / therapy +0.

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

369 trials (45%) carry one category, 101 (12%) add a non-behavioral arm. Most common companion of each category: Physical rehabilitation with Education & self-mgmt (35%); Education & self-mgmt with Physical rehabilitation (52%); Psychological & cognitive with Physical rehabilitation (38%); Mind-body & integrative with Physical rehabilitation (52%); Other behavioral with Physical rehabilitation (23%); Digital health with Education & self-mgmt (43%); Neuroplastic recovery with Physical rehabilitation (56%); Multidisciplinary with Physical rehabilitation (77%); Occupational / RTW with Physical rehabilitation (56%); Experimental paradigm with Mind-body & integrative (24%).

![Trials per intervention category and combinations](figures/fig05_interventions.png)

![Most common category combinations](figures/fig14_upset_combinations.png)

### Primary outcomes

First-listed outcome of 809 trials (trials register 2.34 outcomes on average; 47% register more than one). Share of trials whose first outcome is of each type: pain recovery 38%, pain interference 31%, feasibility acceptability 10%, mechanistic 6%, mood 6%, physical performance 5%, associated symptoms 2%, healthcare use cost 1%. Top instruments: Visual Analog Scale (98), Numeric Rating Scale (74), Fibromyalgia Impact Questionnaire (56), Oswestry Disability Index (44), Brief Pain Inventory (35).

![Primary outcomes by category and subcategory](figures/fig07_outcome_overview.png)

### Intervention category x outcome category

Most frequent clinical outcome type per category (share of its trials; feasibility and mechanistic set aside): Physical rehabilitation pain recovery (41%); Education & self-management pain recovery (38%); Psychological & cognitive therapy pain interference (39%); Mind-body & integrative practice pain recovery (45%); Other behavioral treatment pain recovery (31%); Digital health delivery pain interference (38%); Neuroplastic recovery therapy pain recovery (44%); Multidisciplinary / interdisciplinary program pain interference (63%); Occupational ergonomics & return-to-work pain recovery (44%); Experimental / mechanistic research paradigm pain recovery (25%). Figures in section 1.

### Over time

Share of outcomes, up to 2009 to 2020-2026: pain recovery 41% to 39%; pain interference 41% to 28%; feasibility acceptability 4% to 12%; mechanistic 4% to 8%.

![Outcome categories over time](figures/fig08_outcomes_over_time.png)

![Intervention categories over time](figures/fig09_interventions_over_time.png)

### Condition x outcome category

Recovery / interference share of each condition's trials: Back pain 39% / 34%; Fibromyalgia 28% / 34%; Migraine 45% / 21%; Headache (other types) 55% / 17%.

![Condition x outcome category](figures/fig10_condition_x_outcome.png)

