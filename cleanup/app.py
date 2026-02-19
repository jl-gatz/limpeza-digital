import os

import pendulum
import streamlit as st

from cleanup.content.service import ContentNotFound, load_content
from cleanup.domain import gamification as game
from cleanup.domain.entropy import get_entropy_state
from cleanup.domain.lifecycle import Lifecycle, LifecycleConfig

# -----------------------------
# CONFIG
# -----------------------------

st.set_page_config(
    page_title="Semana da Limpeza Digital", page_icon="🧹", layout="centered"
)

START_DATE = pendulum.datetime(2026, 3, 1, tz="America/Sao_Paulo")
preview_mode = os.getenv("PREVIEW_MODE")
preview_day_env = os.getenv("PREVIEW_DAY")
# -----------------------------
# AUTO PREVIEW CONTROLLER
# -----------------------------

if preview_mode == "auto":
    if "auto_day" not in st.session_state:
        st.session_state.auto_day = 0

    preview_day = st.session_state.auto_day

else:
    preview_day = int(preview_day_env) if preview_day_env else None


# -----------------------------
# LIFECYCLE SEMPRE CONFIGURADO
# -----------------------------

config = LifecycleConfig(
    start_date=START_DATE,
    tz="America/Sao_Paulo",
    preview_day=preview_day,
)

lifecycle = Lifecycle(config)
day = lifecycle.current_day()


# -----------------------------
# CICLO ENCERRADO
# -----------------------------

if lifecycle.is_expired():
    st.title("Ciclo encerrado")
    st.write("Esta aplicação cumpriu seu propósito.")
    st.button("Encerrar definitivamente", on_click=game.reset)
    st.stop()

# -----------------------------
# ENTROPY
# -----------------------------

entropy = get_entropy_state(day)


def apply_entropy_styles(day: int):
    scale = max(1.8 - (day * 0.1), 1.1)
    st.markdown(
        f"""
        <style>
        h1 {{
            font-size: {scale}rem;
            transition: all 0.5s ease-in-out;
        }}
        .block-container {{
            padding-top: {3 - (day * 0.3)}rem;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


apply_entropy_styles(day)

# -----------------------------
# CONTEÚDO
# -----------------------------

try:
    content = load_content(day)
except ContentNotFound:
    st.error("Conteúdo não encontrado.")
    st.stop()

# -----------------------------
# MODO PREVIEW
# -----------------------------

if preview_mode == "auto":
    st.info(f"🔄 Preview automático — Dia {day + 1}")

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("⬅ Dia anterior"):
            st.session_state.auto_day = max(0, day - 1)
            st.rerun()

    with col2:
        if st.button("➡ Próximo dia"):
            st.session_state.auto_day = min(6, day + 1)
            st.rerun()

    with col3:
        if st.button("▶ Percorrer automaticamente"):
            st.session_state.auto_day = (day + 1) % 7
            st.rerun()


# -----------------------------
# INTERFACE
# -----------------------------

if entropy.show_logo:
    st.image("assets/logo_unicamp.jpg", width=120)

st.title(content["title"])

if entropy.verbose_text:
    st.markdown(f"**{content['principle']}**")
    st.write(content["description"])

st.progress((day + 1) / 7)

# -----------------------------
# DESAFIOS
# -----------------------------

if not entropy.minimal_mode:
    st.subheader("Desafio do dia")

    for task in content["challenge"]:
        st.write(f"• {task}")

    done = st.checkbox("Concluir desafio de hoje")
    mb = st.number_input("Espaço liberado (MB)", min_value=0, step=10)

    if done:
        game.complete_day(day, mb)

    state = game.get_state()
    streak = game.get_streak(day)

    st.write(f"🔥 Sequência atual: {streak} dias")
    st.write(f"🌱 Espaço libertado: {state.freed_mb} MB")

else:
    st.write("Hoje, menos interface. Mais reflexão.")

# -----------------------------
# REFLEXÃO
# -----------------------------

if entropy.verbose_text and "reflection" in content:
    st.subheader("Reflexão")
    st.write(content["reflection"])

# -----------------------------
# CELEBRAÇÃO FINAL
# -----------------------------

if lifecycle.is_last_day() and "celebration_message" in content:
    st.success(content["celebration_message"])

# -----------------------------
# RODAPÉ
# -----------------------------

if entropy.show_footer:
    st.write("---")
    st.caption("Universidade Estadual de Campinas")
