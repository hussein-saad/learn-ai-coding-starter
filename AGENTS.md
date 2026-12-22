# AGENTS.md

## Project layout

Sloperator is a Python 3.13 tree-walking interpreter for SlopLang, managed with `uv`.

| Path | Purpose |
| --- | --- |
| `sloperator.py` | CLI entrypoint (`uv run sloperator.py [--check] <file.slop>`) |
| `sloperator/lexer/` | Source text to tokens |
| `sloperator/parser/` | Tokens to AST (`ast.py` has node definitions; see `parser/AGENTS.md`) |
| `sloperator/evaluator/` | AST evaluation, values, and environments |
| `sloperator/runner.py` | Programmatic API: `run_program`, `check_program`, `run_source` |
| `docs/spec.md` | SlopLang syntax, semantics, built-ins, and error behavior |
| `examples/` | Example `.slop` programs |
| `tests/` | Pytest suite |
| `playground/` | Local web editor and runner (`uv run playground/server.py`) |

## Validation

Run all four from the repository root. After any code changes, run `uv run ruff format` first, then these checks:

```bash
uv run pytest
uv run ruff format --check
uv run ruff check
uv run ty check
```

## Regression tests

Run comparison tests with `uv run pytest tests/test_comparisons.py`.

Add or extend a regression test whenever you:

- Fix a bug or behavioral regression, including lexer line-number or parser edge cases.
- Change a diagnostic message, error kind, line number, stdout/stderr output, or CLI exit code.
- Add or change language behavior, built-ins, or operator semantics.
- Add an example under `examples/`; `tests/test_examples.py` requires every example to exit 0, produce empty stderr, and print non-empty stdout.

## Language behavior

For SlopLang syntax, semantics, built-ins, grammar, and error guarantees, see [docs/spec.md](docs/spec.md).
