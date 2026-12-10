from fastapi import APIRouter
from app.schemas.analysis import AnalyzeRequest, GenerateRequest
from app.services.ai_service import analyze
from app.services.brief_generator import generate_brief
from app.services.question_generator import generate_questions

router=APIRouter()

@router.post("/analyze")
def analyze_request(body: AnalyzeRequest):
    return analyze(body.request)

@router.post("/generate")
def generate(body: GenerateRequest):
    data=body.analysis.model_dump()
    return {"brief":generate_brief(data),"questions":generate_questions(data)}
