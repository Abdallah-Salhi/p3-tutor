# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Had heard "token" and "context window" without being able to say what they limit; lesson 0001 teaches this (not yet checked).
- Has not met workflows versus agents or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- Lesson `lessons/0001-context-and-memory-in-an-agent.html` (objective O3, 30 minutes) is written, with quiz 0002 and its key. Not yet taken.
- Misconception ids used in key 0002 (new, besides M3 "memory is automatic"): M7 a bigger window removes the need for retrieval or carries over between sessions; M8 the model knows the user's own documents or the student from training; M9 the model itself keeps earlier steps, so only new text is re-read.
- Next after O3: workflows versus agents, then multi-agent. Revisit O3 later as spaced practice.
