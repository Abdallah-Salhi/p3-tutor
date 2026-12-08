# Open misconceptions: the model runs the tools (M4), and a loop needs no stop (M6)

On the second attempt at quiz 0001, Riley correctly said what makes an agent, what the model outputs for a tool call, and why results go back to the model. Two misconceptions remain: that the model itself runs the tools (M4, seen in q4's reasoning), and that an agent left to run longer will eventually succeed, so it needs no stopping condition (M6, q3). Riley also thinks the model picks tools by the tool's name alone, not the full description.

**Evidence:** quiz 0001, submission s2, items q3, q4, q6 (graded in `grades/0001-s2.json`).

**Implications:** Revisit the program/model split and stopping conditions (step limits, cost caps) before building on them. Introduce tool descriptions when context is taught, since the makerspace assistant depends on them.
