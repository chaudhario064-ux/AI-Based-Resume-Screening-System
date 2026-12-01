
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)


def evaluate_model():

    texts = [
        "Python SQL Excel Power BI data analysis dashboard",
        "Analyzing business data using SQL and Excel",
        "Power BI dashboards data visualization",
        "Python pandas data cleaning reporting",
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

        "Machine Learning Engineer",
        "Machine Learning Engineer",
        "Machine Learning Engineer",
        "Machine Learning Engineer",
        "Machine Learning Engineer",
        "Machine Learning Engineer",

        "Data Analyst", "Data Analyst",
        "Web Developer", "Web Developer",
        "Machine Learning Engineer",
        "Machine Learning Engineer"
    ]

    categories = [
        "Data Analyst",
        "Web Developer",
        "Machine Learning Engineer"
    ]

    X_train, X_test, y_train, y_test = train_test_split(
        texts,
        labels,
        test_size=0.25,
        random_state=42,
        stratify=labels
    )

    models = {
        "Naive Bayes": MultinomialNB(),
        "Random Forest": RandomForestClassifier(
            n_estimators=100,
            random_state=42,
            class_weight="balanced"
        )
    }

    results = {}

    for model_name, classifier in models.items():

        model = Pipeline([
            ("tfidf", TfidfVectorizer()),
            ("classifier", classifier)
        ])

        model.fit(X_train, y_train)

        predictions = model.predict(X_test)

        accuracy = accuracy_score(y_test, predictions)

        matrix = confusion_matrix(
            y_test,
            predictions,
            labels=categories
        )

        report = classification_report(
            y_test,
            predictions,
            labels=categories,
            zero_division=0
        )

        results[model_name] = {
            "Accuracy": round(accuracy * 100, 2),
            "Training Samples": len(X_train),
            "Testing Samples": len(X_test),
            "Classification Report": report,
            "Confusion Matrix": str(matrix)
        }

    return results
