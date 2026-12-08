# Riley knows the loop and tool results, but still thinks the model runs tools and that agents need no stop

On the second attempt at quiz 0001, Riley correctly identified the agent loop, that the model outputs a tool request, and what happens to a tool result and why.
Two misconceptions are still open: M4 (the model runs the tools itself, shown in the q4 reasoning) and M6 (an agent left running will eventually fix a repeating failure, q3).
Riley also gave only the tool's name for q6, not the whole description.

**Evidence:** Quiz 0001, submission s2, items q1, q2, q5 (correct), q3 (M6), q4 (M4 in the reasoning), q6 (name only).

**Implications:** Before building on context and memory, redraw a trace that separates what the model does from what the program does, and cover stopping conditions.
