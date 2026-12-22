from pathlib import Path

import pytest

from sloperator.runner import run_source

EXAMPLES_DIR = Path(__file__).resolve().parent.parent / "examples"


@pytest.mark.parametrize(
    ("example", "expected"),
    [
        (
            "equality.slop",
            "✅\n❌\n❌\n✅ ✅\n✅\n✅ ❌ ❌\n✅\n✅ ❌\n✅\n",
        ),
        ("short-circuit.slop", "❌\n✅\n"),
    ],
)
def test_example_output(example: str, expected: str):
    source = (EXAMPLES_DIR / example).read_text(encoding="utf-8")
    result = run_source(source)

    assert result.exit_code == 0
    assert result.stderr == ""
    assert result.stdout == expected
