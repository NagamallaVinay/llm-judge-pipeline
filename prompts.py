JUDGE_PROMPT = """
You are an impartial AI judge.

Compare Answer A and Answer B for the given question.

Evaluate both answers based on:
1. Correctness
2. Relevance
3. Completeness
4. Faithfulness

Return ONLY valid JSON in exactly this format:

{{
    "winner": "A",
    "reason": "Short explanation"
}}

Rules:
- Return only JSON.
- Do not include markdown.
- Do not include extra text.
- The winner must be either "A" or "B".

Question:
{question}

Answer A:
{answer_a}

Answer B:
{answer_b}
"""