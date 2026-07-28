# LLM-as-Judge Evaluation Pipeline

A lightweight evaluation pipeline that uses an LLM as a judge to compare two generated answers and produce structured evaluation results.

## Features

- JSON-based test suite
- Automated judge prompt construction
- Qwen 2.5:3B via Ollama
- Structured JSON verdicts
- Malformed JSON fallback handling
- A/B position swapping to reduce position bias
- Per-case result aggregation
- CSV and JSON reports
- Evaluation summary

## Tech Stack

- Python 3.11
- Ollama
- Qwen 2.5:3B
- Pandas

## Project Structure

```text
llm-judge-pipeline/
├── test_cases.json
├── prompts.py
├── judge.py
├── parser.py
├── evaluate.py
├── report.py
├── requirements.txt
├── outputs/
│   ├── report.csv
│   └── report.json
└── README.md
```

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
ollama pull qwen2.5:3b
```

## Run Evaluation

```bash
python evaluate.py
```

## Pipeline

Test Suite → A/B Position Swap → Judge Prompt → Qwen Judge → JSON Parsing → Fallback Handling → Per-Case Aggregation → CSV/JSON Report → Summary

## Bias Mitigation

Answer positions are swapped for alternate test cases. The resulting winner is mapped back to the original answer label before reporting.

## Output

The pipeline generates:

- `outputs/report.csv`
- `outputs/report.json`
- Console evaluation summary