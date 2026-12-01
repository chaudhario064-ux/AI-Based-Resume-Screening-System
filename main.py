
from skills import identify_skills
from scoring import calculate_score

required_skills = [
    "Python",
    "SQL",
    "Excel",
    "Power BI",
    "Machine Learning"
]

candidates = []

# Accept 3 candidates
for i in range(3):

    print("\nEnter Candidate", i + 1, "Details")

    name = input("Enter Name: ")
    email = input("Enter Email: ")

    print("Paste Resume Text:")
    resume_text = input()

    # Identify skills
    skills = identify_skills(resume_text)

    # Calculate score
    matched, missing, score = calculate_score(
        skills, required_skills
    )

    # Store candidate details
    candidates.append({
        "name": name,
        "email": email,
        "skills": skills,
        "score": score
    })

# Sort candidates by score
candidates.sort(
    key=lambda candidate: candidate["score"],
    reverse=True
)

# Display ranking
print("\n===== CANDIDATE RANKING =====")

for i, candidate in enumerate(candidates, start=1):

    print("\nRank:", i)
    print("Name:", candidate["name"])
    print("Email:", candidate["email"])
    print("Skills:", candidate["skills"])
    print("Score:", round(candidate["score"], 2), "%")

# Display topper
print("\n===== TOP CANDIDATE =====")
print("Selected Candidate:", candidates[0]["name"])
print("Highest Score:", round(candidates[0]["score"], 2), "%")
