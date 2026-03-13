from app.storage.local_store import (
    get_interview,
    save_analysis
)

from app.llm.azure_client import client
from app.config.settings import MODEL_NAME
from app.utils.decorators import monitor_llm
from app.utils.prompts import ANALYSIS_PROMPT


@monitor_llm("BT-gpt-5.2-Dev")
async def analyze_answer(interview_id, question_id):

    interview = get_interview(interview_id)

    question = None
    ideal_answer = None

    for q in interview["questions"]:
        if q["question_id"] == question_id:
            question = q["question"]
            ideal_answer = q["ideal_answer"]
            break

    answer = interview["answers"][question_id]

    prompt = ANALYSIS_PROMPT.format(
        question=question,
        ideal_answer=ideal_answer,
        answer=answer
    )

    response = await client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.4
    )

    analysis = response.choices[0].message.content

    save_analysis(interview_id, question_id, analysis)