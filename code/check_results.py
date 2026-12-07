"""Check the published MAE comparisons against the aggregate model outputs."""
import csv
from math import isclose
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "replication"

def read(name):
    with (DATA / name).open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))

def main():
    comparisons = []
    for name in ("nmi_metrics.csv", "micha_metrics.csv"):
        rows = read(name)
        for model in rows:
            if model["model"] != "tfidf_ridge" or model["outcome"] not in {
                "trustworthiness", "perceived_credibility_cc4"
            }:
                continue
            baseline, = [
                row for row in rows if row["model"] == "train_median"
                and all(row.get(k) == model.get(k) for k in ("arm", "evaluation", "outcome"))
            ]
            gain = float(baseline["MAE"]) - float(model["MAE"])
            recorded = model.get("MAE_improvement_over_median") or model["improvement_vs_train_median"]
            if not isclose(gain, float(recorded), abs_tol=1e-10):
                raise ValueError((name, model["evaluation"], gain, recorded))
            comparisons.append((model.get("arm", "MIcha"), model.get("evaluation", "fivefold"), gain))
    printed = read("table_3.csv")
    if len(comparisons) != len(printed) or len(printed) != 5:
        raise ValueError("Expected five comparisons")
    for (arm, evaluation, gain), row in zip(comparisons, printed):
        label = arm.replace("Eliza", "ELIZA").replace("GPT", "GPT-3")
        label += " held condition" if evaluation == "leave_primer_out" else " fivefold"
        if row["Evaluation"] != label or row["Improvement [95% interval]"].split()[0] != f"{gain:+.3f}":
            raise ValueError((label, row))
        print(f"{label}: {gain:+.3f}")

if __name__ == "__main__":
    main()
