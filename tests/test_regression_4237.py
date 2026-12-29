import pytest

from rich.text import Span, Text


def test_negative_integer_index_preserves_spans():
    text = Text.from_markup("[bold]hello[/bold]")

    negative_indexed = text[-1]
    positive_indexed = text[len(text) - 1]

    assert negative_indexed.plain == positive_indexed.plain == "o"
    assert negative_indexed.spans == positive_indexed.spans == [Span(0, 1, "bold")]

    with pytest.raises(IndexError):
        text[-len(text) - 1]
