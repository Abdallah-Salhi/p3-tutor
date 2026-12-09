# The loop shape is solid; who runs tools and when a loop stops are still open

On the spaced retake of quiz 0001 (s2), Riley identified the agent loop (q1), saw that the model's output is a request naming a tool with arguments (q2), and explained that the program feeds the result back as the next input (q5).
Two things are still open: Riley's q4 reasoning said the model runs the tools itself (M4), though the count of four model calls was right, and Riley chose "let it run longer" for a stuck loop (M6), so a step limit is not yet an instinct.
Tool descriptions are also thin: the answer to q6 gave only the tool's name, not its purpose and parameters.

**Evidence:** quiz 0001, submission s2, items q1, q2, q3, q4, q5, q6.

**Implications:** Revisit that the program runs tools and the model only requests them, and that every loop needs a stopping condition, before building on them. Writing a tool description with a purpose and parameters fits the mission's tool-description goal.
