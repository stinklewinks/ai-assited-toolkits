# Enforcement and evidence

| Layer | What it does | Typical evidence |
| --- | --- | --- |
| Brief, AGENTS, framework, skill | Documents scope, ownership, and conventions | Accepted brief and role routing |
| Editor, importer, and serializer | Validate objects, references, and import configuration they know about | Saved asset with intended references after reopen, importer or parser diagnostics |
| Compiler, build, and export pipeline | Validate the selected source or produce a runnable artifact | Results for the actual target, stored artifact or build log |
| Permissions and source control | Control operations and make changes attributable | Approved scope, expected changed files, and the ability to recover from an unwanted change |
| Runtime test and independent review | Verify behavior and presentation at the promised evidence level | Recorded inputs and outcomes, gameplay capture where applicable, or device evidence |

Match the gate to the risk. A rule-only change can use existing deterministic tests and a normal flow check. A level, shader, animation, or UI change needs evidence from the actual scene and relevant renderer. A release candidate requires a package and target check when those are part of the accepted brief.

| Gate result | Meaning |
| --- | --- |
| PASS | The required observation matches the expected outcome |
| FAIL | An observed required outcome differs or a blocking regression reproduces |
| NOT VERIFIED | The relevant mode, artifact, tool, or input was unavailable or the check was not exercised |

Source inspection and compilation can each pass while an interaction remains unverified. Keep evidence at the level actually observed. Use the existing playtest skill for the final verdict and explicitly label any non-blocking condition.
