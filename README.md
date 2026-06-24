# Customer Churn ETL Pipeline

## Overview

An end-to-end ETL and Machine Learning pipeline for predicting customer churn using the Telco Customer Churn dataset. The project automates data ingestion, preprocessing, validation, database loading, and model training using Python and SQLite.

---

## Features

- Data Ingestion from CSV
- Data Validation and Quality Checks
- Data Cleaning and Preprocessing
- Feature Encoding using LabelEncoder
- SQLite Database Integration
- Random Forest Classification Model
- Automated Pipeline Execution using `main.py`

---

## Tech Stack

- Python
- Pandas
- NumPy
- Scikit-Learn
- SQLite
- Joblib
- Git & GitHub

---

## Dataset

- Dataset: Telco Customer Churn
- Records: 7,043
- Features: 20
- Target Variable: Churn

---

## Results

- Model: Random Forest Classifier
- Accuracy: 79.56%
- Database: SQLite
- Pipeline Type: ETL + Machine Learning

---

## Project Structure

```text
customer-churn-pipeline/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── database/
│
├── models/
│
├── src/
│   ├── ingestion.py
│   ├── preprocessing.py
│   ├── validate.py
│   ├── load.py
│   └── train.py
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Pipeline Workflow

```text
Raw Data
   ↓
Data Ingestion
   ↓
Data Validation
   ↓
Data Preprocessing
   ↓
SQLite Database Loading
   ↓
Model Training
   ↓
Model Saving
```

---

## Model Training

- Train-Test Split: 80-20
- Algorithm: Random Forest Classifier
- Evaluation Metric: Accuracy Score
- Model Persistence using Joblib

---

## How to Run

### Clone Repository

```bash
git clone https://github.com/jagruthi2275/customer-churn-etl-pipeline.git
cd customer-churn-etl-pipeline
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Complete Pipeline

```bash
py main.py
```

---

## Output Files

```text
data/processed/final_data.csv
database/churn.db
models/churn_model.pkl
```

---

## Author

P. Jagruthi Reddy

B.Tech CSE (AI & ML)  
GITAM University, Visakhapatnam