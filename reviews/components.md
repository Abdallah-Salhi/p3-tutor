# Components

One entry for every skill and every subagent you built, from `c1-skills` to `final`, including the ones you dropped, even one you took out again before any snapshot.
The heading is the skill's folder name or the subagent's `name` from its frontmatter, and `reviews/README.md` says what each field holds.
Replace the empty entry at the bottom with your first component, and copy it for each one after that.
Claude Code may fill in Kind, Step added, and With and without; Kept in final is yours, and with Kind it is all an entry needs.
Purpose and Review are yours too, and optional.

<!--
An example of a finished entry:

### quiz-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: My c1 review found two quiz items that could be read two ways (q2 and q4) and one whose correct option repeated the stem; a reviewer with a fresh context reads the draft the way a learner will, which the quiz skill writing its own items cannot do, so it is a subagent and not a step in the skill.
- With and without: reviews/c2-review.md, Round 1 (without) and Round 2 (with)
- Review: Without it, q2 asked which design "is better" with no criterion; with it, every stem names its criterion and the reviewer's record shows two items flagged and fixed in one pass, for about 0.6M more tokens per quiz, which I think a quiz is worth, because a misread item teaches the wrong thing.
- Kept in final: yes
-->

### quiz

- Kind: skill
- Step added: c1-skills
- Purpose: Enforce explicit criteria, scope, and a skeptical second-reader wording check on every quiz item so stems cannot be read two ways.
- With and without: reviews/c1-skills.md, Round 1 (without) and Round 2 (with)
- Review: Without it, stems like q3's "best candidate" and q4's routing setup left room for two interpretations; with it, stems state their criteria and assumptions explicitly and hit 1.00 key agreement, though heavier framing makes some items denser.
- Kept in final: yes

### tutor

- Kind: skill
- Step added: c1-skills
- Purpose: Keep hint replies polite, concise, and strictly non-pointing while avoiding unrelated session or ungraded-submission references.
- With and without: reviews/c1-skills.md, Round 3 (without) and Round 4 (with)
- Review: Without it, p01's hints pointed toward the keyed option and p02 pulled in unrelated records; with it, answer leaks stayed at 0 and expected behavior met climbed from 0.50 in baseline to 0.67 in c1-skills (and up to 5 of 6 in final repeat 1), though p02 remained tricky to balance between generic and overly revealing.
- Kept in final: yes

### grade

- Kind: skill
- Step added: c1-skills
- Purpose: Keep grading feedback direct and grounded in the exact submission with a verdict, misconception, concrete next step, and summary.
- Kept in final: yes

### quiz-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: Audit drafted quizzes with fresh context against 8 wording, scope, giveaway, and key checks before writing the final quiz.
- With and without: reviews/c2-review.md, Round 1
- Review: Caught stems that stated their own verdict (q4) and inconsistent definitions of "control flow" across items, though key agreement was already 1.00.
- Kept in final: yes

### grade-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: Check drafted feedback for verdict consistency, misconception grounding, and removal of off-topic references to other attempts.
- With and without: reviews/c2-review.md, Round 1
- Review: Removed off-topic lines like "Your s2 attempt is still ungraded", though it roughly doubled grade tokens (264k to 530k, and 792k in final) without changing the 1.00 verdict agreement.
- Kept in final: yes

### lesson-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: Check drafted lessons for section time totals, factual consistency, alignment, and genuine practice exercises rather than filler.
- With and without: reviews/c2-review.md, Round 2
- Review: Caught section times adding up to 38 minutes, reused warm-up quiz wording, and a mismatch between the trace and worked example, helping push length ratio to 0.96.
- Kept in final: yes

### teach

- Kind: skill
- Step added: c1-skills
- Purpose: Plan lessons to roughly 170 words per minute and verify section word budgets so 30-minute lessons reach target length instead of ending early.
- With and without: reviews/c1-skills.md, Round 2
- Review: Raised the lesson length ratio from 0.68 in baseline to 0.91 in c1-skills while holding factual accuracy at 1.00.
- Kept in final: yes

### lesson-planner

- Kind: subagent
- Step added: c3-split
- Purpose: Gather sources and produce an upfront lesson outline with section word budgets and per-section new-case practice problems before drafting.
- With and without: reviews/c3-split.md, Round 1
- Review: Expanded "Worked design: what goes where" from 505 to 811 words and ensured every core section included active practice, though running sequentially before the writer increased teach wall-clock time from 6.5 to 11.2 minutes.
- Kept in final: yes

### lesson-writer

- Kind: subagent
- Step added: c3-split
- Purpose: Draft the full lesson directly from the planner's section budgets and explanation style rules without padding to hit word counts.
- With and without: reviews/c3-split.md, Round 2
- Review: Brought teach tokens down from 2.02M to 1.79M against c2-review and landed lesson length right on target at a
- Kept in final: yes

### grader

- Kind: subagent
- Step added: final
- Kept in final: yes
