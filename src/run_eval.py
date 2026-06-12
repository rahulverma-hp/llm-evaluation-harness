from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

from evaluator import run_evaluation, save_summary


def main() -> None:
    parser = argparse.ArgumentParser(description="Run LLM/RAG evaluation harness")
    parser.add_argument("--tests", default="data/test_set.csv")
    parser.add_argument("--predictions", default="data/sample_predictions.csv")
    parser.add_argument("--output", default="reports/eval_report.csv")
    parser.add_argument("--summary", default="reports/summary.json")
    args = parser.parse_args()

    tests = pd.read_csv(args.tests)
    preds = pd.read_csv(args.predictions)
    report, summary = run_evaluation(tests, preds)

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    report.to_csv(out, index=False)
    save_summary(summary, Path(args.summary))

    print(f"Wrote {out}")
    print(f"Pass rate: {summary.pass_rate:.1%} ({summary.passed}/{summary.total})")


if __name__ == "__main__":
    main()
