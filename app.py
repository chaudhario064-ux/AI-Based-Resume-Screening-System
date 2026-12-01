
from resume_classifier import compare_resume_models
import streamlit as st
import pandas as pd
import numpy as np
import PyPDF2
import re
from datetime import datetime
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from resume_parser import extract_candidate_profile

try:
    from evaluation_module import evaluate_model
except Exception:
    evaluate_model = None


# ==================================================
# PAGE SETTINGS
# ==================================================

st.set_page_config(
    page_title="Recruitment Dashboard",
    page_icon="📋",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==================================================
# PROFESSIONAL UI
# ==================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.stApp {
    background: #f3f6fb;
    color: #172b4d;
    font-family: 'Inter', sans-serif;
}

.main .block-container {
    max-width: 1450px;
    padding-top: 1.8rem;
    padding-bottom: 3rem;
}

section[data-testid="stSidebar"],
section[data-testid="stSidebar"] > div {
    background: #14243d !important;
    border-right: 1px solid #30435e;
}

section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] span,
section[data-testid="stSidebar"] .stMarkdown,
section[data-testid="stSidebar"] .stCaption,
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: #f5f8ff !important;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label {
    background: transparent;
    border-radius: 8px;
    padding: 8px 10px;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background: #263d5d;
}

section[data-testid="stSidebar"] input,
section[data-testid="stSidebar"] textarea {
    background: #ffffff !important;
    color: #172033 !important;
    -webkit-text-fill-color: #172033 !important;
    border: 1px solid #aebdd0 !important;
    border-radius: 7px !important;
}

section[data-testid="stSidebar"] .stButton > button {
    background: #3b82d0 !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 7px !important;
    font-weight: 700 !important;
}

h1, h2, h3, h4 {
    color: #183153 !important;
    font-weight: 750 !important;
}

.stTextInput input,
.stTextArea textarea,
.stNumberInput input {
    background: #ffffff !important;
    color: #172033 !important;
    -webkit-text-fill-color: #172033 !important;
    border: 1px solid #bdc9d8 !important;
    border-radius: 8px !important;
}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #8290a3 !important;
    -webkit-text-fill-color: #8290a3 !important;
}

.stSelectbox div[data-baseweb="select"] > div {
    background: #ffffff !important;
    color: #172033 !important;
    border-color: #bdc9d8 !important;
}

.stSelectbox div[data-baseweb="select"] span {
    color: #172033 !important;
}

[data-testid="stFileUploader"] {
    background: #ffffff !important;
    border: 2px dashed #91a5bf !important;
    border-radius: 12px !important;
    padding: 15px !important;
}

[data-testid="stFileUploader"] section {
    background: #f5f8fc !important;
    border-radius: 8px !important;
}

[data-testid="stFileUploader"] * {
    color: #24364f !important;
}

.stButton > button,
.stDownloadButton > button,
.stFormSubmitButton > button {
    background: #1c4778 !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 650 !important;
    min-height: 42px;
}

.stButton > button:hover,
.stDownloadButton > button:hover,
.stFormSubmitButton > button:hover {
    background: #285f99 !important;
    color: #ffffff !important;
}

div[data-testid="stMetric"] {
    background: #ffffff;
    border: 1px solid #dfe6ef;
    border-radius: 12px;
    padding: 18px;
    box-shadow: 0 2px 8px rgba(20,40,70,0.04);
}

div[data-testid="stMetricLabel"] {
    color: #64748b !important;
}

div[data-testid="stMetricValue"] {
    color: #183153 !important;
    font-weight: 800 !important;
}

div[data-testid="stExpander"] {
    background: #ffffff;
    border: 1px solid #dfe6ef;
    border-radius: 10px;
}

hr {
    border-color: #dfe6ef;
}

.custom-header {
    background: #ffffff;
    padding: 23px 26px;
    border: 1px solid #dfe6ef;
    border-radius: 13px;
    margin-bottom: 22px;
}

.custom-header h1 {
    color: #183153 !important;
    font-size: 29px;
    margin: 0;
}

.custom-header p {
    color: #66758b !important;
    margin: 7px 0 0 0;
}

.footer {
    text-align: center;
    color: #8290a3;
    padding: 25px;
    font-size: 12px;
}
</style>
""", unsafe_allow_html=True)


# ==================================================
# SESSION STATE
# ==================================================

if "candidate_results" not in st.session_state:
    st.session_state.candidate_results = []

if "job_title" not in st.session_state:
    st.session_state.job_title = "Data Analyst"

if "required_skills" not in st.session_state:
    st.session_state.required_skills = [
        "Python", "SQL", "Excel", "Power BI", "Data Analysis"
    ]


# ==================================================
# HELPER FUNCTIONS
# ==================================================

def page_heading(title, subtitle):
    st.markdown(f"""
    <div class="custom-header">
        <h1>{title}</h1>
        <p>{subtitle}</p>
    </div>
    """, unsafe_allow_html=True)


def extract_resume_text(uploaded_file):
    try:
        uploaded_file.seek(0)
        reader = PyPDF2.PdfReader(uploaded_file)

        if reader.is_encrypted:
            return ""

        text = ""
        for page in reader.pages:
            text += (page.extract_text() or "") + "\n"

        uploaded_file.seek(0)
        return text.strip()

    except Exception:
        return ""


def extract_email(text):
    match = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', text)
    return match.group(0) if match else "Not Found"


def extract_phone(text):
    match = re.search(
        r'(?<!\d)(?:\+91[\s-]?)?[6-9]\d{9}(?!\d)',
        text
    )
    return match.group(0) if match else "Not Found"


def extract_name(text):
    lines = [x.strip() for x in text.splitlines() if x.strip()]

    for line in lines[:10]:
        clean = re.sub(r'[^A-Za-z .]', '', line).strip()

        if (
            len(clean.split()) >= 2
            and len(clean) < 45
            and clean.lower() not in [
                "resume", "curriculum vitae", "profile"
            ]
        ):
            return clean

    return "Not Found"


def format_profile_field(value):
    if isinstance(value, list):
        items = [
            str(x).strip()
            for x in value
            if str(x).strip()
            and str(x).strip().lower() not in [
                "not found", "education", "experience"
            ]
        ]
        return ", ".join(items) if items else "Not Found"

    if value is None or not str(value).strip():
        return "Not Found"

    return str(value)


def calculate_jd_similarity(resume_text, job_description):
    if not job_description.strip():
        return 0.0

    try:
        vectorizer = TfidfVectorizer(stop_words="english")
        matrix = vectorizer.fit_transform([
            resume_text,
            job_description
        ])

        score = cosine_similarity(
            matrix[0:1],
            matrix[1:2]
        )[0][0]

        return round(score * 100, 2)

    except Exception:
        return 0.0


def get_recommendation(score):
    if score >= 80:
        return "Highly Recommended"
    elif score >= 65:
        return "Recommended"
    elif score >= 45:
        return "Moderately Suitable"
    return "Not Suitable"


# ==================================================
# CANDIDATE ANALYSIS + ML PREDICTIONS
# ==================================================

def analyze_candidate(uploaded_file, job_description):

    resume_text = extract_resume_text(uploaded_file)

    if not resume_text:
        return None, "Unable to read PDF. Check whether it is a valid text-based PDF."

    try:
        model_predictions = compare_resume_models(resume_text)
    except Exception as error:
        return None, f"ML prediction failed: {error}"

    try:
        profile = extract_candidate_profile(resume_text)
    except Exception:
        profile = {}

    name = format_profile_field(profile.get("Name", "Not Found"))
    email = format_profile_field(profile.get("Email", "Not Found"))
    phone = format_profile_field(profile.get("Phone", "Not Found"))

    if name == "Not Found":
        name = extract_name(resume_text)

    if email == "Not Found":
        email = extract_email(resume_text)

    if phone == "Not Found":
        phone = extract_phone(resume_text)

    education = format_profile_field(profile.get("Education", []))
    college = format_profile_field(profile.get("College", []))
    experience = format_profile_field(profile.get("Experience", []))

    experience_duration = format_profile_field(
        profile.get("Experience Duration", [])
    )

    matched = []
    missing = []

    for skill in st.session_state.required_skills:
        if re.search(
            r'\b' + re.escape(skill) + r'\b',
            resume_text,
            re.IGNORECASE
        ):
            matched.append(skill)
        else:
            missing.append(skill)

    total = len(st.session_state.required_skills)
    skill_score = len(matched) / total * 100 if total else 0

    jd_score = calculate_jd_similarity(
        resume_text,
        job_description
    )

    if job_description.strip():
        final_score = (skill_score * 0.5) + (jd_score * 0.5)
    else:
        final_score = skill_score

    final_score = round(final_score, 2)

    result = {
        "Name": name,
        "Email": email,
        "Phone": phone,
        "Education": education,
        "College": college,
        "Experience": experience,
        "Experience Duration": experience_duration,
        "Matched Skills": ", ".join(matched),
        "Missing Skills": ", ".join(missing),
        "Skill Score": round(skill_score, 2),
        "JD Match": jd_score,
        "Final Score": final_score,
        "Recommendation": get_recommendation(final_score),
        "Resume File": uploaded_file.name,
        "Resume Text": resume_text,
        "Naive Bayes Prediction": str(model_predictions["Naive Bayes"]),
        "Random Forest Prediction": str(model_predictions["Random Forest"]),
        "Date": datetime.now().strftime("%d-%m-%Y %H:%M")
    }

    return result, None


# ==================================================
# MODEL EVALUATION DISPLAY
# ==================================================

def show_model_evaluation(evaluation):

    if isinstance(evaluation, tuple) and len(evaluation) >= 4:

        accuracy, matrix, report, labels = evaluation

        st.markdown("### Overall Performance")

        c1, c2, c3 = st.columns(3)

        c1.metric("Accuracy", f"{float(accuracy) * 100:.1f}%")

        matrix_array = np.array(matrix)

        c2.metric("Test Samples", int(matrix_array.sum()))

        correct = int(np.trace(matrix_array))
        c3.metric("Correct Predictions", correct)

        st.markdown("### Classification Report")

        if isinstance(report, dict):
            rows = []

            for name, values in report.items():
                if isinstance(values, dict):
                    rows.append({
                        "Category": name,
                        "Precision": values.get("precision", 0),
                        "Recall": values.get("recall", 0),
                        "F1 Score": values.get("f1-score", 0),
                        "Support": values.get("support", 0)
                    })

            if rows:
                report_df = pd.DataFrame(rows)

                for col in ["Precision", "Recall", "F1 Score"]:
                    report_df[col] = report_df[col].apply(
                        lambda x: f"{x * 100:.1f}%"
                    )

                st.dataframe(
                    report_df,
                    hide_index=True,
                    width="stretch"
                )

        st.markdown("### Confusion Matrix")

        matrix_df = pd.DataFrame(
            matrix_array,
            index=labels,
            columns=labels
        )

        st.dataframe(matrix_df, width="stretch")

        st.caption(
            "Note: Evaluation results depend on the test dataset size "
            "and quality. A small test dataset does not guarantee "
            "real-world performance."
        )

    elif isinstance(evaluation, dict):

        if all(isinstance(v, dict) for v in evaluation.values()):

            st.markdown("### Model Performance Comparison")

            metric_columns = st.columns(len(evaluation))

            for index, (model_name, metrics) in enumerate(evaluation.items()):
                with metric_columns[index]:

                    st.metric(
                        model_name,
                        f'{metrics.get("Accuracy", 0):.2f}%'
                    )

                    st.caption(
                        f'Training: {metrics.get("Training Samples", 0)} | '
                        f'Testing: {metrics.get("Testing Samples", 0)}'
                    )

                    st.markdown("**Classification Report**")

                    st.code(
                        metrics.get("Classification Report", "Not available"),
                        language="text"
                    )

                    st.markdown("**Confusion Matrix**")

                    st.code(
                        metrics.get("Confusion Matrix", "Not available"),
                        language="text"
                    )

            if evaluation:

                chart_data = pd.DataFrame({
                    "Model": list(evaluation.keys()),
                    "Accuracy": [
                        value.get("Accuracy", 0)
                        for value in evaluation.values()
                    ]
                }).set_index("Model")

                st.markdown("### Accuracy Comparison")
                st.bar_chart(chart_data)

            st.warning(
                "Evaluation uses a small sample dataset. "
                "These results should not be treated as proof of "
                "real-world model accuracy."
            )

        else:

            for key, value in evaluation.items():

                if isinstance(value, (int, float)):
                    st.metric(str(key), f"{value:.2f}")
                else:
                    st.write(f"**{key}:**", value)

    else:
        st.write(evaluation)


# ==================================================
# SIDEBAR NAVIGATION
# ==================================================

with st.sidebar:

    st.markdown("""
    <div style="padding:10px 5px 20px 5px;">
        <div style="font-size:12px;letter-spacing:2px;color:#a9bed9;">
            RECRUITMENT SYSTEM
        </div>
        <div style="font-size:25px;font-weight:800;color:#ffffff;margin-top:7px;">
            Resume Screening
        </div>
        <div style="font-size:12px;color:#c2d0e2;margin-top:5px;">
            Candidate Evaluation Dashboard
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    selected_page = st.radio(
        "NAVIGATION",
        [
            "Overview",
            "Resume Analysis",
            "Candidate Management",
            "Analytics",
            "Model Evaluation",
            "Reports",
            "Job Configuration"
        ],
        label_visibility="visible"
    )

    st.markdown("---")

    st.markdown("### Screening Information")

    st.markdown("**Current Position**")
    st.write(st.session_state.job_title)

    st.markdown("**Required Skills**")

    for skill in st.session_state.required_skills:
        st.write("• " + skill)

    st.markdown("---")
    st.caption("Academic Project | Recruitment Analytics")


# ==================================================
# OVERVIEW
# ==================================================

if selected_page == "Overview":

    page_heading(
        "Recruitment Dashboard",
        "Resume Screening & Candidate Evaluation System"
    )

    results = st.session_state.candidate_results
    total = len(results)

    highly = sum(
        1 for r in results
        if r["Recommendation"] == "Highly Recommended"
    )

    recommended = sum(
        1 for r in results
        if r["Recommendation"] == "Recommended"
    )

    average = (
        round(np.mean([r["Final Score"] for r in results]), 2)
        if results else 0
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Candidates", total)
    c2.metric("Highly Recommended", highly)
    c3.metric("Recommended", recommended)
    c4.metric("Average Score", f"{average}%")

    st.markdown("### Candidate Ranking")

    if results:

        df = pd.DataFrame(results)

        ranking = df[
            [
                "Name",
                "Final Score",
                "Recommendation",
                "Matched Skills"
            ]
        ].sort_values("Final Score", ascending=False)

        st.dataframe(
            ranking,
            hide_index=True,
            width="stretch"
        )

        st.markdown("### Recommendation Summary")
        st.bar_chart(df["Recommendation"].value_counts())

    else:

        st.info(
            "No candidates analyzed yet. "
            "Go to Resume Analysis to upload resumes."
        )


# ==================================================
# RESUME ANALYSIS
# ==================================================

elif selected_page == "Resume Analysis":

    page_heading(
        "Resume Analysis",
        "Upload resumes and evaluate candidates against job requirements."
    )

    st.markdown("### Job Requirements")

    job_description = st.text_area(
        "Job Description",
        value=(
            f"We are looking for a {st.session_state.job_title} with knowledge of "
            + ", ".join(st.session_state.required_skills) + "."
        ),
        height=130,
        placeholder="Enter job description here..."
    )

    st.markdown("### Upload Candidate Resumes")

    uploaded_files = st.file_uploader(
        "Select PDF resumes",
        type=["pdf"],
        accept_multiple_files=True
    )

    st.caption(
        "Supported format: PDF | Multiple resumes can be uploaded together."
    )

    if uploaded_files:

        st.success(f"{len(uploaded_files)} resume(s) selected.")

        for file in uploaded_files:
            st.write("📄 " + file.name)

    if st.button(
        "Analyze Resumes",
        type="primary",
        width="stretch",
        disabled=not uploaded_files
    ):

        progress = st.progress(0)
        new_results = []
        errors = []

        for index, file in enumerate(uploaded_files):

            result, error = analyze_candidate(
                file,
                job_description
            )

            if result:
                new_results.append(result)
            else:
                errors.append(f"{file.name}: {error}")

            progress.progress((index + 1) / len(uploaded_files))

        if new_results:

            st.session_state.candidate_results = new_results

            st.success(
                f"{len(new_results)} candidate(s) analyzed successfully."
            )

        for error in errors:
            st.error(error)

    if st.session_state.candidate_results:

        st.markdown("---")
        st.markdown("### Latest Screening Result")

        latest = st.session_state.candidate_results[-1]

        c1, c2, c3 = st.columns(3)

        c1.metric("Candidate", latest["Name"])
        c2.metric("Final Score", f'{latest["Final Score"]}%')
        c3.metric("Recommendation", latest["Recommendation"])

        st.markdown("**Matched Skills**")
        st.write(latest["Matched Skills"] or "None")

        st.markdown("**Missing Skills**")
        st.write(latest["Missing Skills"] or "None")

        st.markdown("---")
        st.markdown("### ML Model Predictions")

        st.caption(
            "These predictions identify a broad job-role category. "
            "They are separate from the candidate suitability score."
        )

        ml1, ml2 = st.columns(2)

        ml1.metric(
            "Naive Bayes",
            latest.get("Naive Bayes Prediction", "Not available")
        )

        ml2.metric(
            "Random Forest",
            latest.get("Random Forest Prediction", "Not available")
        )


# ==================================================
# CANDIDATE MANAGEMENT
# ==================================================

elif selected_page == "Candidate Management":

    page_heading(
        "Candidate Management",
        "Search, review and compare candidate profiles."
    )

    results = st.session_state.candidate_results

    if not results:

        st.info("No candidate records available. Analyze resumes first.")

    else:

        df = pd.DataFrame(results)

        search = st.text_input(
            "Search Candidate",
            placeholder="Enter candidate name or email..."
        )

        if search:

            df = df[
                df["Name"].str.contains(search, case=False, na=False)
                |
                df["Email"].str.contains(search, case=False, na=False)
            ]

        st.dataframe(
            df[["Name", "Email", "Final Score", "Recommendation"]],
            hide_index=True,
            width="stretch"
        )

        if not df.empty:

            selected_candidate = st.selectbox(
                "Select Candidate Profile",
                df["Resume File"].tolist()
            )

            candidate = next(
                r for r in results
                if r["Resume File"] == selected_candidate
            )

            st.markdown("---")
            st.markdown("### Personal Information")

            c1, c2, c3 = st.columns(3)

            c1.write("**Name**")
            c1.write(candidate["Name"])

            c2.write("**Email**")
            c2.write(candidate["Email"])

            c3.write("**Phone**")
            c3.write(candidate["Phone"])

            st.markdown("### Education & Qualification")

            c1, c2 = st.columns(2)

            c1.write("**Education**")
            c1.write(candidate["Education"])

            c2.write("**College**")
            c2.write(candidate["College"])

            st.markdown("### Work Experience")

            c1, c2 = st.columns(2)

            c1.write("**Experience**")
            c1.write(candidate["Experience"])

            c2.write("**Experience Duration**")
            c2.write(candidate["Experience Duration"])

            st.markdown("### Screening Results")

            c1, c2, c3 = st.columns(3)

            c1.metric("Final Score", f'{candidate["Final Score"]}%')
            c2.metric("Skill Score", f'{candidate["Skill Score"]}%')
            c3.metric("JD Match", f'{candidate["JD Match"]}%')

            st.write("**Recommendation:**", candidate["Recommendation"])
            st.write("**Matched Skills:**", candidate["Matched Skills"])
            st.write("**Missing Skills:**", candidate["Missing Skills"])

            st.markdown("### ML Model Predictions")

            ml1, ml2 = st.columns(2)

            ml1.metric(
                "Naive Bayes",
                candidate.get("Naive Bayes Prediction", "Not available")
            )

            ml2.metric(
                "Random Forest",
                candidate.get("Random Forest Prediction", "Not available")
            )

            with st.expander("View Extracted Resume Text"):
                st.text(candidate["Resume Text"])


# ==================================================
# ANALYTICS
# ==================================================

elif selected_page == "Analytics":

    page_heading(
        "Recruitment Analytics",
        "Insights into candidate performance and screening results."
    )

    results = st.session_state.candidate_results

    if not results:

        st.info("Analyze candidates to view analytics.")

    else:

        df = pd.DataFrame(results)

        st.markdown("### Candidate Score Distribution")
        st.bar_chart(df.set_index("Name")["Final Score"])

        st.markdown("### Recommendation Distribution")
        st.bar_chart(df["Recommendation"].value_counts())

        st.markdown("### Detailed Analytics")

        c1, c2, c3 = st.columns(3)

        c1.metric("Highest Score", f'{df["Final Score"].max()}%')
        c2.metric("Lowest Score", f'{df["Final Score"].min()}%')
        c3.metric("Average Score", f'{df["Final Score"].mean():.2f}%')


# ==================================================
# MODEL EVALUATION
# ==================================================

elif selected_page == "Model Evaluation":

    page_heading(
        "Model Evaluation",
        "Review the performance of the classification models."
    )

    if evaluate_model is None:

        st.warning(
            "evaluation_module.py or evaluate_model() is unavailable."
        )

    else:

        try:

            evaluation = evaluate_model()

            if evaluation is None:
                st.info("Evaluation module returned no results.")
            else:
                show_model_evaluation(evaluation)

        except Exception as error:

            st.error(
                f"Model evaluation could not be loaded: {error}"
            )


# ==================================================
# REPORTS
# ==================================================

elif selected_page == "Reports":

    page_heading(
        "Reports & Downloads",
        "Export screening results and review the candidate summary."
    )

    results = st.session_state.candidate_results

    if not results:

        st.info(
            "No screening report available yet. Analyze resumes first."
        )

    else:

        df = pd.DataFrame(results)

        st.markdown("### Screening Summary")

        c1, c2, c3 = st.columns(3)

        c1.metric("Total Candidates", len(df))

        c2.metric(
            "Average Score",
            f'{df["Final Score"].mean():.2f}%'
        )

        top_candidate = df.sort_values(
            "Final Score",
            ascending=False
        ).iloc[0]["Name"]

        c3.metric("Top Candidate", top_candidate)

        st.markdown("### Candidate Report")

        report_columns = [
            "Name",
            "Email",
            "Phone",
            "Education",
            "College",
            "Experience",
            "Experience Duration",
            "Matched Skills",
            "Missing Skills",
            "Skill Score",
            "JD Match",
            "Final Score",
            "Recommendation",
            "Naive Bayes Prediction",
            "Random Forest Prediction",
            "Resume File",
            "Date"
        ]

        report_df = df[
            [col for col in report_columns if col in df.columns]
        ]

        st.dataframe(
            report_df,
            hide_index=True,
            width="stretch"
        )

        csv = report_df.to_csv(index=False).encode("utf-8-sig")

        st.download_button(
            "Download Screening Report (CSV)",
            data=csv,
            file_name="candidate_screening_report.csv",
            mime="text/csv",
            width="stretch"
        )


# ==================================================
# JOB CONFIGURATION PAGE
# ==================================================

elif selected_page == "Job Configuration":

    page_heading(
        "Job Configuration",
        "Configure the job position and skills required for resume screening."
    )

    st.markdown("### Position Details")

    st.write(
        "Update the job title and required skills. "
        "These settings will be used during candidate evaluation."
    )

    with st.form("job_configuration_form"):

        new_title = st.text_input(
            "Job Title",
            value=st.session_state.job_title
        )

        new_skills = st.text_area(
            "Required Skills",
            value=", ".join(st.session_state.required_skills),
            height=120,
            help="Enter skills separated by commas."
        )

        submitted = st.form_submit_button(
            "Save Configuration",
            width="stretch"
        )

        if submitted:

            cleaned_skills = [
                skill.strip()
                for skill in new_skills.split(",")
                if skill.strip()
            ]

            if not new_title.strip():

                st.error("Please enter a Job Title.")

            elif not cleaned_skills:

                st.error("Please enter at least one required skill.")

            else:

                st.session_state.job_title = new_title.strip()
                st.session_state.required_skills = cleaned_skills

                st.success("Job Configuration saved successfully!")
                st.rerun()

    st.markdown("---")
    st.markdown("### Current Configuration")

    c1, c2 = st.columns(2)

    with c1:
        st.markdown("**Current Position**")
        st.info(st.session_state.job_title)

    with c2:
        st.markdown("**Total Required Skills**")
        st.info(str(len(st.session_state.required_skills)))

    st.markdown("**Configured Skills**")

    skill_columns = st.columns(3)

    for index, skill in enumerate(st.session_state.required_skills):

        with skill_columns[index % 3]:
            st.success("✓ " + skill)


# ==================================================
# FOOTER
# ==================================================

st.markdown("""
<div class="footer">
    Resume Screening System | Academic Project | Recruitment Analytics
</div>
""", unsafe_allow_html=True)

