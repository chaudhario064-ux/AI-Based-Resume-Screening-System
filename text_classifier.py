
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline


# Sample training dataset
training_texts = [
    # Data Analyst
    "Python SQL Excel Power BI data analysis dashboard reporting",
    "Analyzing business data using SQL and Excel",
    "Power BI dashboards data visualization and reports",
    "Data cleaning Python pandas SQL database",
    "Business analyst Excel statistics data reporting",
    "Data analyst using Python SQL Tableau and Power BI",

    # Web Developer
    "HTML CSS JavaScript React frontend web development",
    "Building websites using HTML CSS and JavaScript",
    "React developer frontend user interface development",
    "Backend development using Python Flask and REST API",
    "Full stack developer HTML CSS JavaScript MySQL",
    "Website development using React Node.js and CSS",

    # Machine Learning Engineer
    "Machine learning Python scikit learn model training",
    "Deep learning neural networks artificial intelligence",
    "Training machine learning models using Python",
    "TensorFlow Keras neural networks computer vision",
    "NLP natural language processing machine learning",
    "AI engineer predictive modeling and machine learning"
]

training_labels = [
    "Data Analyst",
    "Data Analyst",
    "Data Analyst",
    "Data Analyst",
    "Data Analyst",
    "Data Analyst",

    "Web Developer",
    "Web Developer",
    "Web Developer",
    "Web Developer",
    "Web Developer",
    "Web Developer",

    "Machine Learning Engineer",
    "Machine Learning Engineer",
    "Machine Learning Engineer",
    "Machine Learning Engineer",
    "Machine Learning Engineer",
    "Machine Learning Engineer"
]


# Create ML pipeline
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", MultinomialNB())
])


# Train model
model.fit(training_texts, training_labels)


def classify_resume(resume_text):

    if not resume_text.strip():
        return "Unable to Classify"

    prediction = model.predict([resume_text])[0]

    return prediction
