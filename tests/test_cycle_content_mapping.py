import pendulum

from cleanup.content.service import load_content
from cleanup.domain.lifecycle import Lifecycle, LifecycleConfig


def test_lifecycle_content_alignment():
    start = pendulum.datetime(2026, 3, 1, tz="America/Sao_Paulo")

    for preview_day in range(7):
        config = LifecycleConfig(start_date=start, preview_day=preview_day)

        lifecycle = Lifecycle(config)
        day = lifecycle.current_day()

        content = load_content(day)

        assert content is not None
