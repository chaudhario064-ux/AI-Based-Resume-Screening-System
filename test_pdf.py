
from resume_parser import extract_resume_text

pdf_path = "resumes/rahul.pdf"

resume_text = extract_resume_text(pdf_path)

print("\n===== RESUME CONTENT =====")

print(resume_text)
