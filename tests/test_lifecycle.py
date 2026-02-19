import pendulum

from cleanup.domain.lifecycle import Lifecycle, LifecycleConfig


def test_preview_mode():
    config = LifecycleConfig(
        start_date=pendulum.datetime(2026, 3, 1, tz="America/Sao_Paulo"),
        preview_day=5,
    )

    lifecycle = Lifecycle(config)

    assert lifecycle.current_day() == 5
    assert lifecycle.is_active()
    assert not lifecycle.is_last_day()
