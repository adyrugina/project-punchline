# Subagent Prompt Template (Mode B and Mode C)

Modes B and C spawn one general-purpose subagent per interview, in a single message so they run in parallel. This keeps raw transcripts out of the main context and scales the same whether there are 3 interviews or 30.

Each subagent receives a self-contained prompt. The template below is the contract — fill in the bracketed fields and omit blocks that don't apply.

```
You are analysing a single user research interview. Read the file(s) below, then return a structured analysis in the exact format specified.

**Files to read:**
[Pick the block that matches the source selection.]

— When using transcript + notes:
- Transcript: [absolute path]
- Notes: [absolute path, or "No notes file available"]

— When using an existing insights file (Mode C, insights source):
- Insights: [absolute path to -insights.md]
This file already contains a per-interview analysis. Extract and normalise it into the output format below rather than re-analysing from scratch.

[If Ady provided a research plan:]
**Research Plan (use as analytical lens):**
[Paste the full text of the plan here.]
Use the objectives and hypotheses to frame what matters in this interview. Do not force findings that aren't in the data.

**Output format — follow this exactly:**
[Paste the Mode A template from references/templates.md]

**Analysis guidelines:**
[Paste the Analysis Guidelines from references/templates.md]

[Mode B only — include this block:]
**Output destination:**
Write the analysis to this file using the Write tool: [absolute path to YYYY-MM-DD-Name-insights.md]
Include the YAML front matter shown in references/templates.md (title, type: summary, status: active, created/last_updated = today).
After writing the file, return a brief confirmation: participant name and file path written.

[Mode C only:]
Return the completed Mode A summary as your response. Do not write any files.
```

## Why the structure matters

- **Self-contained prompt.** Subagents don't share context with the main conversation, so every instruction and piece of source data must be in the prompt. Missing the research plan = generic synthesis.
- **Exact format.** The main context aggregates results in Mode C — consistent structure across subagents lets the aggregation step pattern-match rather than reinterpret.
- **Writing happens in the subagent (Mode B).** The main context never ingests the full per-interview analysis; it only sees a one-line confirmation. This is the context-efficiency win.

## Mode B overwrite check

Before spawning Mode B agents, scan each selected folder for an existing `-insights.md` file. If any exist, list them and ask Ady whether to overwrite or skip — previous insights may contain manual edits worth preserving.
