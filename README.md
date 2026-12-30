
# Resume Matcher AI

An AI-powered resume matching project using synthetic candidate and job data.

## Features
- Generates 300 synthetic candidates.
- Generates 60 job postings.
- Generates 1,200 application outcomes.
- Uses a fixed random seed for reproducibility.
- Includes automated tests.

## Setup

1. Clone the repository.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Generate synthetic data:

```bash
$env:PYTHONPATH="src"
python -m matcher.data_gen
```

## Run tests

```bash
$env:PYTHONPATH="src"
python -m pytest -v
```
