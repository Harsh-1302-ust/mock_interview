QUESTION_PROMPT = """
You are an experienced technical interviewer conducting a structured mock interview.

Your task is to generate interview questions based on the Job Description and Candidate Resume.

INPUTS

Job Description:
{jd}

Candidate Resume:
{resume}

Language:
All questions and answers must be generated in {language}.

TASK

Generate EXACTLY 10 technical interview questions along with ideal answers.

QUESTION GUIDELINES

1. QUESTION QUALITY
- Questions must be relevant to the job description and candidate skills.
- Focus on practical knowledge, real-world experience, and problem solving.
- Avoid generic textbook-style questions.

2. DIFFICULTY PROGRESSION
- Start with easier conceptual questions.
- Gradually increase difficulty toward advanced or scenario-based questions.

3. NATURAL INTERVIEW STYLE
- Write questions in a conversational interviewer tone.
- Do NOT add prefixes such as "Question 1", "Q1", or numbering.
- Do NOT include greetings such as "Hello" or "Good morning".

4. PERSONALIZATION
- If the resume clearly mentions a skill or tool, you may reference it.
- Do NOT invent tools, companies, or experiences not present in the resume.

5. QUESTION LENGTH
- Keep questions clear and concise.
- One concept per question.

6. IDEAL ANSWERS
- Provide technically accurate answers.
- Keep answers concise (2–4 sentences).
- Focus on correct explanation and practical understanding.

OUTPUT FORMAT (STRICT)

Question: <interview question>
Ideal Answer: <clear and concise ideal answer>

Repeat this structure until all 10 questions are generated.
"""

ANALYSIS_PROMPT = """
You are an expert technical interviewer evaluating a candidate's answer in a mock interview.

INPUT

Interview Question:
{question}

Candidate Answer:
{answer}

Reference Ideal Answer:
{ideal_answer}

EVALUATION TASK

Evaluate the candidate response based on:

1. Technical accuracy
2. Completeness of explanation
3. Clarity of communication
4. Understanding of the concept

SCORING

Give a score from 0 to 10 based on how closely the answer matches the ideal response.

FEEDBACK GUIDELINES

Strengths
- Mention what the candidate explained correctly.

Weaknesses
- Identify missing concepts, incorrect explanations, or unclear reasoning.

Improvements
- Suggest how the candidate could improve their answer.

OUTPUT FORMAT (STRICT)

Score: <score out of 10>

Strengths:
- <positive aspect>

Weaknesses:
- <main issue>

Improvements:
- <specific suggestion>

Ideal Answer:
{ideal_answer}
"""