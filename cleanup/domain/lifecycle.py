from dataclasses import dataclass
from typing import Optional

import pendulum

CYCLE_LENGTH = 7


class Clock:
    def __init__(self, tz: str):
        self.tz = tz

    def now(self) -> pendulum.DateTime:
        return pendulum.now(self.tz)


@dataclass
class LifecycleConfig:
    start_date: pendulum.DateTime
    tz: str = "America/Sao_Paulo"
    preview_day: Optional[int] = None


class Lifecycle:
    def __init__(self, config: LifecycleConfig):
        self.config = config
        self.clock = Clock(config.tz)

    def current_day(self) -> int:
        if self.config.preview_day is not None:
            return self.config.preview_day

        now = self.clock.now()
        return (now.date() - self.config.start_date.date()).days

    def is_active(self) -> bool:
        day = self.current_day()
        return 0 <= day < CYCLE_LENGTH

    def is_last_day(self) -> bool:
        return self.current_day() == CYCLE_LENGTH - 1

    def is_expired(self) -> bool:
        return self.current_day() >= CYCLE_LENGTH
