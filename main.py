from parsers.parser_factory import ParserFactory

from models.resume import Resume
from models.job_description import JobDescription

from services.analysis_service import AnalysisService


def main():

    # Get resume file
    resume_path = input("Enter resume path: ")

    parser = ParserFactory.get_parser(resume_path)
    resume_text = parser.parse(resume_path)

    resume = Resume(resume_text)

    # Get Job Description
    print("\nEnter Job Description:")
    jd_text = input("> ")

    job_description = JobDescription(jd_text)

    # Select task
    print("\nChoose Analysis:")
    print("1. Resume Review")
    print("2. Interview Questions")

    choice = input("Enter choice: ")

    task_map = {
        "1": "resume_review",
        "2": "interview"
    }

    task = task_map.get(choice)

    if task is None:
        print("Invalid choice.")
        return

    # Perform analysis
    analysis_service = AnalysisService()

    report = analysis_service.analyze(
        resume,
        job_description,
        task
    )

    # Display result
    print("\n" + "=" * 80)
    print(report.response)
    print("=" * 80)


if __name__ == "__main__":
    main()