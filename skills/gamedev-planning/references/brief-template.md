# Playable milestone brief

## Outcome and approved baseline

- Game and milestone
- Intended player experience and one-sentence loop
- Approved design, references, or prior build to preserve
- Confirmed rules, open decisions, and proposed experiments

## Scope and setup

- Project root, engine and version, renderer, packages, and MCP server when applicable
- Entry map or scene, launch method, target device, and input
- Change targets and owners of gameplay state, data, and presentation
- In-scope behavior and assets, plus explicitly deferred work

## Ownership and order

- Next role and the exact files, graphs, or assets assigned
- State, events, rig, material slots, or scene dependencies another role needs
- Expected deliverable, return handoff, and shared assets requiring sequential edits

## Acceptance

| Check | Initial state and player actions | Expected observation | Evidence |
| --- | --- | --- | --- |
| Primary loop | Describe the normal entry, play, and result steps. | State the observable result. | Name the log, capture, instrumented test, or human playtest. |
| Failure and recovery | Trigger the relevant failure and recover. | State what resets or persists. | Name what proves it. |
| Design risk | Try the route most likely to undermine the core choice. | State what would confirm or call the design into question. | Record the observation or decision. |

Keep only rows relevant to the milestone. Specify exact inputs, preconditions, and evidence before handing the brief to the next role. Include a clean build launch or device test when the deliverable requires one.
