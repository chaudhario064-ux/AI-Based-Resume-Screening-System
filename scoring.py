
def calculate_score(candidate_skills, required_skills):

    matched_skills = []
    missing_skills = []

    for skill in required_skills:

        if skill.lower() in [s.lower() for s in candidate_skills]:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    total_required = len(required_skills)

    if total_required == 0:
        score = 0
    else:
        score = (len(matched_skills) / total_required) * 100

    return matched_skills, missing_skills, score
