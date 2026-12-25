"""
pages/2_Dashboard.py - Week 11: numbers and charts about the data.
"""

import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

VALUE = "household_kg_per_person"
# ==================== CLASS ====================
class FoodWasteData:
    def __init__(self, df):
        self.df = df 

    def average(self):
        return self.df[VALUE].mean()

    def top_countries(self, n=10):
        by_country = self.df.groupby("country")[VALUE].mean()
        return by_country.sort_values(ascending=False).head(n)

    def for_year(self, year):
        rows = self.df[self.df["year"] == year]
        return FoodWasteData(rows)


st.set_page_config(page_title="WasteWise Dashboard", layout="wide")
require_login()

st.title("Household Food Waste Dashboard")
st.write("Explore and compare household food waste per person across countries.")

conn = connect_database()
try:
    df = get_all_records(conn)
except Exception:
    st.info("Run `python load_data.py` in the terminal first.")
    st.stop()
conn.close()

if df.empty:
    st.info("The database is empty. Run `python load_data.py` in the terminal first.")
    st.stop()

#choose what to look at
category = "country"
value = "household_kg_per_person"

#filter by year
years = sorted(df["year"].dropna().unique())
selected_years = st.sidebar.multiselect(
    "Select year",
    years,
    default=years
)

df = df[df["year"].isin(selected_years)]

#filter by country
countries = sorted(df["country"].dropna().unique())
selected_countries = st.sidebar.multiselect(
    "Select countries",
    countries,
    default=countries
)

df = df[df["country"].isin(selected_countries)]
df = df.dropna(subset=[value])

if df.empty:
    st.warning("No data matches your selected filters.")
    st.stop()

#headline numbers
c1, c2, c3 = st.columns(3)

c1.metric("Countries", df["country"].nunique())
c2.metric("Average food waste", f"{df[value].mean():.2f} kg")
c3.metric("Highest food waste", f"{df[value].max():.2f} kg")

#compare countries
st.subheader("Household Food Waste by Country")
country_data = df.groupby("country")[value].mean().sort_values(ascending=False)
st.bar_chart(country_data)

#compare years
st.subheader("Household Food Waste by Year")
year_data = df.groupby("year")[value].mean().sort_index()
st.line_chart(year_data)

#show the selected data
st.subheader("Food Waste Data")
st.dataframe(
    df[["country", "country_code", "year", value]],
    hide_index=True
)