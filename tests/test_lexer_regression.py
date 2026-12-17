import pytest

from sloperator.errors import LexicalError
from sloperator.lexer import tokenize


def test_error_after_line_comment_reports_the_next_line():
    with pytest.raises(LexicalError) as info:
        tokenize("— comment\n@")
    assert info.value.line == 2
    assert str(info.value) == "SlopLang lexical error at line 2: unexpected character '@'"
