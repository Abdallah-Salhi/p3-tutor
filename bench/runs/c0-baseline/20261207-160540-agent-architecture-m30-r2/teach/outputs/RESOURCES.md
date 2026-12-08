# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a limited budget, context rot, just-in-time retrieval, notes outside the window. Use for: deciding what to keep in context, what to save, what to retrieve.
- [Docs: Context windows (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official explanation of the context window and how it is managed. Use for: what the window limits and how to handle growth.
- [Docs: Memory tool (Claude Platform)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  File-based memory across conversations, run client-side by your own code. Use for: designing saved notes between sessions.
- [Article: "Managing context on the Claude Developer Platform" (Anthropic)](https://www.anthropic.com/news/context-management)
  Context editing and the memory tool, with reported performance gains. Use for: clearing stale tool results.
- [Article: "Building effective agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/building-effective-agents)
  Retrieval, tools and memory as the agent's building block; workflows versus agents. Use for: architecture choices. Note: its tooling advice is dated.

## Wisdom (Communities)

- Local: makerspace staff and the senior design team
  Use for: checking which questions students really ask and which facts must be exact.

## Gaps

- A high-trust source on building a search over manuals (chunking, keyword versus meaning search); needed for a later lesson.
