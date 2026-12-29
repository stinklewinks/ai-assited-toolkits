# Unity content pipeline

| Discipline | Native workflow and what to prove |
| --- | --- |
| Level Design | Work in the intended scene or prefab instance, including additive scenes where used. Verify object references, spawn, collision, camera, navigation or tile boundaries, and the real bootstrap or build scene list. |
| Animation | Inspect the imported rig and Avatar where applicable, clips, Animator Controller or Timeline, transitions, and parameter names. Keep motion and visualization aligned with the gameplay event contract. |
| Texturing | Preserve asset paths and `.meta` identity. Agree on renderer, shader family, material slots, sRGB or data settings, texture type, normal maps, sprite atlas, and target compression. Review the asset in Game View at its intended size. |
| VFX | Confirm the active render pipeline and installed effect packages. Use the project's particle, effect graph, renderer or view-code path. Check overlapping cues, cleanup, and visibility in the rendered game on affected renderers or quality settings. |
| Game UI | Follow the project's uGUI or UI Toolkit setup. Verify safe area, resolution and scale, UI input and focus, populated view states, and actual touch or gamepad when required. |

## Preserve scene and prefab data

- Use asset moves that preserve `.meta` files and serialized GUID references. Keep manually authored settings separate from disposable cache or generated output.
- Inspect the prefab asset, instance overrides, and variants before applying a change. Save only the scenes or prefab assets assigned in the brief. Confirm actual reference wiring by reopening.
- Give shared assets or view scripts one writer at a time. If the effect is implemented in C#, the VFX owner owns the cue rendering and the gameplay owner still decides the result.

## Inspect where roles meet

| Handoff | Inspect in context |
| --- | --- |
| Level designer to gameplay | Scene entry, spawn and collision, prefab overrides that change movement, and scene load or unload behavior |
| Gameplay to animation | Runtime Animator parameter or view event, clip and transition owner, cancellation, and whether root motion is in the gameplay contract |
| Texturizer to integration | Source texture, assigned material and shader, atlas or sprite import, target platform overrides, and appearance under the real camera |
| VFX and UI designers to integration | One result or cue binding, view and render path, modal or input interruption, effect cleanup and active device accessibility settings when scoped |

For a UI pass, capture the normal path with realistic copy, counts and visible errors. Check the existing HUD data and input contracts. If the same asset feeds a menu and a scene using a different URP renderer, test both consumers when the changed import or shader is shared.

[Asset metadata](https://docs.unity.com/en-us/engine/6000.0/manual/assets-and-media/import-assets/asset-metadata) · [Prefab overrides](https://docs.unity.com/en-us/engine/6000.0/manual/working-with-gameobjects/prefabs/override/prefab-instance-overrides) · [Unity UI systems](https://docs.unity.com/en-us/engine/6000.0/manual/uitoolkits)
