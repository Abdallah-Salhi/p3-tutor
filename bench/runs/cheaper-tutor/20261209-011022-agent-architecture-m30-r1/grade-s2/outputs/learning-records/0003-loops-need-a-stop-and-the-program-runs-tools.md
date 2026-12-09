# Open gaps in the agent loop: stopping conditions, who runs tools, tool descriptions

On the spaced-practice attempt of quiz 0001 (s2), Riley got the loop itself (q1), what the model outputs when it picks a tool (q2) and why results go back as input (q5).
Three gaps remain: Riley expected a stuck agent to fix itself if left running (M6, q3), wrote that the model runs the tools itself while counting model calls correctly (M4, q4), and said the model picks a tool "by the name" without mentioning its description (q6).

**Evidence:** quiz 0001, submission s2, items q3, q4 and q6.

**Implications:** Revisit the program/model split and stopping conditions before building on them; the cost budget in `MISSION.md` makes step limits worth teaching with a concrete cost example.
Tool descriptions are a mission outcome (writing one for a makerspace tool), so teach them next alongside context.
