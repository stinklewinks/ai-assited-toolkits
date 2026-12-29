# Godot verification and exports

1. **Parse, import, and reload.** Use the target engine executable and check editor import or parser output. For .NET projects, verify the project build as well. Reopen affected scenes or resources and inspect signal connections, exported properties, and asset resolution.
2. **Run the intended entry.** Use the project main scene for a normal player flow and the focused scene for an isolated check. Record which you ran. Read the debugger or runtime logs and use a visible run for camera, controls, rendering, audio, and gameplay feedback. A headless import or a successful launch confirms only its own checks.
3. **Automate repeatable behavior.** Use an existing test addon or project runner if available. Verify the actual launch binary and supported flags with that executable and its version's command-line documentation.
4. **Export the candidate.** Confirm the preset, version-matched templates, target and inclusion rules. Use a scoped output location. Launch the exported game to prove its real entry, resource loading, input and platform behavior. Use the target runtime log for discrepancies.

| Symptom | First comparison |
| --- | --- |
| Wrong scene or resource | Main scene UID or path, project directory, imported references, and whether the editor reopened the intended scene |
| Editor sees different state from disk | Dirty scene tabs, a parallel bridge or import process, or a changed inherited resource |
| Effect works in one project or target only | Active renderer and device, shader capabilities, export platform, and actual settings |
| Works in editor but fails in export | Selected preset, resource filters, export template version, loading paths, and target dependencies |

## Native runner examples

Use the matching editor binary and confirm supported flags with its `--help`. Example PowerShell for a Godot 4 version that exposes these flags:

```powershell
& $godot --headless --path $projectPath --import
& $godot --path $projectPath
& $godot --headless --path $projectPath --export-release $presetName $absoluteArtifactPath
```

The first command waits for import and exits. The second runs the project using the configured main scene. The third requires a named preset, installed target templates and an existing output directory. Use a scratch output directory for checks, then launch the resulting artifact. Keep the command, return status, log and artifact tied to the run. A process that exits successfully has not necessarily exercised the relevant player action.

When checking .NET or mobile targets, record the actual editor, build prerequisites and platform you ran. Use the project's current command and device workflow when it defines additional flags or steps.

[Godot command-line reference](https://docs.godotengine.org/en/stable/tutorials/editor/command_line_tutorial.html) · [Exporting projects](https://docs.godotengine.org/en/stable/tutorials/export/exporting_projects.html)
