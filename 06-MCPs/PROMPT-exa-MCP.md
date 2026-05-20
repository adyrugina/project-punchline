---
title: "Prompt: Install Exa MCP"
type: prompt
status: active
created: 2026-04-03
last_updated: 2026-04-03
---

## Step 1 – Install

Copy and paste this command into Claude Code:

```
!claude mcp add --transport http exa https://mcp.exa.ai/mcp
```

## Step 2 – Restart Claude Code

The new MCP won't show up until you restart. Type `/exit` to quit, then open Claude Code again in this folder.

## Step 3 – Check it's there

Type `/mcp` in Claude Code. You should see `exa` in the list of connected servers.

## Step 4 – Test it

Once you're back in, copy and paste this prompt:

```
Search the web for "What is Product Makers Romania?" and give me a short summary.
```

If Claude can search the web and answer, your MCP is working.
