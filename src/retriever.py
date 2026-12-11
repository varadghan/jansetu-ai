import re

from src.matcher import load_schemes


# MULTILINGUAL CATEGORY KEYWORDS

CATEGORY_KEYWORDS = {

    "Student": [
        "student",
        "students",
        "school",
        "college",
        "education",
        "scholarship",
        "scholarships",
        "hostel",
        "tuition",
        "fees",
        "विद्यार्थी",
        "छात्र",
        "छात्रवृत्ति",
        "शिक्षण",
        "शिक्षा",
        "शिष्यवृत्ती",
        "शाळा",
        "स्कूल",
        "महाविद्यालय",
        "वसतिगृह"
    ],

    "Farmer": [
        "farmer",
        "farmers",
        "farming",
        "agriculture",
        "crop",
        "land",
        "kisan",
        "किसान",
        "शेतकरी",
        "शेती",
        "पीक",
        "फसल",
        "कृषि"
    ],

    "Senior Citizen": [
        "senior citizen",
        "old age",
        "elderly",
        "grandfather",
        "grandmother",
        "retired",
        "वृद्ध",
        "बुजुर्ग",
        "आजोबा",
        "आजी",
        "ज्येष्ठ नागरिक"
    ],

    "Women": [
        "woman",
        "women",
        "mother",
        "pregnancy",
        "pregnant",
        "maternity",
        "lpg",
        "महिला",
        "गर्भवती",
        "माता",
        "आई",
        "गॅस"
    ],

    "Pension": [
        "pension",
        "retirement",
        "retired",
        "old age",
        "पेंशन",
        "पेन्शन",
        "निवृत्तीवेतन"
    ],

    "Housing": [
        "house",
        "housing",
        "home",
        "awas",
        "घर",
        "आवास",
        "घरकुल",
        "मकान"
    ],

    "Street Vendor": [
        "street vendor",
        "hawker",
        "street business",
        "small shop",
        "फेरीवाला",
        "फेरीवाले",
        "रेहड़ी",
        "ठेला"
    ],

    "Artisan": [
        "artisan",
        "craftsman",
        "carpenter",
        "tailor",
        "blacksmith",
        "potter",
        "vishwakarma",
        "कारागीर",
        "कारीगर",
        "सुतार",
        "शिंपी",
        "कुंभार"
    ],

    "Insurance": [
        "insurance",
        "life insurance",
        "accident",
        "death benefit",
        "बीमा",
        "विमा",
        "अपघात",
        "जीवन विमा"
    ]
}


# CHECK WHETHER A KEYWORD EXISTS

def keyword_matches(text, keyword):

    text = text.casefold()
    keyword = keyword.casefold()

    if keyword.isascii():

        pattern = (
            r"\b" + re.escape(keyword) + r"\b"
        )

        return bool(re.search(pattern, text))

    return keyword in text


# DETECT RELEVANT CATEGORIES

def detect_categories(question):

    detected = []

    for category, keywords in CATEGORY_KEYWORDS.items():

        for keyword in keywords:

            if keyword_matches(question, keyword):

                detected.append(category)

                break

    return detected


# RETRIEVE GOVERNMENT SCHEMES

def retrieve_schemes(question):

    all_schemes = load_schemes()

    categories = detect_categories(question)

    ranked_schemes = []

    for scheme in all_schemes:

        score = 0

        scheme_name = scheme["name"].casefold()

        scheme_category = scheme["category"]

        question_text = question.casefold()

        # Category matching

        if scheme_category in categories:

            score += 10

        # Exact scheme name matching

        if scheme_name in question_text:

            score += 20

        # Individual scheme name keywords

        name_words = re.findall(
            r"[a-z0-9]+",
            scheme_name
        )

        ignored_words = {
            "pm",
            "goi",
            "yojana",
            "yojna",
            "scheme",
            "national",
            "government",
            "of",
            "the"
        }

        for word in set(name_words):

            if len(word) < 4:

                continue

            if word in ignored_words:

                continue

            if keyword_matches(question_text, word):

                score += 3

        ranked_schemes.append(
            (score, scheme)
        )

    # Highest relevance first

    ranked_schemes.sort(
        key=lambda item: item[0],
        reverse=True
    )

    return [
        scheme
        for score, scheme in ranked_schemes
    ]