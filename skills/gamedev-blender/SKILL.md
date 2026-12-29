---
name: gamedev-blender
description: Work with Blender models, materials, rigs, shots, and engine exports using verified editor or background workflows.
---

# Blender

Read `.opencode/frameworks/blender.md` from the project when present. Otherwise read `~/.config/opencode/frameworks/blender.md`. Follow its task table to load the relevant reference.

- Identify the exact `.blend`, Blender version, scene, active view layer, source ownership, and requested output. Discover the installed `blenderMCP` tools when using the bridge and verify the actual open file with a read-only query before any mutation. Use an isolated Blender process for saved-file inspection when the bridge is unavailable or another file is open.
- Scope changes to assigned objects, collections, data, or animation channels. Preserve editable inputs and save a versioned candidate. Observe the evaluated result from the agreed view and reopen deliverables when needed for persistence or dependency checks.
- For character performance, load `character-performance` and the assigned `wi-*` skill. Follow the current shot and ownership in the Workforce record. For engine handoff, also use the relevant engine skill and verify the actual receiver.
