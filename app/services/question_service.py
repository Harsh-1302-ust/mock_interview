import uuid
import re
import random

from app.llm.azure_client import client
from app.config.settings import MODEL_NAME
from app.utils.prompts import QUESTION_PROMPT
from app.storage.local_store import create_interview
from app.utils.decorators import monitor_llm


@monitor_llm("BT-gpt-5.2-Dev")
async def generate_questions(jd, resume, language):

    prompt = QUESTION_PROMPT.format(
        jd=jd,
        resume=resume,
        language=language
    )

    response = await client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    text = response.choices[0].message.content

    questions = []
    question_no = 1

    blocks = text.split("Question:")

    for block in blocks:

        if "Ideal Answer:" not in block:
            continue

        parts = block.split("Ideal Answer:")

        question = parts[0].strip()
        ideal_answer = parts[1].strip()

        questions.append({
            "question_no": question_no,
            "question": question,
            "ideal_answer": ideal_answer,
            "question_id": str(uuid.uuid4())
        })

        question_no += 1

        if len(questions) == 10:
            break

    interview_id = create_interview(questions)

    return interview_id, questions