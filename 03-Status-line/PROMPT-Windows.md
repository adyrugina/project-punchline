---
title: "Prompt: Status Line (Windows)"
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

I'm on Windows. Create `~/.claude/statusline-command.ps1` with this content:

```powershell
$data = $input | Out-String | ConvertFrom-Json
$model = $data.model.display_name
$used = $data.context_window.used_percentage
if ($null -eq $used) { $used = 0 }
$pct = [math]::Round($used)
$window = $data.context_window.context_window_size
if ($null -eq $window) { $window = 200000 }
$ESC = [char]27

# Dynamic thresholds based on context window size
if ($window -ge 1000000) {
    # 1M window: sweet spot is ~10-15%, danger at 30%
    $warn = 10
    $danger = 30
} else {
    # 200K window: classic 30-40% rule
    $warn = 30
    $danger = 60
}

if ($pct -le $warn) {
    $pct_str = "$pct%"
} elseif ($pct -le $danger) {
    $pct_str = "${ESC}[38;5;208m$pct%${ESC}[0m"
} else {
    $pct_str = "${ESC}[31m$pct%${ESC}[0m"
}
Write-Host "$model | context: $pct_str"
```

Add this to `~/.claude/settings.json` (merge with existing settings if the file already exists), replacing `YOUR-USERNAME` with the actual current user's Windows username:

```json
{
  "statusLine": {
    "type": "command",
    "command": "powershell -NoProfile -File C:/Users/YOUR-USERNAME/.claude/statusline-command.ps1"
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
