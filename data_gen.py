
import random
import json
from pathlib import Path
from datetime import datetime, timedelta

SEED = 42

random.seed(SEED)

CITIES = ["Karachi", "Lahore", "Islamabad", "Multan", "Peshawar"]
SKILLS = ["Python", "python ", "SQL", "Java", "Node.js", "NodeJS",
          "Excel", "Machine Learning", "React", "FastAPI"]

JOB_TITLES = [
    "Python Developer", "Data Analyst", "AI Engineer",
    "Frontend Developer", "Backend Developer", "ML Engineer"
]


def generate_candidates():
    candidates = []

    for i in range(300):
        skills = random.sample(SKILLS, k=random.randint(1, 5))
        experience = random.choices(
            [0, 1, 2, 3, 5, 7],
            weights=[35, 20, 15, 15, 10, 5]
        )[0]

        candidates.append({
            "candidate_id": f"C{i+1:03}",
            "city": random.choice(CITIES),
            "years_exp": experience,
            "raw_skills": skills,
            "resume_text": (
                f"Candidate with {experience} years experience "
                f"and skills in {', '.join(skills)}."
            )
        })

    return candidates


def generate_jobs():
    jobs = []

    for i in range(60):
        required = random.sample(SKILLS, k=3)
        preferred = random.sample(
            [s for s in SKILLS if s not in required],
            k=2
        )

        jobs.append({
            "job_id": f"J{i+1:03}",
            "title": random.choice(JOB_TITLES),
            "required_skills": required,
            "preferred_skills": preferred,
            "created_at": (
                datetime(2026, 7, 1) +
                timedelta(days=random.randint(0, 179))
            ).isoformat()
        })

    return jobs


def generate_applications(candidates, jobs):
    applications = []

    for i in range(1200):
        candidate = random.choice(candidates)
        job = random.choice(jobs)

        applications.append({
            "candidate_id": candidate["candidate_id"],
            "job_id": job["job_id"],
            "applied_at": (
                datetime(2026, 7, 1) +
                timedelta(days=random.randint(0, 179))
            ).isoformat(),
            "shortlisted": random.randint(0, 1)
        })

    return applications


def save_jsonl(data, filename):
    with open(filename, "w", encoding="utf-8") as file:
        for item in data:
            file.write(
                json.dumps(item, sort_keys=True) + "\n"
            )


def main():
    output_dir = Path("data/synthetic")
    output_dir.mkdir(parents=True, exist_ok=True)

    random.seed(SEED)

    candidates = generate_candidates()
    jobs = generate_jobs()
    applications = generate_applications(candidates, jobs)

    save_jsonl(candidates, output_dir / "candidates.jsonl")
    save_jsonl(jobs, output_dir / "jobs.jsonl")
    save_jsonl(applications, output_dir / "applications.jsonl")

    print("Dataset generated successfully!")
    print("Candidates:", len(candidates))
    print("Jobs:", len(jobs))
    print("Applications:", len(applications))


if __name__ == "__main__":
    main()
