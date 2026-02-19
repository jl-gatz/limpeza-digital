from dataclasses import dataclass


@dataclass
class EntropyState:
    show_logo: bool
    show_footer: bool
    verbose_text: bool
    minimal_mode: bool


def get_entropy_state(day: int) -> EntropyState:
    return EntropyState(
        show_logo=day < 5,
        show_footer=day < 4,
        verbose_text=day < 3,
        minimal_mode=day >= 6,
    )
