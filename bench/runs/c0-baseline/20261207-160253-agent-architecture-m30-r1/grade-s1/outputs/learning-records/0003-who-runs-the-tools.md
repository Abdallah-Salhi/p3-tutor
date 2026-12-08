# Open misconception: the model runs the tools itself (M4), and remembers on its own (M3)

Quiz 0001, first attempt, shows Riley knows the loop's shape, that tools are described to the model by name and description, and that a step limit stops a stuck loop. Riley still believes the model itself runs the tools (M4), so they count one model call for a three-tool request instead of four. Riley also believes the model remembers earlier sessions by itself (M3).

**Evidence:** quiz 0001, submission s1: q2 (chose "the model opens the booking system"), q4 ("it runs the 3 tools itself", answered 1), q6 (said it remembers earlier tool choices across sessions). q1, q3 correct.

**Implications:** Before building on the loop, make the split explicit: the model writes text (a tool request or an answer), the program runs the tool and calls the model again. Every step is one call, which links to cost. The context and memory lesson should start by showing that each call begins with only what the program sends. Check later whether s2 (taken four days afterwards) shows this fixed.
