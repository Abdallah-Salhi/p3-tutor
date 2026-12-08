# The loop is understood; two beliefs still need work: who runs the tools, and why a loop needs a stop

On the second attempt at quiz 0001, Riley (four days after the first) correctly identified the loop as what makes an agent, that the model outputs a request naming a tool, and that the result goes back as the next input.
Two misconceptions are still open: M4 (the model runs the tools itself; Riley's q4 reasoning says it "runs" each tool, though the count of 4 was right) and M6 (a looping agent will eventually succeed without a stopping condition; q3).

**Evidence:** quiz 0001, submission s2, items q2, q4, q5 and q3. In s1, Riley gave 1 call for q4 with the same "runs the tools itself" reasoning, so M4 has softened (right count) but not gone.
Tool selection (q6) improved from s1 on remembered descriptions, but s2 gave only the name, so the idea that the model chooses from full descriptions is not secure.

**Implications:** Before building on context and memory, revisit the model-writes versus program-does split with one traced example, then a retake of q3 and q4. In the context lesson, use the loop to show that the tool results the program passes back are what fills the context.
