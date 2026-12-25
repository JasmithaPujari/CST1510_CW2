"""
fetch_data.py - 
household food waste data from Our World in Data and save it as DATA/raw.csv

Run it: python fetch_data.py
"""

from io import StringIO
from pathlib import Path

import pandas as pd
import requests

URL = (
    "https://ourworldindata.org/grapher/"
    "food-waste-per-capita.csv")######
#extra parameters 
PARAMS = {
    "v": 1,  #Selects the version of the dataset
    "csvType": "full",  #Requests the full CSV dataset
    "useColumnShortNames": "true"  #Uses shorter names for the CSV columns
}

#creates the path where our downloaded CSV file will be saved
RAW_FILE = Path(__file__).parent / "DATA" / "raw.csv"


# ---- Functions -----------------------------------------------------------

def get_data(url, params):
    #this function sends a GET request to download the data from the URL
    try:

        #timeout=20 prevents the program from waiting too long for a response
        response = requests.get(url, params=params, timeout=20)####
        #checks whether the request was successful
        response.raise_for_status()
        return response.text

    except requests.RequestException as error:
        #Catches request-related errors, such as connection problems or timeouts
        print("Could not get the data:", error)######
        return None


def make_table(data):
    #StringIO makes that text behave like a file so Pandas can read it
    return pd.read_csv(StringIO(data))########


def tidy_data(df):
    #function cleans the DataFrame and keeps only the columns
    #find all column names containing the word "household"

    #check whether a household food waste column was found  
    household_column = "_12_3_1__ag_food_wst_pc__households"

    #rename the original column names to shorter names that are easier to use
    df = df.rename(columns={  ######
        "entity": "country",
        "code": "country_code",
        "year": "year",
        household_column: "household_kg_per_person"
    })

    #these are the four columns we want to keep it
    keep = [
        "country",
        "country_code",
        "year",
        "household_kg_per_person"
    ]

    df = df[keep].copy()

    #converts the year column into numeric values
    df["year"] = pd.to_numeric(df["year"], errors="coerce")#####

    df["household_kg_per_person"] = pd.to_numeric(
        df["household_kg_per_person"],
        errors="coerce"
    )

    #remove rows that have missing values in any of these three important columns
    df = df.dropna(
        subset=["country", "year", "household_kg_per_person"]
    )

    return df


def save_data(df, path):
    #this function saves the cleaned DataFrame as a CSV file

    path.parent.mkdir(parents=True, exist_ok=True)

    #index=False prevents Pandas from adding an extra numbered column
    df.to_csv(path, index=False)####

    # Print rows dat were saved and where the file was saved
    print(f"Saved {len(df)} rows to {path}")


# ---- Main program-----------------------------------------------

# It prevents the following code from running automatically if this file is imported into another Python file
if __name__ == "__main__":

    #1: download the data from Our World in Data
    data = get_data(URL, PARAMS)

    #2: continue only if the download was successful
    #if get_data() returned None, the cleaning  steps are skipped
    if data is not None:
        #3:convert the downloaded CSV text into a Pandas DataFrame
        table = make_table(data)

        #4:cleans the DataFrame by renaming, selecting and removing missing data
        table = tidy_data(table)

        #5:displays the first five rows to check the downloaded data
        print("Downloaded household food waste data:")
        print(table.head())

        # 6:saves the cleaned data into DATA/raw.csv
        save_data(table, RAW_FILE)
