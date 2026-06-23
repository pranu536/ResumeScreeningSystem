import nltk

# Download required NLTK data on Render
nltk.download('stopwords')
nltk.download('punkt')

from flask import Flask, render_template, request
import os
import matplotlib.pyplot as plt

from utils.pdf_reader import extract_text
from utils.preprocess import clean_text
from utils.matcher import calculate_scores
from utils.skills import extract_skills, classify_resume

app = Flask(__name__)

UPLOAD_FOLDER = "resumes"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Create folders if they don't exist
os.makedirs("resumes", exist_ok=True)
os.makedirs("static", exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():

    job_desc = request.form["jobdesc"]
    job_desc_clean = clean_text(job_desc)

    # Get all uploaded resumes
    uploaded_files = request.files.getlist("resumes")

    print("Number of resumes uploaded:", len(uploaded_files))

    resume_texts = []
    resume_names = []
    resume_details = []

    for file in uploaded_files:

        if file.filename == "":
            continue

        filepath = os.path.join(
            app.config["UPLOAD_FOLDER"],
            file.filename
        )

        file.save(filepath)

        text = extract_text(filepath)

        cleaned_text = clean_text(text)

        resume_texts.append(cleaned_text)
        resume_names.append(file.filename)

        skills = extract_skills(text)
        category = classify_resume(text)

        resume_details.append({
            "skills": skills,
            "category": category
        })

    if len(resume_texts) == 0:
        return "No resumes uploaded."

    scores = calculate_scores(
        job_desc_clean,
        resume_texts
    )

    results = []

    for i, score in enumerate(scores):

        results.append({
            "name": resume_names[i],
            "score": round(score * 100, 2),
            "skills": resume_details[i]["skills"],
            "category": resume_details[i]["category"]
        })

    # Sort by score descending
    results.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    # Create chart
    names = [r["name"] for r in results]
    score_values = [r["score"] for r in results]

    plt.figure(figsize=(10, 5))

    plt.bar(names, score_values)

    plt.xlabel("Resumes")
    plt.ylabel("Match Score (%)")
    plt.title("Resume Ranking")

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig("static/chart.png")

    plt.close()

    return render_template(
        "result.html",
        results=results
    )


if __name__ == "__main__":
    app.run(debug=True)
    