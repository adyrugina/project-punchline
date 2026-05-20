---
name: research-synthesis
description: Synthesise user research from customer interview transcripts and notes. Trigger whenever Ady wants to analyse, summarise, or extract themes from user interviews, customer interviews, research calls, or participant transcripts. Three modes are supported — single-interview summary, per-interview insights files, and cross-interview aggregate synthesis.
---

# Research Synthesis

Turn interview transcripts and field notes into structured, evidence-backed insights. The skill runs in three modes depending on what Ady needs, and uses parallel subagents to keep raw transcript text out of the main conversation context.

## The three modes at a glance

| Mode | Output | When to pick it |
|------|--------|-----------------|
| **A. Single summary** | One structured summary of one interview | Ady points at one participant or wants a quick read of a specific call |
| **B. Per-interview insights** | A `-insights.md` file saved in each participant's folder | Ady wants durable per-person analysis to browse later in Obsidian; no cross-cut |
| **C. Aggregate synthesis** | One cross-interview synthesis (themes, pain points, recommendations) | Ady wants the big picture across a research round |

Mode B and Mode C both spawn one subagent per interview in parallel. Mode A runs inline.

## Setup: what to ask, and what to skip

The goal is to start analysing as fast as possible. Ask only what you can't infer.

Run through the questions below in order, but **skip any that context already answers**. Treat them as a checklist of unknowns, not a script. Use `AskUserQuestion` when asking.

1. **Interview location.** Skip if Ady gave a path (as argument, in the prompt, or earlier in the conversation). Otherwise: "Where do the interview files sit?"
2. **Analysis mode (A / B / C).** Skip if Ady's phrasing makes it obvious — e.g. "summarise Tom's interview" is Mode A; "what are the themes across these" is Mode C. Otherwise ask with the three options from the table above.
3. **Participant selection.**
   - Mode A: list discovered folders, ask which one.
   - Mode B: list discovered folders, confirm "all" or let Ady narrow down.
   - Mode C: skip — all interviews are in scope.
4. **Source material (Mode C only).** Check each folder for an existing `-insights.md` file first. If *all* folders have one, ask: "Synthesise from the existing insights files (faster, trusts the per-interview analysis) or from the full transcripts (deeper, fresh pass)?" If *some* have insights, offer a hybrid (insights where available, transcripts otherwise) or transcripts-for-all. If *none* have insights, skip this question — transcripts are the only source.
5. **Research plan?** "Is there a research plan or brief I should use as an analytical lens?" If yes, read the file and pass it to every subagent so findings stay anchored to the objectives and hypotheses. If no, let themes emerge from the data.
6. **Output destination (Mode A and C only).** Mode B always writes to `<folder>/YYYY-MM-DD-Name-insights.md`. For A and C, ask: display in conversation, or write to a markdown file? If file, suggest `synthesis-output.md` in the interviews parent folder as the default.

## File discovery

When scanning the interviews directory:

- Look for subfolders (typical pattern `YYYY-MM-DD-Name/`, but don't require it).
- Within each subfolder, identify:
  - **Transcript:** any file with `transcript` in the name — the primary source.
  - **Notes:** any file with `notes` in the name — supplementary. Researcher notes often contain highlighted quotes and observations the transcript alone misses, so include them when they exist.
- Report to Ady: how many interviews were found, which have notes, which are transcript-only. This confirms the scan matched Ady's expectations before any heavy analysis runs.

## Running Mode B or Mode C: parallel subagents

Both modes use the same pattern — one subagent per interview, spawned in a single message so they run concurrently.

### Why subagents, not inline reading

- **Context efficiency.** Raw transcripts can be enormous. Reading 15 of them inline blows up the main conversation and makes later iteration (e.g. "tighten the themes") expensive. Subagents let the main context see only distilled summaries.
- **Speed.** 15 interviews in parallel finish in roughly the time of 1. Sequential inline reading doesn't.
- **Scalability.** The same approach works for 3 interviews or 30 without restructuring.

### The prompt each subagent gets

The full prompt template is in `references/agent-prompt.md`. Read that file before spawning agents. In short, each subagent receives:

- The absolute path(s) to its source file(s) (transcript + notes, *or* an existing insights file if Mode C is using insights as source).
- The full research plan text, if Ady provided one, framed as an analytical lens.
- The Mode A output template (from `references/templates.md`) as the required response format.
- The analysis guidelines (from `references/templates.md`).
- **Mode B only:** an absolute output path and an instruction to write the file using the Write tool. The subagent returns a one-line confirmation rather than the full analysis — that's the context-efficiency win.
- **Mode C only:** an instruction to return the completed Mode A summary as its response, writing no files.

### Before spawning Mode B agents: overwrite check

Scan each target folder for an existing `-insights.md` file. If any exist, list them and ask Ady whether to overwrite or skip — previous insights may contain manual edits.

### After the subagents return

- **Mode B:** confirm which files were written and surface any errors. No cross-interview synthesis is produced. Done.
- **Mode C:** the main context now holds N structured per-interview summaries. Synthesise them into the aggregate template in `references/templates.md`. If a research plan was provided, append the "Mapped to Research Objectives" and "Hypotheses Check" sections.

## Running Mode A: no subagents

Mode A analyses one interview. Read the transcript (and notes, if present) inline in the main context and produce the Mode A template directly. No subagents needed — the overhead isn't worth it for a single file.

## Writing files to the Obsidian vault

When writing any insights or synthesis file that lives inside `/Users/ady/Documents/Work` (the Obsidian vault), include YAML front matter per Ady's global convention. The template is in `references/templates.md`. Use today's date for both `created` and `last_updated` on initial write.

## References

- `references/templates.md` — Mode A / B / C templates, research-plan extension, analysis guidelines, vault YAML schema.
- `references/agent-prompt.md` — the self-contained subagent prompt template for Modes B and C.

Read these when you need them — they're intentionally kept out of the always-loaded body so the skill stays lean.
