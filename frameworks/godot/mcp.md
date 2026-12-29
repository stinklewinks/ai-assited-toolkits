# Godot MCP capability and operation guide

Godot projects may use a process bridge, an editor-plugin bridge, or native tooling. Confirm which model you have before planning asset editing or gameplay proof.

| Need | Process bridge | Editor-plugin bridge |
| --- | --- | --- |
| Identify project | Pass the exact directory containing `project.godot`. Read the reported project and executable version. | Confirm the connected editor's project, active scene and version. |
| Save changes | Identify the scene or resource the operation writes on disk, and end competing writes from the editor. | Confirm whether the operation is in-memory, saved or affects the edited or running scene. |
| Run checks | Verify whether the implementation starts a game, imports, or only launches the editor. Check its output. | Confirm available run, pause, control and capture tools. Identify the game rather than the scene dock. |
| Recover | Read back affected files and open the intended scene. Check parser or import output. | Reconfirm session after reconnect, then compare the actual saved bytes with the observed scene when necessary. |

Coding-Solo's bridge documents tools such as `get_godot_version` and `get_project_info`, project launch and debug output, and specific scene operations. Read their live schemas and pass the agreed project path. An editor plugin can expose different operations. [Coding-Solo Godot MCP](https://github.com/Coding-Solo/godot-mcp)

## Native fallback

1. Use the project's configured Godot executable and version-specific CLI documentation. Resolve the project root and entry; keep imports and writes away from another active editor's dirty assets.
2. Use a read-only query or project inspection to locate resource identities. Use a visible run with the intended input for runtime evidence where the job requires it.
3. Let export, device or interactive checks stand on their own evidence. A headless bridge log should be retained with the exact checks it observed.

[Godot command-line reference](https://docs.godotengine.org/en/stable/tutorials/editor/command_line_tutorial.html) describes native operations independently of any bridge.
