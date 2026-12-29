# encoding=utf-8
import io
import logging

from rich import console as console_module
from rich import live as live_module
from rich.console import Console
from rich.live import Live
from rich.logging import RichHandler


def test_child_process_rich_handler_does_not_render_parent_live_display(
    monkeypatch,
) -> None:
    output = io.StringIO()
    console = Console(
        file=output,
        width=60,
        height=20,
        force_terminal=True,
        legacy_windows=False,
        color_system=None,
        _environ={},
    )
    live = Live(
        "PARENT_LIVE_PROGRESS_BAR",
        console=console,
        auto_refresh=False,
        redirect_stdout=False,
        redirect_stderr=False,
    )
    live.start(refresh=False)

    handler = RichHandler(
        console=console,
        show_time=False,
        show_path=False,
        show_level=False,
        markup=False,
    )
    logger = logging.Logger("child_process")
    logger.setLevel(logging.INFO)
    logger.addHandler(handler)

    def child_pid() -> int:
        return -1

    with monkeypatch.context() as patch:
        patch.setattr("os.getpid", child_pid)
        for module in (console_module, live_module):
            if hasattr(module, "getpid"):
                patch.setattr(module, "getpid", child_pid)
        logger.info("CHILD_PROCESS_LOG_MESSAGE")

    rendered = output.getvalue()
    assert "CHILD_PROCESS_LOG_MESSAGE" in rendered
    assert "PARENT_LIVE_PROGRESS_BAR" not in rendered
