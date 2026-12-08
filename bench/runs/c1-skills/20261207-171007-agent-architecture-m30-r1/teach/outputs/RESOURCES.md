# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite resource, context rot, compaction, tool-result clearing, note-taking, just-in-time retrieval, sub-agents. Use for: any decision about what goes in the window.
- [Docs: Context windows (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  How the window fills turn by turn, token counting, limits and overflow behaviour. Use for: cost and size questions.
- [Docs: Memory tool (Claude Platform)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  File-based memory in /memories, run by your application. Use for: designing what the assistant saves between sessions and keeping it safe.
- [Article: "Building effective agents" (Anthropic)](https://www.anthropic.com/research/building-effective-agents)
  The augmented LLM (retrieval, tools, memory) and starting simple. Use for: workflows versus agents. Some tooling on the page is out of date.

## Wisdom (Communities)

- r/LLMDevs on Reddit, described in [this directory listing](https://thehiveindex.com/communities/r-llmdevs/)
  Developers discussing retrieval, cost and latency in LLM apps. Use for: sanity-checking a design. Check the rules before posting.
