from parsers.parser_factory import ParserFactory

from models.resume import Resume
from models.job_description import JobDescription
from models.reports.resume_review_report import ResumeReviewReport

from prompt_builders.prompt_factory import PromptFactory

from services.llm_factory import LLMFactory


class AnalysisService:

    def analyze(
        self,
        resume_path: str,
        job_description_text: str,
        task: str,
        model: str = "gemini",
    ) -> ResumeReviewReport:

        # Parse resume
        parser = ParserFactory.get_parser(resume_path)
        resume_text = parser.parse(resume_path)
        resume = Resume(resume_text)

        # Create Job Description object
        job_description = JobDescription(job_description_text)

        # Build prompt
        builder = PromptFactory.get_builder(task)
        prompt = builder.build(
            resume,
            job_description,
        )

        # Select LLM
        llm = LLMFactory.get_llm(model)

        # Generate structured response
        report = llm.generate(
            prompt,
            response_schema=ResumeReviewReport,
        )

        return report