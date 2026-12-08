# Plan: Lesson for O3, context and memory in an agent (30 minutes, 5,100 visible words)

Lesson file to be written: `lessons/0001-context-and-memory.html` (next free number in `lessons/`; the writer confirms). Meta tags: `p3-minutes` 30, `p3-objective` O3.
Learner: Riley, a senior-design student who designs a makerspace assistant (answers from machine manuals, checks the booking calendar, books equipment). Comfortable with Python, has never called a model, small model budget. Wants a concrete example first, every term defined at first use, short paragraphs, plain feedback, friendly and direct tone, everyday and simple engineering examples.

## The win

By the end of this lesson you can decide, for the makerspace assistant, what goes into the model's context at each step, how it finds the right page in a long manual, and what it saves between visits, and give a cost-aware reason for each choice.

## Primary source

"Effective context engineering for AI agents", Anthropic Engineering: https://anthropic.com/engineering/effective-context-engineering-for-ai-agents
Why it is the best one: it is the single source that covers the whole objective (context as a finite resource, context rot, just-in-time retrieval, compaction, notes outside the window) in prose the learner can read in one sitting, and it is written by the team that builds agents.
Other sources to cite inside sections (all recorded in `RESOURCES.md`, all opened this session):
- Context windows docs: https://platform.claude.com/docs/en/build-with-claude/context-windows (S1, S2, S3)
- Memory tool docs: https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool (S5)
- Contextual Retrieval: https://www.anthropic.com/engineering/contextual-retrieval?utm_source=tldrai (S4)
Stay vendor-neutral in the text (MISSION says no comparing companies): present these as the ideas, not as a product pitch. No community has been vetted; "Go further" should say so honestly or the writer may run one search; do not invent one.

## Facts the writer must keep straight (all from the sources above)

- Context window: all the text the model can see when it writes a response, including the response itself; a "working memory", not the training data. Everything in the request counts: system prompt, every message, tool results, tool definitions; the reply counts too.
- Accumulation: each turn's input is all earlier history plus the new message; the output becomes part of the next input. Previous turns are preserved completely by default (in chat apps the interface may drop old turns first-in-first-out).
- Context rot: as the token count grows, accuracy and recall degrade; so more space is not automatically better, and curating matters as much as size.
- Goal: the smallest set of high-signal tokens that makes the outcome likely.
- Just-in-time retrieval: keep lightweight references (file paths, queries, links) and load the data only when needed; trade-off is slower, so a hybrid is often best.
- Compaction: summarize a conversation nearing the limit and restart from the summary; clearing old tool results is one of the lightest forms.
- Structured note-taking: the agent writes notes outside the window and reads them back later.
- Memory tool: client-side. The model requests file operations (view, create, str_replace, insert, delete, rename) under /memories; the application runs them on storage it controls and returns results. Nothing is stored in the model. Restrict paths, cap file size, expire old files. Note the docs: "ASSUME INTERRUPTION: your context window might be reset at any moment".
- Retrieval (RAG): under about 200,000 tokens (about 500 pages) you can skip retrieval and put the whole knowledge base in the prompt (caching makes that cheaper); above that, chunk (a few hundred tokens each), embed (a vector that represents meaning), store, then at question time find the most similar chunks and add them to the prompt. Embeddings match by meaning but can miss exact terms; BM25 (keyword matching) is good for identifiers and error codes; a chunk can lose its context (a chunk saying "revenue grew 3%" does not name the company).
- Tokens (not taught yet; define in S1): a token is a small piece of text, often a short word or part of a word, that the model reads and writes; context size and billing are both counted in tokens. Rule of thumb for English: one token is roughly three-quarters of a word (label it as a rough rule and say the real count comes from the API's token counter). Billing is per token, and input tokens are billed on every call.
- Do not state specific model names, prices or window sizes as facts. Use "say 200,000 tokens" as an illustrative window. Label all makerspace token counts "illustrative".

## Sections and budgets

Core sections are S1 to S6. Budgets are visible words, including practice, feedback and captions. They add up to 5,100.

| # | Section | The one idea | Minutes | Words |
|---|---|---|---|---|
| 0 | Opening and warm-up | The win, why it matters for the design review, two recall or prediction questions | 2 | 350 |
| S1 | The context window and tokens | The model sees only what is in one request, and that is measured in tokens | 4 | 700 |
| S2 | What is kept between steps | Nothing is kept by the model: the program resends the whole history every step, so cost grows each step | 4 | 700 |
| S3 | A bigger window is not the fix | Long contexts get worse and cost more, so trim: clear old results, compact, keep only what the next step needs | 4 | 650 |
| S4 | Retrieval for long manuals | Find the right few chunks instead of loading a manual: by meaning, by exact words, or both | 5 | 750 |
| S5 | Memory between sessions | Notes and records saved by the program outside the model, loaded when a session starts | 4 | 700 |
| S6 | Worked example, then faded practice | Put it together for one real request, then do a similar one yourself | 4 | 700 |
| 8 | Summary and explain-it-back | Key ideas and a prompt to write the main idea in their own words | 1.5 | 300 |
| 9 | Go further and closing | Primary source, other sources, community gap, reminder to ask and that a quiz is ready | 1.5 | 250 |
| | Total | | 30 | 5,100 |

Average core section = 4,200 / 6 = 700 words. S6 holds the worked example and the faded practice and is 700, equal to the average and above the smallest (S3, 650). Three figures (inline SVG, labels 18 units or more): the window as a bar filling up (S1), the steps with the history growing (S2), the retrieval pipeline for a manual (S4). Figure text counts in the budget.

## Section 0: Opening and warm-up (350 words)

- Title, "30 minutes", the win sentence, two sentences tying it to the design review and the sponsor's budget.
- Warm-up 1 (recall, learning record 0001): "A chatbot states an outdated fact with confidence. In one sentence, why?" Reveal: its knowledge stops where training stops, and the only other thing it has is the text it is given. This is the floor for this lesson.
- Warm-up 2 (prediction, answered in S2): "In step 2 of an agent run, does the model remember step 1 on its own? Guess before you read." Reveal: "Hold that guess; S2 settles it."
- Define "token" here only by promise ("a unit of text; defined in S1").

## S1: The context window and tokens (700 words)

Concrete first: the laser cutter manual is on disk, but the model has never seen it. A student asks for the minimum cut speed; the model can answer only if that page is placed in the request.
Then the idea: context window = everything the model can see when it writes one response, including its own reply. Define token (see facts). List what counts: system prompt (the standing instructions), tool definitions, every message, tool results, the reply. Figure 1: a bar for a 200,000-token window with segments (illustrative: system prompt 2,000, tool definitions 1,500, question 100, manual excerpt 6,000, room for reply).
Why it matters to Riley: the window caps what fits, and billing counts tokens too, so every token placed in the request costs money.
Misconception to name (tempting: it feels like the assistant "has" its manuals): "The model knows what is on the assistant's disk or in the database." Why tempting: the app as a whole does have them. Why wrong: only text the program puts into the request is visible. Show with the manual example.
Worked example (from the makerspace): the token tally for one request, adding the parts above.

Practice P1 (about 110 words, inside the 700). New case, calculation, not in quiz 0001:
"A request to the assistant holds: system prompt 2,000 tokens, tool definitions 1,500, a manual excerpt of 6,000, and the student's question of 100. How many tokens does the model read in this request?" (Options of equal length, correct answer in position c.)
- a. 6,100 tokens: the excerpt and question only. Feedback: leaves out the system prompt and tool definitions; the model reads those on every call, and they count.
- b. 7,600 tokens: everything except the tool definitions. Feedback: tool definitions are text the model reads in order to know what it can call; they count toward the window and the bill.
- c. 9,600 tokens: all four parts added. Feedback: correct, 2,000 + 1,500 + 6,000 + 100.
- d. 10,600 tokens: the four parts plus a 1,000-token reply. Feedback: the reply does count toward the window once written, but it is not part of what the model reads in this request; do not count text that does not exist yet.

## S2: What is kept between steps (700 words)

Concrete first: trace a request the learner has not seen: "Which filament does the Prusa printer take, and is it free Saturday?" Two tool calls then an answer. Show the request at each call as a growing stack (Figure 2): call 1 holds system prompt + tool definitions + question (2,000); call 2 holds all of that + the model's request + the tool result (illustrative +3,100); call 3 adds again. The point: the model keeps nothing between calls; the program keeps the list of messages and sends all of it each time. Resolve the warm-up 2 guess.
Idea: "kept between steps" means "resent every step", so input tokens are billed again at every call, and a loop of n steps costs roughly the sum of growing requests, not n times the first one. Link to the agent loop (lesson on O1/0002 record: the loop; do not link a lesson file that does not exist; the lessons folder is empty, so refer to it in words only).
Misconception: "The model remembers earlier steps the way a person does" and "memory is inside the model". Show: if the program forgot to append the tool result, the model would ask for the same tool again.
Point out cost: this is why the budget matters for Riley's design review. Prompt caching exists to make repeated prefixes cheaper but they still occupy the window (one sentence, from the docs).

Practice P2 (about 110 words). New case, not quiz q4 (which counted model calls): "Call 1 reads 2,000 tokens. The model requests a tool; its request adds 100 tokens and the tool result adds 3,000. Call 2 then writes the final answer. How many input tokens are billed across the two calls?" (Correct answer in position b.)
- a. 5,100: the second call only. Feedback: the first call was also sent and billed, 2,000 of input.
- b. 7,100: 2,000 for call 1 plus 5,100 for call 2. Feedback: correct, the second call resends everything from the first.
- c. 5,400: second call plus a 300-token answer. Feedback: the answer is output, billed separately, and it still leaves out call 1.
- d. 10,100: adds the 3,000 result as if it were its own call. Feedback: the result is already inside call 2's 5,100; counting it again double counts.

## S3: A bigger window is not the fix (650 words)

Concrete first: a booking-day run in which the assistant has made 30 tool calls: old calendar results (which can be fetched again) and manual pages fill the window; answers get worse and each step costs more.
Idea: context rot (recall and accuracy fall as the number of tokens grows), so the target is the smallest set of high-signal tokens. Three moves, lightest first: (1) do not put it in; (2) clear old tool results you can fetch again, keeping a one-line record that the call happened; (3) compaction: summarize and restart from the summary, keeping the goal, decisions and open items. Cite the context-engineering article and the context windows docs.
Misconception: "A bigger window solves long runs." Tempting: more room feels like more memory. Wrong: rot and cost both grow with size; a bigger window only moves the limit. (Quiz 0001 q3 uses a related distractor in a different case, a looping agent; here the case is a long run that is not looping. Do not echo its wording.)
Caution: summaries can drop a detail that mattered; keep the student's goal and any booking confirmation in the summary or notes.

Practice P3 (about 110 words). New case: "After 30 steps the assistant's context is 150,000 tokens, mostly old calendar lookups and manual pages. Answers are slipping and each call is costly. Which change is best?" (Correct answer in position d.)
- a. Move to a model with a larger window so nothing is dropped. Feedback: the window is not the problem; recall falls and cost rises as tokens grow.
- b. Delete the system prompt, since the model has seen it already. Feedback: the model has no memory of it; without the rules it loses its instructions on the next call.
- c. Remove the student's first question, since it is the oldest text. Feedback: the goal is the one thing that must survive; old is not the same as low value.
- d. Clear old lookups that can be fetched again, keep a short summary. Feedback: correct; it keeps the goal and decisions and drops the bulk that costs tokens and adds noise.
(Equal option lengths; the writer must even them out.)

## S4: Retrieval for long manuals (750 words)

Concrete first: "My prints come out stringy." The 3D printer manual is 90 pages; the page that helps says "oozing" and "retraction", never "stringy".
Idea: the manuals are too long to place in every request (illustrative: 60,000 tokens each, times the number of calls from S2). Retrieval: chunk each manual (a few hundred tokens per piece), embed each chunk (turn it into a list of numbers, a vector, so that pieces with similar meaning land close together), store them; at question time embed the question, fetch the few closest chunks and put only those in the request. Figure 3: manual to chunks to store; question to the top 3 chunks to the request.
Two ways to match, and why use both: embeddings match meaning ("stringy" finds "oozing") but can miss exact terms; keyword search (BM25, which scores exact word matches) catches codes like "E-47" or a model number. A hybrid is common. Also name the failure: a chunk cut from its page may not say which machine it is about; so store the machine name and section with each chunk.
Size rule: if all the manuals together are under about 200,000 tokens you can skip retrieval and put them in the prompt (caching helps), but with calls repeating the manual the cost multiplies; judge by the budget.
Retrieval can be a tool: search_manuals(machine, query) returns a few chunks, which ties to the loop and to just-in-time retrieval.
Misconception: "Retrieval always returns the right page." Wrong: it returns the most similar chunks, which can miss or be wrong, so return a few and let the model say when the answer is not in them.

Practice P4 (about 110 words). New case: "A student asks 'why is the sander so grabby?' The manual says 'aggressive material removal on coarse belts'. Which retrieval finds that page?" (Correct answer in position a; option text equal length.)
- a. Embedding search, which matches meaning rather than the same words. Feedback: correct; "grabby" and "aggressive removal" are close in meaning with no shared word.
- b. Keyword search alone, which matches the student's exact words. Feedback: "grabby" never appears in the manual, so the page scores nothing.
- c. Asking the model to recall the sander manual from training. Feedback: it has never seen your manual and would invent an answer; retrieval exists to supply it.
- d. Loading all manuals for every call, so no search is needed. Feedback: it can work for a small set, but it multiplies cost on every call and context rot hurts; it is not the best fit.

## S5: Memory between sessions (700 words)

Concrete first: Priya finished laser cutter training on Tuesday. On Friday she opens a new session. The context from Tuesday is gone; the model starts blank.
Idea: a session ends when the context is dropped. Memory between sessions is therefore a file or database row the program saves and reloads, never something inside the model. Notes pattern (structured note-taking): the program gives the model a memory tool; the model asks to read or write notes; the program runs it on storage the team controls (cite the memory tool docs: client-side, files under /memories, the model checks memory at the start and records progress as it goes, "assume interruption"). Two kinds of thing to save: facts that must be exact (training status, with date and machine) and soft notes (prefers morning slots). Notes load only at session start, small, per student.
What not to save: things that change and have a source of truth (calendar availability) and things you can re-retrieve (manual text). Save a pointer, not a copy.
Team decision points for Riley (brief list): who writes (the model, or the program only after a staff check, for training status, since a wrong note could allow unsafe machine use); keep it per student and private; cap size and expire old notes (from the docs); notes are text that costs tokens when loaded, so keep them short.
Misconception: "Memory means the model learns from chats" or "the vendor stores it". Wrong: the model's weights do not change in a chat, and the application stores everything.
(Do not teach training or fine-tuning; out of scope.)

Practice P5 (about 110 words). New case (Marcus, bandsaw). Which one should the assistant NOT save as a note to reload next visit? (Assume the assistant's own per-student file is the only record of training.) (Correct answer in position c.)
- a. Marcus passed bandsaw training on 12 October. Feedback: save; exact fact needed next visit and cannot be re-derived.
- b. Marcus likes to book on weekday mornings. Feedback: save; low risk, useful, short.
- c. The bandsaw is free tomorrow from 2 pm to 4 pm. Feedback: correct; a calendar fact changes and will be stale; look it up with the tool next time.
- d. Marcus asked about blade tension on his last visit. Feedback: could be saved as a short pointer; this is a debatable one, so make it clearly useful: "Marcus is working on a project that needs blade changes, ask before booking." (Writer: reword so d is clearly worth saving, to keep a single right answer.)

## S6: Worked example, then faded practice (700 words)

Worked example (about 400 words), steps shown in order, with tokens illustrative: Priya returns and asks "Can I book the laser cutter Friday afternoon, and what settings for 3 mm acrylic?"
1. Session start: the program loads Priya's file (about 150 tokens) into the request: trained on laser cutter, prefers afternoons. Context so far about 3,650.
2. Model calls check_calendar(laser, Friday); result 400 tokens. The result stays in context only until the booking is made, then can be cleared.
3. Model calls search_manuals("laser cutter", "3 mm acrylic settings"); returns three chunks of about 400 tokens (1,200), instead of the 60,000-token manual.
4. The model answers and books. Show the token total with and without retrieval, using S2's resend logic: about 3 calls, so about 3 x 60,000 = 180,000 extra input tokens avoided against about 3,600 with retrieval. (Writer: compute and state the arithmetic carefully; say illustrative.)
5. Session end: the program writes one line to Priya's file (booking made, settings used). Nothing from the calendar result or the chunks is saved.
Keep a small table: item / goes into context / saved between visits / looked up each time.

Faded practice (about 220 words): Marcus, trained on the bandsaw last month, asks "Book the bandsaw Thursday, and which blade for 1 inch oak?" Steps faded: step 1 given; steps 2 to 5 are blanks the learner fills in: what the program loads at start, which tool results to fetch and which to clear, what to retrieve and about how many tokens, what to save at the end and what not to save. Solution on demand, with the checklist: loads Marcus's file; calendar looked up not saved; manual chunks retrieved, not the whole manual; one line saved about the booking and blade choice; the whole session text not saved. Feedback sentence for the common slip: "saving the whole conversation as memory" (tempting because it is easy; wrong because it reloads thousands of tokens and rot returns; save a short note).
Also a plain-language "what to do next" line per Riley's feedback preference.

## Section 8: Summary and explain-it-back (300 words)

Four lines: (1) the model sees only what is in the request, counted in tokens; (2) between steps the program resends everything, so cost grows; (3) bigger is not better; trim and retrieve just in time; (4) between sessions the program saves short notes and records outside the model and reloads them. Prompt: "In three sentences, explain to a teammate why the assistant should not put the whole laser cutter manual in every request, and what it does instead." Offer a self-check, not a quiz item. One line on what comes next: workflows versus agents (O4), and tool descriptions.

## Section 9: Go further and closing (250 words)

Primary source with a one-sentence why; the three other sources, each with a "read this for" line; community: none vetted yet (say so honestly, or after one search); reminder that Riley can ask follow-up questions in the chat; a short quiz on this lesson is ready when Riley is.

## Not the quiz

Quiz 0001's items (agent definition with memory and a large window as distractors; what the model outputs when requesting check_calendar; step limit versus larger window in a looping coding agent; counting model calls in a three-tool run; what the program does with a tool result; how the model knows which tool to call) are not repeated. P1 counts tokens in a request, P2 sums billed input across two calls, P3 handles a long non-looping run, P4 picks a retrieval method, P5 picks what to save, P6 designs the memory plan. No question counts model calls, asks what the model outputs when requesting a tool, or asks what the program does with a tool result. The lesson must not state or restate any quiz answer; the loop is referred to in words only.

## Writer notes

- All numbers in makerspace examples are illustrative; say so once and give the token counter as the way to get real counts.
- Do not refer to a "lesson 0002" file; the lessons folder is empty. Refer to the agent loop in words and to learning records only if needed.
- Practice answer positions are varied: P1 c, P2 b, P3 d, P4 a, P5 c; options within a question are the same length (the plan's option text is a sketch; even out the words and characters when writing).
- Misconception ids: none exist yet for O3 in the workspace; use no ids in the lesson.
- Cheat sheet suggestion: a one-page "what goes where" table (context / retrieved / saved / looked up) plus the three trimming moves.
