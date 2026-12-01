\# AI-Based Resume Screening \& Candidate Analysis System



\## 1. Project Overview



This is a Python-based application that automates the initial resume screening process. It analyzes candidate resumes and compares them with job requirements.



The system helps recruiters identify suitable candidates through skill matching, job description similarity, machine learning classification and candidate suitability scoring.



\## 2. Technologies Used



\- Python

\- Streamlit

\- Pandas

\- NumPy

\- Scikit-learn

\- TF-IDF

\- Naive Bayes

\- Random Forest

\- PyPDF2

\- Matplotlib

\- Natural Language Processing (NLP)



\## 3. Main Features



\- Upload multiple PDF resumes.

\- Extract candidate name, email, phone, education and experience.

\- Identify technical skills.

\- Match skills with job requirements.

\- Calculate Job Description similarity.

\- Generate candidate suitability scores.

\- Provide automated recommendations.

\- Predict job categories using machine learning.

\- Extract important keywords.

\- Perform NLP text processing.

\- Clean candidate data.

\- Display candidate rankings and analytics.

\- Evaluate machine learning models.

\- Generate candidate reports.

\- Download results in CSV format.



\## 4. Project Modules



| File | Description |

|---|---|

| app.py | Main Streamlit application |

| resume\_parser.py | Extracts candidate information |

| resume\_classifier.py | Compares classification models |

| text\_classifier.py | Performs text classification |

| random\_forest\_model.py | Random Forest model |

| evaluation\_module.py | Evaluates ML models |

| model\_evaluation.py | Model evaluation utilities |

| model\_comparison.py | Compares models |

| jd\_matcher.py | Matches resumes with job descriptions |

| scoring.py | Calculates suitability scores |

| recommendation.py | Generates recommendations |

| skills.py | Manages required skills |

| keyword\_extractor.py | Extracts keywords |

| nlp\_processor.py | Processes resume text |

| data\_processor.py | Cleans candidate data |

| confusion\_matrix.py | Displays confusion matrix |

| analyze\_resume.py | Resume analysis script |



\## 5. How to Install and Run



1\. Install Python 3.10 or later.

2\. Open the project folder in VS Code.

3\. Create a virtual environment:



```bash

python -m venv venv

```



4\. Activate the environment in PowerShell:



```powershell

.\\venv\\Scripts\\Activate.ps1

```



5\. Install dependencies:



```bash

pip install -r requirements.txt

```



6\. Run the application:



```bash

streamlit run app.py

```



\## 6. Machine Learning Models



The system uses:



\- Naive Bayes Classifier

\- Random Forest Classifier



The models predict predefined job categories:



\- Data Analyst

\- Web Developer

\- Machine Learning Engineer



The evaluation page displays accuracy, classification reports and confusion matrices.



Note: The current evaluation uses a small educational dataset. Its accuracy should not be treated as real-world model performance.



\## 7. Project Objective



To simplify recruitment screening by automating resume parsing, skill matching, candidate classification, suitability scoring and candidate ranking.



\## 8. Limitations



\- Skill identification mainly uses keyword matching.

\- Job description similarity uses TF-IDF and cosine similarity.

\- Classification supports predefined job categories.

\- The training and testing dataset is small.

\- Scanned PDFs may require OCR support.

\- Model performance needs validation on larger real-world datasets.



\## 9. Future Enhancements



\- Support for DOCX resumes.

\- OCR for scanned PDF resumes.

\- Larger machine learning datasets.

\- Advanced NLP-based resume analysis.

\- Database integration.

\- Improved model evaluation.



\## 10. Project Outcome



This project demonstrates the practical application of Python, Machine Learning, Natural Language Processing, Text Classification and Data Processing in an automated recruitment screening system.

