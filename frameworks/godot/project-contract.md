# Godot project contract

| Contract field | Evidence |
| --- | --- |
| Engine and language | Exact directory with `project.godot`, executable version, standard or .NET editor, installed export templates if relevant |
| Runtime entry | Resolve `run/main_scene` and follow autoloads and scene changes. Identify focused scene entry separately. |
| Scene ownership | Resource path or UID, packed or inherited scene, and script and node owners |
| Input, screen and renderer | Input Map actions, active viewport and rendering method, relevant pointer, keyboard or controller |
| Saved data | Current data owner, user-data location when needed for tests, and expected reset behavior |
| Outputs | Executable, export preset, declared target and scoped destination |

For NumberFall, `project.godot` observed during authoring records a UID main scene and Godot 4.4 feature tags with Compatibility. Match that UID to the scene in the checkout and verify the installed editor before launching. In Hackermans the entry is a direct `res://demo.tscn` reference, with different feature tags.

## Track native resource identity

- Keep `project.godot`, project source, scenes, resources and the version's tracked import or UID metadata with their owning files. The `.godot/` directory is project cache data. Follow the existing repository conventions for generated data and export files. [Godot version control guidance](https://docs.godotengine.org/en/stable/tutorials/best_practices/version_control_systems.html)
- Use editor-supported resource moves or verify that a scripted move updated path, UID and dependent references. If a path is embedded in scripts or an export list, check that consumer explicitly.
- Identify what may change when importing assets or running project code. Avoid competing editor writes. For repeatable runs, use a project snapshot and approved save profile where the target scenario can persist data.
