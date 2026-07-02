# ETL Pipeline – World's Largest Banks by Market Capitalization

## Overview

This project was completed as the final project for the **Python Project for Data Engineering** course, part of the **IBM Data Engineering Professional Certificate**.

The objective was to build an automated ETL (Extract, Transform, Load) pipeline that retrieves information about the world's largest banks by market capitalization, transforms the data into multiple currencies using exchange rate information, and stores the processed data in multiple formats for analysis.

---

## Project Objectives

- Extract the top 10 largest banks by market capitalization from a web page.
- Transform the market capitalization values from USD into:
  - GBP
  - EUR
  - INR
- Save the processed data to:
  - CSV
  - JSON
  - SQLite database
- Execute SQL queries against the database.
- Log each stage of the ETL process with timestamps.

---

## Technologies Used

- Python
- Pandas
- NumPy
- BeautifulSoup4
- Requests
- SQLite3
- Jupyter Notebook

---

## ETL Workflow

### Extract

- Retrieve the HTML page using the Requests library.
- Parse the HTML using BeautifulSoup.
- Extract the top 10 banks and their market capitalization values.

### Transform

- Read exchange rates from a CSV file.
- Convert market capitalization from USD into:
  - GBP
  - EUR
  - INR
- Round converted values to two decimal places.

### Load

- Export the transformed dataset to a CSV file.
- Export the transformed dataset to a JSON file.
- Load the transformed dataset into a SQLite database.

### Query

Run SQL queries to retrieve:

- Complete bank table
- Average market capitalization in GBP
- Top five largest banks

### Logging

Generate a timestamped log file documenting each stage of the ETL pipeline execution.

---

## Project Structure

```
practice-project-etl-global-bank-market-cap/
│
├── .gitignore
├── exchange_rate.csv
├── Largest_banks_data.csv
├── Largest_banks_data.json
├── Banks.db
├── banks_project.ipynb
├── banks_project.py
├── code_log.txt
├── README.md
└── requirements.txt
```

---

## Skills Demonstrated

- ETL pipeline development
- Web scraping with BeautifulSoup
- Data transformation using Pandas
- Working with CSV and JSON data
- SQLite database integration
- SQL querying
- Logging and process monitoring
- Modular Python programming

---

## Author

David Fernandez