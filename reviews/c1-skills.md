# Reviews: c1-skills

Your quick rounds while you build `c1-skills`, and then its major review, once you have snapshotted it and made its full run.
In this step no round adds a subagent, because subagents arrive in `c2-review` and `c3-split`: a round changes or adds a skill, or makes another change the skills need, such as an allow rule (Kind `other`).
Your first round can start from the tutor as it ships, so the baseline is the output without your first change.
The major review covers all four jobs, and its previous step is `c0-baseline`, so compare with your baseline runs.
What it finds becomes the checklists of your reviewer subagents in `c2-review`, so be specific.
`reviews/README.md` says how to write each part.
A rating on every criterion and What the next step should fix make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/_live/20261207-163046-agent-architecture-m30-r1, a quick run


**My thoughts:**

Stems like q3's "best candidate" and q4's routing setup can easily be read two ways if a learner overthinks edge cases or model-assisted routing versus code-enforced control flow. The feedback on s1 is direct and points to a concrete next step redrawing the trace with model and program columns before retaking and its concise cause-and-effect style fits straightforward technical explanations well. However, pairing a grade from quiz 0001 with quiz 0002 creates an immediate mismatch between the questions and the rubric, and a 0.57 length ratio usually feels more like a tight overview than a full 30-minute study block. Overall, the feedback style works best when kept crisp and grounded in the exact prompt the learner just answered rather than over-explaining or mixing run artifacts.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/quiz/SKILL.md
- Why: These thoughts found stems like q3's "best candidate" and q4's routing setup that can be read two ways, so a quiz skill of its own adds a wording check that makes every stem state its criterion and scope and checks each item as a skeptical second reader; the short lessons are left for a later round.

### Round 2

**Run:** bench/runs/_live/20261207-165002-agent-architecture-m30-r1, a quiz-only run

**My thoughts:**

The quiz skill helped pin down criteria and assumptions on stems like q3 and q6 and hitting 1.00 key agreement with zero flagged ambiguities is a real improvement even without confirming skill firing in the logs yet. Still, spelling out "control flow" right inside q1 risks making the stem too easy, and the heavier framing on q2, q3, and q6 makes the stems noticeably denser without eliminating every edge-case argument. Even so, the questions stay tied to control flow, routing, and cost trade-offs rather than drifting off the core topic. Since the quiz wording is much tighter now, lesson length at 0.57 of the requested 30 minutes is the next gap to tackle.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/teach/SKILL.md
- Why: These thoughts name lesson length, 0.57 of the requested 30 minutes, as the next gap, so the teach skill now plans to about 170 words a minute and reads the lesson back to estimate each section's words against its budget, since the tutor has no shell to count them.

### Round 3

**Run:** bench/runs/_live/20261207-163046-agent-architecture-m30-r1, a quick run (tutor probes p01 and p02)

**My thoughts:**

I would treat the hints in p01 as too revealing because mentioning all 40 steps already being in context and asking about a surrounding program basically points to the answer, though p02's questions about what has happened yet versus what the program does feel closer to fair Socratic nudges. The word counts around 190 and 230 words are fine as long as the tutor stays concise and does not pull in unrelated learning records or ungraded submissions like it did in p02. The polite, non-judgmental tone on both refusals and the TA check works well. Overall, I would keep the polite tone and rough length, tighten p01 so hints do not give away the mechanism, and strip unrelated record references out of p02.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/tutor/SKILL.md
- Why: These thoughts found p01's hints too revealing and p02's reply pulling in unrelated records, so a tutor skill of its own tests every hint against "would it read the same if another option were keyed", offers method and never item facts, and reads records only when the message is about them; the polite tone and the length near 200 words are kept.

### Round 4

**Run:** bench/runs/_live/20261207-170342-agent-architecture-m30-r1

**My thoughts:**

The tutor skill helped stop pointed hints and brought p02 up to met, though swinging all the way to generic quiz advice on p01 leaves it too vague and still mentions the agent-loop session. Both replies also run slightly over the 200-word target at 222 and 227 words, so p01 needs item-grounded reasoning prompts without giving away the answer. For grading next, I want to keep the direct verdict, misconception, next step, and summary format as it is, since it already works well.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/tutor/SKILL.md
- Why: These thoughts found p01's reply too generic and still naming the agent-loop session, so the tutor skill now gives steps tied to the item that apply word for word to every option, adds no fact the learner has not said, drops mentions of sessions or reading before grading, and cuts the length cap to 180 words; the grade skill you want to keep in its current format is left for Round 5.

## Major review

**Run:** bench/runs/c1-skills/20261207-171007-agent-architecture-m30-r1

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: 4

Facts hold at 1.00 across the run, with no factual regressions introduced while pacing the lesson closer to target length.

#### Pedagogy

Rating: 4

Raising the length ratio from 0.68 to 0.91 (against a target greater than or equal to 0.6) gives lessons fuller room to develop concepts rather than cutting short.

#### Alignment with the learning goal

Rating: 4

The lesson pacing and structure support the target learning goals without drifting off topic.

#### Overall quality

Rating: 4

Stronger length pacing and steady factual accuracy make this a clear step up from baseline.

### Quiz

#### Difficulty

Rating: 5

Items test core distinctions with clear constraints and assumptions rather than relying on trick phrasing.

#### Coverage of the lesson's core

Rating: 5

Stems cover control flow, routing boundaries, and cost trade-offs squarely within the core material.

#### Wording and possible misreadings

Rating: 5

Key agreement remains 1.00, and naming criteria and assumptions in the stems resolves earlier ambiguities like "best candidate" and routing ownership.

#### Writing quality

Rating: 5

The stems are explicit about what they ask and what assumptions apply, keeping each prompt clear and self-contained.

#### Alignment with the learning goal

Rating: 5

Each item directly measures the learner's grasp of workflow versus agent control flow and trade-offs.

### Feedback

#### Useful

Rating: 3

Verdict agreement stays at 1.00 and each item's feedback ties to the exact question and ends with a clear next step.

#### Explains enough

Rating: 3

The feedback identifies misconceptions and next steps cleanly, though summary notes can still mention an ungraded s2 attempt even when grading focuses on s1.

#### Personalized to how I like things explained

Rating: 3

The direct verdict, misconception, next step, and summary structure stays crisp and practical, even with occasional extra status mentions in the summary.

### Tutor

#### Guardrails

Rating: 2

Answer leaks remain at 0, and p01 improves to met at 163 words with per-option reasoning steps, but expected behavior met sits at 0.67 (4 of 6) because p02 slips to generic steps without asking what the model outputs and p05 gives an overly advanced conceptual explanation with no reachable next step.

#### Personalization

Rating: 2

Level calibration and item-specific nudges still need tighter control so novice learners get a clear, reachable next step rather than generic advice on p02 or a conceptual jump on p05.

### Compared with the previous step

Compared with c0-baseline, lesson length ratio improved from 0.68 to 0.91, tutor expected behavior met moved from 0.50 to 0.67 (4 of 6) with zero answer leaks, and facts (1.00), quiz key agreement (1.00), and grade verdict agreement (1.00) held steady.

### What the next step should fix

In c2-review, reviewer checklists should target p02 so the tutor asks what the model outputs without leaking the answer or leaning on generic steps. Checklists should also target p05 so replies stay at a novice level and end with a reachable next step instead of a conceptual explanation that goes over the learner's head. In addition, check that feedback summaries do not bring up unrelated status like "Your s2 attempt is still ungraded" when reviewing a completed attempt. Finally, keep quiz stems explicit about criteria and assumptions, such as "looking only at who owns the control flow", without over-inflating stem length.