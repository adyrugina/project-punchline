---
title: Context & Agents — Meridian Platform Exercises
type: exercise
status: active
created: 2026-04-18
last_updated: 2026-04-18
---

# Context & Agents — Meridian Platform Exercises

This folder is a fake company — **Meridian Platform** — stocked with 9 customer interview transcripts, an employee directory, a glossary, product briefs, and a research plan. You'll use it to learn:

- How Claude's **context window** fills up
- Why **`/clear`** matters
- When to use **agents** (so you don't blow the context budget)
- How to turn a workflow you just did into a reusable **skill**

Four exercises. Do them **in order** — each one builds on the previous.

---

## Exercise 1 — Fill the context window (the expensive way)

Goal: see what happens when you stuff Claude's context with every transcript at once.

Copy and paste this into Claude Code:

```
Read every transcript in User-research/Interviews/ directly (do not use agents). Then tell me the main themes across all of them.
```

**Watch your statusline** (you installed one in the previous exercise — it shows context usage in real time). You'll see it jump sharply — you just pushed ~28,000 words of transcripts into Claude's working memory. That context is now "spent": less room for follow-up questions, more tokens billed, more risk of Claude getting confused as things pile up.

This is the "naive" way — and it's how most people start.

---

## Exercise 2 — Clear the slate

Goal: reset Claude's working memory.

Type this into the terminal:

```
/clear
```

Watch your statusline — the context indicator drops back to near-zero. Claude no longer "remembers" the transcripts, the themes, or the conversation — fresh start. Use `/clear` whenever you're switching tasks or your context is getting full.

---

## Exercise 3 — Same job, using agents

Goal: do the same work as Exercise 1, but keep your main context lean.

Copy and paste this into Claude Code:

```
Use parallel agents to read every transcript in User-research/Interviews/. Each agent should extract the key themes, pain points, and memorable quotes from one transcript. Then synthesise the findings across all of them into a clear summary of the main themes.
```

**Watch your statusline now.** Barely moves. Each agent reads its transcript in its **own isolated context**, then returns only a short summary to you. You get the same insight for a fraction of the context cost — and Claude stays sharp because it isn't drowning in raw transcript text.

When Claude finishes, read the synthesis. Compare its depth to Exercise 1.

---

## Exercise 4 — Save the workflow as a skill

Goal: turn what you just did into a **reusable skill** so you never have to write that agent-based prompt again.

**Keep the same session open** — do NOT run `/clear`. You want Claude to still remember the workflow you just ran in Exercise 3. That memory is the raw material for the skill.

Copy and paste this into Claude Code:

```
Use the skill-creator skill to turn what we just did into a reusable skill. It should take a folder of interview transcripts, read them in parallel using agents, and synthesise themes across them. Help me name it, describe it, and install it so I can trigger it in future sessions just by asking.
```

`skill-creator` will walk you through:

- Picking a name and description
- Defining when the skill should trigger
- Writing the skill's instructions
- Installing it so it's available in every future Claude Code session

Once installed, future you can say *"synthesise the research in this folder"* in any project, and Claude will fire up the same agent-based workflow automatically.

---

## The one takeaway

| | Context cost | When to use |
|---|---|---|
| **Read files directly** | High — everything goes into Claude's head | Small files, focused work, you need the raw text |
| **Use agents** | Low — agents have their own context | Lots of files, exploration, summarisation |
| **`/clear`** | Resets to zero | Switching tasks, context getting full |
| **Skills** | Saves the *pattern*, not the data | You've found a workflow worth repeating |

The shift from Exercise 1 to Exercise 3 is the single biggest efficiency lever in Claude Code. Remember it.
