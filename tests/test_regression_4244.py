from rich.console import Console
from rich.text import Text


def test_from_ansi_reset_preserves_osc8_hyperlink():
    source = (
        "\x1b]8;;https://example.com\x1b\\"
        "\x1b[31mred\x1b[0mplain"
        "\x1b]8;;\x1b\\"
        "after"
    )
    text = Text.from_ansi(source)
    console = Console(force_terminal=False, legacy_windows=False)

    assert text.plain == "redplainafter"

    red_style = text.get_style_at_offset(console, 0)
    plain_style = text.get_style_at_offset(console, 3)
    after_style = text.get_style_at_offset(console, 8)

    assert red_style.link == "https://example.com"
    assert red_style.color is not None
    assert plain_style.link == "https://example.com"
    assert plain_style.color is None
    assert after_style.link is None
