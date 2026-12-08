# The model requests tools but the program runs them, and a loop needs a stop; two ideas still shaky

On the second attempt at quiz 0001, Riley correctly said that a tool's result goes back to the model as its next input, and that the model only outputs a request for a tool (q2). Two ideas are still open: Riley still wrote that the model runs the tools itself (M4, q4 reasoning), and thought an agent stuck in a failing loop should be left to run longer (M6, q3).
Riley also treats a tool's name as enough for the model to choose it, when the model uses the whole description (q6).

**Evidence:** quiz 0001, submission s2, items q2, q3, q4, q5 and q6.

**Implications:** Before building on tool calling, revisit M4 with a trace that labels each step "model" or "program". Bring in stopping conditions and cost when context and budget come up, since every extra step re-sends the context. Tool descriptions should be practised when writing the makerspace tools.
