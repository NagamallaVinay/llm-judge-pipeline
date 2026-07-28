import pandas as pd


def generate_summary(csv_path="outputs/report.csv"):

    df = pd.read_csv(csv_path)

    total = len(df)

    winner_a = (df["winner"] == "A").sum()
    winner_b = (df["winner"] == "B").sum()

    print("\n========== Evaluation Summary ==========")
    print(f"Total Test Cases : {total}")
    print(f"Winner A         : {winner_a}")
    print(f"Winner B         : {winner_b}")
    print("========================================")