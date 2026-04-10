SKILLS = [
    "python", "machine learning", "nlp", "deep learning",
    "aws", "docker", "kubernetes", "sql",
    "pandas", "numpy", "tensorflow", "pytorch"
]

def extract_skills(text):
    found = []
    for skill in SKILLS:
        if skill in text:
            found.append(skill)
    return found