# Reviews: c3-split

Your quick rounds while you split up the teach job, and then the major review of `c3-split`.
Add one subagent of the teach pipeline per round, so the run before it shows the lesson without it and the run after it shows the lesson with it.
The major review covers the lesson only, and its previous step is `c2-review`.
`reviews/README.md` says how to write each part.
A rating on every criterion and What the next step should fix make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/c2-review/20261207-230057-agent-architecture-m30-r1, the c2-review full run

**My thoughts:**

Fixing section order and word budgets up front in the planner gives the lesson structure before drafting, especially since "Worked example and practice" is only 505 words compared to 848 for "notes as memory". Requiring each exercise to apply the idea to a new case is a decent start, though requiring at least one concrete practice item per major section is clearer than leaving practice distribution loose. Adding another subagent session raises token cost above the 2.02M tokens already used in c2-review, so I only accept the planner if it cuts downstream rework and enforces per-section practice. Change wanted: require the planner to assign at least one new-case practice problem to each core section with explicit word budgets rather than only stating a general rule.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-planner.md
- Why: These thoughts want practice assigned per core section, so the lesson planner now gives every core section at least one written-out new-case practice problem with its own word budget, and budgets the worked-example section at no less than the average core section.

### Round 2

**Run:** bench/runs/c2-review/20261207-230057-agent-architecture-m30-r1, the c2-review full run

**My thoughts:**

Having the writer follow the planned budgets and keep the direct, cause-and-effect explanation style from PREFERENCES.md matters more for clarity than expanding 175-word "Summary" and 172-word "Go further" sections. The real risk with tighter budgets is either drifting short of the target or filling space with fluff to hit a word count. Change wanted: require the writer to follow the planned section budgets and explanation style while forbidding filler or padding just to meet word targets.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-writer.md
- Why: These thoughts want the planned budgets and the explanation style kept without padding, so the lesson writer now follows PREFERENCES.md's direct cause-and-effect style and, when a section is short, adds only the planned example, practice or misconception, never filler.

## Major review

**Run:** bench/runs/c3-split/20261207-231335-agent-architecture-m30-r1

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: 4

Facts hold at 1.00 with zero misconceptions and zero dead links, though two reviewer items remained unfixed, including arithmetic that mixed per-call and total figures.

#### Pedagogy

Rating: 4

The lesson hits a 1.02 length ratio across 4,552 visible words and expands "Worked design: what goes where" from 505 to 811 words with active practice blocks such as "Your turn: sort the items".

#### Alignment with the learning goal

Rating: 4

The 8-section structure stays focused on context and memory mechanics across steps, sessions, and retrieval, despite one unaddressed running example repeating quiz 0001's q4.

#### Overall quality

Rating: 4

Splitting planner and writer brings teach tokens down from 2.02M to 1.79M and lands right on target length, even as wall-clock time rises from 6.5 to 11.2 minutes and list price moves from $2.85 to $3.55.

### Compared with the previous step

Compared with c2-review, teach length ratio moved from 0.96 to 1.02, teach tokens dropped from 2.02M to 1.79M, total tokens moved from 3.38M to 3.12M ($3.55 list price), and facts remained at 1.00 with 0 misconceptions and 0 dead links while teach wall-clock time increased from 6.5 to 11.2 minutes.

### What the next step should fix

The c2 problems are largely gone: practice is no longer undersized at 505 words (now 811 words with active blocks like "Your turn: sort the items"), and the lesson hits target length at a 1.02 ratio with lower teach tokens. Still, two reviewer items were left unfixed, including per-call versus total arithmetic and a running example repeating quiz 0001's q4, and teach wall-clock time rose to 11.2 minutes. For the final step, close out remaining reviewer items such as mixed per-call and total arithmetic and repeated quiz examples while keeping the planned structure and target length intact.