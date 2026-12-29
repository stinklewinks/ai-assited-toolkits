# Godot content pipeline

| Discipline | Native workflow and what to prove |
| --- | --- |
| Level Design | Work in the target packed or inherited scene. Inspect instancing, collision, navigation, tile or grid setup, spawn and cameras. Walk the intended path in the relevant 2D or 3D view. |
| Animation | Inspect AnimationPlayer, AnimationTree if used, imported skeleton and tracks, process mode, and animation paths. Verify transitions, blends, looping and cancellation under game control. |
| Texturing | Keep editable artwork and imported resource settings connected. Verify UVs, material slots, sampler and compression settings, and the actual renderer. Use the project's 2D or 3D material conventions. |
| VFX | Use a renderer-supported particle, shader or scene setup in the project. Exercise the cue in the runtime scene with overlapping triggers and cleanup. Check platform or renderer limits before selecting a new effect technique. |
| Game UI | Follow the Control tree, container or anchor layout, themes, focus neighbors, and project stretch settings. Test populated and interactive states at the intended sizes and input devices. |

## Preserve scene and import identity

- Keep node paths, signals, subresources, inherited scenes, and resource references intact. When saved resources use UIDs and the engine generates tracked UID sidecars, retain them with the corresponding sources. Move resources through a workflow that updates references and verify the result after reload.
- Keep edit-ready source and expected import settings. Verify affected inherited or instanced scenes after reimport. Avoid concurrent edits to the same open scene from a headless process and the editor.
- Imported assets and scenes may have different ownership from the wrapper scene. Apply project-specific edits to the intended source, import settings, or authored scene layer so later reimports preserve the change.

## Inspect where roles meet

| Handoff | Inspect in context |
| --- | --- |
| Level designer to gameplay | Packed scene root, node paths or groups expected by game scripts, collision and navigation, and placement at the normal entry |
| Gameplay to animation | AnimationPlayer tracks or AnimationTree parameters, transition and interruption timing, which transform movement owns |
| Texturizer to integration | Editable artwork, runtime import, UV or sprite region, and shared Material or Resource users after reimport |
| VFX and UI to integration | Trigger lifetime, scene cleanup, active renderer, and readability under the target viewport and Control layout |

When a material or theme is shared, test more than one instance after the change. For Compatibility projects, inspect renderer support before selecting an effect technique, then check it at the intended camera distance and quality in a visible player run. [Renderer capabilities](https://docs.godotengine.org/en/stable/tutorials/rendering/renderers.html)

[Godot import process](https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/import_process.html) · [ResourceUID](https://docs.godotengine.org/en/stable/classes/class_resourceuid.html) · [AnimationTree](https://docs.godotengine.org/en/stable/tutorials/animation/animation_tree.html)
