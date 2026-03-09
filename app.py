from flask import Flask, render_template, request, send_file
from scraper import scrape_jobs
from job_recommendation import recommend_jobs
import csv
import io

app = Flask(__name__)

all_jobs_cache = []
recommended_jobs_cache = []

@app.route("/", methods=["GET", "POST"])
def home():
    global all_jobs_cache, recommended_jobs_cache

    jobs = []
    recommended_jobs = []
    job_title = ""
    location = ""
    skills = ""

    if request.method == "POST":
        job_title = request.form.get("job_title", "")
        location = request.form.get("location", "")
        skills = request.form.get("skills", "")

        jobs = scrape_jobs(job_title, location)
        recommended_jobs = recommend_jobs(skills, jobs) if skills else []

        all_jobs_cache = jobs
        recommended_jobs_cache = recommended_jobs

    return render_template(
        "index.html",
        jobs=jobs,
        recommended_jobs=recommended_jobs,
        job_title=job_title,
        location=location,
        skills=skills
    )

@app.route("/download_csv")
def download_csv():
    if not all_jobs_cache:
        return "No jobs to download!"

    proxy = io.StringIO()
    writer = csv.writer(proxy)
    writer.writerow(["Job Title", "Recommendation Status"])

    for job in all_jobs_cache:
        status = "Recommended" if job in recommended_jobs_cache else "Not Recommended"
        writer.writerow([job, status])

    mem = io.BytesIO()
    mem.write(proxy.getvalue().encode("utf-8"))
    mem.seek(0)
    proxy.close()

    return send_file(
        mem,
        as_attachment=True,
        download_name="job_recommendations.csv",
        mimetype="text/csv"
    )

if __name__ == "__main__":
    app.run(debug=True)
