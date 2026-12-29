# Unreal acceptance cases

Follow the [shared benchmark method](../game-development/11-benchmarks.md). These are proposed cases, with project facts recorded during authoring. Revalidate the asset references and baseline before running.

## Existing-game revision: Arcadium exit feedback

**Baseline.** Use a disposable copy of Arcadium with the current `/Game/Maps/MyLevel`, its existing energy rule, and the current `BP_DreamExit` reference. Record actual threshold, exit appearance in locked and eligible states, and transition destination. Capture the same first-person approach before and after.

**Assignment.** Improve the readability of the eligible exit state using the current visual language. Assign the persistent visual state to the appropriate material or UI owner and any transient cue to VFX only if specified. Gameplay supplies the actual state. The brief keeps the eligibility and progression rules in place.

| Step | Required observation |
| --- | --- |
| Approach below threshold | Exit remains locked and communicates that state |
| Reach the configured threshold | Correct gate state becomes clear from the normal approach |
| Trigger the eligible exit | Exactly the intended completion and transition run |
| Reopen and start a fresh run | Saved cue is present and initial gate state is restored |
| Check another consumer if a shared asset changed | Existing behavior and approved look still match that map's brief |

Use the unchanged baseline as a negative control for a defined new readability requirement. Use a second failure fixture with incorrect gate eligibility to prove the behavioral check also discriminates. Keep the screenshots and interaction evidence separate.

## Specialist delivery: Sim World prop

Use the Ticket Booth source in `Art/Props/TicketBooth`, the verified target prop in `/Game/Maps/SimWorld`, and the existing project lighting. Assign one surface finish in a disposable copy. Deliver editable source, material slot naming and saved integration. Compare a near and normal player view, verify scale and the entrance route, and confirm other users of a shared material kept their approved appearance.

## Clean-room slice

Use the four-pickup fixture and frozen inputs from the shared benchmark. Start a separate Unreal project under the pinned engine. Require the default game map, working input, playable result and replay. Capture PIE state and save and reopen the map. Require packaged launch only when the trial explicitly includes it.
