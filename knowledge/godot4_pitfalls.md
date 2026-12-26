# Godot 4.8 Quick Reference & Pitfalls

1. **Type Inference (`:=`)**: Never use `var x := expr` when `expr` returns `Variant` (e.g. `dict.get()`, `Array[i]`, `load()`). Use explicit types or `var x = expr`.
2. **3D Node Properties**: `Node3D`, `MeshInstance3D`, and `Marker3D` do not have `.modulate` (use `StandardMaterial3D.albedo_color`). `Label3D` uses `.modulate`, not `.font_color`.
3. **Removed / Changed APIs**: Use `is_inside_tree()` instead of `has_tree()`, `AudioServer.is_bus_mute()` instead of `get_bus_mute()`, and pass an `Array` to `PackedStringArray(["a", "b"])`.
4. **Object.get() vs Dictionary.get()**: `Object.get(prop)` accepts only 1 argument; check `"prop" in obj` first. Two-argument `.get(key, default)` is valid only on `Dictionary`.
5. **Scene & Resource Headers (`.tscn` / `.tres`)**: `load_steps` must equal `1 + count(ext_resource) + count(sub_resource)`. Never place `Node` types (like `NavigationAgent3D`) inside `[sub_resource]`.
6. **Lifecycle Order**: Call `look_at()` only after `add_child()` (or use `look_at_from_position()`). Defer child additions inside `_ready()` via `add_child.call_deferred()`.
