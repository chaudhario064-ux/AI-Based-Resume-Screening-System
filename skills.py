
# Available Skills
available_skills = [
    "Python",
    "SQL",
    "Excel",
    "Power BI",
    "Machine Learning",
    "Data Analysis",
    "Java",
    "HTML",
    "CSS"
]

# Function to identify skills
def identify_skills(resume_text):

    found_skills = []

    resume_text = resume_text.lower()

    for skill in available_skills:

        if skill.lower() in resume_text:
            found_skills.append(skill)

    return found_skills
