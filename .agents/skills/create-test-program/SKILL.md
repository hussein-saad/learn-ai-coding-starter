---
name: create-test-program
description: Create an example SlopLang program and exact-output test for a language feature
---

# Create Test Program

Given a SlopLang language feature:

1. Read `docs/spec.md` and confirm the feature's syntax, semantics, precedence, and output rules.
2. Write a small deterministic example in `examples/<feature>.slop` that exercises the feature and prints non-empty output with `hallucinate`. It must exit 0 with empty stderr (`tests/test_examples.py` runs every example).
3. Add an exact-output test for the example in `tests/test_example_outputs.py`. If the file does not exist, create it. Run the example file through `sloperator.runner.run_source`, then assert `result.exit_code == 0`, `result.stderr == ""`, and `result.stdout` equals the exact expected output, including spaces and newlines. Reuse the file's existing parametrized style when adding to it.
4. From the project root, run `uv run ruff format`, then validate:

```bash
uv run pytest tests/test_examples.py tests/test_example_outputs.py
uv run ruff format --check
uv run ruff check
uv run ty check
```
