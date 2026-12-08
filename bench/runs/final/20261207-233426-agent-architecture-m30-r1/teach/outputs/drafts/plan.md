# Plan: lessons/0001-context-and-memory.html (objective O3, 30 minutes)

Meta tags: p3-minutes = 30, p3-objective = O3. Suggested slug: `0001-context-and-memory`.
Total visible-word budget: 5,100 (170 per minute). Lesson numbering: the first file in `lessons/` is 0001.

## Primary source

Anthropic Engineering, "Effective context engineering for AI agents": https://anthropic.com/engineering/effective-context-engineering-for-ai-agents
Read and used for: context as "the set of tokens included when sampling from a large-language model"; context rot and the finite "attention budget"; compaction; structured note-taking ("the agent regularly writes notes persisted to memory outside of the context window"); just-in-time retrieval with lightweight identifiers.

Other sources cited (all in RESOURCES.md):
- Memory tool docs: https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool (client-side: Claude requests memory operations, the application stores the files; not a replacement for context editing).
- Context management announcement: https://www.anthropic.com/news/context-management (context editing clears stale tool results).
- Memory survey: https://arxiv.org/pdf/2603.07670 (optional further reading; short-term versus long-term vocabulary).
Gaps: no verified community for the Wisdom slot (point to the design review and makerspace staff, and say so); no verified source for token pricing, so the lesson uses invented round numbers and labels them as such.

## The win

By the end of this lesson you can decide, for each piece of information in the makerspace assistant (the manuals, the tool results, a student's training status), whether it goes in the context window, is retrieved on demand, or is saved as a note between sessions, and defend the choice by its cost.

## Sections

| # | Section | The one idea | Minutes | Word budget |
|---|---|---|---|---|
| 0 | Opening and warm-up | The win, why it matters to the mission, two recall questions | 2 | 350 |
| 1 | The context window | The model sees only the tokens in its context window, and every call pays for all of them | 5 | 800 |
| 2 | What is kept between steps | The model keeps nothing; the program resends the growing context each step, so you choose what stays | 5 | 800 |
| 3 | Retrieval | A long manual is found a page at a time and brought in on demand, not pasted in | 5.5 | 900 |
| 4 | Notes between sessions | Memory across visits is information the program saves outside the window and loads back | 5.5 | 900 |
| 5 | Worked example and practice | Sort the assistant's information into window, retrieval and notes | 5.5 | 900 |
| 6 | Summary and explain-it-back | Three places information can live | 1 | 250 |
| 7 | Go further and closing | Primary source, other sources, ask questions, quiz ready | 0.5 | 200 |
| | Total | | 30 | 5,100 |

Core sections are 1 to 5: average 860 words. Section 5 (worked example plus practice) is 900, above the average and not the smallest.
Each core section: about 40 percent explanation, 25 percent worked example, practice as budgeted below, feedback included in the practice words.
Figures (inline SVG, 2 to 3): (a) a window as a box filling with tokens across loop steps (section 2); (b) retrieval funnel, manual to chunks to top 3 into the window (section 3); (c) three-place diagram, window, retrieved pages, notes store (section 5). Each with title and figcaption.
Define each new term where it first appears, with an everyday or simple engineering example first: token, context window, context rot, stateless, compaction, retrieval, chunk, note.

## Section 0: Opening and warm-up (350 words)

- Title, "30 minutes", the win sentence, two sentences tying to the mission: the assistant must answer from long manuals, remember each student's training status, and stay in a small budget.
- Warm-up recall (reveal on demand), from learning records, not from quiz items verbatim:
  1. In your own words, why can a chatbot state an outdated fact confidently? (record 0001: knowledge stops at training; it knows only training plus the text it is given.) Answer reveal links this to today: "the text it is given" is the context.
  2. Name the four things that repeat in the agent loop. (record 0002: model asks for an action, the action is carried out, result returns, repeat until done or a limit.)
- Link to the earlier lessons if they exist; none exist yet, so name the learning records only in prose.

## Section 1: The context window (800 words)

Idea: the model reads only what is in its input, called the context; the context window is the maximum amount it can take in at once, counted in tokens (a token is a short chunk of text, roughly three quarters of an English word). Cost is charged per token, and a call is charged for everything it is given, plus what it writes.
Worked example (everyday and engineering): a 120-page laser cutter manual is about 60,000 tokens (invented round numbers, labelled as an estimate). A student asks "What power setting for 3 mm acrylic?" Pasting the whole manual means paying for 60,000 tokens to use perhaps 300 of them. Compare to a desk reference: you do not photocopy the whole binder to answer one question. Hold the budget idea: assume for the lesson a made-up price of 1 unit per 10,000 input tokens.
Misconception named (M1): "A bigger context window solves it: just paste everything." Why tempting: if it fits, it seems free. Why wrong: it still costs per token on every call, and the source says accuracy of recall falls as the window grows ("context rot"); the window is a finite attention budget with diminishing returns. Also quiz q1 option c touches a related claim; do not discuss that item; do not reveal its answer.
Practice 1 (about 170 words including feedback), new case:
Stem: "Your assistant puts the full 60,000-token CNC mill manual in its context, and answering one student takes 4 model calls. Each call is sent the whole context again. About how many manual tokens are processed to answer this one student, and what follows?" (Use invented numbers.)
Options (equal length, correct is B):
 - A. About 60,000 tokens, because the manual is read once and then remembered.
 - B. About 240,000 tokens, because every call is sent the whole manual again.
 - C. About 15,000 tokens, because the 4 calls split the manual between them.
 - D. About 60,000 tokens, because the window is a one-time loading cost.
Feedback: B right: the model keeps nothing between calls, so each call carries the manual (previews section 2), 4 x 60,000. A and D: confuse the window with a memory; there is no one-time load. C: calls do not share out the text; each gets the entire context you send. Next step: so the cost problem is the size of the context times the number of calls.

## Section 2: What is kept between steps (800 words)

Idea: between steps in a loop the model keeps nothing. It is stateless: each call starts blank. The program keeps the running list of messages (the question, each tool request, each tool result) and sends the whole list on every call. So the context grows each step, and what stays in it is the program's decision. Tools for managing it: clear old tool results once used, summarise (compaction: summarise a conversation near the limit and continue with the summary), and keep the instructions short.
Worked example: booking trace for "Book the 3D printer Saturday at 2." Step 1 context: instructions plus question (~500 tokens). check_calendar returns a full-week calendar for all printers (~3,000 tokens). Step 2 context ~3,500; book_machine result adds 100. Show the token count per step in a small table or figure (a): context grows 500, 3,500, 3,600, and the sum of what is paid is 7,600 not 3,600. Then show clearing the calendar result after step 2 records "Saturday 2 pm free, booked" and saves ~3,000 per later call.
Misconception named (M2): "The model remembers the earlier steps itself, like a person thinking." Why tempting: the chat feels continuous. Why wrong: the program resends the text; if the program drops a result, the model has no trace of it. Do not reuse quiz q5/q6 wording (what the program does with a tool result; how the model knows the tools); this section is about how long results stay and what that costs.
Practice 2 (about 170 words), new case:
Stem: "Your assistant fetched a 4,000-token calendar covering all 12 machines to answer a student about the vinyl cutter. The answer is found: Thursday 1 pm is free. The student now asks three follow-up questions about vinyl settings. What should the program do with the calendar result?"
Options (equal length, correct is C):
 - A. Keep it whole, since the model might want it for later questions.
 - B. Ask the model to forget it, since models can erase themselves.
 - C. Replace it with a one-line note, since only the slot matters now.
 - D. Move it to the end of the context, since recent text is cheaper.
Feedback: C right: the three follow-ups would otherwise each pay 4,000 tokens, 12,000 total, for a result no longer needed; a one-line note keeps what matters (and can be re-fetched if the schedule matters again). A: sounds safe but costs and adds noise; re-fetch is cheap. B: the model holds no memory to erase; only the program controls what is sent. D: position does not change price; every token sent is charged.

## Section 3: Retrieval for long manuals (900 words)

Idea: retrieval means searching a store for the few pieces relevant to this question and putting only those in the context. The manual is split in advance into chunks (a few hundred words, cut at headings), each chunk is indexed; at question time a search tool (keyword or by meaning, a vector search) returns the top few chunks, which the model reads. Retrieval is itself a tool in the loop, so it lives in the same loop as check_calendar. Just-in-time: keep light references (manual name, section title) and load the text only when needed (source).
Worked example: "What power setting for 3 mm acrylic?" Search "acrylic 3 mm power" finds the chunk "Settings table: acrylic" (400 tokens) and a safety chunk; context grows 800 tokens instead of 60,000. Show figure (b). Show a tiny Python-flavoured sketch (comfortable with Python): `chunks = split_by_heading(manual)`; `top = search(query, chunks)[:3]`; no model call code, since Riley has not called a model.
Misconception named (M3): "Retrieval means the model has read and learned the manual." Why tempting: the answer comes out correct. Why wrong: nothing is learned; the pages are in the context for that request only, and if the search misses the right chunk the model answers from guesswork, confidently (ties back to record 0001's confident outdated fact).
Practice 3 (about 200 words), new case:
Stem: "Your manual's settings table for the CNC mill is cut into two chunks: the heading 'Aluminium 6061' ends one chunk and the numbers (feed rate, spindle speed) begin the next. A student asks for aluminium feed rate. Search returns the number chunk, with no material name. What is the best fix?"
Options (equal length, correct is D):
 - A. Train the model again on the manual so it knows the table.
 - B. Paste the entire manual in whenever a number is requested.
 - C. Retrieve ten times more chunks so something will be right.
 - D. Cut chunks at headings, so each table keeps its own title.
Feedback: D right: a chunk must make sense on its own; the title travels with the numbers so the model can tell which material the number is for, and the search can match "aluminium". A: training is out of scope and not how retrieval works; it also can't be updated when the manual changes. B: returns to the cost problem of section 1. C: more chunks add noise and tokens, and may still not carry the material name, so the model may take a steel number for aluminium, which is a safety risk.
(Optional second practice if words allow: none; stay at budget.)

## Section 4: Notes between sessions (900 words)

Idea: a session ends and the context is gone; the next visit starts blank. Memory across sessions is information the program saves outside the window (a file, a database row) and loads into the next session's context. The model can write notes by calling a tool, and the program stores them (docs: the memory tool is client-side; files live in your storage). Distinguish: records the program owns (the training database, the source of truth) versus notes the model writes (preferences, progress). Save the small, durable, useful facts, with a date; load only what this request needs.
Worked example: Student Sam, two visits. Visit 1: Sam completes laser cutter training; the booking system's training table holds it. Visit 2, a week later: "Can I book the laser cutter?" The assistant calls check_training_record(sam) rather than relying on a remembered chat; it also keeps a one-line note, "Sam prefers evening slots", loaded at the start. Show that the loaded note is small (about 20 tokens) compared with replaying visit 1's whole chat (3,000).
Misconception named (M4): "To remember a student, keep all their old chats and load them." Why tempting: nothing is lost. Why wrong: costs tokens every visit, buries the useful fact (context rot), and old chat can be stale (training expired); a record fetched live, or a dated note, is better.
Practice 4 (about 200 words), new case:
Stem: "A note saved in March says 'Priya is trained on the band saw.' It is now November and band-saw training expires after 6 months. Priya asks to book the band saw. How should the assistant be designed?"
Options (equal length, correct is A):
 - A. Treat the note as a hint and check the training record before booking.
 - B. Trust the note, since the assistant wrote it and it was true once.
 - C. Delete every note older than a week so none can be wrong.
 - D. Ask Priya whether she is trained, then book on her answer.
Feedback: A right: notes can go stale; permissions should come from the record the makerspace owns, with the note speeding up the conversation only. B: true once is not true now, and the booking would break a safety rule. C: throws away the useful, durable notes (like evening-slot preference) to fix one problem. D: relies on the student's word for a safety permission, and is no better than the stale note.
Avoid: quiz q2/q4's tool-call mechanics.

## Section 5: Worked example, then practice with fading (900 words)

Idea: put the three places together. Information lives in one of: the context window (this request's working text, costs on every call), retrieval (large reference material, fetched on demand), notes and records (kept between sessions, loaded when needed). The deciding questions: how big, how often needed, how long it stays true.
Worked example (full, about 350 words): request "I finished laser training last week, can I book the cutter Friday, and what is the cutting setting for 6 mm plywood?" Walk the table:
| Information | Size | Needed | Place | Reason |
| Instructions and tool descriptions | small | every call | window | always needed |
| Laser manual | 60,000 tokens | one table | retrieval | page at a time |
| Friday calendar for laser | 2,000 tokens | one slot | window briefly, then cleared | short life |
| Training status | one fact | each booking | record, fetched | owned by the system, can expire |
| Evening-slot preference | one line | most visits | note | durable and small |
Then a cost line: paste-all versus designed, with invented numbers (about 70,000 versus 3,500 tokens per call in the made-up price unit), labelled as illustration. Show figure (c).
Faded practice (about 250 words, steps partly filled): new request "Can I use the 3D printer Sunday? Last time you noted I use PLA, and what nozzle temperature does the manual give?" The learner fills the Place and Reason columns for four rows (printer manual, Sunday calendar, PLA preference note, training status), with row one done for them as a start; solution on demand, with a model answer and a one-line reason for each row.
Practice 5, a multiple-choice check on cost (about 100 words), new case:
Stem: "The team has budget for 2,000 requests this month. Which single change most reduces the average cost per request?"
Options (equal length, correct is B):
 - A. Switch from retrieving three chunks to loading each full manual.
 - B. Retrieve three chunks, and clear tool results once they are used.
 - C. Save a transcript of every visit and replay it at the next visit.
 - D. Add a long reminder of all machine rules to every single call.
Feedback: B right: both changes shrink what every call carries. A, C, D each add thousands of tokens to every call, which is the cost multiplied by calls.
Misconception reprise (brief): "Memory is one thing." It is three places with different lifetimes; the choice is the design.

## Section 6: Summary and explain-it-back (250 words)

Three to five lines: the model sees only its context; the program resends and so controls it; big references are retrieved a piece at a time; memory across sessions is notes and records saved outside the window, with dates and a live check for anything that can expire. Prompt: "In your own words, explain to a teammate why the assistant does not paste the manuals into every call, and where Sam's training status lives." Reveal a model answer. Next lesson: writing a tool description so the model uses retrieval and record tools well (O2), or workflows versus agents.

## Section 7: Go further and closing (200 words)

Primary source (Anthropic engineering article), then the memory tool docs, the context management announcement, and the survey as optional. Wisdom: no verified online community; suggest bringing the section 5 table to the team's design review and checking it with the makerspace staff. Reminder that Riley can ask follow-up questions in chat and that a short quiz on this lesson is ready when they are.

## Not the quiz

Quiz 0001 (objectives O1, O2) items seen: what makes an agent (loop), what the model outputs when it uses check_calendar, step limit for a stuck coding agent, count of model calls in a three-tool run, what the program does with a tool result, how the model knows which tool to call.
No practice here repeats those: practices cover token cost per request, clearing a result, chunking, stale notes, and cost design. Do not mention the quiz answers. Quiz 0001 option "larger context window" is only touched in section 1's misconception in general terms, with no reference to that item.
Do not assert that a model "remembers" anything; do not give real prices, only invented round numbers labelled as such.
