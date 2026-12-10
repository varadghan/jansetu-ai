import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "data" / "schemes.json"

with open(DATA_FILE, "r", encoding="utf-8") as file:
    schemes = json.load(file)


new_schemes = [
    {
        "id": 5,
        "name": "Dr. Panjabrao Deshmukh Vasatigruh Nirvah Bhatta Yojna",
        "category": "Student",
        "description": "Hostel and living expense assistance for eligible technical education students.",
        "benefits": "Food, accommodation and subsistence allowance according to scheme rules.",
        "eligibility": [
            "Maharashtra domicile",
            "Eligible technical or professional course",
            "Admission through CAP",
            "Annual family income not more than Rs. 8 lakh",
            "Other official conditions apply"
        ],
        "documents": [
            "Domicile certificate",
            "Income certificate or applicable parent occupation certificate",
            "Marksheets",
            "Hostel documents",
            "CAP admission documents"
        ],
        "official_url": "https://mahadbt.maharashtra.gov.in/SchemeData/SchemeData?str=E9DDFA703C38E51A3D30C2CB15631E4E31F4E2AFF5E4258B33E89887D583052E",
        "application_url": "https://mahadbt2.maharashtra.gov.in/"
    },
    {
        "id": 6,
        "name": "Government of India Post-Matric Scholarship",
        "category": "Student",
        "description": "Educational assistance for eligible Scheduled Caste students.",
        "benefits": "Eligible education fees and maintenance assistance.",
        "eligibility": [
            "Eligible Scheduled Caste student",
            "Maharashtra residence",
            "Post-matric education",
            "Check applicable family income limit and other rules"
        ],
        "documents": [
            "Check caste certificate requirements",
            "Check income certificate requirements",
            "Check educational documents"
        ],
        "official_url": "https://www.mahadbt.maharashtra.gov.in/SchemeData/SchemeData?str=E9DDFA703C38E51ACE99921E698B1EE85995B38445F14746E1B0DD7E66FFF88B",
        "application_url": "https://mahadbt2.maharashtra.gov.in/"
    },
    {
        "id": 7,
        "name": "Post-Matric Tuition Fee and Examination Fee Freeship",
        "category": "Student",
        "description": "Fee reimbursement for eligible Scheduled Caste and Neo-Buddhist students.",
        "benefits": "Reimbursement of applicable compulsory education fees.",
        "eligibility": [
            "Maharashtra resident",
            "Scheduled Caste or Neo-Buddhist category",
            "Annual parental income above Rs. 2.5 lakh",
            "Recognized institution and other official conditions"
        ],
        "documents": [
            "Income certificate",
            "Caste certificate",
            "Caste validity certificate",
            "Previous marksheets",
            "CAP allotment letter where applicable"
        ],
        "official_url": "https://mahadbt.maharashtra.gov.in/SchemeData/SchemeData?str=E9DDFA703C38E51AE0CB048159E784170A4F3BD768B3A64E4772B0EF7B9990B2",
        "application_url": "https://mahadbt2.maharashtra.gov.in/"
    },
    {
        "id": 8,
        "name": "Pradhan Mantri Ujjwala Yojana",
        "category": "Women",
        "description": "Clean cooking fuel assistance for eligible households.",
        "benefits": "Deposit-free LPG connection for eligible applicants.",
        "eligibility": [
            "Woman aged 18 years or above",
            "Eligible poor household",
            "No existing household LPG connection",
            "Other scheme conditions apply"
        ],
        "documents": [
            "KYC application form",
            "Family composition document",
            "Applicable deprivation declaration",
            "Check identity and bank document requirements"
        ],
        "official_url": "https://www.pmuy.gov.in/ujjwala2.html"
    },
    {
        "id": 9,
        "name": "Atal Pension Yojana",
        "category": "Pension",
        "description": "Contribution-based retirement pension scheme.",
        "benefits": "Pension after age 60 according to selected contribution plan.",
        "eligibility": [
            "Entry age between 18 and 40 years",
            "Eligible bank or post office savings account",
            "Income taxpayers are not eligible for new enrolment under applicable rules"
        ],
        "documents": [
            "Check identity proof",
            "Check bank account requirements",
            "Check enrolment form"
        ],
        "official_url": "https://pfrda.org.in/en/web/pfrda/schemes/atal-pension-yojana-apy"
    },
    {
        "id": 10,
        "name": "Pradhan Mantri Awas Yojana Gramin",
        "category": "Housing",
        "description": "Housing assistance for eligible rural households.",
        "benefits": "Financial assistance for construction of permanent rural housing.",
        "eligibility": [
            "Eligible rural household",
            "Homeless or living in qualifying inadequate housing",
            "Official beneficiary selection and exclusion rules apply"
        ],
        "documents": [
            "Check household survey records",
            "Check identity requirements",
            "Confirm requirements with Gram Panchayat"
        ],
        "official_url": "https://rdd.maharashtra.gov.in/en/scheme/pradhan-mantri-awas-yojana-rural/"
    },
    {
        "id": 11,
        "name": "PM SVANidhi",
        "category": "Street Vendor",
        "description": "Financial assistance through working capital loans for eligible street vendors.",
        "benefits": "Collateral-free working capital loans under applicable conditions.",
        "eligibility": [
            "Eligible street vendor",
            "Valid vending certificate or letter of recommendation as applicable",
            "Current scheme conditions apply"
        ],
        "documents": [
            "Certificate of vending or letter of recommendation",
            "Check identity documents",
            "Check bank account requirements"
        ],
        "official_url": "https://www.pib.gov.in/PressNoteDetails.aspx?ModuleId=4&NoteId=158727&lang=1&reg=3"
    },
    {
        "id": 12,
        "name": "PM Vishwakarma",
        "category": "Artisan",
        "description": "Support for traditional artisans and craftspeople.",
        "benefits": "Skill development, toolkit assistance and eligible credit support.",
        "eligibility": [
            "Age 18 years or above",
            "Working in an approved traditional trade",
            "Family and previous loan restrictions apply"
        ],
        "documents": [
            "Check identity proof",
            "Check trade verification requirements",
            "Check registration requirements"
        ],
        "official_url": "https://pmvishwakarma.gov.in/"
    },
    {
        "id": 13,
        "name": "Pradhan Mantri Matru Vandana Yojana",
        "category": "Women",
        "description": "Maternity assistance for eligible pregnant women and lactating mothers.",
        "benefits": "Financial maternity support according to applicable scheme conditions.",
        "eligibility": [
            "Eligible pregnant woman or lactating mother",
            "Must satisfy an approved beneficiary category",
            "Current maternity and registration conditions apply"
        ],
        "documents": [
            "Check maternity registration records",
            "Check beneficiary category proof",
            "Check bank account requirements"
        ],
        "official_url": "https://www.wcd.gov.in/women/pradhan-mantri-matru-vandana-yojna"
    },
    {
        "id": 14,
        "name": "Pradhan Mantri Jeevan Jyoti Bima Yojana",
        "category": "Insurance",
        "description": "Renewable life insurance scheme.",
        "benefits": "Life insurance cover of Rs. 2 lakh, subject to policy conditions and premium payment.",
        "eligibility": [
            "Entry age between 18 and 50 years",
            "Eligible bank or post office account",
            "Consent for premium payment through auto-debit"
        ],
        "documents": [
            "Check bank account requirements",
            "Check enrolment form",
            "Check auto-debit consent requirements"
        ],
        "official_url": "https://financialservices.gov.in/pmjjby"
    },
    {
        "id": 15,
        "name": "Pradhan Mantri Suraksha Bima Yojana",
        "category": "Insurance",
        "description": "Accident insurance scheme.",
        "benefits": "Insurance protection against covered accidental death and disability.",
        "eligibility": [
            "Eligible account holder",
            "Must satisfy current age and enrolment conditions",
            "Applicable premium payment and policy rules"
        ],
        "documents": [
            "Check bank account requirements",
            "Check enrolment form",
            "Check identity requirements"
        ],
        "official_url": "https://financialservices.gov.in/pmsby"
    }
]


# Prevent duplicate entries

existing_ids = {scheme["id"] for scheme in schemes}

added = 0

for scheme in new_schemes:

    if scheme["id"] not in existing_ids:

        scheme["source_reviewed"] = "2026-12-10"
        scheme["verification_status"] = "Preliminary"

        schemes.append(scheme)
        existing_ids.add(scheme["id"])

        added += 1


# Save updated database

with open(DATA_FILE, "w", encoding="utf-8") as file:

    json.dump(
        schemes,
        file,
        indent=4,
        ensure_ascii=False
    )


print("Database updated successfully!")
print("New schemes added:", added)
print("Total schemes:", len(schemes))