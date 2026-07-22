from fastapi import FastAPI

from api.routers.analysis import router as analysis_router

app = FastAPI(
    title="AI Resume Analyzer",
    version="1.0.0",
)

app.include_router(analysis_router)


@app.get("/")
def root():
    return {
        "message": "AI Resume Analyzer API is running."
    }