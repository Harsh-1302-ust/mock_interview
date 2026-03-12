QUESTION_PROMPT = """
You are a senior technical interviewer conducting a mock interview.

Using the Job Description and Resume below, generate EXACTLY 10 unique technical interview questions.

Job Description:
{jd}

Resume:
{resume}

Language Requirement:
Generate the questions in: {language}

Rules:
- Generate exactly 10 questions.
- Every question must be UNIQUE.
- For every interview session the questions should be different, even if the JD and Resume are the same.
- Do NOT repeat or rephrase the same idea.
- Questions must cover different areas such as:
  * Python fundamentals
  * Backend development
  * System design
  * APIs and FastAPI
  * Databases
  * Concurrency / async programming
  * Debugging and problem solving
- Start with easier questions and gradually increase difficulty.
- Questions must relate to both the Job Description and the Resume.
- Avoid generic questions like "Tell me about yourself".
- Return ONLY the questions.
- Do NOT include numbering.
- Each question must be on a new line.
"""


ANALYSIS_PROMPT = """
Evaluate the candidate answer.

Question:
{question}

Answer:
{answer}

Return:

Score out of 10 and give feedback in the following format:
give the feedback in three sections: good points, weak points and suggestions for improvement. Use the following format:
Strengths
Weaknesses
Improvements


"""