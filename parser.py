import json
import re


def parse_verdict(response_text):
    """
    Parses the judge model response safely.
    Falls back to a default verdict if JSON parsing fails.
    """
    try:
        return json.loads(response_text)

    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", response_text, re.DOTALL)

        if match:
            try:
                return json.loads(match.group())
            except Exception:
                pass

        return {
            "winner": "Unknown",
            "reason": "Malformed JSON returned by judge model."
        }