import pytest

from sloperator.runner import run_source


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("!✅", "❌"),
        ("!❌", "✅"),
        ("!!✅", "✅"),
        ("!!❌", "❌"),
    ],
)
def test_unary_not_flips_booleans(expression: str, expected: str):
    result = run_source(f"hallucinate({expression})✨")

    assert result.exit_code == 0
    assert result.stderr == ""
    assert result.stdout == f"{expected}\n"


def test_unary_not_combines_with_each_argument():
    result = run_source("hallucinate(!✅, !❌, !!✅)✨")

    assert result.exit_code == 0
    assert result.stderr == ""
    assert result.stdout == "❌ ✅ ✅\n"


@pytest.mark.parametrize(
    ("expression", "type_name"),
    [
        ("1", "number"),
        ("“slop”", "string"),
        ("nothing()", "nil"),
    ],
)
def test_unary_not_rejects_non_booleans(expression: str, type_name: str):
    source = f"clanker nothing() {{ }}\nhallucinate(!{expression})✨"
    result = run_source(source)

    assert result.exit_code == 1
    assert result.stdout == ""
    assert result.stderr == (
        "SlopLang runtime error at line 2: "
        f"operand of unary '!' must be a boolean, got {type_name}\n"
    )
