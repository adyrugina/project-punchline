# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

Practice-Maven is a **training resource** for learning Claude Code. It is not a software project — there is no build system, tests, or dependencies. Every folder is a self-contained exercise module, ordered by number.

## Folder structure

| Folder | Purpose |
|---|---|
| `01-Zed/` | Terminal + file explorer basics (`terminal-practice.md`, `markdown-cheatsheet.md`, `meeting-notes.md`, `project-brief.md`) plus the `Dad-jokes/` interactive exercise |
| `02-CLAUDE-md/` | Building a personal CLAUDE.md via `claude-md-personalisation-instructions.md` and `PROMPT.md`; sample output in `CLAUDE-md-Ady.md` |
| `03-Status-line/` | Statusline setup — `PROMPT-Mac.md` and `PROMPT-Windows.md` |
| `04-Meridian-Platform/` | Fake company stocked with 9 customer interview transcripts, employee directory, glossary, intro pack, and project brief; exercises live in `exercises.md` |
| `05-Skills/` | Five skill definitions (`research-synthesis`, `skill-creator`, `stakeholder-comms`, `timetrack`, `youtube`) plus install prompts at the top level |
| `06-MCPs/` | MCP install prompts (e.g. Exa) and `Dont-let-MCPs-eat-your-context.md` |

## How exercises work

Each module's entry point is a markdown file containing a fenced code block to copy-paste into Claude Code. The filename varies — `PROMPT.md`, `PROMPT-Mac.md`/`PROMPT-Windows.md`, `PROMPT-<topic>.md`, or `exercises.md` — so look at the folder rather than assuming `PROMPT.md`. Module 01 is hands-on practice files (no single prompt).

## Meridian Platform (04)

Four exercises in `exercises.md` must be done **in order**: fill context naively → `/clear` → repeat with parallel agents → save the workflow as a skill. The 9 interview transcripts live in `04-Meridian-Platform/User-research/Interviews/` (`YYYY-MM-DD-Name-transcript.md`). Other files in this folder (employee directory, glossary, product manager intro pack, project brief) are background context the exercises may reference.

## Skills (05)

Each skill folder contains a `SKILL.md` (the skill definition installed into Claude Code) and a `references/`, `scripts/`, or `agents/` subfolder with supporting material. Skills are not invoked from within this repo — they are installed into `~/.claude/skills/` and triggered from any Claude Code session. The two top-level `PROMPT-*.md` files are install instructions.

## File conventions

All markdown files in this repo use YAML front matter (`title`, `type`, `status`, `created`, `last_updated`). Add front matter when creating new exercise files. Do **not** add front matter to any `CLAUDE.md` file.
