---
title: Don't Let MCPs Eat Your Context
type: exercise
status: active
created: 2026-04-03
last_updated: 2026-04-03
---

# Don't Let MCPs Eat Your Context

## Your context window is working memory

Think of Claude's context window like RAM on a computer – it's the active working memory Claude uses during your conversation. Everything goes in there: your messages, Claude's replies, file contents, and **tool definitions** from your MCPs.

You just installed Exa, which added 3 tools (`web_search_exa`, `get_code_context_exa`, `crawling_exa`). That's tiny. But as you connect more MCPs (calendar, email, browser automation, n8n…), tool definitions start adding up. My setup uses about **28,000 tokens** just for MCP tool definitions – before I've even typed anything.

## How Claude decides what to load

By default, Claude Code uses a **10% rule**:

- If your MCP tool definitions take up **less than 10%** of the context window → load them all upfront
- If they take up **more than 10%** → defer them (load only when Claude actually needs one)

This means the **same MCP setup behaves differently depending on your model**:

| Setup       | Context size     | 28K tokens for tools definition | What happens               |
| ----------- | ---------------- | ------------------------------- | -------------------------- |
| Opus 1M     | 1,000,000 tokens | ~2.8% of context                | Loaded upfront (under 10%) |
| Sonnet 200K | 200,000 tokens   | ~14% of context                 | Deferred (over 10%)        |

Same tools, same MCPs, different behaviour. On Opus, 28K tokens is only 2.8% of the context, so everything loads upfront. On Sonnet, 28K tokens is 14% – over the threshold – so tools stay out until Claude needs one.

When tools are **deferred**, you'll see a system message listing them as available via "ToolSearch" – Claude knows they exist but fetches the full definition only when it decides to use one.

## Take control with `auto:0`

Instead of letting the 10% threshold decide, you can tell Claude Code: **always defer, no matter what.**

The setting is called `ENABLE_TOOL_SEARCH`, and the value `auto:0` means "always use deferred loading when the model supports it."

Why this matters as you grow your setup:
- You'll keep adding MCPs over time (that's the point of this course)
- You don't want tool definitions silently eating your working memory
- Deferred loading means Claude still has access to every tool – it just fetches the definition on demand instead of pre-loading it

## Set it up

Copy and paste this prompt into Claude Code:

```
Update my Claude Code settings to set the environment variable ENABLE_TOOL_SEARCH to "auto:0". This keeps MCP tool definitions out of the context window until Claude actually needs them.
```

The change takes effect on your next conversation. Type `/context` to check – you should see zero MCP tools loaded in your context.
