
from sklearn.feature_extraction.text import TfidfVectorizer


def extract_keywords(text, top_n=10):

    if not text.strip():
        return []

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2),
        max_features=100
    )

    try:

        matrix = vectorizer.fit_transform([text])

        scores = matrix.toarray()[0]

        words = vectorizer.get_feature_names_out()

        keyword_scores = list(zip(words, scores))

        keyword_scores.sort(
            key=lambda item: item[1],
            reverse=True
        )

        keywords = [
            word for word, score in keyword_scores[:top_n]
        ]

        return keywords

    except ValueError:
        return []
