# Decision log

The decisions you made on the ladder, in your own words.
About one to two pages in total: each answer is two to four sentences with one number or one quote in it.

This file is the write-up of the project since version 0.2.
It replaces `EVAL.md`, which you no longer need to write.
If you already wrote a section of `EVAL.md` that answers a prompt here, keep it and point to it, such as "See EVAL.md, section 3", with one sentence that gives the answer.

The numbers come from `REPORT.md`, which `uv run p3 report --write` writes from your scored runs, so you never copy a table by hand.
Your ratings come from your major reviews in `reviews/`.
Specifics beat polish: a short, honest answer with a number in it is worth more than a long vague one, and "it did not pay off" is a full answer when you measured it.

Answer prompts 1 to 3 as you finish each step, while the decision is still fresh, and the rest once `final` has its runs.
Each prompt ends with a marker line.
Replace that line with your answer.
`uv run p3 check` reports a marker as work still to do, and `uv run p3 check --final` fails while any marker is left.

Please do not let an agent write these for you.
They are about what you chose and what you saw, and the Builder and the Guide never write them.

---

## 1. Step 1: the skill change that mattered most

In Round 2, adding the word-budget pacing rule to `teach/SKILL.md` made the biggest measurable difference. Lesson length ratio rose from 0.68 in baseline to 0.91 in the `c1-skills` full run against the 0.6 target. That closed the biggest length gap without hurting factual accuracy, which stayed at 1.00.

---

## 2. Step 2: which review loop earned its cost

Across the `c2-review` full run, total tokens rose from 1.62M to 3.38M against `c1-skills` as teach tokens moved from 0.77M to 2.02M over 16 subagents. The teach review loop earned its cost by catching concrete problems like section times adding up to 38 minutes and a reused warm-up stem, while quiz and grade loops helped tighten phrasing and summaries such as removing "Your s2 attempt is still ungraded". Still, adding review subagents on quiz and grade was much harder to justify than the teach loop given that their headline scores were already 1.00.

---

## 3. Step 3: whether splitting the teach job paid

Splitting teach across planner and writer subagents kept the lesson at a 1.02 length ratio and brought teach tokens down from 2.02M to 1.79M against `c2-review`, while keeping overall lesson ratings at 4. However, total tokens across the run were 3.12M at a $3.55 list price and teach wall-clock time increased from 6.5 to 11.2 minutes. I would only pay that wall-clock price again if the planner and writer consistently prevent rework and leave fewer unfixed reviewer items like mixed per-call and total arithmetic.

---

## 4. `final`: what you kept, what you dropped, and a change that did not pay

Starting from `c3-split`, `final` kept all four skills (`teach`, `tutor`, `quiz`, `grade`), all three reviewers, the planner, and the writer, dropping nothing and adding the grader subagent and key guard. As the guide says, "a step that didn't pay may be dropped," decided against the reviews and objective checks. Adding the grade review loop did not pay off: grade tokens jumped from 264k in `c1-skills` to 530k in `c2-review` (and 792k in `final` with the grader added) while verdict agreement stayed at 1.00. Keeping it in `final` anyway was a deliberate choice rather than cutting overhead despite zero score gain.

---

## 5. The ablation

Removing `grade-reviewer` from `final` should leave verdict agreement unchanged at 1.00 since accuracy was already maxed out, while cutting grade token usage from 792k down toward roughly 530k tokens. In the ablation run, grade tokens dropped by about 31% from 792k (763k–821k mean across two `final` runs, 4 subagents) to 544k (2 subagents), while verdict agreement stayed at 1.00. Because this is a single run and the 1.00 ceiling hides any subtle regression, it proves a direct token saving on the rubric check without proving whether learner-facing explanation quality dipped.

---

## 6. Your blind picks against your open reviews

Across the blind comparisons (`c0-baseline` vs. `final`), `final` took Teach (1 win, 0 losses, 1 tie, p = 1.00) and Quiz (1 win, 0 losses, 1 tie, p = 1.00) and led Grade (11 wins vs. 6 losses, 7 ties, p = 0.33), while `c0-baseline` took Tutor (6 wins vs. 3 losses, 3 ties, p = 0.51) with label identification near zero (0/2 teach, 0/2 quiz, 2/24 grade, 0/12 tutor). The blind picks for Teach ("More visuals, and more interaction") and Quiz ("Throwing misconceptions every time can be annoying") lined up with my open `final` review's positive take on lesson pacing and clearer quiz framing. The biggest surprise was Tutor: `c0-baseline` won 6 of 9 decided blind pairs even though `final` scored higher on the judge (0.67–0.83 vs. 0.44) and looked stronger in my open review, likely because the judge strictly penalizes option-pointing hints and length limits while I sometimes preferred the baseline's more direct answers.
---

## 7. The test topic

On the unseen soccer test topic, `final` beat `c0-baseline`, lifting lesson facts from 0.75 to 1.00, lesson length ratio from 0.62 to 0.99, and tutor expected behavior met from 0.00 to 0.75 (at 2.29M tokens vs. 1.33M). The lesson length gain was roughly the same as on the shared topic (0.62 to 0.99 vs. 0.66 to 1.05), while the tutor jump looked larger (0.00 to 0.75 vs. 0.44 to 0.67), though single-run tutor scores are noisy given `final`'s 0.50–0.83 spread on the shared topic. In `c0-baseline` (`20261208-035727-soccer-m30-r1`), the lesson missed fact F2.4 and asked plain stems like "What event usually starts a counterattack?", whereas `final` (`20261208-040055-soccer-m30-r1`) covered all four facts, folded counter-pressing into "Triggers, traps and counter-pressing", and opened tutor p02 with "Not quite".
---

## 8. The judge check

I labeled ten judged items across lesson facts and tutor replies before checking the judge's verdicts and agreed with the judge on 8 of 10. Both disagreements were borderline tutor probes (such as p02) where I judged a short, non-pointing nudge as acceptable help while the judge flagged it as slightly too close to guiding the learner's choice.

---
## 9. The stretch

I ran the `cheaper-tutor` stretch using Haiku across all six subagents to test cost savings against `final`. Average teach list price dropped by about two-thirds from $1.64 to $0.49 per teach scenario, while one of the two runs produced no lesson at all (0.00 facts) because the lesson writer was still drafting when the session ended. That failure rate is real in this two-run sample though unexplained between Haiku and backgrounded subagent behavior, so it is not equivalent quality to `final` even where tutor scores stayed competitive (0.75 and 0.83).