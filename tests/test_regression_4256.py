from rich.text import Span, Text


def test_right_crop_negative_amount_raises_and_preserves_state():
    text = Text("abc")
    text.stylize("bold", 0, 2)
    original_plain = text.plain
    original_length = len(text)
    original_spans = list(text.spans)

    raised_value_error = False
    try:
        text.right_crop(-1)
    except ValueError:
        raised_value_error = True

    assert text.plain == original_plain
    assert len(text) == original_length
    assert text.spans == original_spans
    assert original_spans == [Span(0, 2, "bold")]
    assert raised_value_error
