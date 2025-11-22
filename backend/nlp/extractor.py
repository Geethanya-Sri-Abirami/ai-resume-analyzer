import re
import spacy

# Load small English model once
nlp = spacy.load("en_core_web_sm")

skills_list = [
    "python", "java", "c++", "machine learning", "deep learning",
    "data analysis", "sql", "nlp", "react", "node.js",
    "html", "css", "javascript", "power bi", "excel"
]

def extract_information(text: str):
    data = {}

    doc = nlp(text)

    data["name"] = extract_name(doc)
    data["email"] = extract_email(text)
    data["phone"] = extract_phone(text)
    data["skills"] = extract_skills(text)
    data["education"] = extract_education(text)
    data["experience"] = extract_experience(text)

    return data


def extract_name(doc):
    for ent in doc.ents:
        if ent.label_ == "PERSON":
            return ent.text
    return None


def extract_email(text):
    match = re.search(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)
    return match.group() if match else None


def extract_phone(text):
    match = re.search(r"(\+91)?\s?\d{10}", text)
    return match.group() if match else None


def extract_skills(text):
    found = []
    lower = text.lower()
    for skill in skills_list:
        if skill in lower:
            found.append(skill)
    return list(set(found))


def extract_education(text):
    keywords = ["bachelor", "master", "b.tech", "bsc", "mtech", "msc", "degree"]
    found = [k for k in keywords if k in text.lower()]
    return found


def extract_experience(text):
    match = re.findall(r"(\d+)\+?\s+years?", text.lower())
    return match if match else None
