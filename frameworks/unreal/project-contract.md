# Unreal project contract

## Record the box you are operating in

| Contract field | Where to establish it |
| --- | --- |
| Project and engine | Exact `.uproject`; enabled plugins and target modules; editor build or resolved source association |
| Runtime entry | Game default map, explicit launch map if used, target World's GameMode override and Player Start |
| Editor entry | Editor startup map and actual current level; editor world versus PIE world |
| Content owner | Native package path, Blueprint class or placed actor identity, map or external actor package, and editable sources |
| Input and runtime | Controller and pawn, mapping context, context activation, camera, and PIE or standalone mode |
| Release target | Project launcher or team build pipeline, platform, configuration, maps included and output |

For Arcadium, start with `MyProject2.uproject`, the project's 5.8 association, and `Config/DefaultEngine.ini`. The configured game default observed when drafting was `/Game/Maps/MyLevel`; the editor default points at the First Person template. Asset ownership can span level instances of `BP_LevelConfig` and shared Blueprint assets such as `BP_DreamExit`. Reconfirm before assigning a writer.

## Package boundaries

- Clarify whether the task changes a class default, placed instance override, data asset, level Blueprint, or runtime actor. If inheritance or map overrides exist, list affected consumers before changing a shared default.
- Record editable source, package path and engine ownership. Use the supported asset browser or editor path for moves, renames, references and redirectors. Preserve unrelated changes and check the map after any move.
- In maps using external actors, include affected packages in the change review. Save the assigned level or assets and verify a second read after reopening. A binary package diff alone is insufficient to establish the intended graph or actor change. [One File Per Actor](https://dev.epicgames.com/documentation/unreal-engine/one-file-per-actor-in-unreal-engine)
- Treat `Saved/`, `Intermediate/`, and `DerivedDataCache/` according to the project's rules. If a prototype already keeps an authoring script under `Saved/`, locate the actual source and record its owner before cleaning or migrating anything.

For a generated Sim World area, record the requested bounds and the labels or tags the generator may replace. Preserve authored actors and validate the work against the actual `/Game/Maps/SimWorld` map when that is the scoped target.
