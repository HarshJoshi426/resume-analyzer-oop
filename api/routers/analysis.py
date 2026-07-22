from fastapi import APIRouter, UploadFile, File, Form

from storage.temp_file_storage import TempFileStorage
from services.analysis_service import AnalysisService

router = APIRouter(
    prefix="/analysis",
    tags=["Analysis"],
)


@router.post("/")
def analyze_resume(
    resume: UploadFile = File(...),
    job_description: str = Form(...),
    task: str = Form(...),
    model: str = Form("gemini"),
):

    # Save uploaded resume
    storage = TempFileStorage()
    resume_path = storage.save(
    resume.file,
    resume.filename,
    )

    # Run analysis
    service = AnalysisService()

    report = service.analyze(
        resume_path=resume_path,
        job_description_text=job_description,
        task=task,
        model=model,
    )

    return report