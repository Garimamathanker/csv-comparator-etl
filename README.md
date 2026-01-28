# Project Title: ETL Data Integrity & CSV Comparator

**Goal:** A Python-based utility designed to compare two CSV datasets (Source vs. Target) to verify data migration accuracy and ensure ETL process integrity.

## 1. Setup Instructions
To run this project locally, ensure you have Python installed and follow these steps:

**Install Dependencies:**

'''Bash
pip install pandas
Navigate to Repository Directory:

'''Bash
cd csv-comparator-etl
Run the Script:

'''Bash
python main.py

## 2. The Logic (How I thought)

**Approach:** I chose the Pandas library for this implementation. Coming from a Machine Learning background, I understand that standard Python loops are inefficient for handling millions of rows. Pandas utilizes "vectorized operations," making the comparison significantly faster and memory-efficient.

**Hardest Bug:** The most challenging issue was a "File Not Found (Errno 2)" error during initial testing. This occurred because the terminal was pointing to a parent directory, preventing the script from locating main.py. I resolved this by correctly navigating via the cd command and using robust relative paths to ensure data/source.csv loads successfully.

## 3. Output Screenshots
The image below displays the terminal output, showing the row-by-row mismatch detection:

Note: I have captured my terminal output and uploaded it to the repository as screenshot.png to ensure it renders correctly in this documentation.

## 4. Future Improvements
If I had additional time, I would implement the following features:

**Data Drift Analysis:** A dedicated module for ML pipelines to check if the statistical distribution of data has shifted significantly.

**Support for Large Datasets:** Implementation of chunk-processing to handle multi-gigabyte files without memory crashes.

**Automated PDF Reporting:** A feature to generate a visual summary report of mismatches for stakeholder review.