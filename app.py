import streamlit as st

from src.matcher import match_schemes
from src.ai_helper import ask_ai


st.set_page_config(
    page_title="JanSetu AI",
    page_icon="🇮🇳",
    layout="wide"
)


st.title("🇮🇳 JanSetu AI")

st.write(
    "Connecting every citizen to their rights and opportunities."
)

st.divider()


# Language Selection

language = st.selectbox(
    "Choose your language",
    ["English", "Hindi", "Marathi"]
)


# Citizen Profile

st.header("👤 Citizen Profile")

col1, col2, col3 = st.columns(3)

with col1:

    age_group = st.selectbox(
        "Select your age group",
        [
            "Below 18",
            "18 to 64",
            "65 and above"
        ],
        index=1
    )

with col2:

    state = st.selectbox(
        "Select your state",
        [
            "Maharashtra",
            "Other State"
        ]
    )

with col3:

    occupation = st.selectbox(
        "Select your occupation",
        [
            "Student",
            "Farmer",
            "Senior Citizen",
            "Other"
        ]
    )


st.divider()


# Government Scheme Recommendations

st.header("📋 Suggested Government Schemes")

st.caption(
    "These are preliminary suggestions, not confirmed eligibility decisions."
)

schemes = match_schemes(
    age_group,
    state,
    occupation
)


if schemes:

    st.success(
        f"{len(schemes)} potentially relevant scheme(s) found."
    )

    for scheme in schemes:

        with st.container(border=True):

            st.subheader(scheme["name"])

            st.write(scheme["description"])

            st.markdown("**Benefits**")

            st.write(scheme["benefits"])

            with st.expander("View Eligibility"):

                for condition in scheme["eligibility"]:
                    st.write("• " + condition)

            with st.expander("Check Documents"):

                for document in scheme["documents"]:
                    st.write("• " + document)

            st.link_button(
                "Official Government Information",
                scheme["official_url"]
            )

            if "application_url" in scheme:

                st.link_button(
                    "Application Portal",
                    scheme["application_url"]
                )

else:

    st.warning(
        "No matching schemes in our current database. "
        "More schemes will be added later."
    )


st.divider()


# Gemini AI Assistant

st.header("🤖 JanSetu AI Assistant")

st.write(
    "Ask questions about your suggested government schemes."
)

if schemes:

    selected_name = st.selectbox(
        "Select a scheme",
        [scheme["name"] for scheme in schemes]
    )

    selected_scheme = next(
        scheme for scheme in schemes
        if scheme["name"] == selected_name
    )

    st.caption(
        "Do not enter Aadhaar numbers, bank details, "
        "phone numbers or other personal information."
    )

    question = st.text_area(
        "Ask your question",
        placeholder="What documents are required?"
    )

    if st.button("Ask JanSetu AI", type="primary"):

        if question.strip():

            with st.spinner("Generating answer..."):

                answer = ask_ai(
                    question,
                    language,
                    selected_scheme
                )

            st.markdown(answer)

            st.link_button(
                "Verify on Official Website",
                selected_scheme["official_url"]
            )

            st.caption(
                "AI-generated explanation. "
                "Verify information with the official department."
            )

        else:

            st.warning("Please enter your question.")

else:

    st.info(
        "Select a profile with a matching scheme "
        "to use the AI assistant."
    )


st.divider()

st.caption(
    "JanSetu AI | Hackathon Prototype | Day 2"
)