---
description: Run a read-only preflight for the selected engine project or Blender file.
agent: gamedev-architect
---

Check the engine project or Blender file described by $ARGUMENTS. For Blender, load `gamedev-blender` and verify the actual open file and scene. If the argument is empty, detect the engine from this workspace and stop if the intended target is ambiguous.

Load `gamedev-mcp` and the matching engine skill. Inspect the current workspace and use a read-only MCP query. Return the exact project, version, map or scene if available, server or instance, capabilities needed for the next step, and anything that remains unverified. Do not launch gameplay, change the editor, or edit configuration during this preflight.
