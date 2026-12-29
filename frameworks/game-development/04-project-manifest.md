# Project manifest and slice brief

Use this proposed manifest when several people or agents need to share project identity, an approved scope, native asset owners, and acceptance criteria. Keep it at an agreed project-local location and pass it to the relevant roles as documentation.

| Section | Required when it affects the slice |
| --- | --- |
| `project` | Project identifier, engine and version evidence, repository or workspace root, source of truth |
| `entry` | Normal game entry, focused test scene or map, player input, camera or aspect |
| `baseline` | Candidate revision or snapshot, approved references, affected source and assets |
| `owners` | Gameplay state owner, specialist files or asset scope, shared write order |
| `interface` | Intent, authoritative state or cue, cancellation, reset, expected consumers |
| `acceptance` | Fixture, player actions, observable result, evidence, and whether it is required |
| `output` | Deliverable artifact, target build profile and output when in scope |

```yaml
project:
  id: pickup-gate-fixture
  engine: use-the-verified-project-version
entry:
  scene: approved-fixture-entry
  input: keyboard
baseline:
  reference: saved-initial-state
owners:
  rules: pickup-and-gate-gameplay-owner
  presentation: gate-cue-owner
interface:
  state: gate_unlocked
  initial: false
  reset: fresh-round
acceptance:
  - id: threshold-crossing
    actions: collect-the-third-unique-pickup
    expected: gate-traversable-and-cue-plays-once
    evidence: runtime-observation-and-state-log
output:
  milestone: playable-prototype
```

The identifiers above describe a benchmark fixture. Replace them with verified files, map or scene paths, and the actual gameplay interface for the chosen engine. Add a target build only if the milestone requires it. See the engine guides for examples anchored in real projects.
