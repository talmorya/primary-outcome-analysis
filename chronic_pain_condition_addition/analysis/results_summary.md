# Results summary

> Auto-generated after every notebook run; do not edit by hand. Numbers are recomputed from `data/processed/`; PDFs of the figures sit next to the PNGs; workings in `analysis/outcome_analysis.ipynb`.

Run `chronic_pain_addition_20261125_104716`, rules `conditions_field_v3`: 1307 included trials, 1294 analysed primary outcomes (first listed per trial). Each trial is represented by the primary outcome it lists first, so every trial counts once (trials register on average more outcomes, see section 2). Outcome categories are rule-based aids, not manual coding. Percentages are shares of trials whose first-listed outcome is of the type.

<!-- reproduction:start -->
## Does the main-cohort pattern reproduce with 'chronic pain' added?

In the main cohort, Psychological & cognitive trials used alone register recovery more often than interference (46% vs 28%, n=39) and recovery is lower when they are combined (25%). Among the trials added by the chronic-pain condition, those used alone register interference more often than recovery (48% vs 20%, n=25) and combining makes little difference to recovery (20% alone vs 26% combined), so the alone-versus-combined recovery difference does not reproduce (extended cohort: p = 0.12). The therapy mix differs too: psychotherapy-type trials, which contribute much of the recovery tilt of the main cohort's pure trials, are rare among the added pure trials (4 vs 13), which are mostly CBT (13) and ACT (7; interference 71% vs recovery 14% as first-listed outcome). What does reproduce is the interference orientation when the category is combined with others (41% vs 25% in the main cohort, 29% vs 26% among the added trials), and the category registers interference more often than other behavioral trials of the same condition in 4 of 5 conditions. So the interference orientation of cognitive therapies holds with chronic pain included, whereas the tilt toward recovery when used alone belongs to the original four conditions rather than to the generic chronic-pain trials.

Tables: `comparison_with_main.md`.
<!-- reproduction:end -->

## 1. Psychological & cognitive therapy: interference or recovery?

In the full cohort the category's trials register pain interference more often than pain recovery (35% vs 28% of trials), and the single-category check gives 36% vs 36% (n=64); the order does not reverse.

| Version (share of the category's trials) | Trials | Interference | Recovery |
|---|---|---|---|
| Full cohort | 326 | 35% | 28% |
| Behavioral arms only (no active non-behavioral arm) | 295 | 36% | 26% |
| Single intervention category only (purity check) | 64 | 36% | 36% |

![Intervention category x outcome category, full cohort](figures/fig06_intervention_x_outcome.png)

![Same, single-category trials only](figures/fig06_single_category.png)

### Alone or combined

328 trials carry the category, only 64 (20%) alone. Most common companions: Education & self-mgmt (44%), Mind-body & integrative (38%), Physical rehabilitation (34%).

| Group | Trials | Interference (95% CI) | Recovery (95% CI) |
|---|---|---|---|
| Alone | 64 | 36% (25-48%) | 36% (25-48%) |
| Combined | 262 | 35% (30-41%) | 26% (21-31%) |

Alone vs combined: recovery p = 0.118, interference p = 0.885 (Fisher exact, exploratory).
 Recovery is 21-33% in each of the 7 companion groups, below the 'alone' value in all of them (no single partner stands out).

![Companions of Psychological & cognitive therapy and outcomes by what it is combined with](figures/fig15_companions_psychological_cognitive.png)

**Reading.** No clean alone-versus-combined reversal in this run. Caution: the 'alone' group is small (n=64), tests are uncorrected, and outcome categories are rule-based aids.

### By registered condition

*all* = alone + combined (e.g. Back pain: 80 = 16 alone + 64 combined); *other* = behavioral trials of the condition without the category. Trials per condition: Back pain 80, Fibromyalgia 52, Migraine 27, Headache (other types) 28, Chronic pain 170. Full table: `tables/tab16_condition_split_psychological_cognitive.csv`.

![Psychological & cognitive therapy by registered condition (faded bars: fewer than 10 trials)](figures/fig16_condition_split_psychological_cognitive.png)

Alone vs combined within a condition (both groups at least 10 trials):

- Back pain: recovery 50% alone vs 27% combined (p = 0.129); interference 25% vs 50%.
- Fibromyalgia: recovery 50% alone vs 11% combined (p = 0.004); interference 25% vs 44%.
- Chronic pain: recovery 21% alone vs 25% combined (p = 0.812); interference 46% vs 32%.

Interference, all Psychological & cognitive therapy trials vs other behavioral trials: Back pain 45% vs 31%; Fibromyalgia 38% vs 32%; Migraine 19% vs 22%; Headache (other types) 25% vs 14%; Chronic pain 34% vs 23% (higher in 4 of 5).

### Therapy subtypes within Psychological & cognitive therapy

Of 328 trials (active-arm text; a trial can name several, 66 do; MBSR is filed under mind-body, so few appear here): 200 CBT, 70 ACT, 6 MBSR, 47 Psychotherapy, 12 Cognitive functional therapy, 25 Motivational interviewing, 43 Behavioral activation / therapy, 0 No named subtype. 64 trials are pure (no other category).

![Psychological & cognitive therapy: therapy subtypes, alone or combined](figures/fig17_psychological_subtypes.png)

![Psychological & cognitive therapy: therapy subtypes, pure trials only](figures/fig18_psychological_subtypes_pure.png)

| Subtype | Pure n | Pure: interf. / recov. | Combined n | Combined: interf. / recov. | Recovery, pure vs combined |
|---|---|---|---|---|---|
| CBT | 36 | 36% / 39% | 162 | 33% / 31% | p = 0.431 |
| ACT | 9 | 78% / 11% | 61 | 41% / 20% | p = 1.000 |
| MBSR | 0 | - / - | 6 | 33% / 17% | - |
| Psychotherapy | 17 | 18% / 35% | 29 | 31% / 24% | p = 0.505 |
| Cognitive functional therapy | 0 | - / - | 12 | 50% / 42% | - |
| Motivational interviewing | 5 | 20% / 20% | 20 | 20% / 5% | p = 0.367 |
| Behavioral activation / therapy | 7 | 29% / 43% | 36 | 33% / 22% | p = 0.347 |
| No named subtype | 0 | - / - | 0 | - / - | - |

Net by subtype among pure trials (trials whose first-listed outcome is recovery minus those whose first outcome is interference; subtypes overlap, so these do not add up): CBT +1, ACT -6, Psychotherapy +3, Motivational interviewing +0, Behavioral activation / therapy +1.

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

587 trials (45%) carry one category, 125 (10%) add a non-behavioral arm. Most common companion of each category: Physical rehabilitation with Mind-body & integrative (43%); Mind-body & integrative with Physical rehabilitation (45%); Education & self-mgmt with Physical rehabilitation (46%); Psychological & cognitive with Education & self-mgmt (44%); Other behavioral with Mind-body & integrative (20%); Digital health with Education & self-mgmt (45%); Neuroplastic recovery with Physical rehabilitation (57%); Multidisciplinary with Physical rehabilitation (77%); Occupational / RTW with Physical rehabilitation (58%); Experimental paradigm with Other behavioral (35%).

![Trials per intervention category and combinations](figures/fig05_interventions.png)

![Most common category combinations](figures/fig14_upset_combinations.png)

### Primary outcomes

First-listed outcome of 1292 trials (trials register 2.54 outcomes on average; 50% register more than one). Share of trials whose first outcome is of each type: pain recovery 33%, pain interference 29%, feasibility acceptability 13%, mechanistic 5%, mood 8%, physical performance 4%, associated symptoms 2%, healthcare use cost 2%. Top instruments: Visual Analog Scale (117), Numeric Rating Scale (113), Brief Pain Inventory (101), Fibromyalgia Impact Questionnaire (57), Oswestry Disability Index (46).

![Primary outcomes by category and subcategory](figures/fig07_outcome_overview.png)

### Intervention category x outcome category

Most frequent clinical outcome type per category (share of its trials; feasibility and mechanistic set aside): Physical rehabilitation pain recovery (35%); Mind-body & integrative practice pain recovery (34%); Education & self-management pain recovery (33%); Psychological & cognitive therapy pain interference (35%); Other behavioral treatment pain recovery (31%); Digital health delivery pain interference (35%); Neuroplastic recovery therapy pain recovery (35%); Multidisciplinary / interdisciplinary program pain interference (60%); Occupational ergonomics & return-to-work pain interference (42%); Experimental / mechanistic research paradigm pain recovery (28%). Figures in section 1.

### Over time

Share of outcomes, up to 2009 to 2020-2026: pain recovery 40% to 34%; pain interference 36% to 27%; feasibility acceptability 4% to 16%; mechanistic 6% to 6%.

![Outcome categories over time](figures/fig08_outcomes_over_time.png)

![Intervention categories over time](figures/fig09_interventions_over_time.png)

### Condition x outcome category

Recovery / interference share of each condition's trials: Chronic pain 27% / 27%; Back pain 39% / 34%; Fibromyalgia 28% / 34%; Migraine 45% / 21%; Headache (other types) 55% / 17%.

![Condition x outcome category](figures/fig10_condition_x_outcome.png)

