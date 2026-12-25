"""
load_data.py - Week 10: fill the database. Safe to run again.

Run it:  python load_data.py
"""

from pathlib import Path

from app_model.db import connect_database
from app_model.records import count_records, load_csv
from app_model.schema import create_user_table
from app_model.users import migrate_users_file

#gets the location of the DATA folder inside THE project
DATA_FOLDER = Path(__file__).parent / "DATA"


#checks if this file is being run directly
if __name__ == "__main__":

    #1: connects to our SQLite database
    conn = connect_database()

    #2:creates the users table if it doesn't exist
    create_user_table(conn)

    #3:gets the location of DA cleaned CSV file
    csv_file = DATA_FOLDER / "raw.csv"

    #4: checks if the CSV file exists before trying to load it
    if csv_file.exists():

        #loads the CSV data into the records table
        load_csv(conn, csv_file)

        #counts the records are now stored in the database
        print(f"Loaded {count_records(conn)} rows into the records table.")

    else:
        print("DATA/raw.csv not found - run fetch_data.py first.")

    #5: moves any existing users from users.txt into the users table
    moved = migrate_users_file(conn, DATA_FOLDER / "users.txt")

    #shows how many users were moved into the database
    print(f"Moved {moved} user(s) from users.txt into the users table.")

    #6: closes the database connection when everything is finished
    conn.close()
