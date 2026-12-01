
import re
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS
from nltk.stem import PorterStemmer, WordNetLemmatizer


# Initialize NLP tools
stemmer = PorterStemmer()
lemmatizer = WordNetLemmatizer()


# =====================================
# TEXT CLEANING
# =====================================

def clean_text(text):

    text = text.lower()

    text = re.sub(r"http\S+|www\S+", "", text)

    text = re.sub(
        r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b",
        "",
        text
    )

    text = re.sub(r"[^a-zA-Z\s]", " ", text)

    text = re.sub(r"\s+", " ", text).strip()

    return text


# =====================================
# TOKENIZATION
# =====================================

def tokenize_text(text):

    return text.split()


# =====================================
# STOPWORD REMOVAL
# =====================================

def remove_stopwords(tokens):

    return [
        word for word in tokens
        if word not in ENGLISH_STOP_WORDS
    ]


# =====================================
# STEMMING
# =====================================

def apply_stemming(tokens):

    return [
        stemmer.stem(word)
        for word in tokens
    ]


# =====================================
# LEMMATIZATION
# =====================================

def apply_lemmatization(tokens):

    return [
        lemmatizer.lemmatize(word)
        for word in tokens
    ]


# =====================================
# COMPLETE NLP PROCESSING
# =====================================

def preprocess_resume_text(text):

    cleaned_text = clean_text(text)

    tokens = tokenize_text(cleaned_text)

    filtered_tokens = remove_stopwords(tokens)

    lemmatized_tokens = apply_lemmatization(filtered_tokens)

    processed_text = " ".join(lemmatized_tokens)

    return processed_text
