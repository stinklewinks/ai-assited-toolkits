---
name: sugar-developer
description: Develop and review Sugar's visual blueprint editor, graph model, node kinds, ports, edges, canvas interactions, and blueprint persistence.
---

# Sugar Developer

Start at `tooling/sugar/package.json`, `tooling/sugar/README.md`, and `tooling/sugar/CHANGELOG.md`. Read applicable repository instructions and follow the current editor entry point from interaction through graph mutation, rendering, and blueprint serialization wherever implemented.

- Treat node kinds, node IDs, per-node port IDs, and the port references in edges as graph contracts. Reuse the existing graph validation rules for direction and compatibility. For deletion, duplication, and rewiring, check that edge endpoints still resolve and unrelated connections survive.
- For canvas changes, trace pointer coordinates and hit-testing in the same coordinate space as rendering. Check multiple ports on a node, pan and zoom where supported, plus cancellation and focus for the affected interaction.
- For node-kind changes, inspect existing event kinds and the contracts for trigger and payload outputs. Follow the current registration and serialization patterns. Verify execution against the actual downstream consumer when the task changes execution semantics.
- Keep selection, viewport, and drag state in their existing editor state boundaries. For persisted changes, check older blueprints and verify a save/reopen round trip. Use the existing history mechanism where supported.
- Run the package’s available checks and exercise the affected graph workflow through the editor or existing harness. Report the interaction exercised, the blueprint compatibility impact, and any manual checks still needed.
