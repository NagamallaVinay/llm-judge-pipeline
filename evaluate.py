import json
import pandas as pd

from judge import judge
from report import generate_summary


def load_test_cases(path="test_cases.json"):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def main():

    cases = load_test_cases()

    results = []

    for i, case in enumerate(cases):

        # Bias Mitigation: Swap Answer A and B for alternate test cases
        if i % 2 == 0:
            answer_a = case["answer_a"]
            answer_b = case["answer_b"]
            swapped = False
        else:
            answer_a = case["answer_b"]
            answer_b = case["answer_a"]
            swapped = True

        verdict = judge(
            case["question"],
            answer_a,
            answer_b
        )

        winner = verdict["winner"]

        # Convert winner back to original answer labels
        if swapped:
            if winner == "A":
                winner = "B"
            elif winner == "B":
                winner = "A"

        results.append({
            "id": case["id"],
            "question": case["question"],
            "winner": winner,
            "reason": verdict["reason"],
            "position_swapped": swapped
        })

    df = pd.DataFrame(results)

    print("\nEvaluation Results\n")
    print(df)

    # Save reports
    df.to_csv("outputs/report.csv", index=False)
    df.to_json("outputs/report.json", orient="records", indent=4)

    print("\nReports generated successfully!")
    print("CSV : outputs/report.csv")
    print("JSON: outputs/report.json")

    # Generate evaluation summary
    generate_summary()


if __name__ == "__main__":
    main()