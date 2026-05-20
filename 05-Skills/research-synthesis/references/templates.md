# Output Templates and Analysis Guidelines

Templates are starting points, not rigid forms. If the data calls for different sections (a comparison between user types, a journey map, a feature-by-feature breakdown), adapt and briefly say why.

---

## Mode A — Single Interview Summary

```
## Interview Summary: [Participant Name]
**Date:** [date] | **Role:** [role if mentioned] | **Duration:** [if available]

### Participant Context
- Role and background (2-3 bullets)
- Relevant experience level with the subject matter

### Key Takeaways
- [3-5 most important points from this interview]

### Pain Points & Friction
- [What frustrated them, what was hard, what blocked them]

### What Worked Well
- [Positive experiences, things they valued]

### Notable Quotes
> "Quote" — context for why this matters

### Opportunities
- [Suggestions, unmet needs, or improvement ideas — from the participant or inferred]
```

---

## Mode B — Per-Interview Insights File

Same structure as Mode A. Saved as `YYYY-MM-DD-Name-insights.md` in the participant's folder (e.g. `2025-05-22-Tom/2025-05-22-Tom-insights.md`). No cross-interview synthesis is produced in Mode B.

---

## Mode C — Aggregate Synthesis

```
## Research Synthesis: [Project/Topic Name]
**Interviews analysed:** [count] | **Date range:** [earliest] to [latest]

### Key Themes
For each theme:
- **Theme name** — Description of the pattern
- Prevalence: how many participants mentioned it
- Supporting evidence: 1-2 short quotes with attribution

### Pain Points (ranked by prevalence)
1. [Pain point] — [X of Y participants] — brief description
2. ...

### What Users Valued
- [Things that resonated positively across interviews]

### User Needs & Goals
- [Underlying needs that emerged, beyond surface-level requests]

### Notable Quotes
Grouped by theme, with participant attribution.

### Recommendations
- [What the data suggests — framed as opportunities, not prescriptions]
- Each recommendation tied back to the evidence

### Open Questions
- [Gaps in the data, contradictions, things needing further investigation]
```

---

## Research-Plan Extension

If Ady provided a research plan, append these sections after the main output so findings stay anchored to the original objectives.

```
### Mapped to Research Objectives
For each objective in the plan:
- **Objective:** [from the plan]
- **Finding:** What the data says about this
- **Evidence strength:** Strong / Moderate / Weak / No data

### Hypotheses Check
For each hypothesis in the plan:
- **Hypothesis:** [from the plan]
- **Verdict:** Supported / Challenged / Inconclusive
- **Evidence:** Brief summary of what supports or challenges it
```

---

## Analysis Guidelines

- **Let the data speak.** Do not impose frameworks that are not in the data. Omit sections that have nothing meaningful rather than padding.
- **Attribute quotes.** Always include participant name (or identifier) with quotes so Ady can trace evidence back to source.
- **Distinguish observation from interpretation.** Be explicit about what participants said vs. what is being inferred — mixing them erodes trust in the synthesis.
- **Flag thin data.** If a finding comes from only one participant, call that out. Prevalence matters.
- **Respect the original language.** Use participant phrasing where possible rather than sanitising it into corporate-speak — the raw wording often carries the real insight.
- **Be concise.** Bullet points over paragraphs; each insight should be scannable.

## YAML Front Matter (for Mode B and any synthesis file written to the Obsidian vault)

Obsidian vault files need front matter. When writing an insights or synthesis file, include:

```yaml
---
title: [e.g. "Tom — Interview Insights" or "Research Synthesis: Onboarding"]
type: summary
status: active
created: YYYY-MM-DD
last_updated: YYYY-MM-DD
---
```

Use today's date for both `created` and `last_updated` on initial write.
