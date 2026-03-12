import json
import uuid
from pathlib import Path

DATA_PATH = Path("data/interviews.json")


def read_data():

    if not DATA_PATH.exists():
        return {}

    with open(DATA_PATH, "r") as f:
        content = f.read().strip()

        if not content:
            return {}

        return json.loads(content)


def write_data(data):

    with open(DATA_PATH, "w") as f:
        json.dump(data, f, indent=2)


def create_interview(questions):

    data = read_data()

    interview_id = str(uuid.uuid4())

    data[interview_id] = {
        "questions": questions,
        "answers": {},
        "analysis": {}
    }

    write_data(data)

    return interview_id


def save_answer(interview_id, question_id, answer):

    data = read_data()

    data[interview_id]["answers"][question_id] = answer

    write_data(data)


def save_analysis(interview_id, question_id, analysis):

    data = read_data()

    data[interview_id]["analysis"][question_id] = analysis

    write_data(data)


def get_interview(interview_id):

    data = read_data()

    return data.get(interview_id)