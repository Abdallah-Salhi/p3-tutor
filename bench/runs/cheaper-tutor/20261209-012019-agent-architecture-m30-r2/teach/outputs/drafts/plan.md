# Plan: Context and memory in an agent (O3)

Lesson file: `lessons/0001-context-and-memory-in-an-agent.html` (no lessons exist yet, so this is number 0001).
Meta: `p3-minutes` = 30, `p3-objective` = O3.
Primary source: Anthropic Engineering, "Effective context engineering for AI agents" (https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents). Supporting: the context-windows docs, the memory tool docs and the glossary, all listed in `RESOURCES.md`.

## The win

By the end of this lesson you can decide, for one makerspace-assistant request, what goes into the context window at each step, what is kept only in memory files between visits, and when to fetch a passage from a manual instead of loading the whole manual.

Mission tie: the assistant must answer from long machine manuals and remember each student's training status between visits, on a small model budget, and the team has to choose what to keep in context.

Level note: the learner has heard "token" and "context window" but cannot say what they limit or why they cost money. Define both in section 1 before using them.

## Sections and budgets

Total: 5,100 visible words for 30 minutes (170 per minute). Core average = 4,300 / 5 = 860 words. The worked-example and practice section (section 3) is the largest core section at 1,000.

| # | Section | One idea | Min | Words |
|---|---|---|---|---|
| 0 | Opening and warm-up | The win, the mission tie, two recall questions | 2 | 250 |
| 1 | The context window is the workbench | Each model call sees only what is in its window, and the window is measured in tokens | 4 | 800 |
| 2 | Inside one session, every earlier step stays | The window grows with each step until the program removes something, and every call pays for the whole window | 5 | 850 |
| 3 | Long manuals: retrieve the passage, do not load the book | Retrieval returns only relevant passages into the window; the model sees only what comes back | 6 | 1,000 |
| 4 | Between sessions, only what is written down survives | Memory outside the window is a file the program reloads; it can be stale and is not the record | 5 | 900 |
| 5 | What to keep, and what it costs | Every kept token is paid on every later call, so keep short notes and fetch the rest | 4 | 750 |
| 6 | Summary, and go further | Key ideas, a prompt to explain in own words, the primary source, the community, the closing | 4 | 550 |
| | Total | | 30 | 5,100 |

Section 6 holds the summary (300) and the go-further list with the closing (250). Sections 0 to 6 add to 5,100.

Figures: Figure 1 in section 1 (the window as stacked parts), Figure 2 in section 2 (window size per call as a growing bar chart), Figure 3 in section 4 (two stores: the window and the memory directory). Section 3 uses one comparison table. Each figure has a `<title>`, a `<figcaption>` and labels of 18 units or more.

Order of teaching in each core section, per `PREFERENCES.md` (example first, then the general idea, define terms on first use): worked example, then the idea, then the misconception, then the practice problem with feedback.

Practice correct positions vary across the five problems: b, d, a, c, b.

---

## Section 0: Opening and warm-up (250 words)

Title, time (30 minutes), the win in one sentence, and the mission tie (above, in two sentences).

Warm-up, two recall questions with answers hidden behind a "show answer" control:
1. From the agent loop lesson: where does a tool's result go before the model sees it again? Answer: into the input of the model's next call.
2. From the first lesson: why can a chatbot state an outdated fact with confidence? Answer: it produces likely text from training, whether or not it is true, and it knows nothing past its training data unless the text it is given says so.

---

## Section 1: The context window is the workbench (800 words, 4 min)

**One idea:** every model call sees only what is inside its context window, and the window is measured in tokens.

**Definitions (first use):** a *token* is the smallest unit a model reads and writes; for Claude it is roughly 3.5 English characters, varies by model and language, and exact counts come from token counting (glossary). The *context window* is the amount of text a model can reference when it generates new text, its working memory, separate from the data it was trained on (glossary).

**What fills the window:** the system prompt, the tool definitions, every message, every tool result, and the output, including thinking (context-windows docs).

**Worked example (the laser cutter, first call):** the assistant's first call holds a system prompt of 600 tokens, three tool definitions of 400 tokens, and the student's question of 25 tokens. Total: 1,025 tokens. The model can use exactly those 1,025 tokens on this call and nothing else.

**Figure 1:** a vertical stack of four labeled parts (system prompt 600, tool definitions 400, question 25, free space to the window's limit). Caption: "On this call, the model can use only what sits in the box."

**Misconception:** "A bigger window means the model uses all of it equally well." This is tempting because a larger number sounds like more capability. The docs say more context is not automatically better: as token count grows, accuracy and recall degrade, which they call context rot. Show it with the laser cutter: adding a 60,000-token manual to every call does not make the answer better; it buries the 25-token question.

**Practice 1 (new case, MCQ, about 220 words including feedback).**

Stem: "The assistant's next call for a 3D-printer question holds a system prompt (600 tokens), five tool definitions (1,000 tokens), the student's question (20 tokens) and a manual passage from an earlier step (1,500 tokens). Which statement is right?"

- a. "The model can use the passage because it was trained on the manual, so the passage tokens add nothing." (wrong)
- b. "The model can use the passage and the question in this call, and nothing outside the window, such as last month's chat, unless the program puts it in." (right)
- c. "The window is full at 3,120 tokens, so the model cannot answer until the program removes something." (wrong)
- d. "Only the system prompt counts toward the window, because tool definitions and results are stored elsewhere." (wrong)

Feedback, shown on answer:
- a: Wrong. Training does not hand the model your manual. The passage helps only because the program put it in this call's window.
- b: Right. The window is the model's working memory for this call. Text outside it is not usable on this call, so the passage works only because it is inside the window.
- c: Wrong. 3,120 tokens is a small share of a window that holds up to a million tokens or 200k tokens by model. Fullness depends on the window size, not on a few thousand tokens.
- d: Wrong. Everything in the request counts: the system prompt, the tool definitions, the messages and the tool results.

Practice budget: about 220 words (stem 45, options 60, feedback 115).

---

## Section 2: Inside one session, every earlier step stays (850 words, 5 min)

**One idea:** within one session the window grows with each step, because the program re-sends everything above; nothing leaves unless the program removes it.

**Worked example (laser cutter, four calls):**
- Call 1: 1,025 tokens (system prompt, tools, question).
- Call 2 adds the `check_calendar` request and its result, 120 tokens: total 1,145.
- Call 3 adds the `search_manuals` request and a 950-token passage: total 2,095 (the passage is 900 tokens and the request is 50).
- Call 4 adds the `check_training_record` result, 80 tokens: total 2,175. The model then writes the final answer.
Call 4 holds everything from call 1 as well. Each call's input is the whole window, and the docs say the history counts toward the window and is billed as input tokens like the rest of the conversation history.

**Figure 2:** a bar chart, one bar per call (1,025, 1,145, 2,095, 2,175), with the added parts labeled on each bar. Caption: "The bars only grow until the program removes something."

**Two ways to slow the growth:** clearing old tool results (context editing clears old tool results in agentic workflows), and compaction, which summarizes a long conversation and restarts from the summary (the engineering article describes it as summarizing a conversation nearing the limit and continuing from that summary).

**Misconception:** "A tool's result is used once, and then it is gone." This is tempting because the answer is finished once the model has read the result. It is wrong: the result stays in every later call until the program removes it, so it keeps costing tokens and crowds out other context.

**Practice 2 (new case, MCQ, about 220 words including feedback).**

Stem: "At call 5, the assistant's window holds the student's question, a calendar result from call 2 (120 tokens), a 900-token manual passage from call 3, and its own answers so far. The program then clears the passage and leaves a one-line note: 'passage cleared'. The student now asks, 'What is the bed size?' Which statement is right?"

- a. "The model can quote the bed size, because it read the passage in call 3 and that reading stays in its memory." (wrong)
- b. "The model can call search_manuals again to get the bed size, since the passage is no longer in the window and the one-line note does not contain the figure." (right)
- c. "The model must answer from the calendar result, because it is the most recent tool result in the window." (wrong)
- d. "The model cannot answer until the student starts a new session, because clearing a passage ends the session." (wrong)

Feedback:
- a: Wrong. Nothing in the window is a memory of the passage once it is cleared. The model sees only the note, which says the passage existed, not what it said.
- b: Right. The window is the only place the model reads from during this session, so a cleared passage has to be fetched again with the tool.
- c: Wrong. The calendar result is about bookings, not about bed size. Recency does not make a result relevant.
- d: Wrong. Clearing a tool result does not end the session. The fix is a tool call in the same session.

Practice budget: about 220 words.

---

## Section 3: Long manuals: retrieve the passage, do not load the book (1,000 words, 6 min) [worked-example section]

**One idea:** a manual too large to load, or too costly to re-send on every call, is searched by a tool that returns only relevant passages into the window; the model reads what comes back and nothing else.

**Definition (first use):** *retrieval-augmented generation* (RAG) means information is retrieved at runtime and passed into the context window with the question. The model does not have to do the search itself; a tool can (glossary).

**Full worked example (3D printer manual, faded later):** the manual is 30,000 words. For the arithmetic, assume one token per word, so 30,000 tokens.
- Step 1: the student asks how to level the bed. The model decides to call `search_manuals("3D printer", "bed leveling")`.
- Step 2: the program searches the manual and returns three passages of 300 words each, about 900 tokens.
- Step 3: the passages enter the window as tool results.
- Step 4: the model answers and cites the passage it used.
Compare with loading the whole manual: 30,000 tokens on every call, so about 33 times more window per call, for the same answer. The table:

| | Load the whole manual | Retrieve passages |
|---|---|---|
| Window tokens per call (for the manual) | 30,000 | 900 |
| What the model sees | the whole book, most of it irrelevant | the passages the search returned |
| Main risk | buried answer, cost on every call | the right page is not returned, so the model cannot see it |

**Misconception:** "Retrieval means the model searched the whole manual and read all 30,000 words." This is tempting because the answer sounds like it came from the whole book. It is wrong: the model read only the three passages. If the search misses the page that answers the question, the model cannot see it, so search quality decides the answer.

**Faded step for the learner (in the lesson, steps 1 and 2 are done; the learner does step 3 in Practice 3).**

**Practice 3 (new case, MCQ, about 240 words including feedback).**

Stem: "A 40,000-word laser cutter manual is used for one student's question over five model calls. Option one: send the whole manual on every call. Option two: one search returns 1,000 tokens of passages, kept in the window for all five calls. Assuming one token per word, which statement is right?"

- a. "Option one sends 200,000 manual tokens across the five calls and option two sends 5,000, so option two uses about 40 times less." (right)
- b. "Option one sends 40,000 tokens and option two sends 1,000, so option two uses about 40 times less." (wrong)
- c. "Option one sends 200,000 tokens and option two sends 1,000, because a retrieved passage is sent only once." (wrong)
- d. "Both options send the same tokens, because the model reads the manual in both cases." (wrong)

Feedback:
- a: Right. Option one is 40,000 times 5, which is 200,000. Option two is 1,000 times 5, which is 5,000, because the kept passages are re-sent on each call.
- b: Wrong. The ratio is right, but the count is for one call. The question covers five calls, and both options pay for each call.
- c: Wrong. A retrieved passage stays in the window and is re-sent on every later call until the program removes it. Only the removal stops the cost.
- d: Wrong. The model reads only what is in its window. Option one puts the whole manual there, and option two puts only the passages there.

Practice budget: about 240 words.

---

## Section 4: Between sessions, only what is written down survives (900 words, 5 min)

**One idea:** when a session ends, its window is discarded; anything needed next time must be in storage the program can read back. Memory is a store the program reloads, and it can be out of date.

**Worked example (student training status):** on 3 March a student completes laser-cutter safety training. The assistant writes a memory file, `/memories/student-ana.txt`, containing "laser cutter: safety training done, 2026-03-03." At the next visit, the program makes the model view `/memories` first, reads that file, and answers from it. The memory tool docs describe this exact pattern: the model checks its memory directory before a task, stores what it learns in files, and reads them back in later conversations, while the application runs each file operation against storage it controls.

**Figure 3:** two stores side by side. Left: "Context window: this session only; gone when the session ends." Right: "Memory directory: files the program saves and reloads; survives between visits." Arrow from right to left labelled "loaded at the start of a visit." Caption: "Only the right-hand store survives the visit."

**Why the record still wins:** the memory copy can be stale. A safety refresher in September does not reach a March note unless the program updates it. For training status the authoritative answer is the training record, which the assistant reaches through a tool; the memory file is a pointer to check.

**Misconception:** "The assistant remembers Ana, because it learned about her in the chat, so a note is permanent and correct." This is tempting, since people remember conversations. It is wrong on two counts: the model's knowledge does not change from one chat to the next, so only what is stored and reloaded carries over; and a stored note is only as current as its last update.

**Practice 4 (new case, MCQ, about 240 words including feedback).**

Stem: "A student returns on 8 December 2026. Their memory file says: 'resin printer: trained 2025-12-02, valid 12 months.' The training record is available through a tool. The student asks, 'Can I book the resin printer?' Which design is best?"

- a. "Answer yes from the memory file, since the assistant wrote it and it is the assistant's own record of the training." (wrong)
- b. "Check the training record with the tool before answering, because the file alone shows training that ran out on 2 December 2026, and a renewal may not be in the file." (right)
- c. "Refuse without checking anything, because memory from earlier visits cannot be used for any answer." (wrong)
- d. "Answer yes, because the assistant trained the student in its last session and the model remembers that session." (wrong)

Feedback:
- a: Wrong. The file is a copy written in the past. It says the training was valid for 12 months from 2 December 2025, which ended on 2 December 2026, six days before this visit.
- b: Right. Memory is a pointer, and the training record is the authority. The file alone shows the training ran out, but a renewal may not have been written into the file, so the record decides.
- c: Wrong. Memory is useful as a pointer to check; refusing without a check throws away a useful lookup and gives the student a wrong no.
- d: Wrong. The model does not remember the session on its own. Only what was written to storage carries over, and this file does not say the student was trained in a last session.

Practice budget: about 240 words.

---

## Section 5: What to keep, and what it costs (750 words, 4 min)

**One idea:** every token kept in the window is paid for on every later call and competes with the rest, so keep short, specific notes and fetch the rest on demand.

**Worked example (the team's two designs, 10 calls per visit):**
- Design A: put the whole booking calendar for a year (60,000 tokens) and the full manual index (40,000 tokens) into every call. Per visit: 100,000 tokens per call, times 10 calls, equals 1,000,000 input tokens.
- Design B: keep a 300-token note per student (their machine, training status, last question) in the window, and fetch the calendar with one tool call of 500 tokens when a question needs it. Per visit: 300 times 10 calls, plus 500, equals 3,500 input tokens.
Design B is about 285 times smaller. The docs note that prompts over 100,000 tokens cost more on one model, which is a reason to check the current pricing before choosing (context-windows docs).

Note: the arithmetic uses the example numbers, not real prices.

**Misconception:** "Put everything into memory and context to be safe; the more the assistant has, the better it answers." This is tempting because it sounds thorough. It is wrong: every extra token is paid on every call, and context rot means recall gets worse as the window fills.

**Practice 5 (new case, MCQ, about 230 words including feedback).**

Stem: "The team wants the assistant to hold the full list of 40 machines and their rules, about 20,000 tokens, in every call, in case a student asks. A student visit has six model calls. The sponsor's budget is small. Which design fits best?"

- a. "Load the full list into every call: 120,000 tokens per visit, the most reliable answers, and nothing to fetch." (wrong)
- b. "Keep a 200-token note of the student's machines and fetch one machine's rules with a lookup tool only on the calls that need them: about 1,200 tokens plus the lookups." (right)
- c. "Drop the list and let the model answer the rules from its training, since the rules are common knowledge." (wrong)
- d. "Load the list once per visit and keep it in the window for all six calls: the cost is lower, because it is loaded only once." (wrong)

Feedback:
- a: Wrong. The cost is 20,000 times 6, which is 120,000 tokens per visit, and it buries the student's question in a long list. Reliable does not mean cheap.
- b: Right. The note is small and loaded every call; the rules come in only when a lookup returns them, so the window holds only what the question needs.
- c: Wrong. The makerspace rules are local and are not in the model's training. Common knowledge is not the same as your rules.
- d: Wrong. Loaded once and kept, the list stays in the window and is re-sent on each of the six calls, so the cost is the same 120,000 tokens.

Practice budget: about 230 words.

---

## Section 6: Summary and go further (550 words total, 4 min)

**Summary (about 300 words):** five lines.
1. The window is the workbench: a model call uses only what is inside it, measured in tokens.
2. Within a session the window grows with each step, and every call pays for the whole window until the program removes something.
3. For long manuals, retrieve passages with a tool; the model sees only what comes back.
4. Between sessions, only what is written to storage survives, and a stored note is a pointer that the record must confirm.
5. Keep notes short and fetch the rest on demand; every kept token costs on every call.

Prompt: "Explain to a teammate, in your own words, why a 30,000-word manual goes into the window in pieces, not whole. Write three sentences, then check against section 3."

**Go further (about 250 words):**
- Primary source, to read next: Anthropic Engineering, "Effective context engineering for AI agents" (https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents).
- Other sources: the context-windows docs (https://platform.claude.com/docs/en/build-with-claude/context-windows), the memory tool docs (https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool) and the glossary (https://platform.claude.com/docs/en/about-claude/glossary).
- Community: your senior design team and the makerspace staff. Test the retrieval design on three real manual questions and ask staff whether training status should come from a record or from a note.

**Closing:** you can ask follow-up questions in the chat about anything unclear, and a short quiz on this lesson is ready when you are.

---

## Checks against the rules

- The practice problems (Practices 1 to 5) are new cases. None repeats a quiz 0001 item: quiz 0001 covers what makes a system an agent, what the model outputs for a tool call, the 40-step loop with a step limit, counting model calls, what the program does with a result, and how the model picks a tool. None of the five practices asks any of these.
- The five core sections (1 to 5) each hold a worked example and one practice problem with feedback for every option. Section 3 holds the full worked example and faded practice and is the largest core section (1,000 against an average of 860).
- Word budgets: 250 + 800 + 850 + 1,000 + 900 + 750 + 550 = 5,100.
- Sources: every URL above came from this session's search results or fetched pages.
- Learner preferences applied: example first, define terms on first use, short paragraphs, blunt feedback with the reason and the next step, no flattery.
