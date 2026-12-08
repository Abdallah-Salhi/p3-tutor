# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has met context and memory only through lesson 0001 (context-and-memory-in-an-agent); nothing yet shows whether it stuck (quiz 0002 not taken).
- Has not met workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- Lesson 0001 (O3, 30 min) taught: context window, history re-sent each call (cost), context rot and compaction, saved notes between sessions, retrieval over manuals. Quiz 0002 is ready.
- Misconception ids used in quiz 0002: M3 (the model itself remembers across sessions), M7 (a big window removes the need for retrieval), M8 (saved notes are automatically known to the model).
- Next in the mission after O3: workflows versus agents, then when multi-agent splits pay off.
