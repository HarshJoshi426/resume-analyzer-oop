from prompt_builders.resume_review_builder import ResumeReviewPromptBuilder
from prompt_builders.interview_builder import InterviewPromptBuilder

from prompt_builders.base_prompt_builder import BasePromptBuilder


class PromptFactory:
    """Returns the appropriate prompt builder."""

    @staticmethod
    def get_builder(task: str) -> BasePromptBuilder:

        task = task.lower()

        if task == "resume_review":
            return ResumeReviewPromptBuilder()

        elif task == "interview":
            return InterviewPromptBuilder()

        else:
            raise ValueError(f"Unsupported task: {task}")