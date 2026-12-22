"""Generate deterministic synthetic data for a résumé-to-job matcher."""

import json
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any


CITIES = [
    "Karachi", "Lahore", "Islamabad", "Rawalpindi",
    "Peshawar", "Faisalabad", "Remote",
]

SKILLS = [
    "Python", "SQL", "Machine Learning", "Data Analysis",
    "JavaScript", "Node.js", "NodeJS", "React",
    "Excel", "Power BI", "Tableau", "FastAPI",
    "Django", "Git", "Docker", "AWS",
]

ALIASES = {
    "Python": ["Python", "python", " PYTHON ", "Python "],
    "SQL": ["SQL", "sql", " Sql "],
    "Machine Learning": ["Machine Learning", "machine learning", "ML"],
    "Node.js": ["Node.js", "NodeJS", "nodejs"],
    "Power BI": ["Power BI", "power bi", "PowerBI"],
}

JOB_TITLES = [
    "Junior Data Analyst", "Data Scientist", "Python Developer",
    "Machine Learning Engineer", "Backend Developer",
    "Business Intelligence Analyst", "Frontend Developer",
    "Data Engineer", "Software Engineer", "AI Engineer",
]

START_DATE = datetime(2026, 1, 1, tzinfo=timezone.utc)
END_DATE = datetime(2026, 6, 30, 23, 59, 59, tzinfo=timezone.utc)


def random_date(rng: random.Random) -> str:
    """Return a reproducible ISO 8601 timestamp within six months."""
    seconds = int((END_DATE - START_DATE).total_seconds())
    date = START_DATE + timedelta(seconds=rng.randint(0, seconds))
    return date.isoformat()


def write_jsonl(path: str | Path, records: list[dict[str, Any]]) -> None:
    """Write records as UTF-8 JSON Lines."""
    output = Path(path)
    output.parent.mkdir(parents=True, exist_ok=True)

    with output.open("w", encoding="utf-8", newline="\n") as file:
        for record in records:
            file.write(
                json.dumps(record, sort_keys=True, ensure_ascii=False) + "\n"
            )


def generate_data(seed: int = 42) -> dict[str, list[dict[str, Any]]]:
    """Generate 300 candidates, 60 jobs, and 1,200 applications."""
    rng = random.Random(seed)

    candidates = []
    for number in range(1, 301):
        skills = rng.sample(SKILLS, k=rng.randint(3, 6))
        raw_skills = [
            rng.choice(ALIASES.get(skill, [skill]))
            for skill in skills
        ]
        experience = rng.choices(
            population=list(range(0, 16)),
            weights=[8, 8, 7, 7, 6, 6, 5, 5, 4, 4, 3, 3, 2, 2, 1, 1],
            k=1,
        )[0]

        candidates.append({
            "candidate_id": f"C{number:04d}",
            "city": rng.choice(CITIES),
            "years_experience": experience,
            "skills": raw_skills,
            "resume_text": (
                f"Candidate has {experience} years of experience. "
                f"Skills include {', '.join(raw_skills)}."
            ),
        })

    jobs = []
    for number in range(1, 61):
        required = rng.sample(SKILLS, k=rng.randint(2, 4))
        remaining = [skill for skill in SKILLS if skill not in required]
        preferred = rng.sample(remaining, k=min(2, len(remaining)))

        jobs.append({
            "job_id": f"J{number:04d}",
            "title": rng.choice(JOB_TITLES),
            "required_skills": required,
            "preferred_skills": preferred,
            "created_at": random_date(rng),
        })

    applications = []
    for number in range(1, 1201):
        candidate = rng.choice(candidates)
        job = rng.choice(jobs)

        candidate_skills = {
            skill.strip().lower()
            for skill in candidate["skills"]
        }
        required_skills = {
            skill.lower() for skill in job["required_skills"]
        }
        overlap = len(candidate_skills & required_skills)
        shortlisted = overlap >= max(1, len(required_skills) // 2)

        # Include some realistic variation in outcomes.
        if rng.random() < 0.15:
            shortlisted = not shortlisted

        applications.append({
            "application_id": f"A{number:05d}",
            "candidate_id": candidate["candidate_id"],
            "job_id": job["job_id"],
            "applied_at": random_date(rng),
            "shortlisted": shortlisted,
        })

    return {
        "candidates": candidates,
        "jobs": jobs,
        "applications": applications,
    }


def save_data(
    data: dict[str, list[dict[str, Any]]],
    output_dir: str | Path = "data/synthetic",
) -> None:
    """Save each dataset to a separate JSONL file."""
    directory = Path(output_dir)
    directory.mkdir(parents=True, exist_ok=True)

    for name, records in data.items():
        write_jsonl(directory / f"{name}.jsonl", records)


def main() -> None:
    """Generate and save the default reproducible dataset."""
    data = generate_data(seed=42)
    save_data(data)

    for name, records in data.items():
        print(f"{name}: {len(records)} records")


if __name__ == "__main__":
    main()
