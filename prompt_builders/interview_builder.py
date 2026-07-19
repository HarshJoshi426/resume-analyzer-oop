from models.resume import Resume
from models.job_description import JobDescription

from prompt_builders.base_prompt_builder import BasePromptBuilder


class InterviewPromptBuilder(BasePromptBuilder):
    """Builds a prompt for generating interview questions."""

    def build(
        self,
        resume: Resume,
        job_description: JobDescription,
    ) -> str:

        return f"""
You are an experienced technical interviewer.

Using the candidate's resume and the job description, generate:

1. Technical interview questions
2. Behavioral interview questions
3. Project-related questions
4. Follow-up questions
5. Expected answers

Resume
-------
{resume.text}

Job Description
---------------
{job_description.text}
"""