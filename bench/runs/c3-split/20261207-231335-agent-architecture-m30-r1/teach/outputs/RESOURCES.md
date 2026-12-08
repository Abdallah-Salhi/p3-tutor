# Agent Architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source for context and memory in agents: context as a finite resource, context rot, just-in-time retrieval, compaction, structured note-taking, sub-agents. Use for: O3 and any question on what an agent should keep in context.
- [Docs: Context windows (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official definition of the context window, how turns accumulate, what counts toward it, compaction and context editing. Use for: exact facts about what is in the window and what happens at the limit.
- [Docs: Memory tool (Claude Platform Docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  How an agent stores and reads files across sessions; the memory tool is client-side, so the application runs the operations and owns the storage. Use for: memory between sessions, the view-first memory protocol, security and expiry of notes.
- [Article: "Introducing Contextual Retrieval" (Anthropic Engineering)](https://www.anthropic.com/engineering/contextual-retrieval?utm_source=tldrai)
  Plain account of retrieval-augmented generation: chunking, embeddings, similarity search, keyword search (BM25) and why chunks lose context; notes that a knowledge base under about 200,000 tokens can go straight into the prompt. Use for: how an assistant finds the right page in a long manual.

## Wisdom (Communities)

- [LangChain Forum, Talking Shop](https://forum.langchain.com/c/talking-shop/12.md)
  Active forum for people building agentic applications. Use for: asking how others handle memory, retrieval and loop problems.
- [r/Rag](https://redlib.hbubli.cc/r/RAG)
  Subreddit on retrieval-augmented generation, with questions on document splitting and retrieval. Use for: sanity-checking chunking and retrieval choices for the manuals. Seen only through a mirror in search results; use reddit.com/r/Rag directly. Quality is mixed, so treat posts as leads, not authority.
