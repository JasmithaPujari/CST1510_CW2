"""
DISPLAYING DATA
=================
Turning a DataFrame into something someone else can actually read.
Run:  streamlit run 01_displaying_data.py
"""

import streamlit as st
import pandas as pd

df = pd.DataFrame({
    "name": ["Router-A", "Switch-1", "AP-Lobby"],
    "open_issues": [12, 3, 0],
    "status": ["WARNING", "OK", "OK"],
})

# --- 1. st.dataframe - interactive, sortable, scrollable -----------
df = pd.DataFrame({
    "item": ["Plastic bottle", "Newspaper", "Glass bottle", "Banana peel", "Tin can", "Pizza box"],
    "type": ["Plastic", "Paper", "Glass", "Food", "Metal", "Paper"],
    "weight_kg": [0.5, 1.2, 0.8, 0.4, 0.3, 0.6],
    "contaminated": [0, 0, 0, 1, 0, 1],
})
st.dataframe(df)

# --- 2. st.table - static, simpler, no sorting ---------------------

st.table(df.head(2))

# --- 3. st.metric - a big headline number, with an optional delta -----
flagged = int((df["avoidable"] > 0).sum())
st.metric("Avoidable items", flagged)
st.metric("Food wasted (kg)", 
round(float(df["weight_kg"].sum()), 1), delta=-0.2)


# --- 4. Status messages - colour-coded, instantly readable ---------

if flagged == 0:
    st.success("No avoidable food waste")
else:
    st.warning(f"{flagged} items were avoidable food waste")

st.success("Food bin collected on time")
st.warning("Compost bin is almost full")
st.error("Fridge has spoiled food to throw out") 


# --- TRY IT ------------------------------------------------------------------
# 1. Build a small DataFrame of your own and display it with st.dataframe().
# 2. Show a metric for how many rows are flagged in your DataFrame.
# 3. Use st.success/st.warning/st.error to report your flagged count,
#    choosing the right one based on whether it is 0 or more than 0.
