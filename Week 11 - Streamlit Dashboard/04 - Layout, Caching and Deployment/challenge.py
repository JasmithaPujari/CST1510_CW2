import pandas as pd
import streamlit as st

@st.cache_data
def load_data():
    return pd.DataFrame({
        "item": ["Plastic bottle", "Newspaper", "Glass bottle", "Banana peel", "Tin can", "Pizza box"],
        "type": ["Plastic", "Paper", "Glass", "Food", "Metal", "Paper"],
        "weight_kg": [0.5, 1.2, 0.8, 0.4, 0.3, 0.6],
    })

df = load_data()
st.title("Household Waste Filter")

chosen = st.sidebar.selectbox("Waste type", ["all"] + sorted(df["type"].unique()))
min_weight = st.sidebar.slider("Minimum weight (kg)", 0.0, 2.0, 0.0)

filtered = df if chosen == "all" else df[df["type"] == chosen]
filtered = filtered[filtered["weight_kg"] >= min_weight]

left, right = st.columns(2)
left.metric("Rows matched", len(filtered))
right.metric("Total weight (kg)", round(filtered["weight_kg"].sum(), 1))

if filtered.empty:
    st.warning("No rows match these filters.")
else:
    st.dataframe(filtered)