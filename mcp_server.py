#!/usr/bin/env python3
"""Minimal zero-dependency MCP (stdio JSON-RPC 2.0) wrapper for Godot 4 AI Toolkit Lite."""
import json
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
SCRIPTS_DIR = BASE_DIR / "scripts"


def _run_py(script_name: str, args: list[str]) -> str:
    script_path = SCRIPTS_DIR / script_name
    if not script_path.exists():
        return json.dumps({"ok": False, "error": f"Script not found: {script_name}"}, ensure_ascii=False)
    proc = subprocess.run(
        [sys.executable, str(script_path), *args],
        capture_output=True,
        text=True,
    )
    out = proc.stdout.strip() or proc.stderr.strip()
    return out if out else json.dumps({"ok": proc.returncode == 0, "returncode": proc.returncode})


TOOLS = [
    {
        "name": "godot_post_write_guard",
        "description": "Validate GDScript 2.0 (.gd) syntax, indentation and block structure after editing.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "file_path": {"type": "string", "description": "Path to the .gd file"}
            },
            "required": ["file_path"],
        },
    },
    {
        "name": "godot_static_audit",
        "description": "Run static audit across a Godot 4 project (.gd, .tscn, .tres) for broken paths, duplicate names and scene issues.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "project_dir": {"type": "string", "description": "Path to the Godot project directory"}
            },
            "required": ["project_dir"],
        },
    },
]


def handle_request(req: dict) -> dict | None:
    method = req.get("method")
    req_id = req.get("id")
    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "godot4-ai-toolkit-lite", "version": "1.0.0"},
            },
        }
    if method == "notifications/initialized":
        return None
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}}
    if method == "tools/call":
        params = req.get("params") or {}
        name = params.get("name")
        args = params.get("arguments") or {}
        if name == "godot_post_write_guard":
            text = _run_py("post_write_guard.py", [str(args.get("file_path", ""))])
        elif name == "godot_static_audit":
            text = _run_py("dsh_mcp_godot.py", ["--audit", str(args.get("project_dir", ""))])
        else:
            text = json.dumps({"ok": False, "error": f"Unknown tool: {name}"})
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {"content": [{"type": "text", "text": text}]},
        }
    if req_id is not None:
        return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Method not found: {method}"}}
    return None


def main() -> None:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError:
            continue
        resp = handle_request(req)
        if resp is not None:
            sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
