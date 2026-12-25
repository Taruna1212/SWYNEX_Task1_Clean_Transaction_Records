# Task 1: Clean Transaction Records

## 1. Project Overview

This project is part of my Data Analyst Internship at SWYNEX.

The objective of this task is to clean retail transaction records, identify data-quality issues, separate invalid records, and prepare a clean dataset for further analysis.

The project uses a simulated retail transaction dataset for learning and practice.

## 2. Tools and Technologies Used

- Python
- Pandas
- Visual Studio Code
- Microsoft Excel
- GitHub

## 3. Project Folder Structure

```text
SWYNEX_Task1_Clean_Transaction_Records/
│
├── Input/
│   ├── data-dictonary-analysis/
|       |-- data-dictonary-working.xlsx
|       |-- data-dictonary.xlsx
│   ├── Retail_Sales_Analysis/
|       |-- retail-sales-raw-working.csv
|       |-- retail-sales-raw.csv
│   └── missing-file.csv
│
├── Output/
│   ├── quality_log.csv
│   ├── quarantine-records.csv
│   ├── retail-sales-clean.csv
│   └── validation-results.csv
│
├── Code/
│   ├── clean_transactions.py
│   ├── inspect_data.py
|   |---README.md
│   └── validate_data.py
│
├── Evidence/
│   ├── 01_Initial_Data_Inspection.png
│   ├── 02_Duplicate_Removal.png
│   ├── 03_Data_Validation.png
│   ├── 04_Cleaned_Data.png
│   ├── 05_Quarantine_Records.png
│   ├── 06_Quality_Log.png
│   └── 07_Validation_Results.png
│
└── README.md
```

## 4. Data Cleaning Steps

The following operations were performed:

1. Loaded the original retail transaction dataset using Pandas.
2. Inspected the dataset, columns, data types and missing values.
3. Identified and removed exact duplicate records.
4. Checked and converted transaction dates.
5. Standardised category names by trimming extra spaces and correcting letter case.
6. Identified invalid dates and missing unit prices.
7. Separated problematic records into a quarantine file.
8. Saved accepted records into a clean CSV file.
9. Recorded the cleaning results in a quality log.

## 5. Project Outputs

The project generates the following output files:

- `retail-sales-clean.csv` – Accepted and cleaned transaction records.
- `quarantine-records.csv` – Records separated because of data-quality issues.
- `quality_log.csv` – Summary of data-cleaning results.
- `validation-results.csv` – Results of the validation test cases.

## 6. How to Run the Project

### Requirements

Install Python and Pandas.

Install Pandas using:

```bash
pip install pandas
```

### Run the inspection script

Open the Code folder in the VS Code terminal and run:

```bash
python inspect_data.py
```

### Run the cleaning script

```bash
python clean_transactions.py
```

### Run the validation script

```bash
python validate_data.py
```

## 7. Validation

The project includes validation checks for:

- Normal input.
- Missing or empty input.
- A documented constraint-violation case.

Actual observed results are recorded in `validation-results.csv`.

## 8. Assumptions and Limitations

- The supplied dataset is treated as simulated practice data.
- The original input file is preserved.
- Exact duplicate records are removed while keeping the first occurrence.
- Records with invalid dates or missing unit prices are separated for review.
- The project is intended for learning and practice, not production use.

## 9. Conclusion

This task helped me practise data inspection, data cleaning, handling missing values, duplicate removal, validation and organising project outputs using Python and Pandas.

The cleaned dataset is prepared for further retail sales analysis.