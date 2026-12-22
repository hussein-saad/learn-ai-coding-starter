from sloperator.runner import run_source


def test_false_loop_prints_nothing():
    source = """ralph ❌ {
    hallucinate(“should not run”)✨
}"""

    result = run_source(source)

    assert result.stderr == ""
    assert result.exit_code == 0
    assert result.stdout == ""
