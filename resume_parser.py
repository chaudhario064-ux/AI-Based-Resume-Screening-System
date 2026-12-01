
import re
from PyPDF2 import PdfReader


def extract_resume_text(pdf_path):
    try:
        reader = PdfReader(pdf_path)

        if reader.is_encrypted:
            reader.decrypt("")

        text = ""

        for page in reader.pages:
            text += (page.extract_text() or "") + "\n"

        return text.strip()

    except Exception as error:
        print(f"PDF Reading Error: {error}")
        return ""


def normalize_resume_text(text):
    lines = [
        line.strip()
        for line in text.splitlines()
        if line.strip()
    ]

    return lines


def extract_candidate_details(resume_text):
    lines = normalize_resume_text(resume_text)

    candidate_name = "Not Found"

    ignored_words = {
        "resume", "content", "curriculum vitae",
        "cv", "profile", "email", "phone",
        "education", "experience", "skills",
        "technical skills"
    }

    for line in lines[:15]:
        cleaned = line.strip("= -_ \t")

        if (
            cleaned
            and cleaned.lower() not in ignored_words
            and "@" not in cleaned
            and not re.search(r"\d{7,}", cleaned)
            and ":" not in cleaned
            and re.fullmatch(r"[A-Za-z][A-Za-z .'-]*", cleaned)
        ):
            if len(cleaned.split()) >= 2:
                candidate_name = cleaned.title()
                break

            candidate_name = cleaned.title()

            # Join split first and last names.
            for next_line in lines[lines.index(line) + 1:]:
                if re.fullmatch(r"[A-Za-z][A-Za-z'-]*", next_line):
                    candidate_name += " " + next_line.title()
                    break

            break

    email_match = re.search(
        r'[\w.+-]+@[\w-]+\.[\w.-]+',
        resume_text
    )
    email = email_match.group(0) if email_match else "Not Found"

    # Supports 10-digit numbers and +91 / 0091 formats.
    phone_pattern = (
        r'(?<!\d)(?:\+91[\s-]?|0091[\s-]?)?'
        r'[6-9]\d{4}[\s-]?\d{5}(?!\d)'
    )

    phone_match = re.search(phone_pattern, resume_text)

    if phone_match:
        phone = phone_match.group(0)
    else:
        phone = "Not Found"

    return candidate_name, email, phone


def extract_education(resume_text):
    lines = normalize_resume_text(resume_text)

    education_details = []
    inside_education = False

    education_headings = [
        "education", "academic background",
        "educational qualification", "qualifications"
    ]

    section_headings = [
        "technical skills", "professional skills",
        "skills", "projects", "experience",
        "work experience", "certifications",
        "additional information", "career objective",
        "internships"
    ]

    for line in lines:
        cleaned = line.strip()

        if any(
            heading in cleaned.lower()
            for heading in education_headings
        ) and len(cleaned) < 50:
            inside_education = True

            # Handle inline format: Education: B.Tech
            value = re.sub(
                r"^(education|academic background|educational qualification|qualifications)\s*:\s*",
                "",
                cleaned,
                flags=re.IGNORECASE
            ).strip()

            if value:
                education_details.append(value)

            continue

        if inside_education:
            if any(
                heading in cleaned.lower()
                for heading in section_headings
            ) and len(cleaned) < 60:
                inside_education = False
                continue

            # Remove PDF bullet symbols.
            cleaned = cleaned.replace("\x7f", "\n")

            parts = [
                part.strip()
                for part in cleaned.split("\n")
                if part.strip()
            ]

            for part in parts:
                if "|" in part:
                    education_details.append(part.strip())
                else:
                    education_details.append(part)

    if not education_details:
        return ["Not Found"]

    # Join split education lines for simple PDFs.
    if len(education_details) > 1 and not any(
        "|" in item for item in education_details
    ):
        combined = " ".join(education_details)
        return [combined]

    return list(dict.fromkeys(education_details))[:10]


def extract_college(resume_text):
    education_details = extract_education(resume_text)

    college_details = []

    for item in education_details:
        parts = item.split("|")

        for part in parts:
            cleaned = part.strip()

            if re.search(
                r"college|university|institute|academy",
                cleaned,
                re.IGNORECASE
            ):
                college_details.append(cleaned)

    return list(dict.fromkeys(college_details)) or ["Not Found"]


def extract_experience(resume_text):
    lines = normalize_resume_text(resume_text)

    # Check for fresher status anywhere in the resume.
    if re.search(
        r"\bfresher\b|\bfresh graduate\b",
        resume_text,
        re.IGNORECASE
    ):
        return ["Fresher"]

    for index, line in enumerate(lines):
        if re.match(
            r"^(experience|work experience|professional experience)\s*:",
            line,
            re.IGNORECASE
        ):
            value = re.sub(
                r"^(experience|work experience|professional experience)\s*:\s*",
                "",
                line,
                flags=re.IGNORECASE
            ).strip()

            if not value and index + 1 < len(lines):
                value = lines[index + 1].strip()

            if value:
                return [value]

    return ["Not Found"]


def extract_experience_duration(resume_text):
    pattern = (
        r'\b\d+(?:\.\d+)?\s*\+?\s*'
        r'(?:years?|yrs?|months?|mos?)\b'
    )

    matches = re.findall(
        pattern,
        resume_text,
        flags=re.IGNORECASE
    )

    return list(dict.fromkeys(matches)) or ["Not Found"]


def extract_candidate_profile(resume_text):
    name, email, phone = extract_candidate_details(resume_text)

    return {
        "Name": name,
        "Email": email,
        "Phone": phone,
        "Education": extract_education(resume_text),
        "College": extract_college(resume_text),
        "Experience": extract_experience(resume_text),
        "Experience Duration": extract_experience_duration(resume_text)
    }
