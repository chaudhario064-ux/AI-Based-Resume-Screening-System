
def calculate_final_score(skill_score, jd_score, jd_provided):

    if jd_provided:
        final_score = (skill_score * 0.5) + (jd_score * 0.5)
    else:
        final_score = skill_score

    return round(final_score, 2)


def get_recommendation(final_score):

    if final_score >= 80:
        return "Highly Recommended"

    elif final_score >= 65:
        return "Recommended"

    elif final_score >= 40:
        return "Needs Improvement"

    else:
        return "Not Recommended"
