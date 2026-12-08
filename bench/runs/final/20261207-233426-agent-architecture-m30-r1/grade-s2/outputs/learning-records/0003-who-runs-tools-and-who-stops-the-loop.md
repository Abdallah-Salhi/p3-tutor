# Riley knows the loop, but still gives the model control the program holds

On the spaced retake of quiz 0001 (from memory), Riley identified the agent loop, knew the model only outputs a request, and knew the result is fed back as the next input. Two beliefs are still open: the model runs the tools itself (M4), and an agent needs no stopping condition (M6). Riley also thinks the model picks a tool by its name alone, not its full description.

**Evidence:** quiz 0001, submission s2: q1, q2 and q5 correct; q3 wrong (M6); q4 right count with the reason "the model ... runs check_calendar" (M4); q6 "By the name" (partial).

**Implications:** Before context and memory, re-teach who does what in the loop: the model asks, the program acts and stops. Show tool descriptions as part of what the model is given as input, which leads into context.
