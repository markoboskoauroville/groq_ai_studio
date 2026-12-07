# dispatcher (Mac only): before a hand acts, take its lease

Marko, 7.12.2026: "you make distributor now, the dispatcher of work, so this collision doesn't happen ... So every time I'm working, zero collision and zero problems."

Use BEFORE any plan or step that types, clicks, brings a window forward, answers a Save/Open panel, runs Macro Recorder,
works on a shared website account (Higgsfield, Suno) or starts a long render (Google Earth, Blender, ffmpeg).

How (Dispatcher (Mantra), 127.0.0.1:8842, the shell command `dispatch`):
- One step with its lease: `dispatch with <resource> --who "Queen" --what "<step>" -- <command>` (acquire, run, always release).
- Keys: `dispatch guard-key --app "<App Name>" --activate --who "Queen" -- macro do 'Send "..."'`; keys ONLY through `macro do` (never osascript keystroke or cliclick: under the guard those are replayed into Marko's window); exit 3 = that app was not in front, nothing was sent: stop and say so. Marko's app, window and Chrome tab come back by themselves at the release.
- Save panels: `macdialog save-dialog-confirm --who "Queen" --expect-ext <ext> --name <name> --folder <dir>`; exit 8 = another worker's panel, leave it.
- Resources: higgsfield-web, suno-web, chrome-front, keyboard, save-panel, macro-recorder, gpu-render, speechify-batch, google-earth, chrome-extension-browser.
- Who holds what: `dispatch leases`. Exit 4 = timeout, nothing held: say who holds it, never force it.
- MARKO on a resource means Marko works there: wait.
- Paid or metered generation: `dispatch log <token> --service ... --kind ... --credits ... --free yes|no` before release.
Chat lines you answer yourself: "who is using the keyboard" / "what is held" -> run `dispatch leases` and read it back;
"what did we spend" -> `dispatch spending --period month`.
