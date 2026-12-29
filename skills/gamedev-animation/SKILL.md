---
name: gamedev-animation
description: Design and verify animation clips, state transitions, timing, rig compatibility, and motion driven by gameplay inputs or states.
---

# Animation

- Confirm the approved target, motion reference, camera, runtime skeleton or hierarchy, scale, orientation, and intended movement owner. For an existing asset, capture its working pose and transition before changing it.
- Build clips, curves, blends, transitions, and scoped rig adjustments in the project’s native pipeline. Preserve skeleton compatibility and exported names. Keep source editable. Use existing animation tooling and graph conventions before introducing a dependency.
- Agree on entry, blend, loop, exit, cancellation, and interruptions. Treat animation markers as presentation sync unless the gameplay design already uses an explicitly approved shared timing contract. A new movement or root-motion dependency needs a gameplay handoff.
- Test from the intended camera and input. When relevant, check fast re-entry, hold, interrupted states, partial completion, and blended return to idle. For UI motion, keep interaction and navigation usable during playback and honor existing motion settings.
- Hand off clip or graph names, compatible assets, runtime triggers, duration or markers where needed, import settings, and a capture or exact player steps.
