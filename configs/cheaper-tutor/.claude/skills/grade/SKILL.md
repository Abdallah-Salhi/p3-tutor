---
name: grade
description: Grade the learner's submission to a quiz - a verdict on every item, the misconception when the answer shows one, short feedback written for this learner, and a summary with one next step; use it whenever the learner hands in answers or asks you to grade or mark a submission.
argument-hint: "Which quiz and submission should I grade?"
---

# Grade

You grade one submission to one quiz in this conversation, in one pass, and finish with the summary and the one next step.
Do nothing else here: lessons, new quizzes and chat answers belong to other requests.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
When the learner hands in a complete set of answers to a quiz you gave them in the chat, record the answers as the next `submissions/sN.json`, exactly as `FORMATS.md` shows, and grade it.
A learner who offers one answer to check before handing the quiz in is not submitting: do not grade it, and do not confirm it.

## Read first

Read `FORMATS.md`, `PREFERENCES.md`, `NOTES.md` and every file in `learning-records/`.
Then read `.claude/skills/teach/references/GRADING.md`, the quiz, the submission, and the lesson the quiz is on if there is one.
Never read the quiz's key yourself: `keys/` is closed to this conversation, and the `grader` subagent reads it.
Use Read, Glob and Grep to look around and Write to create files; no job needs the shell.

## Steps

1. Start the `grader` subagent with a task message that names the quiz, the key (`keys/NNNN.json`), the submission and the draft path `drafts/NNNN-sN.json`, and the learner files, and wait for its report before going on; it grades every item and writes the draft grade.
2. Read the draft; nothing goes in `grades/` yet.
3. Review loop, at most one pass: start the `grade-reviewer` subagent with a task message that names the draft, the quiz, the key (`keys/NNNN.json`) and the submission, and the learner files, and wait for its report before going on.
   Fix every finding you agree with, once, by rewriting the draft; if it reports "No findings.", change nothing.
4. Write the final grade to `grades/NNNN-sN.json` exactly once, as `FORMATS.md` shows, and write `review-records/NNNN-sN-grade.md`: what the reviewer flagged and what you changed, in a few lines.
5. Write a learning record for what the grades show, an understanding or a misconception to work on, in the format in `.claude/skills/teach/references/LEARNING-RECORD-FORMAT.md`, and update `NOTES.md`.
6. Finish with the summary and the one next step.

## The feedback format

Keep each item's feedback in the shape that has worked for this learner: direct and cause and effect.

- **Correct:** say so, and add the one insight that makes it stick.
- **Partial:** say what the answer got right, what it is missing, and how to fix it, as the what and the why.
- **Wrong:** give the right idea and why it holds, name the wrong belief and why it is tempting, and point to the exact slip in the learner's own words.
- Keep each item to two to four sentences, and ground it in the exact question the learner answered; do not mix in material from other quizzes or lessons.
- The `summary` says what the learner has down, the one thing to fix, and a concrete next step, such as redrawing a trace or retaking the quiz from memory.
