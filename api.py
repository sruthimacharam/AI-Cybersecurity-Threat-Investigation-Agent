
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from agents.threat_analysis_agent import analyze_threat


app = FastAPI(
    title="AI Cybersecurity Threat Investigation API",
    description="API for investigating suspicious emails using AI and cybersecurity analysis.",
    version="1.0.0"
)


class InvestigationRequest(BaseModel):

    email_content: str = Field(
        ...,
        min_length=10,
        description="Complete suspicious email content"
    )


class InvestigationResponse(BaseModel):

    status: str
    investigation_report: str


@app.get("/")
def home():

    return {
        "message": "AI Cybersecurity Threat Investigation API is running."
    }


@app.get("/health")
def health_check():

    return {
        "status": "healthy"
    }


@app.post(
    "/investigate",
    response_model=InvestigationResponse
)
def investigate_email(request: InvestigationRequest):

    try:

        report = analyze_threat(request.email_content)

        return {
            "status": "success",
            "investigation_report": report
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail="Investigation failed. Check the application logs."
        ) from error
