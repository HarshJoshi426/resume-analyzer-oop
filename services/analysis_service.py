from models.job_description import JobDescription
from models.report import Report
from models.resume import Resume

from prompt_builders.prompt_factory import PromptFactory
from services.llm_factory import LLMFactory


class AnalysisService:

    def __init__(self):
        self.llm = LLMFactory.get_llm("gemini")

    def analyze(
        self,
        resume: Resume,
        job_description: JobDescription,
        task: str,
    ) -> Report:

        builder = PromptFactory.get_builder(task)

        prompt = builder.build(resume, job_description)

        response = self.llm.generate(prompt)

        return Report(
            task=task,
            response=response
        )