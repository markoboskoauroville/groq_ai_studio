"""Native macOS Save and Open dialogs (30.11.2026, Mac only). Marko: "create macros to click 'Save' on the save dialog,
open on the open dialog, so there is no need for my interaction."

    POST /api/dialog/save  {app?, folder?, name?, timeout?}      -> {ok, status, detail, ...}
    POST /api/dialog/open  {app?, paths: [...], timeout?}        -> {ok, status, detail, ...}
    GET  /api/dialog/state?kind=save|open&app=                   read only
Hands: MACRO_SKILLS tools/macdialog.py (actions save-dialog-confirm, open-dialog-choose; Macro Recorder clicks and types).
Chat (local, no model, $0): "click save on the Chrome save dialog to ~/Downloads as take.mp4",
'choose "/full/path.mp3" in the open dialog'. Only a Save or Open panel is ever touched, once per request: no watching.
"""
import json
import os
import re
import shutil
import subprocess
import sys

from flask import jsonify, request

TOOL = os.path.expanduser("~/Developer/MACRO_SKILLS/tools/macdialog.py")
APPS = {"chrome": "Google Chrome", "firefox": "Firefox", "textedit": "TextEdit", "safari": "Safari"}


def _python():
    """The first python3 that has pyobjc (Queen's own venv has none)."""
    for p in (os.path.expanduser("~/.pyenv/shims/python3"), "/opt/homebrew/bin/python3", shutil.which("python3")):
        if p and os.path.exists(p) and subprocess.run([p, "-c", "import ApplicationServices, AppKit"],
                                                      capture_output=True).returncode == 0:
            return p
    raise RuntimeError("no python3 with pyobjc found")


def run_tool(command, args, app="Google Chrome", timeout=20, paths=()):
    cmd = [_python(), "-I", TOOL, command, "--json", "--app", str(app), "--timeout", str(float(timeout))]
    r = subprocess.run(cmd + list(args) + (["--"] + list(paths) if paths else []), capture_output=True, text=True,
                       timeout=float(timeout) + 120)
    try:
        out = json.loads(r.stdout.strip().splitlines()[-1])
    except Exception:
        out = {"status": "FAILED", "detail": (r.stderr.strip() or r.stdout.strip() or "macdialog failed")[:400]}
    out["ok"] = r.returncode == 0
    return out


def save(app="Google Chrome", folder=None, name=None, timeout=20):
    args = (["--folder=" + folder] if folder else []) + (["--name=" + name] if name else [])
    return run_tool("save-dialog-confirm", args, app, timeout)


def choose(paths, app="Google Chrome", timeout=20):
    return run_tool("open-dialog-choose", [], app, timeout, paths)


def register(app):
    @app.post("/api/dialog/save")
    def dialog_save():
        d = request.get_json(silent=True) or {}
        return jsonify(save(d.get("app") or "Google Chrome", d.get("folder"), d.get("name"), d.get("timeout") or 20))

    @app.post("/api/dialog/open")
    def dialog_open():
        d = request.get_json(silent=True) or {}
        paths = d.get("paths") or ([d["path"]] if d.get("path") else [])
        if not paths:
            return jsonify(ok=False, error="paths is required"), 400
        return jsonify(choose([str(p) for p in paths], d.get("app") or "Google Chrome", d.get("timeout") or 20))

    @app.get("/api/dialog/state")
    def dialog_state():
        kind = "open" if request.args.get("kind") == "open" else "save"
        return jsonify(run_tool(kind + "-dialog-state", [], request.args.get("app") or "Google Chrome", 3))


_STOP = r"(?=\s*,|\s+(?:as|named?|with name)\b|\s+(?:in|on)\s+(?:the\s+)?(?:google\s+)?(?:chrome|firefox|textedit|safari|save|open|file|upload)\b|[.!]?\s*$)"
_PATH = r'"([^"]+)"|((?:~/|/)[^,"]*?)(?=\s+(?:and\s+)?(?:~/|/)|\s*,|\s+(?:in|on)\s+(?:the\s+)?(?:google\s+)?(?:chrome|firefox|textedit|safari|open|file|upload)\b|[!]?\s*$)'


def parse(text):
    """-> None, or ("save", app, folder, name) / ("open", app, paths). Only an order that names a dialog."""
    t = (text or "").strip().replace("“", '"').replace("”", '"')
    m = re.match(r"(?:queen[,:]?\s+)?(?:please\s+)?(click|press|hit|confirm|choose|pick|select|open|attach|upload)\b", t, re.I)
    if not m or len(t) > 1500:
        return None
    bare = re.sub(r'"[^"]*"|(?:~/|/)\S+', " ", t).lower()
    if not re.search(r"\b(dialog(?:ue)?|panel|file picker|file window)\b", bare):
        return None
    found = re.search(r"\b(chrome|firefox|textedit|safari)\b", bare)
    app = APPS[found.group(1)] if found else "Google Chrome"
    verb = m.group(1).lower()
    if verb in ("click", "press", "hit", "confirm") and re.search(r"\bsave\b", bare):
        folder = re.search(r'(?:\bfolder\b|\bto\b|\binto\b)\s*:?\s*(?:"([^"]+)"|((?:~|/)[^,"]*?)' + _STOP + ")", t, re.I)
        name = re.search(r'\b(?:as|named|name)\b\s*:?\s*(?:"([^"]+)"|([^,"/]+?)' + _STOP.replace(r"(?:as|named?|with name)", r"(?:to|into|folder)") + ")", t, re.I)
        pick = lambda x: (x.group(1) or x.group(2)).strip() if x else None  # noqa: E731
        return ("save", app, pick(folder), pick(name))
    if re.search(r"\b(open|file|upload)\b", bare):
        paths = [(a or b).strip() for a, b in re.findall(_PATH, t, re.I) if (a or b).strip().startswith(("/", "~/"))]
        if paths:
            return ("open", app, paths)
    return None


def chat_dialog_command(text):
    """Local chat command; None when the sentence is not an order about a Save or Open dialog."""
    if sys.platform != "darwin":
        return None
    p = parse(text)
    if not p:
        return None
    r = save(p[1], p[2], p[3]) if p[0] == "save" else choose(p[2], p[1])
    return f"{r.get('status')}: {r.get('detail')}"
