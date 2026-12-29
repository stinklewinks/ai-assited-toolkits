# Unreal content pipeline

| Discipline | Native workflow and what to prove |
| --- | --- |
| Level Design | Inspect the map, levels or data layers if used, Player Start, local collision, and navigation. Traverse the intended route and the likely shortcut from the player camera. In World Partition or One File Per Actor projects, inspect affected external actor packages and loaded regions. |
| Animation | Inspect the existing Skeletal Mesh, Skeleton, animation import settings, and Animation Blueprint or Sequencer ownership. Check compatible clips and transitions. Agree on motion or notify contracts that affect gameplay before changing them. |
| Texturing | Identify the source texture, UVs, named slots, master material, and existing instances. Verify texture import settings and the actual map lighting. Use an instance for a local variant when the master exposes the required parameters. |
| VFX | Use the existing Niagara system or the project's established alternative. Trace the approved cue and validate attachment, effect lifetime, looping, cleanup, and visibility in the player camera. Check renderer, quality settings, and platform budget where required. |
| Game UI | Inspect existing UMG widgets or other project UI and its focus, input mode, and display configuration. Verify the actual HUD or menu with populated game state and the intended controls. |

## Preserve the asset chain

- Keep editable source art, import settings, generated packages, and material instances attributable to the affected game asset. Use the Editor or a supported asset workflow for binary packages, moves, and references.
- A shared Actor Blueprint can contain gameplay, animation, and effect logic. Agree on one writer per pass and a named component, graph, or parameter to change. Save, compile where appropriate, then hand off the asset.
- For generated levels, identify which actors or external packages the generator owns. Capture the baseline and scope regeneration to the requested area.

## Inspect where roles meet

| Handoff | Inspect in context |
| --- | --- |
| Level designer to gameplay | Check Player Start and possession, traversable collision and nav coverage, accepted gate or room hook, and a shortcut that could bypass the intended route. |
| Gameplay to animation | Confirm mesh and skeleton, Animation Blueprint class, cue lifetime and expected movement authority. Check transition in, interruption and transition out. |
| Texturizer to VFX | Agree on instance parameters or separate effect material. Check emissive readability under representative lighting and exposure, and persistence when a temporary effect ends. |
| VFX and UI to integration | Bind the gameplay event or state in one known place. Trigger it more than once and leave the level before it finishes to check ownership and cleanup. |

For a map dressing change, compare the same approach in the real camera with comparable lighting and game state. A viewport preview is useful for inspecting geometry and materials. Use PIE to test player-scale silhouettes, routes, contact, and a cue or HUD change.

[World Partition](https://dev.epicgames.com/documentation/unreal-engine/world-partition-in-unreal-engine) · [One File Per Actor](https://dev.epicgames.com/documentation/unreal-engine/one-file-per-actor-in-unreal-engine) · [Animation Blueprints](https://dev.epicgames.com/documentation/en-us/unreal-engine/animation-blueprints-in-unreal-engine) · [Material instances](https://dev.epicgames.com/documentation/unreal-engine/creating-and-using-material-instances-in-unreal-engine) · [Niagara](https://dev.epicgames.com/documentation/unreal-engine/overview-of-niagara-effects-for-unreal-engine?lang=en-US) · [UMG](https://dev.epicgames.com/documentation/unreal-engine/widget-blueprints-in-umg-for-unreal-engine)
