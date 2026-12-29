# WebEngine Engineering Governance

## Scope

These instructions apply when developing WebEngine, its libraries, or applications explicitly built with WebEngine.

## Mission

WebEngine is a declarative-first, model-agnostic, human-governed application engineering ecosystem.

Software must remain understandable, maintainable, and extensible regardless of which human or AI model produced it.

## Engineering principles

- Prefer declarative definitions where they improve clarity.
- Use imperative TypeScript for specialized business logic where appropriate.
- Preserve human-readable source code.
- Maintain explicit architectural boundaries.
- Avoid unnecessary abstractions.
- Avoid unnecessary dependencies.
- Never introduce an AI provider as an application runtime dependency unless explicitly required.
- Preserve reproducibility and portability.
- Respect existing repository conventions.

## Library boundaries

- Juice: styling, design systems, visual composition.
- Sig.js: reactivity, component composition, frontend behavior.
- Nectarine: data modeling, persistence, database generation.
- Seltzer: application services and APIs.
- GrapeVine: infrastructure definitions and provisioning.
- Stenzil: reusable templates.
- Sugar: visual application composition.
- KiwiPress: headless WordPress integration.
- Pulse: application events.
- Pulp: automation workflows.

Verify the current responsibilities and implementation of each library against its source and documentation.

Do not assume that proposed capabilities have been implemented.

## Source of truth

Use the following sources when making engineering decisions:

1. Explicit human-approved requirements.
2. Existing application contracts and architecture.
3. Versioned library schemas and public APIs.
4. Current library documentation.
5. Existing tests and canonical examples.
6. Relevant source code.
7. General engineering knowledge.

If these sources conflict, report the conflict before introducing an architectural change.

## AI interoperability

- Do not generate model-specific application architectures.
- Do not depend on undocumented APIs.
- Do not invent configuration properties or attributes.
- Do not introduce competing frameworks without approval.
- Do not encode application requirements exclusively in conversation history.
- Persist architectural decisions in human-readable repository files.
- Ensure another engineer or AI model can continue the work independently.

## Development workflow

1. Inspect the repository.
2. Identify affected libraries.
3. Load the relevant developer skills.
4. Inspect supported schemas and capabilities.
5. Establish an implementation plan.
6. Implement the smallest coherent change.
7. Validate declarative definitions.
8. Run relevant tests.
9. Review architectural compliance.
10. Document changes and remaining limitations.

## Human governance

Never deploy infrastructure, publish packages, perform destructive migrations, expose secrets, or modify production resources without explicit human approval.

Do not represent unverified work as complete.

## Completion requirements

Every implementation must report:

- Files changed.
- Architectural decisions.
- Validation performed.
- Tests executed.
- Known limitations.
- Unresolved issues.
- Required human decisions.

The application must remain understandable without access to the AI model that created it.
