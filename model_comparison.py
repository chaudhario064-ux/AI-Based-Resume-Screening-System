
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline

# Training Dataset
texts = [
    "Python SQL Excel Power BI data analysis dashboard",
    "Analyzing business data using SQL and Excel",
    "Power BI dashboards and data visualization",
    "Python pandas data cleaning and reporting",
    "Business analyst Excel statistics reports",
    "Data analyst SQL Python Tableau",

    "HTML CSS JavaScript React frontend development",
    "Building websites using HTML CSS JavaScript",
    "React frontend user interface development",
    "Python Flask backend REST API",
    "Full stack developer HTML CSS MySQL",
    "Website development Node.js React",

    "Machine learning Python scikit learn",
    "Deep learning neural networks AI",
    "Training machine learning models Python",
    "TensorFlow Keras computer vision",
    "NLP natural language processing",
    "AI predictive modeling machine learning",

    "SQL database reporting Excel Power BI",
    "Dashboard creation business intelligence data",
    "Frontend JavaScript CSS responsive website",
    "React HTML web application development",
    "Neural network deep learning TensorFlow",
    "Machine learning model prediction Python"
]

labels = [
    "Data Analyst", "Data Analyst", "Data Analyst",
    "Data Analyst", "Data Analyst", "Data Analyst",
    "Web Developer", "Web Developer", "Web Developer",
    "Web Developer", "Web Developer", "Web Developer",
    "Machine Learning Engineer", "Machine Learning Engineer",
    "Machine Learning Engineer", "Machine Learning Engineer",
    "Machine Learning Engineer", "Machine Learning Engineer",
    "Data Analyst", "Data Analyst",
    "Web Developer", "Web Developer",
    "Machine Learning Engineer", "Machine Learning Engineer"
]

# Two Machine Learning Models
models = {
    "Naive Bayes": MultinomialNB(),
    "Random Forest": RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        class_weight="balanced"
    )
}

# Sample Resume
sample_resume = """
Python SQL Excel Power BI.
Created data analysis dashboards.
Performed data cleaning and business reporting.
"""

print("\nRESUME CLASSIFICATION COMPARISON")
print("=" * 45)

predictions = {}

for name, classifier in models.items():

    pipeline = Pipeline([
        ("tfidf", TfidfVectorizer()),
        ("classifier", classifier)
    ])

    pipeline.fit(texts, labels)

    prediction = pipeline.predict([sample_resume])[0]
    predictions[name] = prediction

    print(f"\n{name}")
    print("-" * 30)
    print("Predicted Category:", prediction)

print("\nFINAL COMPARISON")
print("=" * 45)

if predictions["Naive Bayes"] == predictions["Random Forest"]:
    print("Both models predicted the same category.")
else:
    print("Models predicted different categories.")

print("\nNaive Bayes:", predictions["Naive Bayes"])
print("Random Forest:", predictions["Random Forest"])
