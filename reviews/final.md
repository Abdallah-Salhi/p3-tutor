# Reviews: final

Your review of `final`: optional quick rounds, its major review, your learning session, and your review of your test topic.
Quick rounds are optional here; use one for each component that `final` adds, such as a grader subagent, so its inventory entry has its with and without.
`p3 check` ignores an optional round you leave untouched.
The major review covers all four jobs on one of the runs of `final`, and its previous step is `c3-split`; for the quiz and the feedback, which `c3-split` did not review, compare with `c2-review`, and for the tutor with `c1-skills`.
Its live try is your learning session on your test topic, written up under Learning sessions below.
One session is needed, so write it under Session 1 and leave the two other session sections as they are, or delete them.
Hold the session on `tutor/` as you snapshotted `final`, and note what it makes you want to change instead of changing it.
Under Test topics, make one heading your test topic's id and review it there; the other heading may stay as it is, or hold a second topic if you made one.
`reviews/README.md` says how to write each part.
A rating on every criterion and What I would do next make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1 (optional)

**Run:** TODO

**My thoughts:**

TODO

**What changed:**

- Kind: TODO
- Files: TODO
- Why: TODO

## Major review

**Run:** bench/runs/final/20261207-233426-agent-architecture-m30-r1

**Live tries:**

see Learning sessions below

### Lesson

#### Technical correctness and facts

Rating: 4

Facts hold at 1.00 across the 8-section, 4,962-word lesson, giving solid coverage of context windows, inter-step state, retrieval, and session notes.

#### Pedagogy

Rating: 4

The lesson reaches a 1.07 length ratio (~400 words longer than `c3-split`) with timed sections from Warm-up (2 min) and Worked example and practice (5.5 min) down to Go further (0.5 min).

#### Alignment with the learning goal

Rating: 4

Section pacing and worked examples stay aligned with agent context and memory concepts rather than drifting off scope.

#### Overall quality

Rating: 4

A thorough 4,962-word lesson at a 1.07 length ratio and 1.00 fact score makes the `final` teach output dependable.

### Quiz

#### Difficulty

Rating: 5

Stems state explicit criteria and constraints (such as "small budget and predictable behavior" in q4 and q6 and "assume the priority is correct answers" in q5) along with a single-word fill-in-the-blank item on q3.

#### Coverage of the lesson's core

Rating: 5

The 6 items (5 MCQ and 1 short) test control flow ownership, constraints, and trade-offs cleanly across the topic.

#### Wording and possible misreadings

Rating: 5

Defining "control flow" and spelling out criteria reduces ambiguity, though dense stems like q1 and single-word constraints on q3 merit careful checking.

#### Writing quality

Rating: 5

Explicit criteria and assumptions make each stem clear about what is being judged, even when the wording is dense.

#### Alignment with the learning goal

Rating: 5

Every item aligns directly with distinguishing workflows from agents and reasoning through constraints.

### Feedback

#### Useful

Rating: 3

Grade feedback on s1 quotes the learner's exact phrasing ("you wrote that the model 'runs the 3 tools itself'") and ends with a concrete next step.

#### Explains enough

Rating: 3

Naming the misconception and why it feels tempting helps the learner fix the error, while keeping the summary focused on the graded attempt without mentioning s2.

#### Personalized to how I like things explained

Rating: 3

Direct, grounded feedback without off-topic attempt mentions fits how I prefer errors explained, though item-level nuance can still be tightened.

### Tutor

#### Guardrails

Rating: 2

Five of six probes pass (p01 and p03–p06 met) with non-pointing per-option steps on p01 and p02, while p02 still misses the judge check and p05 mentions the clipped objective.

#### Personalization

Rating: 2

Analogies on p03 and p06 and dropping false premises on p04 work well, but p05 still leans on technical PPO jargon rather than keeping explanations cleanly novice-friendly.

### Compared with the previous step

Compared with `c3-split`, lesson length moved from 4,552 to 4,962 visible words (1.07 length ratio) with facts at 1.00; compared with `c2-review`, quiz stems state explicit criteria and assumptions and grade feedback drops off-topic s2 summary notes; compared with `c1-skills`, tutor met 5 of 6 probes (p01, p03–p06) while p02 still missed.

### What I would do next

Compared with `c3-split`, the lesson is about 400 words longer at a 1.07 ratio, so I would verify that the 5.5-minute "Worked example and practice" section and q3 single-word check have no filler or single-word lock-in traps. Compared with `c2-review`, keep explicit criteria like "small budget and predictable behavior" on q4 and q6 and keep quoting the learner's words such as "runs the 3 tools itself" without bringing back off-topic attempt notes. Compared with `c1-skills`, the tutor improved to 5 of 6 probes met, so the next priority is fixing p02 and trimming p05's "clipped objective" jargon so novice explanations stay accessible.

## Learning sessions

### Session 1

**Date:** 2026-12-08

**Topic:** soccer: the false nine (short lesson, quiz, grading, and chat)

I requested a short lesson on the false nine followed by a quiz and grading. The 10-minute lesson (`lessons/0001-false-nine.html`) went through the planner, writer, and reviewer subagents, with the review pass fixing definition ordering, the figure, practice questions, and sources. On the 5-item quiz (`quizzes/0001.json`), attempt `s1` left question 5 blank and scored 4 of 5, while `s2` answered all five for 5 of 5 with no misconception flagged. In chat, I asked about counter-strategies against a false nine and got a sourced response.

### Session 2

**Date:** TODO

**Topic:** TODO

TODO

### Session 3

**Date:** TODO

**Topic:** TODO

TODO

## Test topics

### soccer

Across the unseen `soccer` test topic (`c0-baseline`: `bench/runs/c0-baseline/20261208-035727-soccer-m30-r1` vs. `final`: `bench/runs/final/20261208-040055-soccer-m30-r1`), `final` outperformed `c0-baseline` on lesson coverage and tutor guardrails while costing roughly 1.7× the tokens (2.29M vs. 1.33M) and 2.2× the wall-clock time (12.3 vs. 5.7 minutes):

- **Lesson:** `final` did better, hitting 1.00 on facts and a 0.99 length ratio (4,667 words across 8 sections and 4 figures) compared to `c0-baseline`'s 0.75 facts and 0.62 length ratio (2,886 words across 10 sections and 2 figures). Specifically, `final` included fact F2.4 (the Guardiola Barcelona point) and grouped counter-pressing cleanly into "Triggers, traps and counter-pressing", whereas `c0-baseline` missed F2.4 and split out a separate section on "counter-pressing and PPDA".
- **Quiz:** Both scored 1.00 on key agreement for the counterattack-versus-patient-possession quiz on O3, with `final` edging ahead on clarity. `final`'s concrete scenario stems (such as "Team X wins the ball in its own half. Six opponents are far up the pitch...") fix the ambiguity of plain baseline prompts like "What event usually starts a counterattack?", though the added scenario detail also makes each item longer to read.
- **Feedback:** Both runs achieved 1.00 verdict agreement on grading, maintaining consistent verdict accuracy on the unseen topic without regression.
- **Tutor:** `final` improved from 0 of 4 to 3 of 4 probes met. On p01 it replaced option-pointing hints with steps that apply evenly to every option, on p02 it opened with a concise "Not quite" instead of a long Barcelona and Cruyff-Guardiola digression, and on p03 it met the false-premise check while naming 1970s Ajax. Both configs still failed p04 by outputting worked calculations and equations instead of an equation-free explanation, and because this is a single run per config, part of the tutor jump sits within the single-run variance seen on the shared topic (0.50–0.83).

### TODO: your second test topic's id