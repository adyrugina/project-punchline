---
title: "Prompt: Status Line (Mac)"
type: prompt
status: active
created: 2026-04-03
last_updated: 2026-04-03
---

Configure your Claude Code status line to show the **model name** and **context window usage %**, with color-coded thresholds that adapt to your context window size.

**Result:** `Opus | context: 8%` — thresholds adjust automatically:
- **1M context window:** orange at 10%, red at 30%
- **200K context window:** orange at 30%, red at 60%

![Statusline.png](https://d2426xcxuh3ht5.cloudfront.net/HqOy5KFsRE2WWuA0elfT_Statusline.png)

---

Copy and paste this prompt into Claude Code

````
/statusline

Configure my Claude Code status line to show the model name and context window usage percentage with dynamic thresholds.

First, make sure `jq` is installed (it's a small command-line JSON parser). If it's not already installed, install it with `brew install jq`.

Create `~/.claude/statusline-command.sh` with this content:

```sh
#!/bin/sh
input=$(cat)
model=$(echo "$input" | jq -r '.model.display_name // "unknown"')
used=$(echo "$input" | jq -r '.context_window.used_percentage // 0')
pct=$(printf "%.0f" "$used")
window=$(echo "$input" | jq -r '.context_window.context_window_size // 200000')

# Dynamic thresholds based on context window size
if [ "$window" -ge 1000000 ]; then
  # 1M window: sweet spot is ~10-15%, danger at 30%
  warn=10
  danger=30
else
  # 200K window: classic 30-40% rule
  warn=30
  danger=60
fi

if [ "$pct" -le "$warn" ]; then
  color=""
  reset=""
elif [ "$pct" -le "$danger" ]; then
  color="\033[38;5;208m"
  reset="\033[0m"
else
  color="\033[31m"
  reset="\033[0m"
fi
printf "%s | context: %b%s%%%b\n" "$model" "$color" "$pct" "$reset"
```

Make it executable, then add this to `~/.claude/settings.json` (merge with existing settings if the file already exists):

```json
{
  "statusLine": {
    "type": "command",
    "command": "sh ~/.claude/statusline-command.sh"
  }
}
```

The result should look like `Opus | context: 8%` with dynamic color thresholds: for a 1M context window, orange at 10% and red at 30%; for a 200K window, orange at 30% and red at 60%.
````

---

## Want to customise it further?

The status line can show much more – git branch, token cost, active project, or anything you can script. Copy and paste this prompt into Claude Code to explore more options:

```
I want to customise my Claude Code status line further. Check https://code.claude.com/docs/en/statusline for examples and ideas, then suggest options I could add – like git branch, token cost, or anything else that looks useful. Let's pick one together and set it up.
```
