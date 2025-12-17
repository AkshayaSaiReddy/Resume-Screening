import os
import pandas as pd
from pypdf import PdfReader

# -------------------------
# Known skills database
# -------------------------
KNOWN_SKILLS = [
    "python",
    "java",
    "sql",
    "machine learning",
    "deep learning",
    "nlp",
    "data analysis"
]

# -------------------------
# Read Job Description
# -------------------------
with open("job_description.txt", "r", encoding="utf-8") as file:
    jd_text = file.read().lower()

# -------------------------
# Extract skills from JD
# -------------------------
REQUIRED_SKILLS = [skill for skill in KNOWN_SKILLS if skill in jd_text]

print("Extracted skills from JD:", REQUIRED_SKILLS)

# -------------------------
# PDF text extraction
# -------------------------
def extract_text_from_pdf(pdf_path):
    text = ""
    reader = PdfReader(pdf_path)
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text.lower()
    return text

# -------------------------
# Score calculation and matched skills
# -------------------------
def calculate_score_and_skills(resume_text):
    score = 0
    matched_skills = []
    for skill in REQUIRED_SKILLS:
        if skill in resume_text:
            score += 1
            matched_skills.append(skill)
    return score, matched_skills

# -------------------------
# Process resumes
# -------------------------
results = []
resume_folder = "resumes"
max_score = len(REQUIRED_SKILLS)  # total JD skills

for file in os.listdir(resume_folder):
    if file.endswith(".pdf"):
        path = os.path.join(resume_folder, file)

        resume_text = extract_text_from_pdf(path)
        name = file.replace(".pdf", "").capitalize()
        raw_score, matched_skills = calculate_score_and_skills(resume_text)

        ats_score = round((raw_score / max_score) * 100, 2)  # percentage

        results.append({
            "Name": name,
            "Raw Score": raw_score,
            "ATS Score (%)": ats_score,
            "Matched Skills": ", ".join(matched_skills) if matched_skills else "None"
        })

# -------------------------
# Rank & Save
# -------------------------
df = pd.DataFrame(results)
df = df.sort_values(by="ATS Score (%)", ascending=False)

df.to_csv("ranked_resumes.csv", index=False)

print("\nResume screening completed successfully")
print(df)
