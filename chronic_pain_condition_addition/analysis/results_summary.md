# Results summary

> Auto-generated after every notebook run; do not edit by hand. Numbers are recomputed from `data/processed/`; PDFs of the figures sit next to the PNGs; workings in `analysis/outcome_analysis.ipynb`.

Run `chronic_pain_addition_20261125_104716`, rules `conditions_field_v3`: 1307 included trials, 1294 analysed primary outcomes (first listed per trial). Each trial is represented by the primary outcome it lists first, so every trial counts once (trials register on average more outcomes, see section 2). Outcome categories are rule-based aids, not manual coding. Percentages are shares of trials whose first-listed outcome is of the type.

<!-- reproduction:start -->
## Does the main-cohort pattern reproduce with 'chronic pain' added?

In the main cohort, Psychological & cognitive trials used alone register recovery more often than interference (38% vs 29%, n=63) and recovery is lower when they are combined (28%). Among the trials added by the chronic-pain condition, those used alone register interference more often than recovery (40% vs 23%, n=52) and combining makes little difference to recovery (23% alone vs 22% combined), so the alone-versus-combined recovery difference does not reproduce (extended cohort: p = 0.18). The therapy mix differs too: psychotherapy-type trials, which contribute much of the recovery tilt of the main cohort's pure trials, are rare among the added pure trials (7 vs 14), which are mostly CBT (18) and ACT (14; interference 64% vs recovery 14% as first-listed outcome). What does reproduce is the interference orientation when the category is combined with others (42% vs 28% in the main cohort, 27% vs 22% among the added trials), and the category registers interference more often than other behavioral trials of the same condition in 4 of 5 conditions. So the interference orientation of cognitive therapies holds with chronic pain included, whereas the tilt toward recovery when used alone belongs to the original four conditions rather than to the generic chronic-pain trials.

Tables: `comparison_with_main.md`.
<!-- reproduction:end -->

## 1. Psychological & cognitive therapy: interference or recovery?

In the full cohort the category's trials register pain interference more often than pain recovery (34% vs 27% of trials), and the single-category check gives 34% vs 31% (n=115); the order does not reverse.

| Version (share of the category's trials) | Trials | Interference | Recovery |
|---|---|---|---|
| Full cohort | 479 | 34% | 27% |
| Behavioral arms only (no active non-behavioral arm) | 442 | 34% | 25% |
| Single intervention category only (purity check) | 115 | 34% | 31% |

![Intervention category x outcome category, full cohort](figures/fig06_intervention_x_outcome.png)

![Same, single-category trials only](figures/fig06_single_category.png)

### Alone or combined

483 trials carry the category, only 116 (24%) alone. Most common companions: Education & self-mgmt (40%), Physical rehabilitation (35%), Mind-body & integrative (30%).

| Group | Trials | Interference (95% CI) | Recovery (95% CI) |
|---|---|---|---|
| Alone | 115 | 34% (26-43%) | 31% (24-40%) |
| Combined | 364 | 35% (30-40%) | 25% (21-30%) |

Alone vs combined: recovery p = 0.185, interference p = 0.911 (Fisher exact, exploratory).
 Recovery is 21-29% in each of the 7 companion groups, below the 'alone' value in all of them (no single partner stands out).

![Companions of Psychological & cognitive therapy and outcomes by what it is combined with](figures/fig15_companions_psychological_cognitive.png)

**Reading.** No clean alone-versus-combined reversal in this run. Caution: the 'alone' group is small (n=115), tests are uncorrected, and outcome categories are rule-based aids.

### By registered condition

*all* = alone + combined (e.g. Back pain: 111 = 23 alone + 88 combined); *other* = behavioral trials of the condition without the category. Trials per condition: Back pain 111, Fibromyalgia 78, Migraine 44, Headache (other types) 39, Chronic pain 253. Full table: `tables/tab16_condition_split_psychological_cognitive.csv`.

![Psychological & cognitive therapy by registered condition (faded bars: fewer than 10 trials)](figures/fig16_condition_split_psychological_cognitive.png)

Alone vs combined within a condition (both groups at least 10 trials):

- Back pain: recovery 48% alone vs 28% combined (p = 0.086); interference 26% vs 47%.
- Fibromyalgia: recovery 38% alone vs 14% combined (p = 0.028); interference 33% vs 49%.
- Migraine: recovery 29% alone vs 47% combined (p = 0.333); interference 14% vs 23%.
- Chronic pain: recovery 23% alone vs 22% combined (p = 0.858); interference 41% vs 28%.

Interference, all Psychological & cognitive therapy trials vs other behavioral trials: Back pain 42% vs 31%; Fibromyalgia 45% vs 27%; Migraine 20% vs 22%; Headache (other types) 26% vs 11%; Chronic pain 31% vs 23% (higher in 4 of 5).

### Therapy subtypes within Psychological & cognitive therapy

Of 483 trials (active-arm text; a trial can name several, 119 do): 200 CBT, 70 ACT, 231 Mindfulness-based (MBSR, MBCT), 48 Psychotherapy, 12 Cognitive functional therapy, 25 Motivational interviewing, 43 Behavioral activation / therapy, 0 No named subtype. 116 trials are pure (no other category).

![Psychological & cognitive therapy: therapy subtypes, alone or combined](figures/fig17_psychological_subtypes.png)

![Psychological & cognitive therapy: therapy subtypes, pure trials only](figures/fig18_psychological_subtypes_pure.png)

| Subtype | Pure n | Pure: interf. / recov. | Combined n | Combined: interf. / recov. | Recovery, pure vs combined |
|---|---|---|---|---|---|
| CBT | 44 | 36% / 34% | 154 | 33% / 32% | p = 0.855 |
| ACT | 18 | 61% / 11% | 52 | 40% / 21% | p = 0.491 |
| Mindfulness-based (MBSR, MBCT) | 51 | 31% / 25% | 178 | 33% / 21% | p = 0.568 |
| Psychotherapy | 21 | 19% / 38% | 26 | 31% / 23% | p = 0.342 |
| Cognitive functional therapy | 0 | - / - | 12 | 50% / 42% | - |
| Motivational interviewing | 5 | 20% / 20% | 20 | 20% / 5% | p = 0.367 |
| Behavioral activation / therapy | 9 | 33% / 44% | 34 | 32% / 21% | p = 0.201 |
| No named subtype | 0 | - / - | 0 | - / - | - |

Net by subtype among pure trials (trials whose first-listed outcome is recovery minus those whose first outcome is interference; subtypes overlap, so these do not add up): CBT -1, ACT -9, Mindfulness-based (MBSR, MBCT) -3, Psychotherapy +4, Motivational interviewing +0, Behavioral activation / therapy +1.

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

584 trials (45%) carry one category, 125 (10%) add a non-behavioral arm. Most common companion of each category: Physical rehabilitation with Education & self-mgmt (39%); Psychological & cognitive with Education & self-mgmt (40%); Education & self-mgmt with Physical rehabilitation (46%); Mind-body & integrative with Physical rehabilitation (49%); Other behavioral with Psychological & cognitive (18%); Digital health with Psychological & cognitive (49%); Neuroplastic recovery with Physical rehabilitation (57%); Multidisciplinary with Physical rehabilitation (77%); Occupational / RTW with Physical rehabilitation (58%); Experimental paradigm with Other behavioral (35%).

![Trials per intervention category and combinations](figures/fig05_interventions.png)

![Most common category combinations](figures/fig14_upset_combinations.png)

### Primary outcomes

First-listed outcome of 1292 trials (trials register 2.54 outcomes on average; 50% register more than one). Share of trials whose first outcome is of each type: pain recovery 33%, pain interference 29%, feasibility acceptability 13%, mechanistic 5%, mood 8%, physical performance 4%, associated symptoms 2%, healthcare use cost 2%. Top instruments: Visual Analog Scale (117), Numeric Rating Scale (113), Brief Pain Inventory (101), Fibromyalgia Impact Questionnaire (57), Oswestry Disability Index (46).

![Primary outcomes by category and subcategory](figures/fig07_outcome_overview.png)

### Intervention category x outcome category

Most frequent clinical outcome type per category (share of its trials; feasibility and mechanistic set aside): Physical rehabilitation pain recovery (35%); Psychological & cognitive therapy pain interference (34%); Education & self-management pain recovery (33%); Mind-body & integrative practice pain recovery (39%); Other behavioral treatment pain recovery (31%); Digital health delivery pain interference (35%); Neuroplastic recovery therapy pain recovery (35%); Multidisciplinary / interdisciplinary program pain interference (60%); Occupational ergonomics & return-to-work pain interference (42%); Experimental / mechanistic research paradigm pain recovery (28%). Figures in section 1.

### Over time

Share of outcomes, up to 2009 to 2020-2026: pain recovery 40% to 34%; pain interference 36% to 27%; feasibility acceptability 4% to 16%; mechanistic 6% to 6%.

![Outcome categories over time](figures/fig08_outcomes_over_time.png)

![Intervention categories over time](figures/fig09_interventions_over_time.png)

### Condition x outcome category

Recovery / interference share of each condition's trials: Chronic pain 27% / 27%; Back pain 39% / 34%; Fibromyalgia 28% / 34%; Migraine 45% / 21%; Headache (other types) 55% / 17%.

![Condition x outcome category](figures/fig10_condition_x_outcome.png)

