"""
pages/3_Manage.py - Week 11: add, edit and delete rows.
"""

import pandas as pd
import streamlit as st

from app_model.db import connect_database
from app_model.records import add_record, delete_record, get_all_records, get_columns, update_record
from app_model.session import require_login

st.set_page_config(page_title="Manage Food Waste Data", layout="wide")
require_login()

st.title("Manage Food Waste Data")
st.write("Add new country records, edit existing information or delete records.")

conn = connect_database()

try:
    df = get_all_records(conn)
except Exception:
    st.info("Run `python load_data.py` in the terminal first.")
    st.stop()

if df.empty:
    st.info("The database is empty. Run `python load_data.py` in the terminal first.")
    st.stop()

columns = get_columns(conn)
is_number = {c: pd.api.types.is_numeric_dtype(df[c]) for c in columns}

add_tab, edit_tab, delete_tab = st.tabs(["Add a record", "Edit a record", "Delete a record"])

with add_tab:
    st.write("Enter the details of a new household food waste record.")

    with st.form("add_form"):
        values = {}

        for column in columns:
            if is_number[column]:
                values[column] = st.number_input(column, value=0.0)
            else:
                values[column] = st.text_input(column)

        if st.form_submit_button("Add record"):
            if (not values["country"].strip() or values["year"] < 2000
                    or values["household_kg_per_person"] <= 0):
                st.error("Enter a country, a year from 2000 and a weight above 0.")
            else:
                add_record(conn, values)
                st.success("New record added successfully.")

with edit_tab:
    st.write("Change information in an existing record.")

    row_id = st.number_input(
        "Record ID (shown on the Data page)",
        min_value=1,
        step=1,
        key="edit_id"
    )

    column = st.selectbox("Choose a column to change", columns, key="edit_col")

    if is_number[column]:
        new_value = st.number_input("Enter the new value", value=0.0, key="edit_number")
    else:
        new_value = st.text_input("Enter the new value", key="edit_text")

    if st.button("Save changes"):
        if update_record(conn, int(row_id), column, new_value):
            st.success("Record updated successfully.")
        else:
            st.error("No record was found with that ID.")

with delete_tab:
    st.write("Delete a record from the household food waste database.")

    delete_id = st.number_input(
        "Record ID to delete",
        min_value=1,
        step=1,
        key="delete_id"
    )

    sure = st.checkbox("I confirm that I want to delete this record.")

    if st.button("Delete record", disabled=not sure):
        if delete_record(conn, int(delete_id)):
            st.success("Record deleted successfully.")
        else:
            st.error("No record was found with that ID.")

conn.close()
