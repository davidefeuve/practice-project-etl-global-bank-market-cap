"""Acquiring and Processing Information on the World's Largest Banks

In this project, we will work with real-world data and perform the operations
of Extraction, Transformation, and Loading (ETL) as required.

- Task 1: Logging function
- Task 2: Extraction of data
- Task 3: Transformation of data
- Task 4: Loading to CSV
- Task 5: Loading to Database
- Task 6: Function to Run queries on Database
- Task 7: Verify log entries
"""

# Importing the required libraries
import requests
import sqlite3
import numpy as np
import pandas as pd
from bs4 import BeautifulSoup
from datetime import datetime as dt

# Code for ETL operations on World's Largest Banks data

def log_progress(message):
    ''' This function logs the mentioned message of a given stage of the
    code execution to a log file. Function returns nothing'''

    timestamp_format = '%d/%m/%Y %H:%M:%S' # Day/Month/Year Hour-Minute-Second 
    now = dt.now() # get current timestamp 
    timestamp = now.strftime(timestamp_format) 
    with open("./code_log.txt","a") as f: 
        f.write(timestamp + ' : ' + message + '\n')


def extract(url, table_attribs):
    ''' This function aims to extract the required
    information from the website and save it to a data frame. The
    function returns the data frame for further processing. '''

    page = requests.get(url).text
    soup = BeautifulSoup(page, "html.parser")
    df = pd.DataFrame(columns=table_attribs)
    tables = soup.find_all("tbody")
    rows = tables[0].find_all("tr")
    for row in rows:
        col = row.find_all("td")
        if len(col) != 0:
            data_dict = {"Name": col[1].find_all("a")[1]["title"],
                         "MC_USD_Billion": float(col[2].contents[0][:-1])}
            df1 = pd.DataFrame(data_dict, index=[0])
            df = pd.concat([df, df1], ignore_index=True)

    return df


def transform(df, csv_path):
    '''
    This function accesses the CSV file for exchange rate
    information and adds three columns to the data frame, each
    containing the transformed version of the Market Cap column
    in the respective currencies.
    '''

    # Read the exchange rate CSV file
    exchange_rate = pd.read_csv(csv_path)

    # Convert the exchange rate DataFrame to a dictionary
    exchange_rate = exchange_rate.set_index("Currency").to_dict()["Rate"]

    # Ensure exchange_rate['GBP'] is always a float
    gbp_rate = float(exchange_rate["GBP"])
    df["MC_GBP_Billion"] = [np.round(x * gbp_rate, 2) for x in df["MC_USD_Billion"]]

    # Ensure exchange_rate['EUR'] is always a float
    eur_rate = float(exchange_rate["EUR"])
    df["MC_EUR_Billion"] = [np.round(x * eur_rate, 2) for x in df["MC_USD_Billion"]]

    # Ensure exchange_rate['INR'] is always a float
    inr_rate = float(exchange_rate["INR"])
    df["MC_INR_Billion"] = [np.round(x * inr_rate, 2) for x in df["MC_USD_Billion"]]

    return df


def load_to_csv(df, csv_path):
    ''' This function saves the final data frame as a CSV file in
	the provided path. Function returns nothing.'''

    df.to_csv(csv_path, index=False)


def load_to_json(df, json_path):
    ''' This function saves the final data frame as a JSON file in
	the provided path. Function returns nothing.'''

    df.to_json(json_path, orient='records', indent=4)


def load_to_db(df, sql_connection, table_name):
    ''' This function saves the final data frame to a database
	table with the provided name. Function returns nothing.'''

    df.to_sql(table_name, sql_connection, if_exists='replace', index=False)


def run_query(query_statement, sql_connection):
    ''' This function runs the query on the database table and
    prints the output on the terminal. Function returns nothing. '''

    print(query_statement)
    query_output = pd.read_sql(query_statement, sql_connection)
    print(query_output)

''' Here, you define the required entities and call the relevant
functions in the correct order to complete the project. Note that this
portion is not inside any function.'''

# Project variables
url = "https://web.archive.org/web/20230908091635/https://en.wikipedia.org/wiki/List_of_largest_banks"
exchange_rate_csv = "./exchange_rate.csv"
table_attribs = ["Name", "MC_USD_Billion"]
output_csv_path = "./Largest_banks_data.csv"
json_path = "./Largest_banks_data.json"
db_name = "Banks.db"
table_name = "Largest_banks"
log_file = "./code_log.txt"

# Clear previous log file
with open("./code_log.txt", "w"):
    pass

log_progress('Preliminaries complete. Initiating ETL process')

df = extract(url, table_attribs)
print(df)

log_progress('Data extraction complete. Initiating Transformation process')

df = transform(df, exchange_rate_csv)
print(df)

log_progress('Data transformation complete. Initiating loading process')

load_to_csv(df, output_csv_path)

log_progress('Data saved to CSV file')

load_to_json(df, json_path)

log_progress('Data saved to JSON file')

sql_connection = sqlite3.connect(db_name)

log_progress('SQL Connection initiated.')

load_to_db(df, sql_connection, table_name)

log_progress('Data loaded to Database as table. Running the query')

# Call run_query()
# 1. Print the contents of the entire table
query_statement = f"SELECT * from {table_name}"
run_query(query_statement, sql_connection)

# 2. Print the average market capitalization of all the banks in Billion GBP
query_statement = f"SELECT AVG(MC_GBP_Billion) FROM {table_name}"
run_query(query_statement, sql_connection)

# 3. Print only the names of the top 5 banks
query_statement = f"SELECT Name from {table_name} LIMIT 5"
run_query(query_statement, sql_connection)

log_progress("Process Complete")

# Close SQLite3 connection
sql_connection.close()

log_progress("Server Connection closed")

# Display the execution log
with open("code_log.txt", "r") as f:
    print(f.read())