import streamlit as st

from src.matcher import load_schemes, recommend_schemes
from src.search import search_schemes
from src.translations import translate
from src.chatbot import chat_with_ai, get_suggested_questions
from src.chatbot import chat_general, get_general_suggested_questions
from src.retriever import retrieve_schemes
from src.accessibility import (
    render_voice_input,
    render_voice_output,
    render_scheme_tools
)

# PAGE CONFIGURATION

st.set_page_config(
    page_title="JanSetu AI",
    page_icon="🇮🇳",
    layout="wide"
)


# SIDEBAR

with st.sidebar:

    st.title("🇮🇳 JanSetu AI")

    language = st.selectbox(
        "Language / भाषा",
        ["English", "Hindi", "Marathi"],
        format_func=lambda x: {
            "English": "English",
            "Hindi": "हिन्दी",
            "Marathi": "मराठी"
        }[x],
        key="selected_language"
    )


# TRANSLATION FUNCTIONS

def t(key):
    return translate(key, language)


def local(en, hi, mr):
    return {
        "English": en,
        "Hindi": hi,
        "Marathi": mr
    }[language]


category_keys = {
    "Student": "student",
    "Farmer": "farmer",
    "Senior Citizen": "senior",
    "Street Vendor": "vendor",
    "Artisan": "artisan",
    "Other": "other"
}


def category_label(category):

    if category in category_keys:
        return t(category_keys[category])

    extra = {
        "Women": local("Women", "महिलाएँ", "महिला"),
        "Pension": local("Pension", "पेंशन", "निवृत्तीवेतन"),
        "Housing": local("Housing", "आवास", "घरकुल"),
        "Insurance": local("Insurance", "बीमा", "विमा")
    }

    return extra.get(category, category)


# NAVIGATION

with st.sidebar:

    page = st.radio(
        t("navigation"),
        ["home", "find", "search", "assistant"],
        format_func=t,
        key="navigation_page"
    )

    st.divider()

    st.metric(
        t("total"),
        len(load_schemes())
    )

    st.caption("Maharashtra Pilot Project")


# MAIN HEADER

st.title("🇮🇳 JanSetu AI")

st.write(t("tagline"))

st.caption(t("disclaimer"))

st.divider()


# CONVERSATION MEMORY

if "chat_histories" not in st.session_state:

    st.session_state.chat_histories = {}


# DISPLAY SCHEME FUNCTION

def display_scheme(scheme, prefix):

    with st.container(border=True):

        st.subheader(scheme["name"])

        st.caption(
            category_label(scheme["category"])
        )

        st.write(scheme["description"])

        st.markdown(
            "**" + t("benefits") + "**"
        )

        st.write(scheme["benefits"])

        st.caption(
            local(
                "Preliminary information. Verify official rules.",
                "प्रारंभिक जानकारी। आधिकारिक नियमों की पुष्टि करें।",
                "प्राथमिक माहिती. अधिकृत नियमांची खात्री करा."
            )
        )

        # ELIGIBILITY RESULTS

        if "eligibility_result" in scheme:

            result = scheme["eligibility_result"]

            if result["failed"]:

                st.warning(t("not_match"))

            elif result["passed"]:

                st.success(t("potential"))

            else:

                st.info(t("more_info"))

            with st.expander(t("why")):

                for condition in result["passed"]:

                    st.write("✅ " + condition)

                for condition in result["failed"]:

                    st.write("❌ " + condition)

                for condition in result["pending"]:

                    st.write("⚠️ " + condition)

        # ELIGIBILITY REQUIREMENTS

        with st.expander(t("eligibility")):

            for condition in scheme["eligibility"]:

                st.write("• " + condition)

        # DOCUMENT CHECKLIST

        with st.expander(t("documents")):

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
                local(
                    f"{completed} of {total} completed",
                    f"{total} में से {completed} पूरे",
                    f"{total} पैकी {completed} पूर्ण"
                )
            )

            st.caption(
                local(
                    "Checklist completion does not confirm eligibility.",
                    "सूची पूरी होने से पात्रता की पुष्टि नहीं होती।",
                    "यादी पूर्ण झाली म्हणजे पात्रता निश्चित होत नाही."
                )
            )

                # DOWNLOAD CHECKLIST AND APPLICATION GUIDANCE

        render_scheme_tools(
            scheme,
            prefix,
            language
        )
        
        # OFFICIAL WEBSITE

        st.link_button(
            t("official"),
            scheme["official_url"]
        )

        if "application_url" in scheme:

            st.link_button(
                local(
                    "Application Portal",
                    "आवेदन पोर्टल",
                    "अर्ज पोर्टल"
                ),
                scheme["application_url"]
            )


# HOME PAGE

if page == "home":

    st.header(t("welcome"))

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            t("total"),
            len(load_schemes())
        )

    with col2:

        st.metric(
            local("Languages", "भाषाएँ", "भाषा"),
            3
        )

    with col3:

        st.metric(
            local("Pilot State", "राज्य", "राज्य"),
            local("Maharashtra", "महाराष्ट्र", "महाराष्ट्र")
        )

    st.divider()

    st.subheader(
        local(
            "How JanSetu AI Works",
            "जनसेतु एआई कैसे काम करता है",
            "जनसेतु एआय कसे काम करते"
        )
    )

    st.info(
        local(
            "Step 1: Enter your citizen profile.",
            "चरण 1: अपनी जानकारी दर्ज करें।",
            "पायरी 1: आपली माहिती भरा."
        )
    )

    st.info(
        local(
            "Step 2: Discover relevant schemes.",
            "चरण 2: संबंधित योजनाएँ खोजें।",
            "पायरी 2: संबंधित योजना शोधा."
        )
    )

    st.info(
        local(
            "Step 3: Check eligibility conditions.",
            "चरण 3: पात्रता की शर्तें देखें।",
            "पायरी 3: पात्रतेच्या अटी तपासा."
        )
    )

    st.info(
        local(
            "Step 4: Review required documents.",
            "चरण 4: आवश्यक दस्तावेज देखें।",
            "पायरी 4: आवश्यक कागदपत्रे तपासा."
        )
    )

    st.info(
        local(
            "Step 5: Ask JanSetu AI.",
            "चरण 5: जनसेतु एआई से पूछें।",
            "पायरी 5: जनसेतु एआयला विचारा."
        )
    )


# FIND MY SCHEMES PAGE

elif page == "find":

    st.header("👤 " + t("profile"))

    st.caption(t("privacy"))

    col1, col2 = st.columns(2)

    with col1:

        age = st.number_input(
            t("age"),
            min_value=1,
            max_value=120,
            value=20,
            key="profile_age"
        )

        state = st.selectbox(
            t("state"),
            ["Maharashtra", "Other State"],
            format_func=lambda x: (
                local("Maharashtra", "महाराष्ट्र", "महाराष्ट्र")
                if x == "Maharashtra"
                else local("Other State", "अन्य राज्य", "इतर राज्य")
            ),
            key="profile_state"
        )

    with col2:

        occupation = st.selectbox(
            t("occupation"),
            [
                "Student",
                "Farmer",
                "Senior Citizen",
                "Street Vendor",
                "Artisan",
                "Other"
            ],
            format_func=category_label,
            key="profile_occupation"
        )

        income_group = st.selectbox(
            t("income"),
            ["unknown", "low", "middle", "high"],
            format_func=lambda x: {
                "unknown": local(
                    "Prefer not to say",
                    "नहीं बताना चाहते",
                    "सांगू इच्छित नाही"
                ),
                "low": local(
                    "Up to ₹2.5 lakh",
                    "₹2.5 लाख तक",
                    "₹2.5 लाख पर्यंत"
                ),
                "middle": local(
                    "Above ₹2.5 lakh to ₹8 lakh",
                    "₹2.5 लाख से अधिक और ₹8 लाख तक",
                    "₹2.5 लाखांपेक्षा जास्त ते ₹8 लाख"
                ),
                "high": local(
                    "Above ₹8 lakh",
                    "₹8 लाख से अधिक",
                    "₹8 लाखांपेक्षा जास्त"
                )
            }[x],
            key="profile_income"
        )

    income_values = {
        "unknown": None,
        "low": 250000,
        "middle": 800000,
        "high": 800001
    }

    interests = st.multiselect(
        t("interests"),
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
        ],
        format_func=category_label,
        key="profile_interests"
    )

    profile = {
        "age": age,
        "state": state,
        "occupation": occupation,
        "income": income_values[income_group],
        "interests": interests
    }

    st.divider()

    st.header("📋 " + t("schemes"))

    if state != "Maharashtra":

        st.warning(
            local(
                "Personalized matching currently supports Maharashtra only.",
                "व्यक्तिगत योजना सुझाव अभी केवल महाराष्ट्र के लिए उपलब्ध हैं।",
                "वैयक्तिक योजना सूचना सध्या फक्त महाराष्ट्रासाठी उपलब्ध आहेत."
            )
        )

    else:

        schemes = recommend_schemes(profile)

        if schemes:

            st.success(
                local(
                    f"{len(schemes)} relevant schemes found.",
                    f"{len(schemes)} संबंधित योजनाएँ मिलीं।",
                    f"{len(schemes)} संबंधित योजना सापडल्या."
                )
            )

            for scheme in schemes:

                display_scheme(scheme, "recommendation")

        else:

            st.warning(t("no_results"))


# SEARCH SCHEMES PAGE

elif page == "search":

    st.header("🔍 " + t("search"))

    query = st.text_input(
        local(
            "Search by English scheme name or category",
            "योजना का अंग्रेजी नाम या श्रेणी खोजें",
            "योजनेचे इंग्रजी नाव किंवा प्रकार शोधा"
        ),
        placeholder="PM-KISAN, Farmer, Pension"
    )

    results = search_schemes(query)

    st.write(
        local(
            f"{len(results)} schemes found",
            f"{len(results)} योजनाएँ मिलीं",
            f"{len(results)} योजना सापडल्या"
        )
    )

    if results:

        for scheme in results:

            display_scheme(scheme, "search")

    else:

        st.warning(t("no_results"))


# ADVANCED AI CHATBOT PAGE

# ==========================================
# DAY 4.1 - ADVANCED GENERAL AI CHATBOT
# ==========================================

elif page == "assistant":

    st.header("🤖 " + t("assistant"))

    st.write(
        local(
            "Discover government schemes with JanSetu AI.",
            "जनसेतु एआई से सरकारी योजनाएँ खोजें।",
            "जनसेतु एआयच्या मदतीने सरकारी योजना शोधा."
        )
    )

    st.warning(t("privacy"))

    st.caption(
        local(
            "Questions and recent conversation are sent to Gemini AI. Do not enter sensitive personal information.",
            "प्रश्न और हाल की बातचीत जेमिनी एआई को भेजी जाती है। निजी जानकारी दर्ज न करें।",
            "प्रश्न आणि अलीकडील संभाषण जेमिनी एआयला पाठवले जाते. संवेदनशील माहिती देऊ नका."
        )
    )

    # ASSISTANT MODE SELECTION

    assistant_mode = st.radio(
        local(
            "Choose Assistant Mode",
            "सहायक का प्रकार चुनें",
            "सहाय्यकाचा प्रकार निवडा"
        ),
        ["general", "specific"],
        format_func=lambda mode: {
            "general": local(
                "General AI Assistant",
                "सामान्य एआई सहायक",
                "सामान्य एआय सहाय्यक"
            ),
            "specific": local(
                "Specific Scheme Assistant",
                "विशिष्ट योजना सहायक",
                "विशिष्ट योजना सहाय्यक"
            )
        }[mode],
        key="assistant_mode"
    )

    st.divider()

    selected_scheme = None

    # GENERAL AI MODE

    if assistant_mode == "general":

        st.success(
            local(
                "Ask about any government scheme in our database. No scheme selection required.",
                "हमारे डेटाबेस की किसी भी सरकारी योजना के बारे में पूछें। योजना चुनना आवश्यक नहीं है।",
                "आमच्या डेटाबेसमधील कोणत्याही सरकारी योजनेबद्दल विचारा. योजना निवडण्याची गरज नाही."
            )
        )

        history_key = "general_chat"

        suggested_questions = (
            get_general_suggested_questions(language)
        )

    # SPECIFIC SCHEME MODE

    else:

        schemes = load_schemes()

        if not schemes:

            st.warning(t("no_results"))

            st.stop()

        scheme_map = {
            scheme["id"]: scheme
            for scheme in schemes
        }

        selected_id = st.selectbox(
            local(
                "Select Government Scheme",
                "सरकारी योजना चुनें",
                "सरकारी योजना निवडा"
            ),
            list(scheme_map.keys()),
            format_func=lambda x: scheme_map[x]["name"],
            key="chat_scheme"
        )

        selected_scheme = scheme_map[selected_id]

        history_key = str(selected_id)

        suggested_questions = (
            get_suggested_questions(language)
        )

        st.info(selected_scheme["description"])

    # CONVERSATION MEMORY

    if "chat_histories" not in st.session_state:

        st.session_state.chat_histories = {}

    if history_key not in st.session_state.chat_histories:

        st.session_state.chat_histories[history_key] = []

    # CLEAR CHAT

    if st.button(
        "🗑️ " + t("clear"),
        key=f"clear_{history_key}"
    ):

        st.session_state.chat_histories[history_key] = []

    history = st.session_state.chat_histories[history_key]

    # DISPLAY CHAT HISTORY

    for message in history:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

    # SUGGESTED QUESTIONS

    with st.expander(
        "💡 " + t("suggested"),
        expanded=not bool(history)
    ):

        suggested_prompt = None

        for index, question in enumerate(
            suggested_questions
        ):

            if st.button(
                question,
                key=f"suggested_{history_key}_{index}",
                use_container_width=True
            ):

                suggested_prompt = question
    # VOICE INPUT

    voice_prompt = render_voice_input(
        language,
        history_key
    )

       # USER CHAT INPUT

    user_prompt = st.chat_input(
        local(
            "Ask about government schemes...",
            "सरकारी योजनाओं के बारे में पूछें...",
            "सरकारी योजनांबद्दल विचारा..."
        ),
        max_chars=1500
    )

    prompt = user_prompt or suggested_prompt or voice_prompt

    # GENERATE AI RESPONSE

    if prompt and prompt.strip():

        previous_history = history.copy()
        history.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user"):

            st.markdown(prompt)

        with st.chat_message("assistant"):

            with st.spinner(
                local(
                    "Finding relevant information...",
                    "संबंधित जानकारी खोज रहे हैं...",
                    "संबंधित माहिती शोधत आहे..."
                )
            ):

                if assistant_mode == "general":

                    answer = chat_general(
                        prompt,
                        language,
                        previous_history
                    )

                else:

                    answer = chat_with_ai(
                        prompt,
                        language,
                        selected_scheme,
                        previous_history
                    )

            st.markdown(answer)

            history.append({
            "role": "assistant",
            "content": answer,
            "language": language
        })
                # TEXT TO SPEECH

    render_voice_output(
        history,
        language,
        history_key
    )

    # OFFICIAL GOVERNMENT SOURCES

    st.divider()

    if assistant_mode == "specific":

        st.link_button(
            t("official"),
            selected_scheme["official_url"]
        )

    else:

        with st.expander(
            local(
                "🔗 Government Scheme Source Directory",
                "🔗 सरकारी योजनाओं के स्रोत",
                "🔗 सरकारी योजनांचे स्रोत"
            )
        ):

            user_questions = [
                message["content"]
                for message in history
                if message["role"] == "user"
            ]

            search_context = " ".join(user_questions[-3:])

            ranked_schemes = retrieve_schemes(
                search_context
            )

            st.caption(
                local(
                    "Database links ranked by relevance. These are not confirmed eligibility results or verified AI citations.",
                    "डेटाबेस के संबंधित लिंक। ये पात्रता की पुष्टि या सत्यापित एआई संदर्भ नहीं हैं।",
                    "डेटाबेसमधील संबंधित लिंक. ही पात्रतेची पुष्टी किंवा पडताळलेले एआय संदर्भ नाहीत."
                )
            )

            for scheme in ranked_schemes:

                st.link_button(
                    scheme["name"],
                    scheme["official_url"]
                )

    st.caption(t("disclaimer"))

# FOOTER

st.divider()

st.caption(
    "JanSetu AI | Day 5 | AI for Social Impact"
)