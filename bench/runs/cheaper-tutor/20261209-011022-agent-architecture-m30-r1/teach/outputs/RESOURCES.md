# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source for context as a finite budget, context rot, just-in-time retrieval, and structured note-taking outside the window. Use for: how an agent keeps state across steps and long tasks.
- [Docs: "Context windows" (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official definition of the context window and what counts toward it (system prompt, messages, tool results, tool definitions, output and thinking), plus the overflow error. Use for: exact rules about what fills the window on each call.
- [Docs: "Memory tool" (Claude Platform Docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Official description of file-based memory that persists across sessions, with the app (not the model) running storage. Use for: how memory between sessions is built and who is responsible for it.
- [Glossary (Claude Platform Docs)](https://platform.claude.com/docs/en/about-claude/glossary)
  Short official definitions of token and context window. Use for: checking vocabulary before a design review.

## Wisdom (Communities)

- Local: makerspace staff and the student users of the current booking system
  Use for: checking whether the assistant's answers about training status and bookings match what staff actually do at the front desk.

## Gaps

- No source yet on how to price a specific model's tokens for a budget. Check the live pricing page before the design review, since prices change.
- No source yet on designing a booking-calendar tool's description for a model. Quiz 0001 and the next lesson on tool design should look for one.
