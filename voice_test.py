import streamlit as st

from src.voice_helper import speech_to_text


st.set_page_config(
    page_title="JanSetu AI Voice Test",
    page_icon="🎙️",
    layout="centered"
)


st.title("🎙️ JanSetu AI Voice Assistant")

st.write(
    "Speak your question in English, Hindi or Marathi."
)


language = st.selectbox(
    "Select Language",
    ["English", "Hindi", "Marathi"]
)


st.warning(
    "Do not speak Aadhaar numbers, bank details "
    "or sensitive personal information."
)


recording = st.audio_input(
    "Record your question",
    sample_rate=16000
)


if recording:

    st.audio(recording)

    st.caption(
        "Your recording will be sent to Gemini AI "
        "when you click Convert Voice to Text."
    )

    if st.button(
        "Convert Voice to Text",
        type="primary"
    ):

        try:

            with st.spinner("Recognizing your voice..."):

                text = speech_to_text(
                    recording.getvalue(),
                    language
                )

            st.session_state["recognized_text"] = text

            st.success(
                "Voice recognized successfully!"
            )

        except Exception as error:

            st.session_state.pop("recognized_text", None)

            st.error(str(error))


if "recognized_text" in st.session_state:

    st.subheader("Recognized Question")

    st.write(
        st.session_state["recognized_text"]
    )


st.divider()

st.caption(
    "JanSetu AI | Day 5 | Voice Recognition Test"
)