from pydantic import BaseModel
from app.models.language import Language

class QuestionGenerationRequest(BaseModel):
    job_id: str
    language: Language
    is_applied: bool
    is_manager_initiated: bool


class AnswerSubmissionRequest(BaseModel):
    interview_id: str
    question_id: str
    question_no: int
    answer: str