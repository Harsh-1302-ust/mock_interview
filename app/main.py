from fastapi import FastAPI, BackgroundTasks
import json

from app.schemas.request import (
    QuestionGenerationRequest,
    AnswerSubmissionRequest
)

from app.schemas.response import QuestionGenerationResponse

from app.services.question_service import generate_questions
from app.services.answer_service import submit_answer
from app.services.analysis_service import analyze_answer
from app.storage.local_store import get_interview


app = FastAPI()


def load_jd(job_id):

    with open("data/jds.json") as f:
        jds = json.load(f)

    return jds[job_id]


def load_resume():

    with open("data/resumes.json") as f:
        resumes = json.load(f)

    return resumes["candidate_1"]


@app.post("/generate_questions")
async def generate_questions_api(req: QuestionGenerationRequest):

    jd = load_jd(req.job_id)

    resume = load_resume()

    interview_id, questions = await generate_questions(jd, resume, req.language)

    return QuestionGenerationResponse(
        interview_id=interview_id,
        questions=questions
    )


@app.post("/submit_answer")
async def submit_answer_api(
    req: AnswerSubmissionRequest,
    background_tasks: BackgroundTasks
):

    await submit_answer(req)

    background_tasks.add_task(
        analyze_answer,
        req.interview_id,
        req.question_id
    )

    return {"message": "answer submitted"}


@app.get("/overall_analysis/{interview_id}")
async def overall_analysis(interview_id: str):

    interview = get_interview(interview_id)

    return interview["analysis"]