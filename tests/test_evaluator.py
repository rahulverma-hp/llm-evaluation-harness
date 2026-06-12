import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from evaluator import evaluate_row, run_evaluation
import pandas as pd


def test_evaluate_row_match():
    ok, note = evaluate_row("Total revenue sum is 100", "revenue")
    assert ok is True
    assert note == "match"


def test_evaluate_row_miss():
    ok, note = evaluate_row("hello", "refund")
    assert ok is False


def test_run_evaluation_summary():
    tests = pd.DataFrame(
        [
            {"id": 1, "category": "sql", "question": "q", "expected_contains": "count"},
            {"id": 2, "category": "rag", "question": "q", "expected_contains": "policy"},
        ]
    )
    preds = pd.DataFrame(
        [
            {"id": 1, "answer": "count = 5"},
            {"id": 2, "answer": "no match"},
        ]
    )
    report, summary = run_evaluation(tests, preds)
    assert len(report) == 2
    assert summary.passed == 1
    assert summary.pass_rate == 0.5
