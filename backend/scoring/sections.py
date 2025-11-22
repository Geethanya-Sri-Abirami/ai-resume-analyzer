def section_completeness(data: dict):
    score = 0
    required_sections = {
        "name": 15,
        "email": 15,
        "phone": 10,
        "skills": 25,
        "education": 20,
        "experience": 15
    }

    for section, weight in required_sections.items():
        if data.get(section):
            score += weight

    return min(score, 100)
