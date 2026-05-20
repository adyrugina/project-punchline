---
name: timetrack
description: Fetch client calendar events from Google Calendar and display a multi-client time tracking summary for invoicing.
---

# Time Tracking Skill

Fetches client events from Google Calendar (identified by calendar color) and displays a time tracking summary with Days (for invoicing) and Hours (for personal tracking). Supports multiple clients via `clients.yaml`. Writes a single invoice-ready Markdown file to `~/Documents/Work/01-Tasks/`.

## Instructions

Run the Python script and display its output:

```bash
python3 ~/.claude/skills/timetrack/scripts/timetrack.py
```

Optional: specify how many months to look back (default: 2):

```bash
python3 ~/.claude/skills/timetrack/scripts/timetrack.py --months 3
```

Optional: filter to a specific client by short code:

```bash
python3 ~/.claude/skills/timetrack/scripts/timetrack.py --client EB
```

Requires the `gws` CLI to be installed and authenticated (`gws auth login -s calendar`).

Client definitions live in `~/.claude/skills/timetrack/scripts/clients.yaml`. Each client has a `name`, `short` code, and Google Calendar `color_id`.

Display the script output as-is (it's already formatted as markdown).
