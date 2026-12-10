import json
from pathlib import Path

from src.eligibility import check_eligibility


DATA_FILE = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "schemes.json"
)


# Load government scheme database

def load_schemes():

    with open(DATA_FILE, "r", encoding="utf-8") as file:

        return json.load(file)


# Original matching function

def match_schemes(age_group, state, occupation):

    schemes = load_schemes()

    matched = []

    if state != "Maharashtra":

        return matched

    for scheme in schemes:

        if scheme["category"] == "Senior Citizen":

            if age_group == "65 and above":

                matched.append(scheme)

        elif scheme["category"] == occupation:

            matched.append(scheme)

    return matched


# Advanced recommendation engine

def recommend_schemes(profile):

    schemes = load_schemes()

    occupation = profile.get("occupation")
    state = profile.get("state")
    age = profile.get("age")

    interests = profile.get("interests") or []

    recommendations = []

    if state != "Maharashtra":

        return recommendations

    categories = set(interests)

    if occupation:

        categories.add(occupation)

    if age is not None and age >= 65:

        categories.add("Senior Citizen")

    for scheme in schemes:

        if scheme["category"] not in categories:

            continue

        result = check_eligibility(
            scheme,
            profile
        )

        recommendation = scheme.copy()

        recommendation["eligibility_result"] = result

        recommendations.append(recommendation)

    # Show matching conditions first

    recommendations.sort(
        key=lambda scheme: len(
            scheme["eligibility_result"]["failed"]
        )
    )

    return recommendations