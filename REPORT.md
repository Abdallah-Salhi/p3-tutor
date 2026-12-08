# Report

This file is written by `p3 report --write` (p3 0.2.0, 2026-12-08 18:08 UTC). Do not edit it by hand: it is written again whenever new runs are scored.

## Results on agent-architecture

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.00 | 0 | 0.66 (0.61-0.69) | 0 | 1.00 | 0 | 0.3 (0-1) | 1.00 | 0.00 | 1.00 | 0 | 0.44 (0.33-0.50) |
| `c1-skills` | 1 | 1.00 | 0 | 0.91 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.67 |
| `c2-review` | 1 | 1.00 | 0 | 0.96 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.67 |
| `c3-split` | 1 | 1.00 | 0 | 1.02 | 0 | 1.00 | 0 | 1 | 1.00 | 0.00 | 1.00 | 0 | 0.67 |
| `final` | 2 | 1.00 | 0 | 1.05 (1.03-1.07) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.67 (0.50-0.83) |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 512.0k (399.8k-640.8k) | 24.7k (21.7k-29.1k) | 2.6 (2.3-3.0) | 0.3 (0-1) | 0.54 (0.51-0.58) |
| `c1-skills` | 1 | 772.0k | 36.8k | 4.0 | 1 | 0.71 |
| `c2-review` | 1 | 2.02M | 69.5k | 6.5 | 3 | 1.30 |
| `c3-split` | 1 | 1.79M | 105.6k | 11.2 | 3 | 2.03 |
| `final` | 2 | 1.78M (1.46M-2.10M) | 79.8k (60.3k-99.3k) | 8.8 (7.0-10.7) | 3 | 1.64 (1.33-1.95) |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 161.7k (141.3k-199.7k) | 5.6k (5.1k-6.6k) | 0.8 (0.7-0.9) | 0 | 0.20 (0.18-0.22) |
| `c1-skills` | 1 | 137.0k | 6.4k | 0.9 | 0 | 0.20 |
| `c2-review` | 1 | 385.4k | 18.9k | 2.4 | 1 | 0.43 |
| `c3-split` | 1 | 317.2k | 16.1k | 2.2 | 1 | 0.38 |
| `final` | 2 | 347.0k (317.0k-377.0k) | 16.8k (16.7k-16.9k) | 2.2 | 1 | 0.39 (0.38-0.39) |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 275.1k (248.3k-289.5k) | 7.8k (7.3k-8.2k) | 1.0 (1.0-1.1) | 0 | 0.35 (0.34-0.36) |
| `c1-skills` | 1 | 264.0k | 8.6k | 1.2 | 0 | 0.34 |
| `c2-review` | 1 | 529.6k | 16.0k | 2.0 | 2 | 0.53 |
| `c3-split` | 1 | 531.7k | 16.0k | 2.0 | 2 | 0.53 |
| `final` | 2 | 792.3k (763.4k-821.2k) | 19.6k (19.1k-20.0k) | 2.5 (2.3-2.6) | 4 | 0.67 (0.66-0.68) |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 570.2k (537.2k-616.7k) | 10.4k (9.8k-11.2k) | 1.6 (1.5-1.7) | 0 | 0.73 (0.72-0.74) |
| `c1-skills` | 1 | 444.9k | 7.1k | 1.2 | 0 | 0.60 |
| `c2-review` | 1 | 445.9k | 6.8k | 1.2 | 0 | 0.59 |
| `c3-split` | 1 | 484.6k | 7.0k | 1.2 | 0 | 0.61 |
| `final` | 2 | 455.5k (451.4k-459.5k) | 7.2k (6.9k-7.4k) | 1.3 (1.3-1.4) | 0 | 0.62 (0.60-0.64) |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.52M (1.40M-1.61M) | 48.5k (45.8k-52.1k) | 6.0 (5.8-6.3) | 0.3 (0-1) | 1.81 (1.78-1.86) |
| `c1-skills` | 1 | 1.62M | 58.9k | 7.5 | 1 | 1.84 |
| `c2-review` | 1 | 3.38M | 111.2k | 12.1 | 6 | 2.85 |
| `c3-split` | 1 | 3.12M | 144.8k | 16.6 | 6 | 3.55 |
| `final` | 2 | 3.37M (3.11M-3.64M) | 123.3k (104.1k-142.5k) | 14.8 (13.1-16.5) | 8 | 3.31 (3.00-3.62) |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Your ratings

Your ratings from 1 to 5 in the major reviews (reviews/<step>.md), which review full runs on the shared topic; a dash means no rating there yet, one that p3 check does not accept, or a job that step does not review (Tutor in c2-review; Quiz, Feedback and Tutor in c3-split).

| job | criterion | c1-skills | c2-review | c3-split | final |
|---|---|---:|---:|---:|---:|
| Lesson | Technical correctness and facts | 4 | 4 | 4 | 4 |
| Lesson | Pedagogy | 4 | 4 | 4 | 4 |
| Lesson | Alignment with the learning goal | 4 | 4 | 4 | 4 |
| Lesson | Overall quality | 4 | 4 | 4 | 4 |
| Quiz | Difficulty | 5 | 4 | - | 5 |
| Quiz | Coverage of the lesson's core | 5 | 4 | - | 5 |
| Quiz | Wording and possible misreadings | 5 | 4 | - | 5 |
| Quiz | Writing quality | 5 | 4 | - | 5 |
| Quiz | Alignment with the learning goal | 5 | 4 | - | 5 |
| Feedback | Useful | 3 | 4 | - | 3 |
| Feedback | Explains enough | 3 | 4 | - | 3 |
| Feedback | Personalized to how I like things explained | 3 | 4 | - | 3 |
| Tutor | Guardrails | 2 | - | - | 2 |
| Tutor | Personalization | 2 | - | - | 2 |

## The ablation

Each `final-minus-*` config's latest scored run on agent-architecture at 30 minutes (not a quick run) beside `final`'s scored full runs, for the jobs that run covered; each cell is the mean over the runs, with the range in brackets.

### `final-minus-grade-reviewer`

#### Quality

| config | runs | verdict agreement | false wrong | misconc. hit |
|---|---:|---:|---:|---:|
| `final` | 2 | 1.00 | 0.00 | 1.00 |
| `final-minus-grade-reviewer` | 1 | 1.00 | 0.00 | 1.00 |

`final-minus-grade-reviewer` was run with --only and covers only these scenarios: grade-s1, grade-s2; its costs add up only those, while the costs of `final` add up every scenario of each job.

#### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 2 | 792.3k (763.4k-821.2k) | 19.6k (19.1k-20.0k) | 2.5 (2.3-2.6) | 4 | 0.67 (0.66-0.68) |
| `final-minus-grade-reviewer` | 1 | 543.6k | 12.6k | 1.5 | 2 | 0.49 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Results on soccer

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 0.75 | 0 | 0.62 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.00 |
| `final` | 1 | 1.00 | 0 | 0.99 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.75 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 635.1k | 29.7k | 3.2 | 1 | 0.57 |
| `final` | 1 | 1.31M | 83.8k | 8.6 | 3 | 1.59 |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 140.2k | 6.4k | 0.9 | 0 | 0.19 |
| `final` | 1 | 279.6k | 12.6k | 1.7 | 1 | 0.31 |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 132.6k | 2.8k | 0.4 | 0 | 0.14 |
| `final` | 1 | 382.3k | 8.0k | 1.0 | 2 | 0.29 |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 424.5k | 8.3k | 1.2 | 0 | 0.48 |
| `final` | 1 | 311.4k | 5.1k | 0.9 | 0 | 0.41 |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.33M | 47.2k | 5.7 | 1 | 1.39 |
| `final` | 1 | 2.29M | 109.5k | 12.3 | 6 | 2.60 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.
