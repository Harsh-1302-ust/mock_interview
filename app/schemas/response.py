from pydantic import BaseModel

class Question(BaseModel):
    question_no: int
    question: str
    question_id: str
    ideal_answer: str


class QuestionGenerationResponse(BaseModel):
    interview_id: str | None = None
    questions: list[Question] | None = None
    error: str | None = None