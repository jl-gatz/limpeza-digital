from dataclasses import dataclass

import streamlit as st

TOTAL_DAYS = 7


@dataclass
class GamificationState:
    completed_days: set
    freed_mb: int


def _init_state():
    if "completed_days" not in st.session_state:
        st.session_state.completed_days = set()

    if "freed_mb" not in st.session_state:
        st.session_state.freed_mb = 0


def get_state() -> GamificationState:
    _init_state()
    return GamificationState(
        completed_days=st.session_state.completed_days,
        freed_mb=st.session_state.freed_mb,
    )


def complete_day(day: int, mb_freed: int = 0):
    _init_state()
    st.session_state.completed_days.add(day)
    st.session_state.freed_mb += mb_freed


def get_progress() -> float:
    _init_state()
    return len(st.session_state.completed_days) / TOTAL_DAYS


def get_streak(current_day: int) -> int:
    _init_state()
    streak = 0
    for d in reversed(range(current_day + 1)):
        if d in st.session_state.completed_days:
            streak += 1
        else:
            break
    return streak


def reset():
    st.session_state.clear()
