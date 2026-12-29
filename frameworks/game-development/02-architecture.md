# Game architecture and authority

```mermaid
flowchart LR
  Input[Player input] --> Controller[Input and movement adapter]
  Controller --> Rules[Authoritative rules and state]
  Content[Scenes, assets and tuning] --> Rules
  Rules --> State[State snapshot and presentation cues]
  Rules --> Storage[Save or network adapter if required]
  State --> Presentation[UI, animation, audio and VFX]
  Presentation --> Player[Player feedback]
```

The diagram describes boundaries to look for in existing projects. Preserve established equivalents. A prototype can hold two responsibilities in one component if the interface is legible and the owned state is clear.

| Boundary | Contract before editing |
| --- | --- |
| Input to rules | Intent or action, when accepted, active input context, and handling of repeats or blocked input |
| Rules to presentation | Result or state, payload, lifetime, trigger cardinality, cancellation and re-entry behavior |
| Rules to data | Authored tuning versus mutable session values, fallback, and who can change each one |
| Rules to persistence | Stable identity, save or service owner, when to commit, and what a restart restores |
| Rules to multiplayer | Which process accepts intent, who resolves outcomes, and what clients can display or predict |
| Level to rules | Entry point, spawned or placed components, legal route, hooks, and reset boundaries |

Choose where the state belongs by its required lifetime. A cue belongs to presentation when the game result can be proved without it. The state rule belongs to Gameplay when it changes movement, scoring, hit timing, gates, or saves. When an asset mixes both, agree on the affected graph or region before passing it to the next writer.

The editor, editor bridge, scripts used to author assets, and OpenCode are development tools. The shipped player should resolve its runtime assets and rules with the project's installed game dependencies.
