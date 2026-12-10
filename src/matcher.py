import json
from pathlib import Path


DATA_FILE = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "schemes.json"
)


def load_schemes():

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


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