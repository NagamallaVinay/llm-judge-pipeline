import ollama

from prompts import JUDGE_PROMPT
from parser import parse_verdict


def judge(question, answer_a, answer_b):

    prompt = JUDGE_PROMPT.format(
        question=question,
        answer_a=answer_a,
        answer_b=answer_b
    )

    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    response_text = response["message"]["content"]

    verdict = parse_verdict(response_text)

    return verdict