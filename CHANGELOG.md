# Changelog

## - 2027-01-02
### Fixed & Added
- **External Project Root Auto-Detection (`project.godot`):** Audit and readiness tools now automatically detect `project.godot` at the repository root (`.`) before falling back to `GAME/`.
- **Typed GDScript 4.4+ Audit Filtering:** Eliminated false positives on typed `Dictionary[K, V]` and `Vector2` / `Vector3` / `Vector4` receivers in `dsh_mcp_godot.py`.
- **Zero-Dependency MCP Server (`mcp_server.py`):** Added built-in stdio JSON-RPC 2.0 wrapper alongside Agent Skill (`SKILL.md`).
