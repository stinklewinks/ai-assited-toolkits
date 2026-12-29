---
name: gamedev-specialist-handoff
description: Define ownership, asset interfaces, and evidence when gameplay, art, levels, and integration hand work to one another.
---

# Hand off a discipline deliverable

Use the project's current source, editor state, art, and accepted decisions. Treat older specs as design history where they conflict with a later choice or working prototype. Give one role the next bounded task. Include the other disciplines only when the feature crosses their boundaries.

## Interfaces that matter

- Gameplay supplies the documented state or event, when it occurs, required parameters, lifetime, and repeatability. Establish who decides the outcome and what happens if presentation is missing. Route new or incompatible behavior back to Gameplay Architect before wiring.
- Animation supplies the clips, graph or transition, skeleton, optional motion or sync markers, and the presentation parameters. State the agreement for root motion, movement, or timing if the change crosses that boundary.
- Texturing supplies source and runtime textures, assigned material slots, atlas or palette impact, import settings, and representative lighting evidence.
- VFX supplies the effect asset, renderer and attachment requirements, effect lifetime and cleanup, cue parameters, and any performance or accessibility constraints.
- Level Design supplies the map or area, intended routes, expected metrics and collision, and gameplay hooks placed. UI supplies screen states, actions, view data, interaction behavior, and presentation handoffs.

If several roles touch the same scene, Blueprint, prefab, material, or source file, write in sequence. Give the next role a saved baseline or a separately staged asset. Use named files or assets so Integration can assemble them without guessing. A skill or asset assignment guides OpenCode's scope. Actual tool, project, and source-control permissions still apply.

## Copyable handoff

```text
Game and exact project / scene or map
Accepted brief and approved baseline
Next role and the artifact or behavior it owns
Files or assets it may change
Input state, event, cue or asset interface and owner
Expected player-visible outcome and reproduction steps
Evidence already collected and checks still needed
Open decision or dependency, if any
```

Keep a handoff to one block. Use “append” or “replace” explicitly if the user is already working from a pasted brief.
