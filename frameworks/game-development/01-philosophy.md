# Game engineering philosophy

A game is defined by what the player can do, what the game communicates in response, and which decisions matter. Start with a small loop that can be played from its normal entry and repeated. Describe the player's objective, action, feedback, result, and recovery before choosing systems or assets.

| Principle | Working decision |
| --- | --- |
| Human-owned design | Record which mechanics, visuals, and player paths the user approved. Identify proposals and unresolved choices where they affect the brief. |
| Native composition | Start with the engine's existing scenes, assets, data and built-in components. Reuse project conventions before writing a new system. |
| Expressive game logic | Give timing, state, persistence, and authority an explicit owner. Use readable code or graphs for behavior that benefits from them. |
| Specialist authorship | Gameplay, level design, animation, texturing, VFX, and UI have separate outputs and one writer per shared asset during a pass. |
| Reproducible evidence | A second person should be able to run the same path and identify which result was observed. |

Use the approved visual baseline for revision work. If the request changes one presentation cue, inspect its runtime result and preserve the other cues and rules the user accepted. If the brief is a prototype, define what observation would change the design decision. A speedrunner's obvious bypass can be a better test than a normal success run.

Use the [design and source hierarchy](../game-development.md#source-of-truth) when a brief, old design document, and active prototype disagree. 
