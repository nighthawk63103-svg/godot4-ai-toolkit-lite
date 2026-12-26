---
name: godot4-ai-toolkit-lite
description: Godot 4.x AI Toolkit Lite (Free edition) - GDScript static pre-compiler and AI agent skill: static code/scene linter and auto-fixer (.gd/.tscn/.tres), runtime log error extractor, and Blender .glb 3D asset generator, zero external Python dependencies.
---

# Godot 4.8 AI Workflow Toolkit

All-in-one skill for building, auditing, debugging, and generating 3D assets for Godot 4.8 projects. See `knowledge/godot4_pitfalls.md` for core Godot 4.8 rules.

## 1. Static Code & Scene Guard (`scripts/dsh_mcp_godot.py`, `scripts/post_write_guard.py`)
- Audits `.gd`, `.tscn`, and `.tres` files for Godot 4.8 pitfalls: `var :=` type inference from `Variant`, `modulate` on `Node3D`, `font_color` on `Label3D`, two-argument `Object.get()`, nodes inside `[sub_resource]`, duplicate `class_name`/`func`, unbalanced brackets, and wrong `load_steps`.
- Run audit: `python3 scripts/dsh_mcp_godot.py --audit GAME`
- Auto-fix indentation & `load_steps`: `python3 scripts/post_write_guard.py <FILE.gd>` and `python3 scripts/dsh_mcp_godot.py --fix-load-steps <FILE.tscn>`

## 2. Runtime Log Debugger (`scripts/dsh_mcp_godot.py --bugs`)
- Extracts only fresh `ERROR`, `SCRIPT ERROR`, and `[WARN_DEAD_FEATURE]` entries after the latest `[BOOT]` marker from runtime logs.
- Run debugger: `python3 scripts/dsh_mcp_godot.py --bugs`

## 3. Blender 3D `.glb` Generator (`scripts/dsh_mcp_blender.py`)
- Scaffolds parametric Blender Python generator scripts and exports valid binary `.glb` 2.0 models (includes stdlib-only GLB fallback if `numpy` is missing).
- Check Blender: `python3 scripts/dsh_mcp_blender.py --check`
- Scaffold & build: `python3 scripts/dsh_mcp_blender.py --scaffold <name>` then `python3 scripts/dsh_mcp_blender.py --script <gen.py> --out <model.glb>`

## 4. Anti-Loop & Token Guardrails
- **3-Attempt Circuit Breaker:** If the same `SCRIPT ERROR` or audit rule fails 3 times in a row on the same file, STOP immediately, report the exact file/line and root cause to the user, and do not retry blindly.
- **Windowed File Reads:** Never read `.gd` files longer than 150 lines in full; read only a `±40` line window around the target function or error line.
- **Single-File Verification:** After editing a `.gd` file, run `python3 scripts/post_write_guard.py <FILE.gd>` and `python3 scripts/dsh_mcp_godot.py --audit <FILE.gd>` instead of re-auditing the entire project on every minor edit.
