# Reviews: c2-review

Your quick rounds while you build the review loops on teach, quiz and grade, and then the major review of `c2-review`.
Add one reviewer subagent per round, so the run before it shows the output without it and the run after it shows the output with it.
The major review covers the lesson, the quiz and the feedback, and its previous step is `c1-skills`.
Say in it whether the problems your `c1-skills` review found are gone.
`reviews/README.md` says how to write each part.
A rating on every criterion and What the next step should fix make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/c1-skills/20261207-171007-agent-architecture-m30-r1, the c1-skills full run

**My thoughts:**

The earlier wording complaints on q3 and q4 look resolved in the c1 quiz, though the new q5 stem gives away its own answer by stating the model chooses no step and no tool. In grading, s1's summary mentions that s2 is still ungraded and s2 q6 pulls in a prior attempt instead of focusing strictly on the answer just submitted. To fix those gaps, the quiz reviewer should flag stems that give away the answer in the prompt, and the grade reviewer should flag any reference to another attempt or ungraded submission.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/quiz-reviewer.md, tutor/.claude/agents/grade-reviewer.md
- Why: These thoughts name a quiz stem that states its own answer and grade text that mentions other attempts; both reviewers were drafted from the c1 findings and now carry those two checks, as rules for any topic. The two edits are one request, so the quiz and grade reviewers count as one round's change.

### Round 2

**Run:** bench/runs/c1-skills/20261207-171007-agent-architecture-m30-r1, the c1-skills full run

**My thoughts:**

At 4,208 visible words and a 0.91 length ratio across ten timed sections, the c1 lesson hits the target length much closer than baseline. Checking raw word count and section minute headers alone does not show whether the practice exercises actually test the concepts or just pad length. The lesson reviewer should check that the practice section contains genuine exercises rather than filler text.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-reviewer.md
- Why: These thoughts say length alone does not show whether practice is real, so the lesson reviewer now flags practice items that only restate the text or fill space.

## Major review

**Run:** bench/runs/c2-review/20261207-230057-agent-architecture-m30-r1

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: 4

Facts hold at 1.00, and the lesson review caught section-time math adding to 38 minutes, reused quiz wording in the warm-up, and a mismatch between the trace and worked example.

#### Pedagogy

Rating: 4

The lesson reaches 4,502 visible words with a 0.96 length ratio across 9 sections, giving fuller coverage while needing tighter checks on practice depth versus filler.

#### Alignment with the learning goal

Rating: 4

The revised sections stay anchored to context and memory mechanics without repeating earlier quiz stems or drifting off topic.

#### Overall quality

Rating: 4

Stronger internal consistency and a 0.96 length ratio make the lesson solid, though it comes at a higher token cost (2.02M teach tokens over 6.5 minutes).

### Quiz

#### Difficulty

Rating: 4

Turning q5 into a budget calculation and tightening item wording keeps the challenge sensible, though long definitions inside q1 and q4 add reading load.

#### Coverage of the lesson's core

Rating: 4

Items stay focused on control flow ownership, routing, and cost trade-offs, while skipping distractors in the key leaves one reviewer item unaddressed.

#### Wording and possible misreadings

Rating: 4

Key agreement stays at 1.00, definitions of control flow are unified, and q4 no longer gives away its own verdict, even as dense stems on q1 and q4 risk over-complication.

#### Writing quality

Rating: 4

The stems are clearer on criteria and assumptions than in c1, though embedding long definitions directly in q1 and q4 makes those stems heavier to parse.

#### Alignment with the learning goal

Rating: 4

Each question maps directly to control flow and architectural trade-offs without duplicating earlier wording issues.

### Feedback

#### Useful

Rating: 4

Verdict agreement remains 1.00, and both s1 and s2 feedback address the specific submission with actionable next steps.

#### Explains enough

Rating: 4

Quoting the learner's own words on s2 q6 and fixing s2's mismatched "redraw a trace" summary makes the explanations clearer and better grounded.

#### Personalized to how I like things explained

Rating: 4

The feedback stays direct and focused on the learner's actual response rather than straying into ungraded attempt notes.

### Compared with the previous step

Compared with c1-skills, lesson length ratio improved from 0.91 to 0.96, facts (1.00), quiz key agreement (1.00), and grade verdict agreement (1.00) stayed steady, and tutor remained at 0.67 with no reviewer added in this step, while total tokens rose from 1.62M to 3.38M across 16 subagents.

### What the next step should fix

The c1 problems are mostly gone: q4 no longer states its own verdict, control flow definitions are aligned across stems, and the off-topic "s2 is still ungraded" summary line is removed. Still, dense stems like q1 and q4 and token cost rising to 3.38M (2.02M on teach) show where further refinement is needed. In c3-split, focus on trimming wordy stem definitions such as those in q1 and q4 while keeping item scope clear, and verify that practice exercises in the lesson require active problem-solving rather than filler. Splitting responsibilities in c3-split should also help keep token usage disciplined without losing the gains made in c2-review.