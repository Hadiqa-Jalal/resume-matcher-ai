# Resume Matcher AI

A résumé-to-job matching project using synthetic candidate, job, and application data.

## Project Structure

```text
resume-matcher-ai/
├── data/
│   └── synthetic/
│       ├── candidates.jsonl
│       ├── jobs.jsonl
│       └── applications.jsonl
├── src/
│   └── matcher/
│       ├── __init__.py
│       └── data_gen.py
├── tests/
│   └── test_data_gen.py
├── requirements.txt
├── .env.example
└── README.md
```

## Requirements

- Python 3.11 or a compatible Python version
- pip

## Setup

Clone the repository and navigate into the project directory.

Install the dependencies:

```powershell
python -m pip install -r requirements.txt
```

Configure the source path in PowerShell:

```powershell
$env:PYTHONPATH = "src"
```

## Generate Synthetic Data

Run:

```powershell
python -m matcher.data_gen
```

The generator creates three JSON Lines files in `data/synthetic/`:

- `candidates.jsonl` — 300 synthetic candidates
- `jobs.jsonl` — 60 synthetic jobs
- `applications.jsonl` — 1,200 application outcomes

The generator uses a fixed random seed for reproducibility.

## Run Tests

```powershell
$env:PYTHONPATH = "src"
python -m pytest tests/test_data_gen.py -v
```

## Data Privacy

The generator creates synthetic records and is designed for development and testing. No real candidate personal data is intentionally included.