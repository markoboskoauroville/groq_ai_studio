# Skill: talk-mode (Mac; local, no model, $0)

Marko, 15.11.2026 (training mode), rewritten 29.11.2026 for v22. **When:** "talk mode status", "auto send on/off", "talk mode cancel".
**What:** Talk Mode (Mantra) v22+, menu-bar app, push to talk: Space in its window records, Space again writes the words into the chosen session. ONE switch, **AUTO SEND** (on = typed and sent; off = typed only, Marko presses Return). Escape cancels a take. State in `~/Library/Application Support/Talk Mode (Mantra)/state.json` (`state` READY|RECORDING|THINKING|NO MIC|NO SESSION, `auto_send`, `plain`, `target`).
**Steps (code: ops_hands.py `chat_talkmode`):** if the app is not running, say so (never start it by myself: the star starts apps). status = state.json `plain`. The switch: read `auto_send`, only when it differs `macro ax-press "Talk Mode (Mantra)" "AUTO SEND"`, read it back (macro skill talk-auto-send). Cancel: `open -g talkmode://cancel`.
**Gone in v22:** talk mode on/off, AUTO/MANUAL, Space (Bar) Mode and their URLs; say so if asked.
