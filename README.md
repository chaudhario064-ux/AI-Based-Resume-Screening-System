# AI-Based Resume Screening & Candidate Analysis System

An intelligent resume screening application developed using Python, Machine Learning and Streamlit. The system helps recruiters analyze candidate resumes, identify relevant skills, compare profiles with job requirements and generate suitability recommendations.

## Project Information

| Detail | Information |
|---|---|
| Project Name | AI-Based Resume Screening System |
| Developer | Om Lomesh Chaudhari |
| Institute | Matoshri College of Engineering and Research Centre, Nashik |
| Internship Organization | Sparkiit EdTech LLP |
| Development Period | November – December 2026 |
| Application | Streamlit Web Application |

## Project Overview

The purpose of this project is to simplify the initial resume screening process through automated resume analysis and candidate evaluation.

The application extracts information from PDF resumes, identifies relevant skills, compares candidate profiles against job requirements and calculates suitability scores. It also provides machine learning-based job role predictions and an interactive recruitment dashboard.

## Key Features

- PDF Resume Upload and Text Extraction
- Candidate Profile Extraction
- Skills Identification and Matching
- Missing Skills Detection
- Job Description Matching
- Candidate Suitability Score Calculation
- Candidate Ranking and Recommendations
- Machine Learning-Based Job Role Classification
- Naive Bayes and Random Forest Model Comparison
- NLP-Based Text Processing
- Candidate Analytics and Visual Reports
- CSV Report Download
- Interactive Streamlit Dashboard

## Dashboard Screenshots

### 1. Overview
![Overview Dashboard](screenshots/overview.jpg.png)

### 2. Resume Analysis
![Resume Analysis](screenshots/resume_analysis.jpg.png)

### 3. Candidate Management
![Candidate Management](screenshots/candiate_management.jpg.png)

### 4. Analytics
![Analytics Dashboard](screenshots/analytics.jpg.png)

### 5. Model Evaluation
![Model Evaluation](screenshots/model%20evaluation.jpg.png)

### 6. Reports
![Reports Dashboard](screenshots/reports.jpg.png)

### 7. Job Configuration
![Job Configuration](screenshots/job_configuration.jpg.png)

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | Web application interface |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning |
| PyPDF2 | PDF text extraction |
| Matplotlib | Data visualization |

## Machine Learning Models

The project uses two classification approaches:

1. Naive Bayes
2. Random Forest

These models are used to predict candidate job-role categories based on resume text.

**Evaluation Note:** The current model evaluation uses a small manually prepared dataset. The reported accuracy should be treated as an initial experimental result, not as evidence of production-level performance.

## Project Structure

```text
AI-Based-Resume-Screening-System/
│
├── app.py
├── analyze_resume.py
├── resume_parser.py
├── resume_classifier.py
├── random_forest_model.py
├── evaluation_module.py
├── model_evaluation.py
├── model_comparison.py
├── jd_matcher.py
├── nlp_processor.py
├── data_processor.py
├── keyword_extractor.py
├── recommendation.py
├── scoring.py
├── skills.py
├── requirements.txt
├── README.md
│
├── screenshots/
│   ├── overview.jpg.png
│   ├── resume_analysis.jpg.png
│   ├── candiate_management.jpg.png
│   ├── analytics.jpg.png
│   ├── model evaluation.jpg.png
│   ├── reports.jpg.png
│   └── job_configuration.jpg.png
│
└── test_*.py
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/chaudhario064-ux/AI-Based-Resume-Screening-System.git
```

### 2. Open Project Directory

```bash
cd AI-Based-Resume-Screening-System
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## Future Enhancements

- Advanced resume ranking algorithms
- Larger and more diverse training datasets
- Improved classification performance
- Support for additional resume formats
- Database integration
- Secure candidate data management
- Cloud deployment

## Conclusion

This project demonstrates the practical application of Python, Machine Learning, NLP and data processing in recruitment automation. It provides an interactive platform for resume evaluation and candidate analysis while offering scope for further development.

## Author

**Om Lomesh Chaudhari**

B.Tech – Information Technology

Matoshri College of Engineering and Research Centre, Nashik

**Internship Organization:** Sparkiit EdTech LLP

---

*Developed as part of an internship project.*
