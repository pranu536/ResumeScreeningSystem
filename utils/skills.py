SKILLS = [
    "python",
    "java",
    "machine learning",
    "deep learning",
    "sql",
    "html",
    "css",
    "javascript",
    "react",
    "flask",
    "django",
    "aws",
    "git",
    "power bi",
    "tableau"
]

def extract_skills(text):

    text = text.lower()

    found_skills = []

    for skill in SKILLS:
        if skill in text:
            found_skills.append(skill)

    return found_skills


def classify_resume(text):

    text = text.lower()

    if "machine learning" in text:
        return "Data Scientist"

    elif "java" in text:
        return "Java Developer"

    elif "html" in text or "css" in text:
        return "Web Developer"

    elif "aws" in text:
        return "Cloud Engineer"

    return "General"