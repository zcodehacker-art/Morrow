import streamlit as st

st.set_page_config(
    page_title="MORROW",
    page_icon="✦",
    layout="wide"
)

st.title("MORROW")
st.caption("Think ahead. Live aware.")

st.divider()

st.subheader("Good morning.")
st.write("What would you like to make progress on today?")

user_message = st.chat_input("Talk to MORROW...")

if user_message:
    st.chat_message("user").write(user_message)

    st.chat_message("assistant").write(
        "I'm here to help you think clearly and plan ahead. "
        "Let's build something useful together."
    )