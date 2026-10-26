"""Local presentation editor: serve this folder and save only its workflow model."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import tempfile
import threading
import webbrowser
from urllib.request import urlopen
from datetime import datetime, timezone
from uuid import uuid4

ROOT = Path(__file__).resolve().parent
MODEL_FILE = ROOT / "workflow-data.js"
LOCK = threading.Lock()
MAX_BYTES = 2_000_000
ID_PATTERN = re.compile(r"[a-z][a-z0-9_-]{0,99}\Z")
SCALAR_FIELDS = ("title", "short", "location", "description", "trigger", "question", "inspect", "ask", "action", "wait", "escalate", "example", "confirm")
ARRAY_FIELDS = ("read", "contacts", "writes", "notAllowed")
PAGE_FIELDS = ("title", "accent", "intro", "note", "agentName", "agentDescription", "agentCaption", "footer", "footerNote")
BLOCKS = {"trigger", "agent", "read", "ask", "action", "wait", "resume", "handover"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def text(value, label, required=False):
    require(isinstance(value, str) and len(value) <= 20_000, f"{label} must be text under 20,000 characters.")
    if required:
        require(bool(value.strip()), f"{label} is required.")


def safe_id(value):
    return isinstance(value, str) and bool(ID_PATTERN.fullmatch(value)) and value not in {"__proto__", "prototype", "constructor"}


def validate(model):
    require(isinstance(model, dict) and type(model.get("schemaVersion")) is int and model["schemaVersion"] == 1, "Unsupported workflow format.")

    def safe_keys(value):
        if isinstance(value, dict):
            for key, child in value.items():
                require(key not in {"__proto__", "prototype", "constructor"}, "Unsupported workflow property.")
                safe_keys(child)
        elif isinstance(value, list):
            for child in value:
                safe_keys(child)

    safe_keys(model)
    text(model.get("revision"), "Project version", True)
    page = model.get("page")
    require(isinstance(page, dict), "Page text is missing.")
    for key in PAGE_FIELDS:
        text(page.get(key), f"Page {key}")
    scopes = model.get("scopes")
    stages = model.get("stages")
    require(isinstance(scopes, dict) and len(scopes) <= 300, "Use at most 300 scopes.")
    require(isinstance(stages, list) and len(stages) <= 100, "Use at most 100 stages.")
    for identifier, scope in scopes.items():
        require(safe_id(identifier) and isinstance(scope, dict), "Invalid scope.")
        for key in SCALAR_FIELDS:
            text(scope.get(key), f"Scope {key}", key in {"title", "short"})
        require(scope.get("status") in {"pending", "discussed"}, "Invalid scope status.")
        for key in ARRAY_FIELDS:
            values = scope.get(key)
            require(isinstance(values, list) and len(values) <= 100, f"Invalid {key} list.")
            for value in values:
                text(value, key)
        if "diagram" in scope:
            diagram = scope["diagram"]
            require(isinstance(diagram, dict), "Invalid diagram.")
            hidden = diagram.get("hidden", [])
            require(isinstance(hidden, list) and all(k in BLOCKS for k in hidden), "Invalid hidden diagram element.")
            titles = diagram.get("titles", {})
            require(isinstance(titles, dict), "Invalid diagram titles.")
            for key, value in titles.items():
                require(key in BLOCKS, "Invalid diagram title.")
                text(value, "Diagram title")
            extra = diagram.get("extra", [])
            require(isinstance(extra, list) and len(extra) <= 50, "Use at most 50 added diagram elements.")
            seen = set()
            for node in extra:
                require(isinstance(node, dict) and safe_id(node.get("id")) and node["id"] not in seen, "Invalid diagram element.")
                seen.add(node["id"])
                text(node.get("title"), "Diagram title", True)
                text(node.get("body"), "Diagram body")
                require(node.get("tone") in {"neutral", "agent"}, "Invalid diagram style.")
    identities = set()

    def identity(value):
        require(safe_id(value) and value not in identities, "Step and stage identifiers must be unique.")
        identities.add(value)

    for stage in stages:
        require(isinstance(stage, dict), "Invalid stage.")
        identity(stage.get("id"))
        text(stage.get("title"), "Stage title", True)
        text(stage.get("caption", ""), "Stage description")
        text(stage.get("rule", ""), "Operating rule")
        rows = stage.get("rows")
        require(isinstance(rows, list) and len(rows) <= 200, "Use at most 200 steps per stage.")
        for row in rows:
            require(isinstance(row, dict), "Invalid step.")
            identity(row.get("id"))
            for key in ("title", "role", "body"):
                text(row.get(key), f"Step {key}", key == "title")
            text(row.get("conditional", ""), "Step condition")
            text(row.get("returnText", ""), "Return label")
            if "notes" in row:
                text(row["notes"], "Meeting notes")
            if row.get("scope"):
                require(isinstance(row["scope"], str) and row["scope"] in scopes, "A step connects to a missing scope.")
            paths = row.get("fork", [])
            require(isinstance(paths, list) and len(paths) <= 12, "Use at most 12 decision paths.")
            for path in paths:
                require(isinstance(path, dict), "Invalid decision path.")
                text(path.get("title"), "Path title", True)
                text(path.get("body", ""), "Path description")
                text(path.get("linkText", ""), "Path link label")
    for stage in stages:
        for row in stage["rows"]:
            if row.get("returnTo"):
                require(isinstance(row["returnTo"], str) and row["returnTo"] in identities, "A return link points to a missing step.")
            for path in row.get("fork", []):
                if path.get("link"):
                    require(isinstance(path["link"], str) and path["link"] in identities, "A decision path points to a missing step.")
    return model


def read_model():
    source = MODEL_FILE.read_text(encoding="utf-8").strip()
    prefix = "window.WASEL_WORKFLOW = "
    require(source.startswith(prefix) and source.endswith(";"), "The project data file could not be read.")
    value = source[len(prefix):-1].strip()
    if value.startswith("JSON.parse(") and value.endswith(")"):
        value = json.loads(value[len("JSON.parse("):-1])
    return validate(json.loads(value))


def save_model(model):
    model["revision"] = uuid4().hex
    data = json.dumps(model, ensure_ascii=False, indent=2, allow_nan=False)
    encoded = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    output = f"window.WASEL_WORKFLOW = JSON.parse({encoded});\n"
    history = ROOT / ".history"
    history.mkdir(exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    (history / f"workflow-{stamp}.js").write_bytes(MODEL_FILE.read_bytes())
    temporary = None
    try:
        with tempfile.NamedTemporaryFile("w", dir=ROOT, prefix=".workflow-", suffix=".tmp", encoding="utf-8", delete=False) as stream:
            temporary = Path(stream.name)
            stream.write(output)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, MODEL_FILE)
    finally:
        if temporary and temporary.exists():
            temporary.unlink()
    return model["revision"]


class EditorHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        super().end_headers()

    def send_json(self, status, value):
        output = json.dumps(value).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(output)))
        self.end_headers()
        self.wfile.write(output)

    def valid_host(self):
        return self.headers.get("Host") in {f"127.0.0.1:{self.server.server_port}", f"localhost:{self.server.server_port}"}

    def do_GET(self):
        if not self.valid_host():
            self.send_json(403, {"error": "Open the local editor address."})
            return
        if self.path == "/api/editor-status":
            try:
                with LOCK:
                    self.send_json(200, {"editor": True, "revision": read_model()["revision"]})
            except (ValueError, OSError, TypeError):
                self.send_json(500, {"error": "The project data file could not be read."})
            return
        super().do_GET()

    def do_POST(self):
        if not self.valid_host():
            self.send_json(403, {"error": "Open the local editor address."})
            return
        if self.path != "/api/workflow":
            self.send_json(404, {"error": "Unknown editor action."})
            return
        origin = self.headers.get("Origin")
        allowed = {f"http://127.0.0.1:{self.server.server_port}", f"http://localhost:{self.server.server_port}"}
        if self.headers.get("X-WASEL-Editor") != "1" or (origin and origin not in allowed):
            self.send_json(403, {"error": "Save from the local editor interface."})
            return
        if self.headers.get_content_type() != "application/json":
            self.send_json(400, {"error": "Expected a workflow backup."})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            require(0 < length <= MAX_BYTES, "Choose a workflow under 2 MB.")
            def reject_constant(value):
                raise ValueError("Invalid numeric value.")
            model = validate(json.loads(self.rfile.read(length), parse_constant=reject_constant))
            with LOCK:
                current = read_model()
                if self.headers.get("If-Match") != current["revision"]:
                    self.send_json(409, {"error": "The project changed since this page loaded. Download your draft or reload before saving."})
                    return
                revision = save_model(model)
            self.send_json(200, {"saved": True, "revision": revision})
        except (ValueError, TypeError, KeyError, RecursionError):
            self.send_json(400, {"error": "The workflow is invalid or has a broken connection. The project file was not changed."})
        except OSError:
            self.send_json(500, {"error": "The project file could not be written. Your browser draft is retained."})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8766)
    parser.add_argument("--open-browser", action="store_true", help="Open the editor, or reuse an existing local editor.")
    args = parser.parse_args()
    if args.open_browser:
        try:
            with urlopen(f"http://127.0.0.1:{args.port}/api/editor-status", timeout=1) as response:
                existing = json.load(response)
            if existing.get("editor") is True:
                webbrowser.open(f"http://127.0.0.1:{args.port}/")
                raise SystemExit(0)
        except (OSError, ValueError):
            pass
    with ThreadingHTTPServer(("127.0.0.1", args.port), EditorHandler) as server:
        print(f"Workflow editor: http://127.0.0.1:{server.server_port}/", flush=True)
        if args.open_browser:
            webbrowser.open(f"http://127.0.0.1:{server.server_port}/")
        server.serve_forever()
