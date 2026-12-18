# 📊 DataLens

**CSV Data Analysis and Quality Checker**

DataLens is a Python-based application that analyses CSV datasets and identifies data quality issues. It provides an interactive dashboard to view dataset information, missing values, duplicate records and column-wise analysis.

## Features

- Upload CSV datasets.
- View total rows and columns.
- Detect missing values.
- Identify duplicate rows.
- Analyse individual columns and their data types.
- Generate data quality assessments.
- Visualise missing values using bar charts.
- Store dataset information and analysis results using SQLite.
- Download column-wise analysis as a CSV report.

## Screenshots

### 1. Introduction
![Introduction](screenshots/01-introduction.png)

### 2. Dataset Overview
![Dataset Overview](screenshots/02-dataset-overview.png)

### 3. Dataset Preview
![Dataset Preview](screenshots/03-dataset-preview.png)

### 4. Data Quality Analysis
![Quality Analysis](screenshots/04-quality-analysis.png)

### 5. Missing Values Visualization
![Missing Values](screenshots/05-missing-values-chart.png)

### 6. Download Analysis
![Download Analysis](screenshots/06-download-analysis.png)

## Technologies Used

- Python
- Pandas
- SQLite
- Streamlit

## Project Structure

```text
DataLens/
├── app.py
├── main.py
├── database.py
├── data_loader.py
├── data_analyzer.py
├── requirements.txt
├── .gitignore
├── README.md
├── screenshots/
│   ├── 01-introduction.png
│   ├── 02-dataset-overview.png
│   ├── 03-dataset-preview.png
│   ├── 04-quality-analysis.png
│   ├── 05-missing-values-chart.png
│   └── 06-download-analysis.png
└── data/
    └── students.csv
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/vrutikachudasama-ai/datalens-csv-analyzer.git
```

2. Open the project folder:

```bash
cd datalens-csv-analyzer
```

3. Install the required libraries:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
streamlit run app.py
```

## How It Works

1. The user uploads a CSV dataset.
2. Pandas loads and analyses the dataset.
3. DataLens checks for missing values and duplicate rows.
4. Analysis results are stored in an SQLite database.
5. Streamlit displays the results through an interactive dashboard.
6. The user can download the column-wise analysis report.

## Project Status

Core application implemented and tested with different CSV datasets.

## Author

Developed as a Python, Database Management and Data Analysis project.