# The model writes tool requests; Riley still believes the model runs them

On quiz 0001 (submission s1), Riley got the loop (q1) and the step-limit safeguard (q3) right, and knows the model is given tool names and descriptions. Riley also believes the model opens the booking system and runs the tools itself (M4), and that it remembers earlier sessions on its own (M3).
Both beliefs are open and must be corrected before context and memory: the model sees only what the program puts in its input, and every step is a separate model call.

**Evidence:** quiz 0001, submission s1: q2 (chose "model opens the booking system"), q4 (answered 1, "runs the 3 tools itself"), q6 ("remembers on its own which tool it picked ... in earlier sessions").

**Implications:** Start the context and memory lesson from the model-writes / program-runs split. Submission s2 (taken from memory four days later) is not yet graded and will show whether this has been corrected.
