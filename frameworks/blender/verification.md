# Blender verification

| Check | Evidence |
| --- | --- |
| Baseline | Full source path, version, scene, view layer, assigned objects, frame and camera |
| Saved candidate | Exact saved path, clean reopen, resolved textures and libraries, the assigned objects and actions |
| Visual result | Matched viewport or render views at agreed scale and sampled frames, including edge cases |
| Animation | Evaluated poses and contacts, clip or action and slot, FPS, range, root motion or in-place behavior |
| Asset interchange | Export format and settings, actual receiver import or reimport, dimensions, orientation, surfaces, and clip playback |

Check the saved candidate in a separate process when persistence or external dependencies matter. Use a representative render or approved camera preview for visible changes and compare the same frames and angles. Use samples or measured motion evidence only for what was actually evaluated. For an asset going to a game, exercise it in the receiving project and report separately which checks ran there.

Return versioned source and deliverables, settings required to reproduce the handoff, observed evidence, and any unresolved item with its owner.
