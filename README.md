# Student Placement Prediction System (`placement_predict`)

An end-to-end Machine Learning system for predicting student placement outcomes and salary packages based on academic, technical, and interpersonal performance metrics.

## Project Structure

```text
placement_predict/
├── config/             # Project configuration files
├── notebooks/          # Exploratory data analysis & prototyping
├── src/
│   ├── api/            # API endpoints & deployment logic
│   ├── data/           # Data ingestion, validation & preprocessing pipelines
│   │   ├── raw_placement_data.csv
│   │   └── ingest.py
│   └── models/         # Model training, evaluation & inference logic
├── tests/              # Automated unit and integration test suite
├── .gitignore
├── requirements.txt
└── README.md
```

## Lab 2 — Production Data Ingestion & Validation

The ingestion engine safely loads raw CSV data, normalizes column headers, and enforces strict schema validation rules.

### Running Ingestion

```bash
python src/data/ingest.py
```

### Running Tests

```bash
python -m pytest tests/
```
