# Results summary

> Auto-generated after every notebook run; do not edit by hand. Numbers are recomputed from `data/processed/`; PDFs of the figures sit next to the PNGs; workings in `analysis/outcome_analysis.ipynb`.

Run `full_20261109_104453`, rules `conditions_field_v3`: 824 included trials, 811 analysed primary outcomes (first listed per trial). Each trial is represented by the primary outcome it lists first, so every trial counts once (trials register on average more outcomes, see section 2). Outcome categories are rule-based aids, not manual coding. Percentages are shares of trials whose first-listed outcome is of the type.

## 1. Psychological & cognitive therapy: interference or recovery?

In the full cohort the category's trials register pain interference more often than pain recovery (38% vs 30% of trials), but in the single-category check the order **reverses** (recovery 46% vs interference 28%, n=39).

| Version (share of the category's trials) | Trials | Interference | Recovery |
|---|---|---|---|
| Full cohort | 173 | 38% | 30% |
| Behavioral arms only (no active non-behavioral arm) | 148 | 39% | 28% |
| Single intervention category only (purity check) | 39 | 28% | 46% |

![Intervention category x outcome category, full cohort](figures/fig06_intervention_x_outcome.png)

![Same, single-category trials only](figures/fig06_single_category.png)

### Alone or combined

175 trials carry the category, only 39 (22%) alone. Most common companions: Education & self-mgmt (42%), Physical rehabilitation (37%), Mind-body & integrative (35%).

| Group | Trials | Interference (95% CI) | Recovery (95% CI) |
|---|---|---|---|
| Alone | 39 | 28% (17-44%) | 46% (32-61%) |
| Combined | 134 | 41% (33-50%) | 25% (19-33%) |

Alone vs combined: recovery p = 0.017, interference p = 0.190 (Fisher exact, exploratory).
 Recovery is 20-31% in each of the 6 companion groups, below the 'alone' value in all of them (no single partner stands out).

![Companions of Psychological & cognitive therapy and outcomes by what it is combined with](figures/fig15_companions_psychological_cognitive.png)

**Reading.** Most Psychological & cognitive therapy trials are combined, and combined trials register recovery less often; the category may be aimed at recovery when used alone, but this is only suggested by these numbers. Caution: the 'alone' group is small (n=39), tests are uncorrected, and outcome categories are rule-based aids.

### By registered condition

*all* = alone + combined (e.g. Back pain: 80 = 16 alone + 64 combined); *other* = behavioral trials of the condition without the category. Trials per condition: Back pain 80, Fibromyalgia 52, Migraine 27, Headache (other types) 28. Full table: `tables/tab16_condition_split_psychological_cognitive.csv`.

![Psychological & cognitive therapy by registered condition (faded bars: fewer than 10 trials)](figures/fig16_condition_split_psychological_cognitive.png)

Alone vs combined within a condition (both groups at least 10 trials):

- Back pain: recovery 50% alone vs 27% combined (p = 0.129); interference 25% vs 50%.
- Fibromyalgia: recovery 50% alone vs 11% combined (p = 0.004); interference 25% vs 44%.

Interference, all Psychological & cognitive therapy trials vs other behavioral trials: Back pain 45% vs 32%; Fibromyalgia 38% vs 32%; Migraine 19% vs 22%; Headache (other types) 25% vs 14% (higher in 3 of 4).

### Therapy subtypes within Psychological & cognitive therapy

Of 175 trials (active-arm text; a trial can name several, 37 do; MBSR is filed under mind-body, so few appear here): 112 CBT, 22 ACT, 5 MBSR, 30 Psychotherapy, 10 Cognitive functional therapy, 12 Motivational interviewing, 24 Behavioral activation / therapy, 0 No named subtype. 39 trials are pure (no other category).

![Psychological & cognitive therapy: therapy subtypes, alone or combined](figures/fig17_psychological_subtypes.png)

![Psychological & cognitive therapy: therapy subtypes, pure trials only](figures/fig18_psychological_subtypes_pure.png)

| Subtype | Pure n | Pure: interf. / recov. | Combined n | Combined: interf. / recov. | Recovery, pure vs combined |
|---|---|---|---|---|---|
| CBT | 23 | 30% / 52% | 87 | 46% / 29% | p = 0.047 |
| ACT | 2 | 100% / 0% | 20 | 35% / 30% | p = 1.000 |
| MBSR | 0 | - / - | 5 | 40% / 20% | - |
| Psychotherapy | 13 | 15% / 46% | 16 | 38% / 31% | p = 0.466 |
| Cognitive functional therapy | 0 | - / - | 10 | 50% / 40% | - |
| Motivational interviewing | 4 | 25% / 25% | 8 | 0% / 0% | p = 0.333 |
| Behavioral activation / therapy | 4 | 25% / 25% | 20 | 40% / 10% | p = 0.437 |
| No named subtype | 0 | - / - | 0 | - / - | - |

Net by subtype among pure trials (trials whose first-listed outcome is recovery minus those whose first outcome is interference; subtypes overlap, so these do not add up): CBT +5, ACT -2, Psychotherapy +4, Motivational interviewing +0, Behavioral activation / therapy +0.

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

374 trials (45%) carry one category, 101 (12%) add a non-behavioral arm. Most common companion of each category: Physical rehabilitation with Mind-body & integrative (39%); Mind-body & integrative with Physical rehabilitation (48%); Education & self-mgmt with Physical rehabilitation (52%); Psychological & cognitive with Education & self-mgmt (42%); Other behavioral with Physical rehabilitation (23%); Digital health with Mind-body & integrative (44%); Neuroplastic recovery with Physical rehabilitation (56%); Multidisciplinary with Physical rehabilitation (77%); Occupational / RTW with Physical rehabilitation (56%); Experimental paradigm with Mind-body & integrative (24%).

![Trials per intervention category and combinations](figures/fig05_interventions.png)

![Most common category combinations](figures/fig14_upset_combinations.png)

### Primary outcomes

First-listed outcome of 809 trials (trials register 2.34 outcomes on average; 47% register more than one). Share of trials whose first outcome is of each type: pain recovery 38%, pain interference 31%, feasibility acceptability 10%, mechanistic 6%, mood 6%, physical performance 5%, associated symptoms 2%, healthcare use cost 1%. Top instruments: Visual Analog Scale (98), Numeric Rating Scale (74), Fibromyalgia Impact Questionnaire (56), Oswestry Disability Index (44), Brief Pain Inventory (35).

![Primary outcomes by category and subcategory](figures/fig07_outcome_overview.png)

### Intervention category x outcome category

Most frequent clinical outcome type per category (share of its trials; feasibility and mechanistic set aside): Physical rehabilitation pain recovery (41%); Mind-body & integrative practice pain recovery (40%); Education & self-management pain recovery (38%); Psychological & cognitive therapy pain interference (38%); Other behavioral treatment pain recovery (31%); Digital health delivery pain interference (38%); Neuroplastic recovery therapy pain recovery (44%); Multidisciplinary / interdisciplinary program pain interference (63%); Occupational ergonomics & return-to-work pain recovery (44%); Experimental / mechanistic research paradigm pain recovery (25%). Figures in section 1.

### Over time

Share of outcomes, up to 2009 to 2020-2026: pain recovery 41% to 39%; pain interference 41% to 28%; feasibility acceptability 4% to 12%; mechanistic 4% to 8%.

![Outcome categories over time](figures/fig08_outcomes_over_time.png)

![Intervention categories over time](figures/fig09_interventions_over_time.png)

### Condition x outcome category

Recovery / interference share of each condition's trials: Back pain 39% / 34%; Fibromyalgia 28% / 34%; Migraine 45% / 21%; Headache (other types) 55% / 17%.

![Condition x outcome category](figures/fig10_condition_x_outcome.png)

