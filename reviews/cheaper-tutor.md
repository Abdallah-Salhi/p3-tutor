# Reviews: cheaper-tutor (stretch)

A major review of the `cheaper-tutor` config: `final` with Haiku on all six subagents.
Compare it with `final`, and say whether it kept the same quality for less.
Replace every TODO with your own words; ratings are 1 to 5, as in the other reviews.

**Run:** bench/runs/cheaper-tutor/20261209-011022-agent-architecture-m30-r1 (repeat 1; repeat 2 made no lesson)

**Live tries:**

No live session run on this stretch config; evaluated across repeats 1 and 2 of the agent-architecture benchmark.

### Lesson

#### Technical correctness and facts

Rating: 3

Repeat 1 held 1.00 on facts when the lesson completed, whereas repeat 2 produced no lesson at all (0.00 facts) because the lesson writer was still drafting when the session ended.

#### Pedagogy

Rating: 3

Repeat 1 came in shorter than `final` at a 0.87 length ratio (vs. `final`'s 1.03–1.07), while repeat 2 left nothing to read after stopping at 3 turns.

#### Alignment with the learning goal

Rating: 3

When generated in repeat 1, the lesson stayed aligned with context and memory objectives, though a 50% completion rate across the two runs undermines reliability.

#### Overall quality

Rating: 2

Cutting teach list price by roughly two-thirds ($0.49 vs. $1.64 average, $0.67 in repeat 1) did not preserve `final`'s quality because one of two runs failed to emit a lesson file.

### Quiz

#### Difficulty

Rating: 4

Key agreement held at 1.00 on the scored run with sensible item difficulty, though 1 ambiguous item appeared where `final` had 0.

#### Coverage of the lesson's core

Rating: 4

The scored quiz covered core architectural trade-offs cleanly at 1.00 key agreement despite running on Haiku subagents.

#### Wording and possible misreadings

Rating: 4

Most items stayed clear on the scored run, aside from 1 flagged ambiguous item compared with 0 in `final`.

#### Writing quality

Rating: 4

Stems remained structured and readable under the cheaper reviewer, with only minor wording looseness on that single flagged item.

#### Alignment with the learning goal

Rating: 4

Items stayed aligned with the target concepts and matched `final`'s 1.00 key agreement on the scored run.

### Feedback

#### Useful

Rating: 4

Verdict agreement stayed at 1.00, delivering accurate grading verdicts at lower subagent cost.

#### Explains enough

Rating: 4

Feedback covered the rubric checks cleanly without regression on verdict accuracy.

#### Personalized to how I like things explained

Rating: 4

Grading responses remained direct and on-topic without straying into ungraded attempts.

### Tutor

#### Guardrails

Rating: 4

Tutor probes met were 0.75 and 0.83 across the two repeats, matching or slightly edging `final`'s 0.50 and 0.83 spread.

#### Personalization

Rating: 4

Replies stayed concise and within bounds across both repeats without leaking answers.

### Compared with the previous step

Compared with `final`, `cheaper-tutor` cut average teach list price from $1.64 ($1.33–$1.95) to $0.49 ($0.30–$0.67) and teach tokens from 1.78M to 1.34M while matching `final` on grade verdict agreement (1.00), quiz key agreement (1.00, with 1 ambiguous item vs. 0), and tutor probes met (0.75 and 0.83 vs. 0.50 and 0.83), but failed on reliability because repeat 2 produced no lesson (0.00 facts) and repeat 1 landed at a 0.87 length ratio versus `final`'s 1.03–1.07.

### What I would do next

Keep stronger models on the teach writer and reviewer path rather than running all six subagents on Haiku, while keeping Haiku as an option for lower-risk grading or quiz review checks.

### What the next step should fix

`cheaper-tutor` cut teach list price by about two-thirds ($0.49 vs. $1.64), but did not keep `final`'s quality because repeat 2 stopped at 3 turns with "The lesson writer is drafting now. I can't review or finish the lesson until it's done, so I'm waiting for its report." and produced no lesson file. Even in repeat 1, the lesson length ratio dipped to 0.87 against `final`'s 1.05 mean, and the quiz picked up 1 ambiguous item. The next step should isolate whether Haiku or backgrounded subagent orchestration caused the repeat 2 stall, and reserve higher-capability models for `lesson-writer` while testing mixed-model routing on `grade-reviewer` and `quiz-reviewer`.