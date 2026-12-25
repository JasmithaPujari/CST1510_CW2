"""
pages/1_Data.py - Week 11: look at the data, search it and sort it.
"""

import streamlit as st

from app_model.db import connect_database
from app_model.records import count_records, get_all_records, get_columns, search_records
from app_model.session import require_login

st.set_page_config(page_title="Food Waste Data", layout="wide")
require_login()

st.title("Household Food Waste Data")
st.write("Explore food waste per person across different countries and years.")

conn = connect_database()

try:
    df = get_all_records(conn)
except Exception:
    st.info("The database has no data yet. Run `python load_data.py` in the terminal first.")
    st.stop()

left, right = st.columns([1, 2])
search_column = left.selectbox("Search in column", get_columns(conn))
search_text = right.text_input("Search for a country or value")

if search_text:
    df = search_records(conn, search_column, search_text)

#filter the numerical data
numbers = [c for c in df.select_dtypes("number").columns if c != "row_id"]

if numbers and not df.empty:
    column = st.selectbox("Choose a number column to filter", numbers)
    low, high = float(df[column].min()), float(df[column].max())

    if low < high:
        chosen = st.slider("Select a range", low, high, (low, high))
        df = df[df[column].between(*chosen)]

#sort the data
sort_column = st.selectbox("Sort by", df.columns)
largest_first = st.checkbox("Largest first", value=True)
df = df.sort_values(sort_column, ascending=not largest_first)

st.caption(f"Showing {len(df)} of {count_records(conn)} records")
st.dataframe(df, hide_index=True)

conn.close()
