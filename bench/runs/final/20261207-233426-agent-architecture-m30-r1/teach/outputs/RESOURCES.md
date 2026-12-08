# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Defines context as the set of tokens given to the model, and covers context rot, compaction, structured note-taking and just-in-time retrieval. Use for: what belongs in the context window, how to keep it small, and notes as memory (objective O3).
- [Docs: Memory tool (Claude Platform Docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Official description of memory as files the program stores and the model reads and writes through a tool; covers context editing alongside it. Use for: how notes between sessions work in practice, and that the program, not the model, owns the storage.
- [Article: "Managing context on the Claude Developer Platform" (Anthropic)](https://www.anthropic.com/news/context-management)
  Announcement of context editing and the memory tool, with reported gains. Use for: clearing stale tool results and saving notes before the window fills.
- [Survey: "Memory for Autonomous LLM Agents: Mechanisms, Evaluation, and Emerging Frontiers" (arXiv 2603.07670)](https://arxiv.org/pdf/2603.07670)
  March 2026 survey of how agent memory is designed and evaluated. Use for: vocabulary (short-term versus long-term memory) and background beyond the lesson; skim, do not read in full.

## Wisdom (Communities)

- Local: the team's own design review, and the makerspace staff who answer students' questions today.
  Use for: testing which questions need the manual, which need the student's record, and what staff would write in a note.

## Gaps

- No high-trust, moderated online community for agent builders has been verified yet; find one before recommending it.
- A source that explains tokens and per-request cost in plain terms, with current pricing, has not been found; the lesson uses invented round numbers and says so.
