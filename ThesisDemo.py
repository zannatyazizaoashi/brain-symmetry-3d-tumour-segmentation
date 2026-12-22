"""Recompute native-grid Dice summaries and open the offline dashboard."""
import csv
import json
import sys
import webbrowser
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parent


def evaluate():
    results = {"val": {}, "test": {}, "extra": {}}
    with (ROOT / "dice_totals.csv").open(newline="", encoding="utf-8") as source:
        for row in csv.DictReader(source):
            split, model = row["split"], row["model"]
            count = int(row["cases"])
            if count != 125 or model in results[split]:
                raise ValueError(f"Invalid cohort or duplicate model: {model}")
            regions = [float(row[key]) / count for key in ("wt_sum", "tc_sum", "et_sum")]
            scores = [mean(regions), *regions]
            if split == "extra":
                small_count = int(row["small_et_cases"])
                if small_count != 31:
                    raise ValueError("Unexpected small ET cohort size")
                scores.append(float(row["small_et_sum"]) / small_count)
            if not all(0 <= score <= 1 for score in scores):
                raise ValueError(f"Invalid Dice score for {model}")
            results[split][model] = scores
            print(f"{split:6} {model:22} Mean Dice {scores[0]:.4f}")
    if [len(group) for group in results.values()] != [6, 6, 4]:
        raise ValueError("Incomplete set of experiments")
    return results


if __name__ == "__main__":
    results = evaluate()
    if "--check" not in sys.argv:
        template = (ROOT / "dashboard.template").read_text(encoding="utf-8")
        payload = json.dumps(results).replace("<", r"\u003c")
        page = ROOT / "Thesis-Demo.html"
        page.write_text(template.replace("DATA", payload), encoding="utf-8")
        webbrowser.open(page.as_uri())
