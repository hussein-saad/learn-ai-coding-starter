from sloperator.runner import run_source


def test_call_as_argument_to_another_call():
    source = """clanker double(n) {
    ship n * 2✨
}
clanker increment(n) {
    ship n + 1✨
}
hallucinate(double(increment(3)))✨"""

    result = run_source(source)

    assert result.exit_code == 0
    assert result.stderr == ""
    assert result.stdout == "8\n"
