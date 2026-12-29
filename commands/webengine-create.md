---
description: Plan, build, and verify a professional WebEngine application with explicit approval gates
agent: webengine-architect
---

You are coordinating a WebEngine application engineering workflow for: $ARGUMENTS

PHASE 0 — SOURCE OF TRUTH
Read AGENTS.md, applicable frameworks, installed skills, current repository code/tests, and the installed library versions. Never infer unsupported APIs. State missing capabilities.

PHASE 1 — DISCOVERY AND PLAN (architect, read-only)
Produce: user journeys; functional/nonfunctional requirements; application sitemap; domain/data model; routes/services; authorization matrix; architecture decisions; dependency and capability evidence; implementation milestones; measurable acceptance criteria. Separate assumptions from verified facts. Do not edit code.

PHASE 2 — DESIGN SPECIFICATION
Produce a distinct industry-appropriate visual direction: typography scale, tokens, surfaces, layout rhythm, responsive breakpoints, density, interaction states, and page-by-page information hierarchy. For Juice, verify all attribute/value combinations against installed source or generated capability evidence. Never substitute class soup or invented attributes. Explicitly call out gaps.

APPROVAL GATE A — Present plan and design spec; await user approval before implementation.

PHASE 3 — IMPLEMENTATION HANDOFF
After approval, hand off the approved plan to webengine-developer using /webengine-build or an explicit agent switch. Implement incrementally. No production deploy, paid infrastructure, destructive migration, or secrets changes without separate approval.

PHASE 4 — INDEPENDENT REVIEW
Use /webengine-audit with webengine-reviewer after implementation. Verify behavior, architectural compliance, security, accessibility, performance, responsive behavior, and screenshots where tools exist. Report evidence, unknowns, and defects. Do not claim visual quality from compilation alone.

PHASE 5 — REMEDIATION AND ACCEPTANCE
Fix approved defects, rerun checks, request human visual approval, and provide a handoff with files changed, tests, risks, and next steps. No implicit release approval.

If agent-to-agent delegation is unsupported in the current OpenCode installation, STOP at the handoff and give the exact next command; do not pretend phases ran automatically.
