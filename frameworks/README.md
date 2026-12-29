# WebEngine AI Architecture — proposal

CitrusWorx engineering reference. Organized summary of the 15-part architecture discussion, with a proposed YAML example and four original industry prompt archives.

## Index
- [01-philosophy.md](01-philosophy.md)
- [02-architecture.md](02-architecture.md)
- [03-declarative-engineering.md](03-declarative-engineering.md)
- [04-application-manifest.md](04-application-manifest.md)
- [05-repository-structure.md](05-repository-structure.md)
- [06-waes.md](06-waes.md)
- [07-enforcement.md](07-enforcement.md)
- [08-context-packages.md](08-context-packages.md)
- [09-mcp.md](09-mcp.md)
- [10-context-efficiency.md](10-context-efficiency.md)
- [11-benchmarks.md](11-benchmarks.md)
- [12-industry-resources.md](12-industry-resources.md)
- [13-declarative-first.md](13-declarative-first.md)
- [14-roadmap.md](14-roadmap.md)
- [15-manifesto.md](15-manifesto.md)

## Status and limitations
The manifest, WAES, MCP interfaces, benchmarks and repository conventions are proposals, not verified implemented features. Reconcile with the actual repository before adoption. Compatibility is measurable against contracts, not guaranteed for every model. No repository changes or live tests were performed.

<!-- winkles-game-engine-frameworks -->
## Game engine frameworks

- [Game Development Engineering Series](game-development.md#engineering-series) covers architecture, native authoring, the project manifest, repository structure, engineering standards, enforcement, context, MCP, benchmarks, and adoption.
- [Unreal Engine](unreal.md), [Unity](unity.md), and [Godot](godot.md) each include a project contract plus gameplay, content, MCP, verification, and acceptance references.

[Blender](blender.md) covers asset production, animation, bridge operation, verification, and handoffs.

Start from the matching engine and use its task table to load the relevant chapter. The OpenCode engine skills point here on demand.
<!-- end winkles-game-engine-frameworks -->
