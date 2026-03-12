from app.storage.local_store import save_answer
from app.utils.decorators import monitor_llm

@monitor_llm("BT-gpt-5.2-Dev")
async def submit_answer(req):

    save_answer(
        req.interview_id,
        req.question_id,
        req.answer
    )

    return {"status": "answer saved"}