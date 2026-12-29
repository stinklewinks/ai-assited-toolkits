# Game development engineering standard

Use these checks to describe and review game changes. Apply the checks that concern the requested scope and evidence level. A checked item needs a visible result, verified artifact, specific file or runtime observation, or a documented limitation.

| Check | Acceptance evidence |
| --- | --- |
| GE-01 Target identity | Exact project root, engine version, runtime entry and editor instance when used |
| GE-02 Player loop | Initial state, intended controls, player-visible success or failure, and recovery or replay |
| GE-03 Ownership | One authority for each changed gameplay state. One writer per shared asset during the pass. |
| GE-04 Native composition | Existing engine primitives or project assets identified. New runtime dependency justified by a specific requirement. |
| GE-05 Content integrity | Editable source where needed, imported asset references, and a saved and reopened result |
| GE-06 Accessible feedback | The intended information stays perceivable in the changed UI or effect scenario, including agreed input or device needs |
| GE-07 Persisted behavior | Relevant save, reconnect, scene travel or repeat-play path observed |
| GE-08 Target execution | Actual build and platform checked when they are part of the milestone |
| GE-09 Reproducibility | Exact conditions, result and evidence. Missing tests named. |
| GE-10 Independent review | Reviewer can reproduce the result or tell what remains unverified, and route findings to the owner |

Choose the required checks at planning time. Broaden review when a shared asset, reusable gameplay component, or build profile changes multiple consumer paths. Follow the user's scoped intent when a change only affects a single level, material, mode, or prototype.
