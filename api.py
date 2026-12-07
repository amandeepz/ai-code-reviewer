
import logging

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from code_reviewer import analyze_code


# ---------------- APPLICATION SETUP ----------------

logging.basicConfig(level=logging.INFO)

logger = logging.getLogger(__name__)

app = FastAPI(
    title="AI Code Reviewer API",
    description="A RAG-powered code review backend using LLMs.",
    version="1.0.0"
)


# ---------------- REQUEST MODEL ----------------

class CodeReviewRequest(BaseModel):

    code: str = Field(
        min_length=1,
        max_length=50000,
        description="Source code to be reviewed."
    )


# ---------------- RESPONSE MODEL ----------------

class CodeReviewResponse(BaseModel):

    report: str


# ---------------- HEALTH CHECK ----------------

@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "application": "AI Code Reviewer"
    }


# ---------------- CODE REVIEW ENDPOINT ----------------

@app.post(
    "/review",
    response_model=CodeReviewResponse
)
def review_code(request: CodeReviewRequest):

    try:

        logger.info("Received code review request.")

        report = analyze_code(request.code)

        return CodeReviewResponse(
            report=report
        )

    except Exception:

        logger.exception("Code review processing failed.")

        raise HTTPException(
            status_code=500,
            detail="Code review could not be completed."
        )
