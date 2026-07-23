import os
import requests

from models.reports.resume_review_report import ResumeReviewReport


class APIClient:

    BASE_URL = os.getenv(
        "API_URL",
        "http://127.0.0.1:8000"
    )

    def analyze(
        self,
        resume,
        job_description: str,
        task: str,
        model: str,
    ) -> ResumeReviewReport:

        files = {
            "resume": (
                resume.name,
                resume,
                "application/octet-stream",
            )
        }

        data = {
            "job_description": job_description,
            "task": task,
            "model": model,
        }

        response = requests.post(
            f"{self.BASE_URL}/analysis/",
            files=files,
            data=data,
        )

        response.raise_for_status()

        return ResumeReviewReport.model_validate(
            response.json()
        )