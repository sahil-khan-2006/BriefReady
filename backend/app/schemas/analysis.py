from pydantic import BaseModel, Field

class AnalyzeRequest(BaseModel):
    request: str = Field(min_length=12, max_length=12000)

class Requirement(BaseModel):
    text: str
    evidence: str | None = None
    reason: str | None = None

class Analysis(BaseModel):
    original_request: str
    confirmed: list[Requirement]
    unclear: list[Requirement]
    missing: list[Requirement]
    vague_terms: list[str]
    summary: str
    mode: str = "rules"

class GenerateRequest(BaseModel):
    analysis: Analysis
