---
name: gamedev-gameplay-engineering
description: Design and implement mechanics as readable source, gameplay graphs, state contracts, and reproducible rule checks.
---

# Gameplay engineering

1. Name the approved rule, normal input, exact gameplay owner and state transitions. Decide which state is authoritative, which data designers tune, and how reset, replay, interruptions, or persistence affect it. For online play, identify which decisions the server owns.
2. Reuse the engine and project's input, physics, state, and persistence paths. Put the rule in the project's gameplay code or gameplay graphs, such as Blueprint gameplay logic. Give presentation a stable state read or event. Avoid timing contracts that depend on frame count or effect length unless the game's existing design deliberately requires them.
3. Specify the minimum cue contract. Include when it fires, the data the recipient needs, and repeat, cancel, and reset behavior when relevant. Keep the result deterministic or independently verifiable where practical.
4. Exercise the accepted path, failure or interruption, replay, and the likely boundary or shortcut. Use the intended action path in the player controller or normal entry point where available. Existing animation or effect assets can help a playtest, but gameplay should retain its rule behavior without them.
5. Return a code or graph handoff with source paths, interface names, reproduction steps, and evidence. Use `gamedev-specialist-handoff` for any presentation or integration dependency.
