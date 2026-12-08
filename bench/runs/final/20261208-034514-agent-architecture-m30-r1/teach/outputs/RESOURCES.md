# Agent Architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering, Sep 2025)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Defines context, context rot, just-in-time retrieval, compaction, structured note-taking and sub-agents. Use for: what belongs in an agent's context, and how to keep it small, across steps and across sessions.
- [Docs: "Context windows" (Claude Platform docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window (system prompt, messages, tool results, tool definitions, the reply), how turns accumulate, context rot, compaction and tool-result clearing. Use for: how the context window fills step by step, and what happens at the limit.
- [Docs: "Memory tool" (Claude Platform docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  A concrete design for memory between sessions: the model asks for file operations in a /memories directory and the application runs them on storage it controls. Use for: how notes persist across sessions, what the program (not the model) is responsible for, and safety limits (path checks, size caps, expiry).
- [Article: "Introducing Contextual Retrieval" (Anthropic Engineering)](https://www.anthropic.com/engineering/contextual-retrieval?utm_source=tldrai)
  Explains retrieval for a knowledge base too large for the prompt: chunk, embed, store; embeddings match meaning, BM25 matches exact terms; why a chunk can lose its context; the point (about 200,000 tokens) under which you can skip retrieval. Use for: how the assistant finds the right page in a long manual.

## Wisdom (Communities)

No community has been vetted yet.

## Gaps

- A high-trust, moderated community where the learner can test agent-architecture judgment (design critique, cost and context trade-offs). Search for one before the first design review.
- A vendor-neutral, university-level reference on retrieval-augmented generation (the Aalto course page that appeared in search returned 404 and was left out).
