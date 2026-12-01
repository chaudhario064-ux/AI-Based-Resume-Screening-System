
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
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


# Split data into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    texts,
    labels,
    test_size=0.25,
    random_state=42,
    stratify=labels
)


# Convert text into numerical features
vectorizer = TfidfVectorizer()

X_train_vectorized = vectorizer.fit_transform(X_train)
X_test_vectorized = vectorizer.transform(X_test)


# Train ML model
model = MultinomialNB()

model.fit(X_train_vectorized, y_train)


# Make predictions
predictions = model.predict(X_test_vectorized)


# Calculate accuracy
accuracy = accuracy_score(y_test, predictions)

print("MODEL EVALUATION")
print("----------------")

print("Training Samples:", len(X_train))
print("Testing Samples:", len(X_test))

print("\nAccuracy Score:")
print(f"{accuracy * 100:.2f}%")

print("\nClassification Report:")
print(
    classification_report(
        y_test,
        predictions,
        zero_division=0
    )
)
