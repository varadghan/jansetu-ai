import streamlit as st

from src.matcher import load_schemes, recommend_schemes
from src.search import search_schemes
from src.eligibility import check_eligibility
from src.ai_helper import ask_ai


# Page Configuration

st.set_page_config(
    page_title="JanSetu AI",
    page_icon="🇮🇳",
    layout="wide"
)


# Website Header

st.title("🇮🇳 JanSetu AI")

st.write(
    "Connecting every citizen to their rights and opportunities."
)

st.caption(
    "Independent hackathon prototype — "
    "Not an official government application."
)

st.divider()


# Sidebar

with st.sidebar:

    st.header("JanSetu AI")

    language = st.selectbox(
        "Choose Language",
        ["English", "Hindi", "Marathi"]
    )

    page = st.radio(
        "Navigation",
        [
            "Home",
            "Find My Schemes",
            "Search Schemes",
            "AI Assistant"
        ]
    )

    st.divider()

    st.metric(
        "Available Government Schemes",
        len(load_schemes())
    )

    st.caption("Maharashtra Pilot Project")


# Display Scheme Function

def display_scheme(scheme, prefix):

    with st.container(border=True):

        st.subheader(scheme["name"])

        st.caption(scheme["category"])

        st.write(scheme["description"])

        st.markdown("**Benefits**")

        st.write(scheme["benefits"])

        st.caption(
            "Preliminary scheme information. "
            "Verify current rules on the official website."
        )

        # Eligibility Results

        if "eligibility_result" in scheme:

            result = scheme["eligibility_result"]

            if result["failed"]:

                st.warning(
                    "Does not match selected conditions"
                )

            elif result["passed"]:

                st.success(
                    "Potentially eligible"
                )

            else:

                st.info(
                    "More information required"
                )

            with st.expander("Why this recommendation?"):

                for condition in result["passed"]:

                    st.write("✅ " + condition)

                for condition in result["failed"]:

                    st.write("❌ " + condition)

                for condition in result["pending"]:

                    st.write("⚠️ " + condition)

        # Eligibility Information

        with st.expander("View Eligibility Requirements"):

            for condition in scheme["eligibility"]:

                st.write("• " + condition)

        # Interactive Document Checklist

        with st.expander("Document Checklist"):

            completed = 0

            documents = scheme["documents"]

            for index, document in enumerate(documents):

                checked = st.checkbox(
                    document,
                    key=f"{prefix}_{scheme['id']}_{index}"
                )

                if checked:

                    completed += 1

            total = len(documents)

            if total > 0:

                st.progress(completed / total)

            st.write(
                f"{completed} of {total} checklist items completed"
            )

            st.caption(
                "Checklist completion does not confirm "
                "application readiness or eligibility."
            )

        # Official Website

        st.link_button(
            "Official Government Information",
            scheme["official_url"]
        )

        if "application_url" in scheme:

            st.link_button(
                "Application Portal",
                scheme["application_url"]
            )


# HOME PAGE

if page == "Home":

    st.header("Welcome to JanSetu AI")

    st.write(
        "Discover government schemes, understand their "
        "benefits and get AI-powered explanations."
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Government Schemes",
            len(load_schemes())
        )

    with col2:

        st.metric("AI Languages", 3)

    with col3:

        st.metric("Pilot State", "Maharashtra")

    st.divider()

    st.subheader("How JanSetu AI Works")

    st.info("Step 1: Enter your citizen profile.")

    st.info("Step 2: Discover relevant government schemes.")

    st.info("Step 3: Check preliminary eligibility.")

    st.info("Step 4: Review the document checklist.")

    st.info("Step 5: Ask the AI assistant for guidance.")

    st.success(
        "Select Find My Schemes from the sidebar to begin."
    )


# FIND MY SCHEMES PAGE

elif page == "Find My Schemes":

    st.header("👤 Citizen Profile")

    st.caption(
        "Enter general profile information. "
        "Do not enter Aadhaar, bank details or your name."
    )

    col1, col2 = st.columns(2)

    with col1:

        age = st.number_input(
            "Enter your age",
            min_value=1,
            max_value=120,
            value=20
        )

        state = st.selectbox(
            "Select your state",
            [
                "Maharashtra",
                "Other State"
            ]
        )

    with col2:

        occupation = st.selectbox(
            "Select your occupation",
            [
                "Student",
                "Farmer",
                "Senior Citizen",
                "Street Vendor",
                "Artisan",
                "Other"
            ]
        )

        income_group = st.selectbox(
            "Annual family income",
            [
                "Prefer not to say",
                "Up to Rs. 2.5 lakh",
                "Above Rs. 2.5 lakh to Rs. 8 lakh",
                "Above Rs. 8 lakh"
            ]
        )

    income_values = {
        "Prefer not to say": None,
        "Up to Rs. 2.5 lakh": 250000,
        "Above Rs. 2.5 lakh to Rs. 8 lakh": 800000,
        "Above Rs. 8 lakh": 800001
    }

    income = income_values[income_group]

    interests = st.multiselect(
        "Select your areas of interest",
        [
            "Student",
            "Farmer",
            "Senior Citizen",
            "Women",
            "Pension",
            "Housing",
            "Street Vendor",
            "Artisan",
            "Insurance"
        ]
    )

    profile = {
        "age": age,
        "state": state,
        "occupation": occupation,
        "income": income,
        "interests": interests
    }

    st.caption(
        "Income ranges are used only for the preliminary "
        "threshold checks currently implemented."
    )

    st.divider()

    st.header("📋 Recommended Government Schemes")

    if state != "Maharashtra":

        st.warning(
            "Personalized recommendations are currently "
            "limited to Maharashtra."
        )

    else:

        schemes = recommend_schemes(profile)

        if schemes:

            st.success(
                f"{len(schemes)} relevant schemes found."
            )

            st.caption(
                "Results include both matching and "
                "non-matching conditions for comparison."
            )

            for scheme in schemes:

                display_scheme(
                    scheme,
                    "recommendation"
                )

        else:

            st.warning(
                "No matching schemes in the current database. "
                "Try selecting additional interests."
            )


# SEARCH SCHEMES PAGE

elif page == "Search Schemes":

    st.header("🔍 Search Government Schemes")

    query = st.text_input(
        "Search by scheme name or category",
        placeholder="Example: Farmer, Pension, Scholarship"
    )

    results = search_schemes(query)

    st.write(
        f"{len(results)} schemes found."
    )

    if results:

        for scheme in results:

            display_scheme(
                scheme,
                "search"
            )

    else:

        st.warning(
            "No schemes found. Try another search."
        )


# AI ASSISTANT PAGE

elif page == "AI Assistant":

    st.header("🤖 JanSetu AI Assistant")

    st.write(
        "Ask questions about government schemes in "
        "English, Hindi or Marathi."
    )

    schemes = load_schemes()

    if schemes:

        selected_name = st.selectbox(
            "Select Government Scheme",
            [
                scheme["name"]
                for scheme in schemes
            ]
        )

        selected_scheme = next(
            scheme
            for scheme in schemes
            if scheme["name"] == selected_name
        )

        st.info(
            selected_scheme["description"]
        )

        st.warning(
            "Your question is sent to Gemini AI. "
            "Do not enter personal, financial or "
            "identification information."
        )

        question = st.text_area(
            "Ask your question",
            placeholder="What documents are required?"
        )

        if st.button(
            "Ask JanSetu AI",
            type="primary"
        ):

            if question.strip():

                with st.spinner(
                    "JanSetu AI is generating an answer..."
                ):

                    answer = ask_ai(
                        question,
                        language,
                        selected_scheme
                    )

                st.subheader("AI Response")

                st.markdown(answer)

                st.link_button(
                    "Verify on Official Website",
                    selected_scheme["official_url"]
                )

                st.caption(
                    "AI-generated information may contain "
                    "errors. Confirm all details with the "
                    "official government department."
                )

            else:

                st.warning(
                    "Please enter a question."
                )

    else:

        st.warning("No scheme data available.")


# Footer

st.divider()

st.caption(
    "JanSetu AI | Day 3 | AI for Social Impact"
)