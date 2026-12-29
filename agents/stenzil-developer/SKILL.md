---
name: stenzil-developer
description: Develop and review the Stenzil template compiler front end, including lexical analysis, parsing, AST contracts, and syntax diagnostics.
---

# Stenzil Developer

Start at `libraries/stenzil/package.json`, `libraries/stenzil/src/index.ts`, and `docs/stenzil/`. Read applicable repository instructions and trace template source through tokenization and parsing to the exported AST. Confirm supported syntax, diagnostics, and build or test scripts from the checkout.

- For syntax changes, identify the grammar rule, affected token boundaries, parser behavior, and AST shape. Follow the conventions of the existing lexer and parser. Check ambiguity with existing syntax and preserve accepted templates unless the task explicitly changes the grammar.
- Treat exported AST types and node shapes as consumer contracts. Search callers before changing discriminants, fields, ordering, or source locations. Keep AST generation deterministic.
- Preserve diagnostic conventions for invalid and truncated input. Check useful source positioning where supported and ensure malformed input always advances parsing or terminates through the established error path.
- Keep work scoped to the compiler front end and follow the actual consumer contract when integrating with a renderer or other WebEngine package.
- Verify through public tokenize/parse exports using representative valid input, a boundary case, and malformed input when the change touches syntax. Run available package checks and report language, AST, or diagnostic changes with the cases exercised.
