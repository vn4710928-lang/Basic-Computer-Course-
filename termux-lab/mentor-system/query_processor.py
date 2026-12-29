import unicodedata


STOPWORDS = {
    "क्या", "है", "होता", "के", "का", "की", "में",
    "और", "से", "को", "एक", "यह", "वह",
    "how", "what", "where", "when", "why",
    "is", "are", "am", "the", "a", "an",
    "of", "in", "on", "to", "for", "and"
}


def normalize_query(query):
    query = unicodedata.normalize("NFC", query)
    return query.casefold().strip()


def tokenize(query):
    tokens = []
    current = []

    for char in normalize_query(query):
        category = unicodedata.category(char)

        if category[0] in ("L", "M", "N"):
            current.append(char)
        else:
            if current:
                tokens.append("".join(current))
                current = []

    if current:
        tokens.append("".join(current))

    return tokens


def process_query(query):
    normalized = normalize_query(query)
    all_tokens = tokenize(normalized)

    search_terms = [
        token for token in all_tokens
        if token not in STOPWORDS
    ]

    return {
        "original": query,
        "normalized": normalized,
        "all_tokens": all_tokens,
        "search_terms": search_terms
    }
