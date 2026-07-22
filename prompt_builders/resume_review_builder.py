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
5. Suggestions for improvement

IMPORTANT:

Return ONLY valid JSON.

Do not include markdown.
Do not include code fences.
Do not include explanations.

The response must conform to the provided response schema.

Resume
-------
{resume.text}

Job Description
---------------
{job_description.text}
"""