(function () {

    const translations = {

        "Home": ["मुखपृष्ठ", "मुखपृष्ठ"],
        "Explore Schemes": ["योजनाएँ खोजें", "योजना शोधा"],
        "Eligibility": ["पात्रता", "पात्रता"],
        "AI Assistant": ["एआई सहायक", "एआय सहाय्यक"],
        "Updates": ["नई जानकारी", "नवीन माहिती"],
        "Get Started": ["शुरू करें", "सुरू करा"],

        "Your Government Scheme Companion": [
            "सरकारी योजनाओं में आपका साथी",
            "सरकारी योजनांसाठी आपला साथी"
        ],

        "Government Schemes,": [
            "सरकारी योजनाएँ,",
            "सरकारी योजना,"
        ],

        "Made Simple for Everyone.": [
            "सभी के लिए सरल।",
            "सर्वांसाठी सोप्या."
        ],

        "Check Eligibility →": [
            "पात्रता जाँचें →",
            "पात्रता तपासा →"
        ],

        "Talk to JanSetu AI": [
            "जनसेतु एआई से बात करें",
            "जनसेतु एआयशी बोला"
        ],

        "Find Schemes by Category": [
            "श्रेणी के अनुसार योजनाएँ खोजें",
            "गटानुसार योजना शोधा"
        ],

        "Students": ["विद्यार्थी", "विद्यार्थी"],
        "Student": ["विद्यार्थी", "विद्यार्थी"],
        "Farmers": ["किसान", "शेतकरी"],
        "Farmer": ["किसान", "शेतकरी"],
        "Women": ["महिलाएँ", "महिला"],
        "Senior Citizens": ["वरिष्ठ नागरिक", "ज्येष्ठ नागरिक"],
        "Senior Citizen": ["वरिष्ठ नागरिक", "ज्येष्ठ नागरिक"],
        "Employment": ["रोजगार", "रोजगार"],
        "Healthcare": ["स्वास्थ्य सेवा", "आरोग्य सेवा"],
        "Housing": ["आवास", "घरकुल"],
        "Small Businesses": ["छोटे व्यवसाय", "लघु व्यवसाय"],

        "Quick Eligibility Checker": [
            "त्वरित पात्रता जाँच",
            "त्वरित पात्रता तपासणी"
        ],

        "Which Schemes Can You Apply For?": [
            "आप किन योजनाओं के लिए आवेदन कर सकते हैं?",
            "आपण कोणत्या योजनांसाठी अर्ज करू शकता?"
        ],

        "Your Age": ["आपकी आयु", "आपले वय"],
        "Your State": ["आपका राज्य", "आपले राज्य"],
        "Occupation": ["व्यवसाय", "व्यवसाय"],
        "Maharashtra": ["महाराष्ट्र", "महाराष्ट्र"],
        "Other State": ["अन्य राज्य", "इतर राज्य"],
        "Select occupation": ["व्यवसाय चुनें", "व्यवसाय निवडा"],
        "Street Vendor": ["रेहड़ी-पटरी विक्रेता", "फेरीवाला"],
        "Artisan": ["कारीगर", "कारागीर"],
        "Homemaker": ["गृहिणी या गृहस्थ", "गृहिणी किंवा गृहस्थ"],
        "Employee": ["कर्मचारी", "कर्मचारी"],
        "Unemployed": ["बेरोजगार", "बेरोजगार"],
        "Other": ["अन्य", "इतर"],
        "None": ["कोई नहीं", "काही नाही"],

        "Annual Family Income (₹)": [
            "वार्षिक पारिवारिक आय (₹)",
            "वार्षिक कौटुंबिक उत्पन्न (₹)"
        ],

        "Additional Scheme Interest": [
            "अन्य योजना श्रेणी",
            "इतर योजनेचा गट"
        ],

        "Check My Eligibility →": [
            "मेरी पात्रता जाँचें →",
            "माझी पात्रता तपासा →"
        ],

        "Popular Government Schemes": [
            "लोकप्रिय सरकारी योजनाएँ",
            "लोकप्रिय सरकारी योजना"
        ],

        "Meet JanSetu AI": [
            "जनसेतु एआई से मिलें",
            "जनसेतु एआयला भेटा"
        ],

        "JanSetu AI Assistant": [
            "जनसेतु एआई सहायक",
            "जनसेतु एआय सहाय्यक"
        ],

        "Send": ["भेजें", "पाठवा"],

        "How JanSetu AI Works": [
            "जनसेतु एआई कैसे काम करता है",
            "जनसेतु एआय कसे कार्य करते"
        ],

        "Latest Government Updates": [
            "सरकारी जानकारी",
            "सरकारी माहिती"
        ],

        "Why Choose JanSetu AI?": [
            "जनसेतु एआई क्यों चुनें?",
            "जनसेतु एआय का निवडावे?"
        ],

        "Useful Links": [
            "उपयोगी लिंक",
            "उपयुक्त दुवे"
        ],

        "Search schemes...": [
            "योजनाएँ खोजें...",
            "योजना शोधा..."
        ],

        "Type your question here...": [
            "अपना प्रश्न यहाँ लिखें...",
            "आपला प्रश्न येथे लिहा..."
        ],

        "Enter age": [
            "आयु दर्ज करें",
            "वय नोंदवा"
        ]

    };


    const selector =
        document.getElementById("languageSelect") ||
        document.querySelector(".language-select");

    if (!selector) return;

    selector.id = "languageSelect";

    selector.disabled = false;

    const languages = [
        "English",
        "Hindi",
        "Marathi"
    ];

    Array.from(selector.options).forEach((option, index) => {

        if (languages[index]) {
            option.value = languages[index];
        }

    });


    const originalText = new WeakMap();

    const originalPlaceholders = new WeakMap();

    function changeLanguage() {

        const language = selector.value;

        const index = language === "Hindi" ? 0 :
                      language === "Marathi" ? 1 : -1;

        document.documentElement.lang =
            language === "Hindi" ? "hi" :
            language === "Marathi" ? "mr" : "en";


        document.querySelectorAll(
            "select:not(#languageSelect) option"
        ).forEach(option => {

            if (!option.hasAttribute("value")) {
                option.value = option.value;
            }

        });


        const walker = document.createTreeWalker(
            document.body,
            NodeFilter.SHOW_TEXT
        );

        let node;

        while ((node = walker.nextNode())) {

            if (!node.parentElement) continue;

            if (node.parentElement.closest(
                "script, style, #languageSelect, #schemeGrid, #chatMessages, #eligibilityResult"
            )) {
                continue;
            }

            if (!originalText.has(node)) {

                originalText.set(
                    node,
                    node.nodeValue.trim().replace(/\s+/g, " ")
                );

            }

            const english = originalText.get(node);

            if (translations[english]) {

                node.nodeValue = index === -1
                    ? english
                    : translations[english][index];

            }

        }


        document.querySelectorAll("[placeholder]").forEach(element => {

            if (!originalPlaceholders.has(element)) {

                originalPlaceholders.set(
                    element,
                    element.placeholder
                );

            }

            const english = originalPlaceholders.get(element);

            if (translations[english]) {

                element.placeholder = index === -1
                    ? english
                    : translations[english][index];

            }

        });

    }


    selector.addEventListener("change", changeLanguage);

    changeLanguage();

})();