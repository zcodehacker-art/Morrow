
import streamlit as st
from pathlib import Path
from textwrap import dedent

st.set_page_config(
    page_title="MORROW",
    page_icon="✦",
    layout="wide"
)

# Load brand CSS
css_path = Path(__file__).parent / "ui" / "styles.css"

css = css_path.read_text(encoding="utf-8")

st.markdown(
    f"<style>{css}</style>",
    unsafe_allow_html=True
)

# Brand header
header = dedent("""
<div class="morrow-header">
    <div class="eyebrow">PERSONAL INTELLIGENCE</div>
    <h1>MORROW</h1>
    <div class="tagline">Think ahead. Live aware.</div>
</div>
""")

st.markdown(header, unsafe_allow_html=True)

st.divider()

# Welcome section
st.markdown(
    '<div class="welcome-title">Good morning.</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="welcome-text">'
    'What would you like to make progress on today?'
    '</div>',
    unsafe_allow_html=True
)

# Chat
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_message = st.chat_input("Talk to MORROW...")

if user_message:
    st.session_state.messages.append({
        "role": "user",
        "content": user_message
    })

    with st.chat_message("user"):
        st.write(user_message)

    response = (
        "I'm here to help you think clearly and plan ahead. "
        "Let's build something useful together."
    )

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    with st.chat_message("assistant"):
        st.write(response)
