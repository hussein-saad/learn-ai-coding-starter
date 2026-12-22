# Parser Conventions

- Use one method per grammar rule: each production in the grammar in `docs/spec.md` gets its own `Parser` method (e.g. `logic_or`, `logic_and`, `equality`, `comparison`, `term`, `factor`, `unary`, `call`, `primary`).
- Make syntax errors describe what token was found: raise errors through `Parser.error`/`expect` so messages include `, found '<lexeme>'`, or `, but reached end of file` for `EOF`, rather than omitting the offending token.
