from models.resume import Resume
from models.job_description import JobDescription

from prompt_builders.base_prompt_builder import BasePromptBuilder


class ResumeReviewPromptBuilder(BasePromptBuilder):
    """Builds a prompt for reviewing a resume against a job description."""

    def build(
        self,
        resume: Resume,
        job_description: JobDescription,
    ) -> str:

        return f"""
You are an expert ATS reviewer and senior technical recruiter.

Analyze the following resume against the provided job description.

Provide:
1. ATS compatibility score (0-100)
2. Matching skills
3. Missing skills
4. Strengths
5. Weaknesses
6. Suggestions for improvement

Resume
-------
{resume.text}

Job Description
---------------
{job_description.text}
"""