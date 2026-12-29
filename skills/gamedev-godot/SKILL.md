---
name: gamedev-godot
description: Work in a Godot project using the installed MCP bridge or native Godot tooling, scenes and resources, and runtime or export checks.
---

# Godot

Read `.opencode/frameworks/godot.md` from the game workspace when present. Otherwise read `~/.config/opencode/frameworks/godot.md`. Use its task table to select the relevant project contract, gameplay, content, MCP, verification, or benchmark reference.

## Identify the bridge and project

- Read `project.godot` and the engine version. Confirm the renderer, scripting language or .NET requirements, input actions, main scene, and relevant autoloads.
- Some bridges invoke Godot processes per project path. Others attach to an editor via a plugin. For a process bridge such as Coding-Solo's, pass the exact directory containing `project.godot` and read the version and project info. For an editor plugin, verify the connected project and active scene before editing. Discover the actual tool schema, since the two connection models can expose different scene, runtime, and capture capabilities. [Coding-Solo bridge](https://github.com/Coding-Solo/godot-mcp)

## Implement

- Use native node and scene composition, resources, signals, and the project's Input Map. Reuse the existing autoloads and keep scene-specific behavior local where that fits the architecture.
- Protect packed and inherited scene structure, signal connections, exported properties, resource UIDs, and node paths that scripts depend on. If editing text scenes or resources directly, ensure the editor and bridge have no competing unsaved edits. Keep the project's tracked UID files with their owning assets.
- After script or scene changes, verify parser and import results. Reload the changed scene or resource and inspect its references. For C#, use the version-matched .NET editor and existing solution or build workflow.

## Verify

- Run the project main scene for normal flow. Launch a specific scene only when the brief calls for a focused check. Read the debugger or runtime output and confirm the expected scene loaded. Headless import or logic checks cover the conditions they exercise. Use a visible run for rendering, input, camera, or audio acceptance.
- Use the project's selected export preset and version-matched templates to produce a candidate when required. Launch the exported game to check the real main scene, input actions, and resource loading. [Godot command-line and export reference](https://docs.godotengine.org/en/stable/tutorials/editor/command_line_tutorial.html)
- If the bridge can launch Godot but cannot drive player input, use supported project tests where they fit. Record the exact interactive actions still needed for a playtest.
