# LLM Evaluation Harness

Repeatable benchmark suite for **LLM / RAG / agent** outputs: test sets, pass-rate metrics, CSV reports, and prompt A/B comparison.

Built to support **LLM performance evaluation** workflows (RBC AiXel-style: guardrails, regression checks, stakeholder-ready metrics).

## Features

- CSV test set format (`question`, `expected_contains`, `category`)
- Evaluator with pass/fail + notes per row
- Summary metrics: pass rate, category breakdown
- Prompt A/B comparison (two result files)
- `pytest` unit tests for evaluator logic

## Quickstart

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python src/run_eval.py --predictions data/sample_predictions.csv --output reports/eval_report.csv
pytest
```

## Outputs

- `reports/eval_report.csv` — per-question results
- `reports/summary.json` — pass rate + category stats

## Use with your projects

Point `--predictions` at outputs exported from:

- [Data-Analytic-Agent](https://github.com/rahulverma-hp/Data-Analytic-Agent)
- [Document-RAG](https://github.com/rahulverma-hp/Document-RAG)
