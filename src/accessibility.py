import streamlit as st
import hashlib

from src.voice_helper import speech_to_text
from src.tts_helper import text_to_speech


def label(language, en, hi, mr):

    return {
        "English": en,
        "Hindi": hi,
        "Marathi": mr
    }.get(language, en)


# ==========================================
# VOICE INPUT
# ==========================================

def render_voice_input(language, history_key):

    voice_prompt = None

    draft_key = f"voice_draft_{history_key}"

    with st.expander(
        label(
            language,
            "🎙️ Ask Using Your Voice",
            "🎙️ बोलकर प्रश्न पूछें",
            "🎙️ बोलून प्रश्न विचारा"
        )
    ):

        st.caption(
            label(
                language,
                "Your recording is sent to Gemini AI when you convert it. Do not speak sensitive personal information.",
                "रिकॉर्डिंग जेमिनी एआई को भेजी जाएगी। निजी जानकारी न बोलें।",
                "रेकॉर्डिंग जेमिनी एआयला पाठवले जाईल. संवेदनशील माहिती बोलू नका."
            )
        )

        recording = st.audio_input(
            label(
                language,
                "Record your question",
                "अपना प्रश्न रिकॉर्ड करें",
                "आपला प्रश्न रेकॉर्ड करा"
            ),
            sample_rate=16000,
            key=f"recording_{history_key}"
        )

        if recording is not None:

            if st.button(
                label(
                    language,
                    "Convert Voice to Text",
                    "आवाज को टेक्स्ट में बदलें",
                    "आवाजाचे मजकुरात रूपांतर करा"
                ),
                key=f"convert_{history_key}"
            ):

                try:

                    with st.spinner("Recognizing speech..."):

                        recognized = speech_to_text(
                            recording.getvalue(),
                            language
                        )

                    st.session_state[draft_key] = recognized[:1500]

                    st.success("Voice recognized successfully!")

                    if len(recognized) > 1500:

                        st.warning(
                            "Recording text was shortened to 1500 characters."
                        )

                except Exception as error:

                    st.session_state[draft_key] = ""

                    st.error(str(error))

        if draft_key not in st.session_state:

            st.session_state[draft_key] = ""

        recognized_text = st.text_area(
            label(
                language,
                "Review or edit your question",
                "अपना प्रश्न जाँचें या बदलें",
                "आपला प्रश्न तपासा किंवा बदला"
            ),
            key=draft_key,
            max_chars=1500
        )

        if st.button(
            label(
                language,
                "Send Voice Question",
                "प्रश्न भेजें",
                "प्रश्न पाठवा"
            ),
            key=f"send_voice_{history_key}",
            disabled=not recognized_text.strip()
        ):

            voice_prompt = recognized_text.strip()

    return voice_prompt


# ==========================================
# AI VOICE RESPONSE
# ==========================================

def render_voice_output(history, language, history_key):

    answers = [
        message
        for message in history
        if message["role"] == "assistant"
    ]

    audio_key = f"generated_audio_{history_key}"

    if not answers:

        st.session_state.pop(audio_key, None)

        return

    latest_message = answers[-1]

    latest_answer = latest_message["content"]

    answer_language = latest_message.get(
        "language",
        language
    )

    answer_hash = hashlib.sha256(
        (
            answer_language + latest_answer
        ).encode("utf-8")
    ).hexdigest()

    with st.expander(
        label(
            language,
            "🔊 Listen to AI Answer",
            "🔊 एआई का उत्तर सुनें",
            "🔊 एआयचे उत्तर ऐका"
        )
    ):

        st.caption(
            label(
                language,
                "The answer text is sent to an external speech service.",
                "उत्तर का टेक्स्ट बाहरी आवाज सेवा को भेजा जाता है।",
                "उत्तराचा मजकूर बाह्य आवाज सेवेला पाठवला जातो."
            )
        )

        if st.button(
            label(
                language,
                "Generate Audio",
                "ऑडियो बनाएँ",
                "ऑडिओ तयार करा"
            ),
            key=f"generate_audio_{history_key}"
        ):

            try:

                with st.spinner("Generating voice..."):

                    audio = text_to_speech(
                        latest_answer,
                        answer_language
                    )

                st.session_state[audio_key] = {
                    "hash": answer_hash,
                    "audio": audio
                }

            except Exception:

                st.session_state.pop(audio_key, None)

                st.error(
                    "Unable to generate audio. Please check your internet connection."
                )

        saved_audio = st.session_state.get(audio_key)

        if saved_audio and saved_audio["hash"] == answer_hash:

            st.audio(
                saved_audio["audio"],
                format="audio/mpeg"
            )


# ==========================================
# DOWNLOADABLE DOCUMENT CHECKLIST
# ==========================================

def render_scheme_tools(scheme, prefix, language):

    documents = scheme.get("documents", [])

    checklist = [
        "JANSETU AI",
        "Government Scheme Document Checklist",
        "",
        f"Scheme: {scheme['name']}",
        "",
        "Required documents:",
        ""
    ]

    for index, document in enumerate(documents):

        checked = st.session_state.get(
            f"{prefix}_{scheme['id']}_{index}",
            False
        )

        mark = "[X]" if checked else "[ ]"

        checklist.append(
            f"{mark} {document}"
        )

    checklist.extend([
        "",
        "Official website:",
        scheme.get("official_url", ""),
        "",
        "Important:",
        "This is preliminary information.",
        "Verify all requirements on the official portal.",
        "Completing this checklist does not guarantee eligibility."
    ])

    checklist_text = "\n".join(checklist)

    st.download_button(
        label(
            language,
            "📥 Download Document Checklist",
            "📥 दस्तावेज सूची डाउनलोड करें",
            "📥 कागदपत्रांची यादी डाउनलोड करा"
        ),
        data=checklist_text.encode("utf-8-sig"),
        file_name=f"jansetu_checklist_{scheme['id']}.txt",
        mime="text/plain",
        key=f"download_{prefix}_{scheme['id']}"
    )

    # GENERAL APPLICATION GUIDANCE

    with st.expander(
        label(
            language,
            "📝 How to Apply",
            "📝 आवेदन कैसे करें",
            "📝 अर्ज कसा करावा"
        )
    ):

        steps = {

            "English": [
                "Open the official government website.",
                "Read the latest eligibility requirements.",
                "Prepare the required documents.",
                "Check the official application process.",
                "Submit the application through the authorized channel.",
                "Save the acknowledgement if provided.",
                "Check your application status."
            ],

            "Hindi": [
                "सरकारी वेबसाइट खोलें।",
                "पात्रता के नवीनतम नियम पढ़ें।",
                "आवश्यक दस्तावेज तैयार करें।",
                "आधिकारिक आवेदन प्रक्रिया देखें।",
                "अधिकृत माध्यम से आवेदन जमा करें।",
                "यदि उपलब्ध हो तो आवेदन की रसीद सुरक्षित रखें।",
                "आवेदन की स्थिति जाँचें।"
            ],

            "Marathi": [
                "अधिकृत सरकारी वेबसाइट उघडा.",
                "पात्रतेचे नवीनतम नियम वाचा.",
                "आवश्यक कागदपत्रे तयार करा.",
                "अधिकृत अर्ज प्रक्रिया तपासा.",
                "अधिकृत माध्यमातून अर्ज सादर करा.",
                "पावती मिळाल्यास ती जतन करा.",
                "अर्जाची स्थिती तपासा."
            ]
        }

        for index, step in enumerate(
            steps.get(language, steps["English"]),
            start=1
        ):

            st.write(f"{index}. {step}")

        st.warning(
            label(
                language,
                "These are general steps. The actual process depends on the scheme.",
                "ये सामान्य चरण हैं। वास्तविक प्रक्रिया योजना पर निर्भर करती है।",
                "या सामान्य पायऱ्या आहेत. प्रत्यक्ष प्रक्रिया योजनेनुसार बदलू शकते."
            )
        )