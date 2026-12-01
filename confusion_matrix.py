
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
import matplotlib.pyplot as plt


# Sample dataset
texts = [
    "Python SQL Excel Power BI data analysis dashboard",
    "Analyzing business data SQL Excel",
    "Power BI dashboards data visualization",
    "Python pandas data cleaning reporting",
    "Business analyst Excel statistics",
    "Data analyst SQL Python Tableau",

    "HTML CSS JavaScript React frontend",
    "Building websites HTML CSS JavaScript",
    "React frontend user interface",
    "Python Flask backend REST API",
    "Full stack developer HTML CSS MySQL",
    "Website development Node.js React",

    "Machine learning Python scikit learn",
    "Deep learning neural networks AI",
    "Training machine learning models",
    "TensorFlow Keras computer vision",
    "NLP natural language processing",
    "AI predictive modeling machine learning",

    "SQL database reporting Excel Power BI",
    "Dashboard business intelligence data",
    "Frontend JavaScript CSS responsive website",
    "React HTML web application development",
    "Neural network deep learning TensorFlow",
    "Machine learning prediction Python"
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


# TF-IDF
vectorizer = TfidfVectorizer()

X_train = vectorizer.fit_transform(X_train)
X_test = vectorizer.transform(X_test)


# Train model
model = MultinomialNB()
model.fit(X_train, y_train)


# Predict
predictions = model.predict(X_test)


# Confusion Matrix
cm = confusion_matrix(
    y_test,
    predictions,
    labels=[
        "Data Analyst",
        "Web Developer",
        "Machine Learning Engineer"
    ]
)

print("CONFUSION MATRIX:")
print(cm)


# Display matrix
display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=[
        "Data Analyst",
        "Web Developer",
        "ML Engineer"
    ]
)

display.plot(cmap="Blues", xticks_rotation=30)

plt.title("Resume Classification Confusion Matrix")
plt.tight_layout()

plt.show()
