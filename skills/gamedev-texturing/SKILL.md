---
name: gamedev-texturing
description: Texture characters, props, environments, or atlased models against established art direction and target engine import settings.
---

# Texturing and materials

- Verify the target asset, UVs, slots, scale, and the project's renderer. Inspect existing source texture files and engine material setup. Match the approved palette, surface style, and texture budget, including shared atlases and naming conventions.
- Keep UV, topology, shared material, and atlas changes scoped to the brief. For a local variant, prefer a project-native instance or localized texture assignment where possible. Preserve unrelated uses of shared assets and their import settings.
- Use the target engine's expected channels, color spaces, normal-map convention, compression, and mip behavior for the installed renderer. Record intentional deviations and retain editable source or bake settings needed to reproduce the result.
- Verify in the game with representative lighting, distance, and camera angle. Check seams, bleeding, readability, and the impact on other users of a shared atlas or material. Record measurements if the brief sets a performance or memory budget.
- Hand off editable source, runtime assets, slot bindings, any material parameters Integration must set, and matching before-and-after views when available.
