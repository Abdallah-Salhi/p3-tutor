# Riley thinks the model runs the tools itself (M4), and that it remembers across sessions (M3)

On quiz 0001 (first attempt) Riley defined an agent correctly and knew a step limit stops a runaway loop, but said the model "runs the 3 tools itself" (1 model call) and picked the option where the model reads the booking system on its own. Riley also added that the model remembers earlier sessions on its own.
Next lessons should show the model's output as text only (a tool request), with the program running the tool and calling the model again for each step.

**Evidence:** quiz 0001, submission s1, items q2 and q4 (M4) and q6 (M3); q1 and q3 correct.

**Implications:** M3 matters for the next topic, context and memory: the model keeps nothing between calls unless the program puts it back into the input. The later attempt (s2) may show whether M4 has been corrected.
