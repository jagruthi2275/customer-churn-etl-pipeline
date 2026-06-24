# Customer Churn ETL Pipeline

## Overview
End-to-end ETL and Machine Learning pipeline for predicting customer churn using the Telco Customer Churn dataset.

## Features
- Data Ingestion
- Data Validation
- Data Preprocessing
- SQLite Data Loading
- Random Forest Model Training
- Automated Pipeline Execution

## Tech Stack
- Python
- Pandas
- Scikit-Learn
- SQLite
- Joblib

## Results
- Dataset Size: 7,043 telecom customer records
- Features: 20
- Target Variable: Churn
- Model: Random Forest Classifier
- Accuracy: 79.56%

## Project Structure

customer-churn-pipeline/
│
├── data/
├── database/
├── models/
├── src/
│   ├── ingestion.py
│   ├── preprocessing.py
│   ├── validate.py
│   ├── load.py
│   └── train.py
│
├── main.py
├── requirements.txt
└── README.md

## Pipeline Workflow

Raw Data
   ↓
Ingestion
   ↓
Validation
   ↓
Preprocessing
   ↓
SQLite Loading
   ↓
Model Training
   ↓
Model Saving

## Run Pipeline

```bash
py main.py