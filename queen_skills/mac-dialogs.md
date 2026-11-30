# Skill: mac-dialogs, Save and Open dialogs (Mac only)

Marko, 30.11.2026: "create macros to click 'Save' on the save dialog, open on the open dialog, so there is no need for my interaction."

**When:** a Save or Open dialog raised by your own task is on screen (or will be in a moment) and he, or the task, says
"click save on the save dialog", "choose this file in the open dialog", "upload these files" while the file window is up.
**How:** the chat sentence is answered locally, no model, $0. App = Chrome unless the sentence names Firefox, TextEdit or Safari.
- `click save on the Chrome save dialog to ~/Downloads/x as take one.mp4`  (folder and name are optional; give the folder)
- `choose "/full/path/a.mp3" and "/full/path/b.mp3" in the open dialog`  (several files: one folder; quote paths with commas)
Routes: `POST /api/dialog/save {"app","folder","name"}`, `POST /api/dialog/open {"app","paths":[...]}`,
`GET /api/dialog/state?kind=save|open&app=Google Chrome`. Behind them `macdialog` (macro skills `save-dialog-confirm`,
`open-dialog-choose`): Accessibility reads, Macro Recorder clicks and types under the input guard.
**Check:** only `SAVED: <path>` proves a save; `DIALOG_CLOSED` means no folder was given, so look for the file yourself.
`OPENED` means the panel took the files: read the page or app back. Report the status word and the path as the tool said it.
**Traps:** it never overwrites (an existing name becomes "name 2.ext": tell him the new name). `BLOCKED` = another question is
on screen (permission, password, delete, "which extension?", "Upload 4 files to this site?"): leave it and tell him.
`NO_DIALOG` = nothing was touched. After `FAILED` look with the state route; never press again blindly. `ABORTED` = Marko took
over: stop. Never answer a dialog that your task did not raise, and never run it as a watcher.
