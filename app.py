import streamlit as st

st.set_page_config(
    page_title="JanSetu AI",
    layout="centered"
)

st.title("JanSetu AI")

st.write("Connecting every citizen to their rights and opportunities.")

language = st.selectbox(
    "Choose your language",
    ["English", "हिन्दी", "मराठी"]
)

st.success(f"You chose: {language}")

st.info("This is the Day 1 test page. The real app comes later.")