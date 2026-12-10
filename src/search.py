from src.matcher import load_schemes


def search_schemes(query):

    schemes = load_schemes()

    query = query.strip().lower()

    if not query:
        return schemes

    results = []

    for scheme in schemes:

        searchable_text = (
            scheme["name"] + " "
            + scheme["category"] + " "
            + scheme["description"] + " "
            + scheme["benefits"]
        ).lower()

        if query in searchable_text:

            results.append(scheme)

    return results