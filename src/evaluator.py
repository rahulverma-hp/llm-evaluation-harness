from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

import pandas as pd


@dataclass
class EvalSummary:
    total: int
    passed: int
    pass_rate: float
    by_category: dict[str, dict[str, float]]

    def to_dict(self) -> dict:
        return {
            "total": self.total,
            "passed": self.passed,
            "pass_rate": self.pass_rate,
            "by_category": self.by_category,
        }


def evaluate_row(answer: str, expected_contains: str) -> tuple[bool, str]:
    answer_norm = (answer or "").strip().lower()
    needle = (expected_contains or "").strip().lower()
    if not needle:
        return False, "empty expected_contains"
    ok = needle in answer_norm
    return ok, "match" if ok else f"missing: {expected_contains}"


def run_evaluation(tests: pd.DataFrame, predictions: pd.DataFrame) -> tuple[pd.DataFrame, EvalSummary]:
    merged = tests.merge(predictions, on="id", how="inner", suffixes=("_test", "_pred"))
    if merged.empty:
        raise ValueError("No overlapping ids between tests and predictions")

    rows: list[dict] = []
    for row in merged.itertuples(index=False):
        passed, note = evaluate_row(getattr(row, "answer", ""), getattr(row, "expected_contains", ""))
        rows.append(
            {
                "id": row.id,
                "category": getattr(row, "category", "general"),
                "question": getattr(row, "question", ""),
                "expected_contains": getattr(row, "expected_contains", ""),
                "answer": getattr(row, "answer", ""),
                "passed": passed,
                "note": note,
            }
        )

    report = pd.DataFrame(rows)
    passed = int(report["passed"].sum())
    total = int(len(report))
    by_category: dict[str, dict[str, float]] = {}
    for cat, grp in report.groupby("category"):
        c_total = len(grp)
        c_passed = int(grp["passed"].sum())
        by_category[str(cat)] = {
            "total": c_total,
            "passed": c_passed,
            "pass_rate": round(c_passed / c_total, 4) if c_total else 0.0,
        }

    summary = EvalSummary(
        total=total,
        passed=passed,
        pass_rate=round(passed / total, 4) if total else 0.0,
        by_category=by_category,
    )
    return report, summary


def save_summary(summary: EvalSummary, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(summary.to_dict(), indent=2), encoding="utf-8")
