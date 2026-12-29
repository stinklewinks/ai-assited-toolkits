# Winkles Interactive reference projects

These current projects supply examples of architecture and workflow. Recheck local files and editor targets before using them. Keep approved game content in its own project when preparing comparable trials.

| Project | Reference points | Use as evidence for |
| --- | --- | --- |
| Trivia! Royale in `F:/gdev/triviaroyale3000` | `Docs/GameModes.md`, `Docs/DeveloperManual.md`, portrait hub and mode scenes, `Assets/Scripts/TriviaQuest` | Distinct local and online paths, seeded rule versus view ownership, shared palette, device and accessible UI checks |
| Arcadium in `F:/gdev/MyProject2` | `Docs/Arcadium-Game-Design.txt`, `Docs/DesignDoc.md`, `/Game/Maps/MyLevel`, `/Game/Gameplay` | Blueprint-first ownership, configured entry versus template, exit rule, cues, and map-transition evidence |
| Sim World in `F:/gdev/SimWorld` | `/Game/Maps/SimWorld`, `Tools/Greybox/build_greybox.py`, `Art/Props/TicketBooth` | Bounded regeneration, source-art handoff, map versus default entry, and actual traversal |
| NumberFall or Hackermans under `F:/gdev` | Each project's `project.godot` and main scene | Version and renderer checks, UID versus direct scene path, small scoped Godot fixtures |

Use [Unreal](../unreal/benchmark.md), [Unity](../unity/benchmark.md), or [Godot](../godot/benchmark.md) for a reproducible exercise. A design intent, draft route, build log and observed behavior are distinct sources. Carry any meaningful discrepancy into the brief before changing the project.
