# Plan: O3, context and memory in an agent (30 min, about 5,100 visible words)

Primary source: Anthropic Engineering, "Effective context engineering for AI agents", https://anthropic.com/engineering/effective-context-engineering-for-ai-agents

Other sources, all read this session and in RESOURCES.md:
- Context windows, https://platform.claude.com/docs/en/build-with-claude/context-windows
- Memory tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
- Introducing Contextual Retrieval, https://www.anthropic.com/engineering/contextual-retrieval?utm_source=tldrai
- Community: LangChain Forum Talking Shop, https://forum.langchain.com/c/talking-shop/12.md ; r/Rag (link the mirror URL seen in search only if reddit.com cannot be verified; otherwise omit)

Meta tags for the lesson: p3-minutes 30, p3-objective O3. Link back to the agent-loop lesson/record 0002 where the lesson folder has one.

## The win

By the end of this lesson you can decide, for the makerspace assistant, what stays in the model's context at each step, what is saved as notes between a student's visits, and how it retrieves the right page from a long machine manual, and you can defend each choice by its token cost.

## Sections

| # | Title | The one idea | Min | Words |
|---|---|---|---|---|
| 0 | Opening and warm-up | The win, why it matters for the budget, recall of the loop | 2.6 | 450 |
| 1 | The context window: all the model sees | The model sees only the window's text, and every token in it is counted and paid for | 4.4 | 750 |
| 2 | Between steps: the window only grows | Each loop step re-sends the whole history, so cost climbs and recall degrades; trim or summarize | 5 | 850 |
| 3 | Between sessions: nothing is kept unless you save it | A new session starts empty; notes outside the window are the memory, and the program owns them | 5 | 850 |
| 4 | Retrieval: finding the right page | Do not load the manual; split it, search it, put the few best chunks in | 5 | 850 |
| 5 | Worked design: what goes where | Sort every item into window, retrieved, saved or dropped; worked then faded | 5.3 | 900 |
| 6 | Summary, explain-back and sources | Five lines, a prompt, primary source and Go further | 2.7 | 450 |
| | Total | | 30 | 5,100 |

Core sections 1 to 5 total 4,200 words, average 840. Section 5, which holds the worked example and the faded practice, is 900 and is the largest, as required. Each core section's word budget includes its practice item(s), shown below as "practice words".

## Writing rules for every section
- Concrete makerspace example first, then the general idea; define each term where it first appears (token, context window, context rot, compaction, memory, retrieval, chunk, embedding).
- Short paragraphs, one idea at a time, friendly and direct, no flattery.
- Cite the source right after each claim it backs.
- MCQ options within one question have equal word counts (and near-equal characters); the correct option sits in a different position in each question (planned: 1=c, 2=a, 3=d, 4=b); no formatting hint.
- Every option gets feedback: why right, or why tempting and wrong. Feedback revealed on demand after the choice.
- Where a number is an approximation, say so. Token ratio used: about 200,000 tokens is about 500 pages, so roughly 400 tokens per page (from the Contextual Retrieval article); the lesson says "roughly" and tells Riley that real counts come from the provider's token counter (the context-windows doc mentions a token counting API).
- Do not state model-specific window sizes as fixed facts; say windows differ by model and cite the docs page, as the list changes.
- Figures (inline SVG, 2 to 3): (a) the window as a bar that fills across loop steps, with segments for system prompt, tools, history, tool results; (b) the chunk, embed, search, top-k pipeline for a manual; (c) a four-bucket sort (window, retrieved, saved, dropped).

## Section 0: Opening and warm-up (450 words)
- Title, 30 min, the win, two sentences tying to the mission: the assistant must answer from long manuals, remember students between visits and stay inside a small model budget.
- Warm-up (about 120 words, answers on demand), recalling record 0002 and not quiz 0001 items: "Write the loop for the request 'Is the bandsaw free Thursday afternoon?' as four or five steps, starting with the question and ending with the stop. Which step is carried out by your program and which by the model?" Reveal answer: question and tools go to the model; model asks for check_calendar; program runs it; result returns to the model; model writes the final answer, which ends the loop.
- Bridge: in that loop, "returns to the model" hides a question this lesson answers: what exactly does the model see at each step, and what happens tomorrow?

## Section 1: The context window, all the model sees (750 words, practice 130)
- Idea: a model call sees only the text in its context window (the working memory for one call); it knows nothing else beyond training. Everything counts: system prompt, tool definitions, every message, tool results, and the reply it writes. Tokens defined here (a piece of text, often part of a word); tokens are what the window is measured in and what the bill counts. Link to record 0001's "knows only training plus the text it is given".
- Worked example: the assistant's one call for "Is the laser cutter free tomorrow at 3 pm?" with a token tally: system prompt about 800, six tool definitions about 1,200, the question about 30. Show that before any manual page is added, 2,000 tokens ride on every call.
- Misconception named: "the model remembers what I told it earlier in the same chat by itself". It does not; the program sends the earlier text again each call. Tempting because chat apps feel like conversation. (Do not frame as a quiz-style "agent vs single call" question.)
- Practice 1 (new case, MCQ, correct = c). Stem: Your team adds four new tools to the assistant, each with a 250-token description, and nothing else changes. What is the effect on a request that needs three model calls? Options:
  a. No effect, because tool descriptions are read once when the assistant starts up. Wrong: tempting as if tools were installed software; the definitions are part of each call's input, so the model sees them each time.
  b. It adds 1,000 tokens once, because only the first call carries the definitions. Wrong: tempting because the first call is where tools are introduced; every call is separate and must include them to be able to use them.
  c. It adds 1,000 tokens to each of the three calls, 3,000 tokens in all. Right: tool definitions count toward the window on every call.
  d. It adds 1,000 tokens to the final call only, when the answer is written. Wrong: tempting from "the answer is where text is written"; the model needs tool definitions at every step where it may choose a tool.
- Source: Context windows doc ("Everything in the request counts toward the context window...tool definitions").

## Section 2: Between steps, the window only grows (850 words, practice 160)
- Idea: in the loop, each step's call includes the previous history plus the new tool result; nothing is dropped unless the program drops it. Long manual page results pile up. Two costs: money (more input tokens each call) and quality (context rot: recall of what is in the window gets worse as it grows; cite the primary source and Context windows doc). Context is a finite resource with diminishing returns. Then the three ways to keep it lean: clear old tool results (lightest touch), compaction (summarize near the limit and continue from the summary), and send less in the first place. Keep the facts that must survive in a note, not in the summary alone.
- Worked example: the laser request in three steps, with a table of tokens per call: call 1 about 2,000; search_manuals returns a 6,000-token page, so call 2 is about 8,000; check_calendar adds 300, check_training_record adds 100, so call 4 is about 8,500. Total input tokens across four calls, roughly 2,000+2,030+8,030+8,430... (use clean numbers in the lesson, say about 27,000 against 8,500 for a single call). The page that was needed for one step is paid for in every later call.
- Misconception named: "a bigger window fixes it; just buy more room". Bigger room is not free: every extra token is paid for each call and recall degrades (context rot). Do not rely on the previous quiz's context-window distractor; this lesson frames it as cost and rot, not as loop-stopping.
- Practice 2 (new case, MCQ, correct = a). Stem: In the run above, the 6,000-token manual page was only needed in step 2. Which change cuts cost and clutter for steps 3 and 4 without losing the answer? Options:
  a. Clear the old page from history once the model has noted the rule it needs. Right: tool-result clearing is the lightest form of trimming; the needed fact survives as the model's own line in the answer or a note.
  b. Raise the token limit for the reply so the model can write more text. Wrong: tempting because "limit" sounds related; the reply limit does nothing about input already in history.
  c. Ask the model in the system prompt to ignore the page from now on. Wrong: tempting; instructions to ignore do not remove the tokens, which are still sent and paid for and can still distract.
  d. Restart the request from the beginning after every single tool call. Wrong: tempting as "fresh start"; it throws away the question and results already gathered and repeats work.
- Practice 2b (optional, 60 words inside the 160): one-line prediction "What fact would you save before clearing the page?" with the answer on demand: the one rule (for example, minimum cutting distance or the training requirement), not the page.

## Section 3: Between sessions, nothing is kept unless you save it (850 words, practice 170)
- Idea: when a session ends, its window is gone; the next session starts empty. The model has no memory of Dana's visit on Tuesday. Memory is therefore a design: the program saves notes outside the window (files, a database) and loads them at the start of the next session. With the memory tool pattern, the model asks to view and write files and the program carries those operations out, in storage the team controls (cite memory tool doc: client-side). The model checks its memory directory before the task, and the doc's protocol assumes interruption. Note-taking in the primary source (structured note-taking).
- Worked example: Dana finishes laser safety training on Tuesday. The note, in a per-student file: `dana: laser cutter training passed 2026-11-03, recorded by staff; prefers short step lists`. On Friday, a fresh session, the program loads Dana's file first (a small cost of about 60 tokens), and the assistant skips the training question. Show the two sizes: notes are tiny compared with replaying Tuesday's whole chat (say 9,000 tokens).
- Design cautions (short): notes go stale (a re-certification rule in October), so keep date and source with the fact and check the system of record when the stakes are real (a booking); keep notes small, because they load into every call; notes about students are personal data, so keep what the assistant needs and let staff delete (memory doc: security, expiration).
- Misconception named: "the model learns from the conversation, so it will remember". Nothing in the model changes at all (record 0001: the model's knowledge is training plus input). Memory is text the program puts back.
- Practice 3 (new case, MCQ, correct = d). Stem: Dana's note says "laser training passed" and was saved in March. In October the makerspace starts requiring yearly retraining. Dana asks to book the laser. What is the best design? Options:
  a. Trust the note, because it is saved and the model has read it. Wrong: tempting as saved means true; the note cannot know the rule changed.
  b. Delete all notes each term, so every student starts fresh and safe. Wrong: tempting as it cures staleness; it also throws away useful, correct preferences and forces everyone to repeat training questions.
  c. Use a larger model, so that it will work out the rule changed. Wrong: tempting; no model can see a rule change that is in neither the window nor the notes.
  d. Store the date with the fact, then check the training record before booking. Right: dated notes show their age, and the system of record settles the booking.
- Four options of equal length (about 14 words each).

## Section 4: Retrieval, finding the right page (850 words, practice 170)
- Idea: the laser manual is 60 pages, roughly 24,000 tokens. Putting it in every call is paid for every call (Section 2); a small knowledge base can fit in the window (the Contextual Retrieval article says under about 200,000 tokens may go straight into the prompt), but the budget decides. Retrieval-augmented generation: split the manual into chunks (a few hundred tokens), turn each chunk into an embedding (a list of numbers that places similar meaning close together), search for the chunks closest to the question, and put only the best three or so into the window. Keyword search (BM25) finds exact words and codes; embeddings find meaning; many systems use both. Chunks can lose context (a chunk saying "set it to 40" does not say which machine), so each chunk keeps its manual title and section heading. Agents can also search just in time: keep light references (file names, section titles) and load a page only when needed (primary source).
- Worked example: question "why does the laser cut not go all the way through 6 mm plywood?" The manual says "kerf" and "focal height" and never "cut through". Pipeline walk with numbers: 60 pages become about 120 chunks of about 200 tokens; top 3 chunks are 600 tokens against 24,000 for the whole manual, which is 4 percent of the tokens.
- Figure (b) pipeline.
- Misconception named: "retrieval means the model learns the manual" (it only reads three chunks pasted into the window for this call), and "retrieval always finds the right page" (it can miss; so the assistant should show the manual section it used).
- Practice 4 (new case, MCQ, correct = b). Stem: A student asks about "error E-47" on the 3D printer. The manual's troubleshooting table lists E-47 but never explains it in everyday words. Which search is most likely to bring that table row into the window? Options:
  a. An embedding search alone, because it understands meaning better than words. Wrong: tempting as it sounds smarter; a code has little meaning to match, so it can rank loosely related chunks higher.
  b. A keyword search on the exact code, ideally combined with embeddings. Right: exact strings such as codes are what keyword search is good at.
  c. A shorter chunk size so that every chunk becomes one sentence long. Wrong: tempting as smaller is more precise; one-sentence chunks lose the table row's surrounding heading and machine name.
  d. A larger model, so that it can guess what the code means. Wrong: tempting; a model that has not seen this printer's manual will guess, and guesses sound confident (record 0001).
  Keep the four options equal length.

## Section 5: Worked design, what goes where (900 words, practice 300)
- Idea: every piece of information for the assistant belongs in one of four places: in the window now, retrieved when needed, saved between sessions, or dropped. The question for each item: Is it needed on every call? Does it outlive the session? Is it too big to carry? Is it available fresh from a tool? Rule of thumb from the source: the smallest set of high-signal tokens; do the simplest thing that works.
- Worked example (about 350 words, fully worked): Dana returns Friday: "Can I use the laser cutter tomorrow at 3, and do I need training?" Walk through eight items with the decision and reason: system prompt and tool definitions (window, every call); Dana's note (loaded at start, saved); the laser cutter manual (retrieved, 3 chunks); the calendar answer (tool result, read fresh, not saved, dropped after the answer); the 6,000-token page (cleared after the rule is extracted); the training record (tool, fresh, not copied into notes except as a dated pointer); the student's new preference (saved at the end); the full chat history of the session (dropped after the session, apart from the saved line). Include a token total: about 2,000 base plus 60 note plus 600 retrieved plus 300 calendar, near 3,000 per call instead of about 27,000+.
- Faded practice (about 300 words including answer on demand), a new case so the text does not solve it: "A student asks the assistant about the bandsaw blade type for cutting 3 mm aluminium and whether last week's booking for Thursday is still on." Riley fills a table of seven items by choosing window, retrieved, saved or dropped (two rows prefilled for support, five blank): bandsaw manual; last week's booking details; the student's training status for the bandsaw; the system prompt; a 5,000-token calendar dump for the whole month; the student's stated project (an aluminium bracket); the step-by-step reasoning notes of the loop. Solution on demand with a reason per row; the common slip to expect and say so: saving the booking (stale, read it fresh) and keeping the monthly calendar dump in the window (clear it after the answer).
- Practice 5 as the faded task above; one-line feedback for each row's right choice and the tempting wrong choice. (Not MCQ; row feedback counts as feedback for every option because each row lists all four buckets with a line on why the other three fail for the key rows.)
- Misconception named: "save everything, so nothing is lost". Everything saved must later be loaded and paid for, may go stale, and holds personal data.

## Section 6: Summary, explain-back, sources (450 words)
- Five lines: window is the only thing the model sees and it is paid for each call; the window grows each step so trim; nothing survives a session unless saved by the program; retrieval brings in a few chunks, not the manual; decide per item: window, retrieved, saved or dropped.
- Explain-back prompt: "In your own words, in three sentences, tell your team why the assistant does not just load all the manuals into every call and how it still answers a question about page 31."
- Go further: primary source first (Effective context engineering), then Context windows, Memory tool, Contextual Retrieval; the community (LangChain Forum, r/Rag) to test choices; next lesson: workflows versus agents (O4 area, per MISSION).
- Closing: ask follow-ups in chat; a short quiz on this lesson is ready when they are.

## Checks against the quiz
Quiz 0001 items (agent versus single call, what the model outputs at tool request, step limit with a larger window, counting model calls, what the program does with a result, how the model knows which tool) are not repeated. Section 2 stays away from step limits and loop-stopping; Section 1 does not ask how the model chooses a tool. The warm-up asks for a sketch of a different request (bandsaw Thursday) and touches the loop but not q4, q5 or q6 as written. The lesson also does not reveal the quiz answers.

## Open points for the writer
- Token figures are teaching approximations; label them so.
- The training-status example: be clear that the team may keep status in a staff system (read by tool) and the assistant's notes then hold a dated pointer plus preferences; the lesson shows both so Riley can choose.
- Avoid pinning model names or window sizes in prose; link the docs.
