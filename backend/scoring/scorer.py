def compute_score(data: dict):
    score = 0

    # Email
    if data.get("email"):
        score += 15

    # Phone
    if data.get("phone"):
        score += 10

    # Skills
    if data.get("skills"):
        score += min(30, len(data["skills"]) * 4)

    # Education
    if data.get("education"):
        score += 20

    # Experience
    if data.get("experience"):
        score += 20

    if score > 100:
        score = 100

    return score
