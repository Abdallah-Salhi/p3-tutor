# Agent Architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source on context as a finite attention budget, context rot, just-in-time retrieval, note-taking outside the window, compaction and sub-agents. Use for: what the context window holds at each step and how agents keep state across steps. Read first for context and memory.
- [Docs: "Context windows" (Claude Platform docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official definition of what counts toward the window (system prompt, tool definitions, messages, tool results, output and thinking), context rot, and overflow behavior. Use for: exact claims about what fills the window and how input is billed.
- [Docs: "Memory tool" (Claude Platform docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Official description of a file-based memory directory that persists between sessions, read on demand, with the application running the storage. Use for: designing what survives between visits, and path-safety rules for memory files.
- [Glossary: "Tokens", "Context window", "RAG" (Claude Platform docs)](https://platform.claude.com/docs/en/about-claude/glossary)
  Short, authoritative definitions of token, context window as working memory, and retrieval-augmented generation. Use for: defining terms the first time they appear.

## Wisdom (Communities)

- Local: your senior design team and the makerspace staff
  Use for: checking whether students' training status should come from the training record or from the assistant's memory, and testing the retrieval design on three real manual questions before the design review.

## Gaps

- No high-trust source yet on how to split and index long machine manuals for retrieval (chunk size, search quality, measuring whether the right page is returned). Search for a retrieval-evaluation guide before the design review.
- No source yet on the makerspace's own cost limits per request. Ask the sponsor for the budget figure rather than estimating it.
