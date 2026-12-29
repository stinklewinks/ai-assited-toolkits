# Blender MCP and background operation

Use the configured `blenderMCP` server when OpenCode exposes it. Inspect the actual tool schema and choose a narrow read operation. Report the attached Blender version, full file path or verified instance, scene, view layer, mode, selection, active camera, and frame range as relevant. Compare the file to the approved source using a full path. An untitled scene can only be the target when the brief explicitly assigns it.

If a read needs Blender Python, inspect only the minimum view or data needed. Before a write, confirm object and datablock ownership, save a separate candidate if appropriate, and recheck the target after reconnecting. Leave the user's active file loaded unless they explicitly request a different one. If a tool times out after a write request, inspect the result before retrying.

## Local alternative

Use a separate Blender process with the matching version and a trusted scene. From the WI Game Development workspace, the existing `Workforce/inspect_scene.py` can inventory a scene or sample evaluated object and bone tracks. Run it against an absolute source path (or from the project root) and use a new output directory. Background inspection covers scene facts and evaluated transforms. It cannot establish viewport or final-camera appearance on its own. [Blender command-line arguments](https://docs.blender.org/manual/en/5.0/advanced/command_line/arguments.html)
