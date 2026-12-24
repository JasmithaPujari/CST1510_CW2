import pandas as pd
import streamlit as st


df = pd.DataFrame({
    "item": ["Plastic bottle", "Newspaper", "Glass bottle", "Banana peel", "Tin can", "Pizza box"],
    "type": ["Plastic", "Paper", "Glass", "Food", "Metal", "Paper"],
    "weight_kg": [0.5, 1.2, 0.8, 0.4, 0.3, 0.6],
    "contaminated": [0, 0, 0, 1, 0, 1],
})

st.dataframe(df)
st.table(df.head(2))
flagged = int((df["contaminated"] > 0).sum())
st.metric("Contaminated items", flagged)
if flagged == 0:
    st.success("No contaminated items")
else:
    st.warning(f"{flagged} items are contaminated")


chosen = st.selectbox("Type", ["all"] + sorted(df["type"].unique()))
st.dataframe(df if chosen == "all" else df[df["type"] == chosen])
threshold = st.slider("Weight above (kg)", 0.0, 2.0, 0.5)
st.dataframe(df[df["weight_kg"] > threshold])


show_only_flagged = st.checkbox("Show only flagged")
st.dataframe(df[df["contaminated"] > 0] if show_only_flagged else df)
search = st.text_input("Search item name")
st.dataframe(df[df["item"].str.contains(search, case=False)])

sales_df = pd.DataFrame({
    "day": pd.date_range("2026-01-01", periods=10),
    "city": ["Leeds", "York"] * 5,
    "sales": [12, 9, 15, 11, 18, 14, 20, 13, 22, 17],
})
cities = sorted(sales_df["city"].unique())
chosen_cities = st.multiselect("Cities", cities, default=cities)
minimum = st.number_input("Minimum sales", min_value=0, value=0, step=1)
sales = sales_df[sales_df["city"].isin(chosen_cities) & (sales_df["sales"] >= minimum)]
st.metric("Rows shown", len(sales))
if sales.empty:
    st.warning("No rows match these filters.")
else:
    st.line_chart(sales.set_index("day")["sales"])
    st.bar_chart(sales.groupby("city")["sales"].sum())

chosen_type = st.selectbox("Waste type", ["all"] + sorted(df["type"].unique()))
min_weight = st.slider("Minimum weight (kg)", 0.0, 2.0, 0.0)
filtered = df if chosen_type == "all" else df[df["type"] == chosen_type]
filtered = filtered[filtered["weight_kg"] >= min_weight]
st.metric("Rows matched", len(filtered))
if filtered.empty:
    st.warning("No rows match these filters.")
else:
    st.dataframe(filtered)
