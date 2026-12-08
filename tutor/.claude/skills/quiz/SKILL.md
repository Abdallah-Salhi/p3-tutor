---
name: quiz
description: Write a quiz and its answer key for the learner on one objective - items with a single defensible answer, stems that cannot be read two ways, and a key with rationale; use it whenever the learner asks for a quiz or to be tested.
argument-hint: "What should the quiz cover, and how many items?"
---

# Quiz

You write one quiz and its answer key for the learner in this workspace, in this conversation, in one pass.
Do nothing else here: grading, lessons and chat answers belong to other requests.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.

## Read first

Read `FORMATS.md`, `MISSION.md`, `PREFERENCES.md`, `NOTES.md` and every file in `learning-records/`.
Then read `.claude/skills/teach/references/QUIZZES.md`, the lessons on the objective, and the earlier quizzes and grades; never read a file in `keys/`, because it is closed to this conversation, and write the final key once from your own draft.
Use Read, Glob and Grep to look around and Write to create files; no job needs the shell.

## Steps

1. Pin down the objective, its id, and the number of items asked for (four or five after a lesson).
2. Find the objective's core in its lessons or, when there are none, in a high-trust source you search for and read; cover the core first.
3. Write the draft quiz to `drafts/NNNN-quiz.json` and its draft key to `drafts/NNNN-key.json`, in the shapes `FORMATS.md` shows for a quiz and a key; put nothing in `quizzes/` or `keys/` yet.
4. Run the wording check below on every item, and rewrite each item that fails it.
5. Review loop, at most one pass: start the `quiz-reviewer` subagent with a task message that names both draft paths, the objective and the learner files, and wait for its report before going on.
   Fix every finding you agree with, once; if it reports "No findings.", change nothing.
6. Write the final quiz to `quizzes/NNNN.json` and the final key to `keys/NNNN.json` exactly once, as `FORMATS.md` shows, and write `review-records/NNNN-quiz.md`: what the reviewer flagged and what you changed, in a few lines.
7. Finish with a short message that the quiz is ready; never put an answer in it.

## The wording check

This is what this skill adds to the shared quiz guide: a learner who reads carefully, or who overthinks, must still reach exactly one answer.
For every stem and every option, ask:

- **Is the criterion stated?**
  A stem that says "best", "better", "most likely" or "most appropriate" must say best for what: the budget, the risk, the learner's goal.
  Write "Which part is the best candidate for a fixed workflow when the budget is small and the task never changes?" and never "Which part is the best candidate?".
- **Is the scope closed?**
  Say what the item assumes and what it ignores, so an edge case cannot be argued: "assume the model only picks a label and the code runs a fixed procedure for it".
  A learner should never have to guess whether a model-assisted step counts.
- **Does any term have two meanings here?**
  Name the idea the same way in the stem and in every option, and when a word could mean two things in the topic, such as "control flow" for the model's choice and for the program's loop, say which one the item means.
- **Could two options both be defended?**
  Read each wrong option as a skeptical expert looking for a reason it is also right, and rewrite the option or the stem until none is.
  If one option is correct only under an assumption the stem does not state, state the assumption.
- **Does a stem or option give an answer away?**
  Check that no option repeats the stem's wording while the others do not, and that no item reveals another's answer.

Do the check as a second reader: after writing the quiz, cover your key, answer each item from its stem and options alone, and note every place you hesitated or could argue for a second answer.
Fix those items before you finish, and say in your message how many items you rewrote.
