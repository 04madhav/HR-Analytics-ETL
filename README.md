# HR Analytics ETL Pipeline

## Overview

This project implements an end-to-end ETL (Extract, Transform, Load) pipeline for HR Analytics using multiple datasets including employee records, engagement surveys, training data, and attendance logs.

The pipeline extracts data from CSV files, performs data cleaning and transformation, loads the processed data into SQLite, and visualizes insights using a Streamlit dashboard.

## Features

* Multi-source ETL pipeline
* Data validation and cleaning
* Employee analytics warehouse
* SQLite database integration
* Interactive Streamlit dashboard
* Automated Excel report generation

## Tech Stack

* Python
* Pandas
* SQLAlchemy
* SQLite
* Streamlit
* Git & GitHub

## Dataset

* Employee Data
* Employee Engagement Survey Data
* Training & Development Data
* Attendance Data

## Dashboard Insights

* Employee Distribution by Department
* Employee Ratings
* Engagement Scores
* Training Cost Analysis
* Workforce Analytics KPIs

## Project Structure

Attendance_ETL/
├── data/
├── database/
├── dashboard/
├── etl/
├── reports/
├── README.md
└── requirements.txt

## How to Run

1. Create virtual environment
2. Install dependencies
3. Run ETL pipeline
4. Launch Streamlit dashboard

```bash
python etl/pipeline.py
streamlit run dashboard/app.py
```
