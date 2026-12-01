
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

# Training dataset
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

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    texts,
    labels,
    test_size=0.25,
    random_state=42,
    stratify=labels
)

# Create ML pipeline
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        class_weight="balanced"
    ))
])

# Train model
model.fit(X_train, y_train)

# Test model
predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("\nRANDOM FOREST MODEL EVALUATION")
print("--------------------------------")
print("Training Samples:", len(X_train))
print("Testing Samples:", len(X_test))
print(f"Accuracy: {accuracy * 100:.2f}%")

print("\nClassification Report:")
print(classification_report(
    y_test,
    predictions,
    zero_division=0
))

# Test resume
sample_resume = """
Python SQL Excel Power BI.
Created data analysis dashboards.
Performed data cleaning and business reporting.
"""

print("\nSAMPLE RESUME PREDICTION:")
print(model.predict([sample_resume])[0])
