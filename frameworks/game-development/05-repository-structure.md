# Project structure and source ownership

Use the game's native directories and source-control workflow. Map how source assets, runnable content, editor automation, test fixtures, and artifacts relate before creating more folders.

| Layer | Keep attributable to | Verify |
| --- | --- | --- |
| Game source and native assets | Project root and appropriate source or content owner | Scene, prefab, class or resource opens, compiles, and retains its references |
| Editable art | Approved source files and target export/import settings | Reimport recreates the expected engine asset and preserves binding |
| Generated content | Generator, input data, seed where applicable, and authored exclusions | On a disposable copy, a scoped regeneration preserves unrelated work |
| Project settings | Engine format and project owner | Default entry, actual target, and selected dependencies are captured |
| Tests and fixtures | Independently described acceptance case | Setup starts clean, artifacts identify the candidate, and controls discriminate |
| Output and logs | Build, verification, or export run | Artifact is located and traceable to its setup and check |
| Local setup | Machine-specific connection and accounts | Project references the required capability without embedding secrets or host-only paths in shared docs |

Track native metadata, import options, resource IDs, and required binary assets according to the established repository rules. Keep disposable caches and build output separate. Check current checkout and dirty editor packages before touching a shared asset.

For Unreal's external actors, Unity's asset metadata, and Godot's resource paths and sidecars, read the relevant engine project contract before refactors and bulk asset moves.
