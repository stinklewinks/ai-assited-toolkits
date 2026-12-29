---
name: webengine-application-engineering
description: Evidence-based lifecycle for planning, designing, building, reviewing, and accepting complete WebEngine applications.
---

# WebEngine Application Engineering

## Core rule
Inspect repository source, tests, installed library versions, and relevant existing skills before asserting capabilities. Respect AGENTS.md and source-of-truth hierarchy.

## Workflow
1. Requirements and acceptance criteria: identify roles, workflows, domain entities, threat boundaries, and nonfunctional constraints.
2. Capability matrix: record library, installed version, evidence location, supported API, uncertainty, and workaround if needed.
3. Design intelligence: choose industry-specific information architecture, type hierarchy, density, layout, theme tokens, responsive behavior, interaction states, and accessibility requirements. Use only verified Juice attributes.
4. Architecture: plan Sig.js frontend, Seltzer backend, Nectarine models/queries, and other libraries only when applicable and supported.
5. Approval: architect plans; developer implements after approval; reviewer independently evaluates.
6. Validation: tests, build, security, a11y, responsive, screenshots, and performance. Mark absent evidence as NOT RUN.
7. Acceptance: human visual sign-off and explicit release approval are separate gates.

## Required outputs
- Application brief and user journeys
- Capability/evidence matrix
- Design specification and route map
- Data and security model
- Implementation plan and acceptance checklist
- Validation report with PASS/FAIL/NOT RUN/UNKNOWN

## Prohibitions
Do not fabricate successful tool execution, tests, visual review, APIs, or agent delegation. Do not silently add dependencies or provision services.
