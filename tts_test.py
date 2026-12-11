import streamlit as st

from src.tts_helper import text_to_speech


st.set_page_config(
    page_title="JanSetu AI Speech Test",
    page_icon="🔊"
)


st.title("🔊 JanSetu AI Voice Response")

language = st.selectbox(
    "Select Language",
    ["English", "Hindi", "Marathi"]
)


samples = {

    "English":
        "Welcome to JanSetu AI. "
        "I can help you find government schemes.",

    "Hindi":
        "जनसेतु एआई में आपका स्वागत है। "
        "मैं सरकारी योजनाएँ खोजने में आपकी मदद कर सकता हूँ।",

    "Marathi":
        "जनसेतु एआयमध्ये आपले स्वागत आहे. "
        "मी तुम्हाला सरकारी योजना शोधण्यास मदत करू शकतो."
}


text = st.text_area(
    "Enter text",
    value=samples[language],
    key=f"text_{language}",
    max_chars=3000,
    height=150
)


st.caption(
    "Text is sent to an external speech service. "
    "Do not enter sensitive personal information."
)


if st.button("🔊 Generate Voice"):

    try:

        with st.spinner("Generating audio..."):

            audio = text_to_speech(
                text,
                language
            )

        st.success("Audio generated successfully!")

        st.audio(
            audio,
            format="audio/mp3"
        )

    except Exception:

        st.error(
            "Unable to generate audio. "
            "Check your internet connection."
        )


st.caption("JanSetu AI | Day 5 | Speech Test")