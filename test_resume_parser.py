
from resume_parser import (
    extract_resume_text,
    extract_candidate_profile
)

pdf_path = "resumes/rahul.pdf"

print("\n========== RAHUL RESUME TEST ==========\n")

resume_text = extract_resume_text(pdf_path)

if resume_text:
    profile = extract_candidate_profile(resume_text)

    for key, value in profile.items():
        print(f"\n{key}:")
        print(value)
else:
    print("Resume could not be read.")

print("\n========== TEST COMPLETED ==========")
