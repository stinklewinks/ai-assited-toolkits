# Blender project contract

Record the approved source path, expected Blender version, scene and view layer, owner, target camera or receiving engine, and a new deliverable path. Name the objects, collections, rigs, materials, or channels the assignment owns. Identify active unsaved work before an operation that would save or reload the editor.

## Dependencies

- Inventory linked libraries, overrides, external textures and image sequences, caches, fonts, and any scripts or add-ons the file depends on. Classify each as packed, intentionally external, or missing. Open bundled references from the copy's actual directory because relative paths are resolved from the blend file.
- Record the units and scale, axis conventions, transform and origin conventions, frame range and rate, render engine, and project color management relevant to the delivery. Preserve approved shared data and describe any local copy or override.
- Draft the versioned output location before writing. Use a separate candidate for destructive operations such as applying modifiers to an export mesh, baking rig evaluation, or repacking sources. A new file needs a clean reopen with the expected dependency paths.

For a game asset, record the target engine, accepted skeleton or asset identity, export format and preset, and which person owns import settings. Keep rig and source dependencies available alongside the engine-facing artifact.
