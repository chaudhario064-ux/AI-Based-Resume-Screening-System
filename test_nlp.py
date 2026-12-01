
from nlp_processor import (
    clean_text,
    tokenize_text,
    remove_stopwords,
    apply_stemming,
    apply_lemmatization,
    preprocess_resume_text
)

# Sample Resume Text
text = "The developers are building applications and managing databases."

print("ORIGINAL TEXT:")
print(text)


# Text Cleaning
cleaned = clean_text(text)

print("\nCLEANED TEXT:")
print(cleaned)


# Tokenization
tokens = tokenize_text(cleaned)

print("\nTOKENIZED WORDS:")
print(tokens)


# Stopword Removal
filtered = remove_stopwords(tokens)

print("\nAFTER STOPWORD REMOVAL:")
print(filtered)


# Stemming
stemmed = apply_stemming(filtered)

print("\nAFTER STEMMING:")
print(stemmed)


# Lemmatization
lemmatized = apply_lemmatization(filtered)

print("\nAFTER LEMMATIZATION:")
print(lemmatized)


# Final NLP Output
final_text = preprocess_resume_text(text)

print("\nFINAL PROCESSED TEXT:")
print(final_text)
