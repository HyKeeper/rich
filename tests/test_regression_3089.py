from rich.progress import Progress, TimeRemainingColumn


def test_eta_is_displayed_for_slow_tasks():
    now = 0.0

    def get_time():
        return now

    progress = Progress(auto_refresh=False, get_time=get_time)
    task_id = progress.add_task("Doing stuff...", total=100)

    progress.update(task_id, advance=1)
    now += 150.0
    progress.update(task_id, advance=1)

    task = progress.tasks[0]
    assert task.time_remaining is not None

    rendered = TimeRemainingColumn().render(task)
    assert str(rendered) not in {"-:--:--", "--:--"}
