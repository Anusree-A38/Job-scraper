def recommend_jobs(user_skills, job_list):
    user_skills = [s.strip().lower() for s in user_skills.split(",")]

    role_skill_map = {
        "full stack": ["react", "node", "mongodb", "express"],
        "web developer": ["html", "css", "javascript"],
        "backend": ["python", "node", "sql"],
        "frontend": ["react", "javascript", "css"],
        "software engineer": ["python", "java", "sql"],
        "business analyst": ["sql", "excel", "powerpoint"],
        "data scientist": ["python", "r", "machine learning", "statistics"],
        "data analyst": ["sql", "excel", "tableau"],
        "devops": ["aws", "docker", "kubernetes"],
        "project manager": ["agile", "scrum", "communication"],
        "qa engineer": ["selenium", "cypress", "automation"],
        "mobile developer": ["swift", "kotlin", "react native"],
        "cloud engineer": ["aws", "azure", "linux"],
        "ai engineer": ["python", "deep learning", "nlp"],
        "hr analyst": ["excel", "communication", "reporting"]
    }

    recommended = []

    for job in job_list:
        job_lower = job.lower()
        matched_skills = []

        for role, skills in role_skill_map.items():
            if role in job_lower:
                matched_skills.extend(skills)

        score = sum(1 for skill in user_skills if skill in matched_skills)

        if score > 0:
            recommended.append((job, score))

    recommended.sort(key=lambda x: x[1], reverse=True)
    return [job for job, score in recommended]
