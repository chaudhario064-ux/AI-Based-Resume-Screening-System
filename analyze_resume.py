
import os
import csv

from resume_parser import extract_resume_text
from skills import identify_skills
from scoring import calculate_score

# Resume folder location
folder_path = "resumes"

# Skills required by company
required_skills = [
    "Python",
    "SQL",
    "Excel",
    "Power BI",
    "Machine Learning"
]

# Store candidate results
candidates = []

print("\n===================================")
print("     AI RESUME SCREENING SYSTEM")
print("===================================")

# Check whether resume folder exists
if not os.path.exists(folder_path):

    print("Error: Resumes folder not found!")

else:

    # Read all files from resumes folder
    for file in os.listdir(folder_path):

        if file.lower().endswith(".pdf"):

            pdf_path = os.path.join(folder_path, file)

            print("\nProcessing:", file)

            try:

                # Check empty PDF
                if os.path.getsize(pdf_path) == 0:
                    print("Skipping: PDF is empty")
                    continue

                # Extract resume text
                resume_text = extract_resume_text(pdf_path)

                if not resume_text.strip():
                    print("Skipping: No readable text found")
                    continue

                # Identify candidate skills
                candidate_skills = identify_skills(resume_text)

                # Calculate candidate score
                matched, missing, score = calculate_score(
                    candidate_skills,
                    required_skills
                )

                # Store candidate information
                candidates.append({
                    "name": file,
                    "score": score,
                    "matched": matched,
                    "missing": missing
                })

                print("Resume analyzed successfully!")

            except Exception as e:

                print("Unable to process:", file)
                print("Error:", e)

    # Rank candidates
    candidates.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    # Display results
    print("\n===================================")
    print("       CANDIDATE RANKING")
    print("===================================")

    if len(candidates) == 0:

        print("No valid resumes found.")

    else:

        for rank, candidate in enumerate(candidates, start=1):

            print("\nRank:", rank)
            print("Candidate:", candidate["name"])
            print("Suitability Score:", round(candidate["score"], 2), "%")
            print("Matched Skills:", candidate["matched"])
            print("Missing Skills:", candidate["missing"])

            if candidate["score"] >= 80:
                print("Result: Highly Suitable")

            elif candidate["score"] >= 50:
                print("Result: Moderately Suitable")

            else:
                print("Result: Needs Improvement")

    # Export results to CSV
    if candidates:

        with open(
            "candidate_results.csv",
            "w",
            newline="",
            encoding="utf-8"
        ) as csvfile:

            writer = csv.writer(csvfile)

            writer.writerow([
                "Rank",
                "Candidate Name",
                "Suitability Score",
                "Matched Skills",
                "Missing Skills",
                "Result"
            ])

            for rank, candidate in enumerate(candidates, start=1):

                if candidate["score"] >= 80:
                    result = "Highly Suitable"

                elif candidate["score"] >= 50:
                    result = "Moderately Suitable"

                else:
                    result = "Needs Improvement"

                writer.writerow([
                    rank,
                    candidate["name"],
                    round(candidate["score"], 2),
                    ", ".join(candidate["matched"]),
                    ", ".join(candidate["missing"]),
                    result
                ])

        print("\nCSV report generated successfully!")
        print("File Name: candidate_results.csv")

print("\n===================================")
print("          ANALYSIS COMPLETE")
print("===================================")
