# Unity project contract

## Capture the project and the chosen run path

| Contract field | Evidence |
| --- | --- |
| Editor and packages | `ProjectSettings/ProjectVersion.txt`, current package manifest and lockfile, confirmed editor instance |
| Runtime entry | Build profile or scene list, first scene, additive or bootstrap flow and actual Game View |
| Input | Project input backend, enabled action maps and schemes, event system, test device or pointer |
| Presentation | Pipeline and renderer selected by project and camera, prefab or view owner, and UI toolkit |
| Data and service environment | Rule owner, data source, local save or online module, test environment permissions |
| Output | Profile, device or player target and exact artifact, when requested |

For Trivia! Royale, the observed checkout declares Unity `6000.6.9f1`, URP `17.6.0` and Input System `1.20.1`. The scene list begins at `Assets/Scenes/MainMenu.unity`. Verify the current values and mode launch route. Editor tests for a guest or practice run and a linked service must state which path ran.

## Asset and source-control boundaries

- Preserve `.meta` identity for moves and migration. Record the prefab asset, variant, override or scene instance the change owns. A theme or atlas consumed by multiple scenes needs a representative coverage list.
- Keep editable authoring source, imported assets and package settings attributable to the same feature. Confirm they appear in the intended assembly, render path and player scene after reimport.
- Respect existing project and team conventions for generated caches, test artifacts and build output. Route gameplay, test, editor and package code through the existing assembly boundaries.
- Preserve source references when changing already serialized fields or Unity object types. Check an existing saved scene or prefab after reload and reopen. [Unity serialization rules](https://docs.unity.com/en-us/engine/6000.0/manual/programming-environment/code-reload-serialization/script-serialization/rules)
