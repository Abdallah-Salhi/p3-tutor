# Lesson plan: O3, context and memory in an agent (30 minutes)

- Lesson file: `lessons/0001-context-and-memory-in-an-agent.html` (the `lessons/` folder is empty, so the number is 0001).
- Meta tags: `p3-minutes` = 30, `p3-objective` = O3.
- Quiz to follow: `quizzes/0002.json`, on O3. Its items must be new; none of the lesson's practice repeats quiz 0001.
- Primary source: "Effective context engineering for AI agents", Anthropic Engineering: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Budget: 5,100 visible words in total, 170 per minute.
- Vocabulary: define each term where it first appears (token, context window, context rot, retrieval, memory file). Use "input" and "output" for what a call receives and writes.
- Prices in the cost examples are invented for arithmetic (see Section 2). The lesson says so, and points the learner to the live pricing page for real figures.

## The win

By the end of this lesson you can say what the model sees on each step of an agent run, what the assistant keeps between sessions and who keeps it, and what each retrieval step and notes file costs and saves.

## Tie to the mission

The makerspace assistant answers from long machine manuals, checks the booking calendar and must remember each student's training status between visits, all within a small model budget. Each of those three jobs is a question of what goes into the model's input, and what that input costs on every call.

## Sections

| # | Section | Idea it teaches | Minutes | Words | Core? |
|---|---|---|---|---|---|
| 0 | Opening | The win, the mission tie, and what tokens and context mean in one line | 2 | 300 | no |
| 1 | Warm-up | Recall of the loop's stop conditions, then what the model is given on the next call | 3 | 350 | yes |
| 2 | The context window and tokens | The context window is the model's working memory for one call, measured in tokens | 4 | 700 | yes |
| 3 | What is kept between steps, and what it costs | Each call resends the whole history, so input grows and every token is billed | 5 | 850 | yes |
| 4 | Memory between sessions | Nothing carries over unless a program stores it and loads it back | 4 | 750 | yes |
| 5 | Retrieval from a long manual | Look up only the passages a question needs, instead of loading the manual | 4 | 700 | yes |
| 6 | Worked example and practice: deciding what the assistant keeps | For each fact, choose where it lives and what it costs | 4 | 850 | yes |
| 7 | Summary | Five key ideas, and a prompt to explain them | 2 | 300 | no |
| 8 | Go further and closing | Primary source, other sources, the makerspace community, the quiz reminder | 2 | 300 | no |
| | Total | | 30 | 5,100 | |

Budgets check: 300 + 350 + 700 + 850 + 750 + 700 + 850 + 300 + 300 = 5,100. Minutes: 2 + 3 + 4 + 5 + 4 + 4 + 4 + 2 + 2 = 30.
Core average: (350 + 700 + 850 + 750 + 700 + 850) / 6 = 700. Section 6 (the worked example and practice section) is 850, above the average.
Every core section (1 to 6) has at least one new-case practice item, and its words sit inside its budget.

## Misconception ids

The learner's files name no misconception ids yet, and `keys/` is off limits to me, so the ids below are my picks: M3 to M6. The lesson writer should check them against `keys/0001.json` before writing, and renumber if quiz 0001 already uses M3 to M6 for other things. Do not reuse the electricity examples' M1 and M2 from FORMATS.md.

- M3: the model remembers earlier steps of the run on its own, so the input does not need to repeat them.
- M4: more context, or the whole manual, always gives better answers.
- M5: the assistant learns each student from their chats automatically, so memory between sessions needs no design.
- M6: only the final answer costs tokens; tool requests and results are free.

---

## Section 0: Opening (300 words, 2 min, not core)

- Title, time (30 minutes), the win sentence above.
- Mission tie (two or three sentences, from above).
- One paragraph on the plan: three questions this lesson answers, with tokens and the context window defined in two lines each (the learner has heard the words but cannot say what they limit).

## Section 1: Warm-up (350 words, 3 min, core)

Purpose: spacing from learning records 0002 and 0001.

- Recall W1, answer revealed on demand (about 70 words): "Name two ways an agent loop can stop."
  Reveal: The model writes a final answer with no tool request, or a limit, such as a step limit, ends the loop.
- One bridge line (about 30 words): the model is called again after every tool result, so the question for this lesson is what that next call is given.
- Practice W2 (new case, about 200 words including feedback). Feedback is shown at once.

  Stem: "Your assistant gets 'Is the bandsaw free Friday?' The model asks for check_calendar, the program runs it and sends back the result. The model is then called again to write its answer. What does that second call contain?"

  - a) "Only the calendar result, since the model keeps its own earlier request in memory." [M3]
    Feedback: "Close, but the model keeps nothing between calls on its own. Each call is built only from the input sent to it, so the earlier request has to be sent again."
  - b) "Only the student's question, since the program logs tool results and does not send them on." [none]
    Feedback: "The program does not hide the result from the model. It is sent back as part of the next input, which is how the model sees it."
  - c) "The student's question, the model's tool request and the calendar result, all together." (correct)
    Feedback: "Right. Each call sends the whole conversation so far, and the model answers from that input alone. The answer is the one that needs no memory on the model's side."
  - d) "Whatever the model remembers from the last session with this student." [M5]
    Feedback: "The model does not carry last session's chats unless something stores them and sends them back. Section 4 shows how that works."

  Correct option: c. Option lengths are kept within a few words of each other.

## Section 2: The context window and tokens (700 words, 4 min, core)

- Explanation (about 200 words).
  - Token: the unit a model reads and writes; a token can be a whole word, part of a word, or a character or byte, and the count depends on the model and the text. Cite the glossary: https://platform.claude.com/docs/en/about-claude/glossary
  - Context window: the model's working memory for one call. It is separate from the training data. Everything in the request counts: system prompt, messages, tool results, tool definitions, and the output, including thinking if it is on. Cite the context-windows doc: https://platform.claude.com/docs/en/build-with-claude/context-windows
  - Say that the window limit depends on the model: the docs list 200k and 1M windows, so check the model the team picks.
- Worked example (about 150 words). The assistant's first call for "Is the laser cutter free Tuesday?": system prompt about 400 tokens, six tool definitions about 350, the question about 20. Output: a tool request. Mark the counts as illustrative. The total fits easily in a 1M window, but the window is not the cost limit.
- Misconception (about 100 words): M4, "A bigger window means the model uses everything and answers better." Why tempting: a 1M window sounds like a library. Why wrong: as the token count grows, recall and accuracy degrade ("context rot"), so more context is not automatically better. An input that is too long for the window is rejected with an error.
- Practice P1 (new case, about 180 words including feedback).

  Stem: "A student asks about the bandsaw, and the assistant needs three calls to answer. For the third call, which of these is NOT part of the context window?"

  - a) "The system prompt and the tool definitions." [none]
    Feedback: "Wrong: both are sent with every call, so they fill the window on the third call too."
  - b) "The tool results from the first and second calls." [none]
    Feedback: "Wrong: a tool result is sent back to the model as input, so it counts toward the third call's window."
  - c) "The model's own text from the first and second calls." [none]
    Feedback: "Wrong: the model's earlier output is part of the conversation sent back in, so it counts."
  - d) "The whole booking database, which the program holds." (correct)
    Feedback: "Right. The program keeps the database. Only what a tool returns reaches the model, and only that counts toward the window."

  Correct option: d.

## Section 3: What is kept between steps, and what it costs (850 words, 5 min, core)

- Explanation (about 170 words). Each model call is separate. The program sends the whole history again each time, so the input grows at every step. You pay for every input token on every call, and for every output token the model writes. Cost of one call = input tokens × input price + output tokens × output price. Cost of a run = sum over its calls.
- Worked example (about 300 words). Run for "Is the bandsaw free Friday, and am I trained?" Show as a table:

  | Call | Input tokens | What the input holds | Output tokens |
  |---|---|---|---|
  | 1 | 1,000 | system prompt, tool definitions, question | 50 (request for check_calendar) |
  | 2 | 1,250 | the above, the 50-token request, a 200-token calendar result | 50 (request for check_training_record) |
  | 3 | 1,450 | the above, the 50-token request, a 150-token training result | 80 (final answer) |

  Totals: 3,700 input tokens and 180 output tokens. Invented prices, for arithmetic only: $1 per million input tokens, $5 per million output tokens. Cost per run: 3,700 × $1 / 1,000,000 = $0.0037, plus 180 × $5 / 1,000,000 = $0.0009, so $0.0046. Per 1,000 requests: $4.60. Note that the team must use the live pricing for the model it picks.
- Misconception (about 120 words). M3 and M6 together: "The model remembers its earlier steps, so the input does not grow," and "only the final answer costs anything." Why tempting: a run looks like one conversation, and the tool requests look like nothing. Why wrong: call 3 is billed for the request and result from calls 1 and 2, and tool requests are output tokens.
- Practice P2 (new case, about 250 words including feedback).

  Stem: "Is the sander free Monday? Call 1 has 900 input tokens and writes a 40-token tool request. Call 2 has the 40-token request and a 120-token tool result added to its input, and writes the final answer. How many input tokens does the whole run use?"

  - a) "1,060 tokens." [none]
    Feedback: "That is the second call alone. The first call also cost input tokens, and both calls are billed."
  - b) "1,960 tokens." (correct)
    Feedback: "Right. The first call used 900 and the second used 1,060, because it carries the 40-token request and the 120-token result. Both count."
  - c) "900 tokens." [M6]
    Feedback: "That is the first call alone. Every call the model makes is billed for its input, including the second one."
  - d) "1,020 tokens." [none]
    Feedback: "You added the 120-token result to the first call's input but left out the 40-token request. The second call carries the request as well."

  Correct option: b.

## Section 4: Memory between sessions (750 words, 4 min, core)

- Explanation (about 170 words). Nothing carries over between sessions by itself. Memory between sessions is something a program stores and loads back into the input at the start of the next session. Three places: a record (for example, a row for each student's training status), memory files that the model reads and writes through a tool, and a notes file. Cite the memory tool doc, which says the model only requests memory operations and "Memory lives entirely in your application": https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
- Worked example (about 250 words). Dana's training record is one line: student Dana, laser cutter induction passed on 2026-11-02, about 20 tokens. In session two, the program loads that line into the input, and the assistant answers "Yes, you are cleared." The model did not remember Dana. The program did. Point out the cost: sending the line costs about 20 tokens each call, whereas a whole past chat would cost thousands. So store facts, not transcripts.
- Misconception (about 100 words): M5, "The assistant learns each student automatically from their chats." Why tempting: a chat feels like the assistant knows you. Why wrong: a chat does not change the model. Only what the program stores and loads again carries over.
- Practice P3 (new case, about 200 words including feedback).

  Stem: "A student, Omar, passed the bandsaw induction at the front desk yesterday. Where should that fact go so that the assistant knows it tomorrow?"

  - a) "In his training record, which the program loads at the start of each session." (correct)
    Feedback: "Right. A stored record that the program loads at the start of each session is how the fact reaches the model next time."
  - b) "In the chat transcript, which the assistant will read automatically next time." [M5]
    Feedback: "Nothing is read automatically. A transcript comes back only if the program stores it and sends it in, and it costs many tokens each time."
  - c) "In the model's own memory of this chat, so the next session picks it up." [M5]
    Feedback: "The model keeps nothing between sessions by itself. The fact must be stored outside the model."
  - d) "Nowhere; the model can work out his status from his booking history." [none]
    Feedback: "Bookings show when someone booked, not whether they passed an induction. The assistant can only know what was recorded."

  Correct option: a.

## Section 5: Retrieval from a long manual (700 words, 4 min, core)

- Explanation (about 170 words). Retrieval puts only the relevant passages into the window, looked up when the question needs them. The manual is split into passages with headings and stored. A search tool takes the question and returns the best few passages. Those are the only manual text in the window. The Anthropic article calls this just-in-time retrieval, and says the trade-off is that lookup at run time needs good search and guidance. Cite https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Worked example (about 250 words). The laser cutter manual is 120 pages, about 60,000 tokens (illustrative). Student asks: "What focus height for 3 mm acrylic?" search_manuals returns three passages totaling 700 tokens. The input for that call is about 1,500 (setup) + 700 = 2,200 tokens. Loading the whole manual would make it 1,500 + 60,000 = 61,500 tokens, about 28 times as much. At the invented $1 per million, that is $0.0022 against $0.0615 per call.
- Misconception (about 120 words): M4, "Load the whole manual so nothing is missed." Why tempting: it feels safe, and the answer is in there somewhere. Why wrong: every call pays for every page, and the article's point is that recall degrades as the window fills.
- Practice P4 (new case, about 200 words including feedback).

  Stem: "The bandsaw manual has 300 pages. A student asks how to set blade tension for resawing. The search tool returns a lathe passage. Which change would most help the assistant find the right page?"

  - a) "Put the whole 300-page manual into every call, so the right page is always there." [M4]
    Feedback: "This costs far more on every call, and more tokens can make recall worse. Retrieval exists so you do not do this."
  - b) "Return every passage that mentions 'blade', so nothing is missed." [M4]
    Feedback: "Too many passages dilute the answer and fill the window. Return the few best matches, not every match."
  - c) "Split the manual by heading, and return the top few passages with their headings." (correct)
    Feedback: "Right. Headings let the search match the question to the right section, and a few passages keep the window small. The model can see which section each came from."
  - d) "Skip the search and let the model answer from what it learned in training." [none]
    Feedback: "The model's training does not include your bandsaw's manual, and its answer may be wrong or out of date. The manual is the source."

  Correct option: c.

## Section 6: Worked example and practice: deciding what the assistant keeps (850 words, 4 min, core)

- Intro (about 130 words). For each fact the assistant needs, choose where it lives: in this call's input, in a record between sessions, in a manual to retrieve, or in an outside system that a tool changes.
- Worked example (about 300 words). "Can I use the lathe Tuesday 2 to 4 pm, and am I trained?" Table:

  | Fact | Where it lives | When it reaches the input |
  |---|---|---|
  | The assistant's rules | System prompt | Every call |
  | Tool descriptions | Tool definitions | Every call, and they cost tokens |
  | Free slots on Tuesday | Booking calendar | Only when check_calendar is called |
  | Training status | Student record | Loaded at session start |
  | Lathe safety passage | Manual, via search | Only if the question needs it; not in this run |
  | The new booking | Booking calendar, written by a tool | Saved outside the chat |

  Then one sentence: the chat history stays small because each fact lives where it is needed.
- Misconception (about 80 words): M4 again, in one line: "Put everything the assistant might need into the prompt."
- Practice P5a (new case, about 170 words including feedback).

  Stem: "A student asks the assistant to book the sander for Friday, and then asks how to clean its dust bin. Which design keeps context small and cost low?"

  - a) "Keep every earlier chat with every student in each call, so nothing is missed." [M4]
    Feedback: "Every call would pay for all those chats, and most have nothing to do with this student. Keep only what this request needs."
  - b) "Load the training record, retrieve only the dust bin passage, and let a tool write the booking into the calendar." (correct)
    Feedback: "Right. Each fact lives where it is needed: the record, the passage, and the calendar. The booking is saved by the calendar, not by the chat."
  - c) "Send the whole 200-page sander manual with the booking request, so the answer is grounded." [M4]
    Feedback: "The manual is most of the cost here, and only one passage answers the question. Retrieve that passage."
  - d) "Leave out the training record and assume the student is trained, since most are." [none]
    Feedback: "An assumption about training is the wrong fact to guess. The record is short and cheap to load, and it decides whether the booking should go ahead."

  Correct option: b.

- Practice P5b (new case, about 170 words including feedback).

  Stem: "A run of the same kind has three calls, with 1,300, 1,450 and 1,600 input tokens, and 60 output tokens per call. Input costs $1 per million tokens and output $5 per million. What does 1,000 such runs cost?"

  - a) "$4.35." [none]
    Feedback: "That is the input cost alone. The output tokens are billed too, at their own price."
  - b) "$5.25." (correct)
    Feedback: "Right. Input is 4,350 tokens, which is $0.00435 per run. Output is 180 tokens at $5 per million, which is $0.0009 per run. Together $0.00525 per run, so $5.25 per 1,000 runs."
  - c) "$0.00525." [none]
    Feedback: "That is the cost of one run. Multiply by 1,000 for 1,000 runs."
  - d) "$21.75." [none]
    Feedback: "You priced the input tokens at the output rate of $5 per million. Input is $1 per million here, so check each price against its own tokens."

  Correct option: b.

## Section 7: Summary (300 words, 2 min, not core)

- Five lines:
  1. The context window is the model's working memory for one call, measured in tokens; everything in the call counts.
  2. Each call resends the history, so input grows at each step and cost grows with it.
  3. Nothing carries over between sessions unless a program stores it and loads it back.
  4. Retrieval loads only the passages a question needs; notes and records keep facts that outlast the window.
  5. Decide, fact by fact, where each one lives.
- Prompt (about 60 words): "In your own words, explain to a teammate why the assistant loads Omar's training record rather than remembering Omar. Say what the record costs on each call."

## Section 8: Go further and closing (300 words, 2 min, not core)

- Primary source, to read next: "Effective context engineering for AI agents," https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Other sources cited: the context windows doc (https://platform.claude.com/docs/en/build-with-claude/context-windows), the memory tool doc (https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool), the glossary (https://platform.claude.com/docs/en/about-claude/glossary).
- Community to test it: the makerspace staff at the front desk, for whether the assistant's training and booking answers match what they do.
- Closing: ask follow-up questions in the chat about anything unclear, and a short quiz on this lesson (`quizzes/0002.json`) is ready when they are.

---

## Notes for the lesson writer

- Every external link comes from this session's search results or fetched pages, exactly as seen. The URLs above are those.
- No quiz 0001 item is repeated. Quiz 0001 covers the loop, what the model outputs, the step limit, counting model calls, what the program does with a result, and how the model knows which tool to call. None of the practice items above asks those.
- Cheat sheet: write `cheatsheets/context-and-memory.html` with the token and window definitions, the cost formula, and the table of where each fact lives. Link it from the lesson.
- The lesson should give no quiz answer. The practice correct options are a, b, c, d as marked above.
- Keep option lengths within a few words in every multiple-choice item.
