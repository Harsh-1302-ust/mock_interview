import uuid
import re

from app.llm.azure_client import client
from app.config.settings import MODEL_NAME
from app.utils.prompts import QUESTION_PROMPT
from app.storage.local_store import create_interview
from app.utils.decorators import monitor_llm


@monitor_llm("BT-gpt-5.2-Dev")
async def generate_questions(jd, resume, language):

    prompt = QUESTION_PROMPT.format(jd=jd, resume=resume, language=language)

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7  # slightly higher for diversity
    )

    text = response.choices[0].message.content

    questions = []
    seen = set()
    question_no = 1

    for q in text.split("\n"):

        q = q.strip()

        if not q:
            continue

        # remove numbering like "1. "
        q = re.sub(r"^\d+[\).\-\s]*", "", q)

        # normalize for duplicate detection
        key = q.lower()

        if key in seen:
            continue

        seen.add(key)

        questions.append({
            "question_no": question_no,
            "question": q,
            "question_id": str(uuid.uuid4())
        })

        question_no += 1

        if len(questions) == 10:
            break

    interview_id = create_interview(questions)

    return interview_id, questions