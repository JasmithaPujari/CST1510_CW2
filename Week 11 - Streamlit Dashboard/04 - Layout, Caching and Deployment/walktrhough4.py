import time
 
import pandas as pd
import streamlit as st
 
st.set_page_config(page_title="Household Waste")   # first Streamlit command
 
@st.cache_data
def load_waste():
    time.sleep(1) 
    return pd.DataFrame(
        {"weight_kg": [4.2, 3.1, 1.8, 2.5]}, index=["Plastic", "Paper", "Glass", "Food"]
    )
 
data = load_waste()
 
chosen = st.sidebar.multiselect("Waste types", list(data.index), default=list(data.index))
shown = data.loc[chosen]
 
left, right = st.columns(2)
left.metric("Recycled (kg)", 8)
right.metric("Landfill (kg)", 3)
 
tab1, tab2 = st.tabs(["Overview", "Details"])
if shown.empty:
    tab1.warning("No waste types chosen.")
else:
    tab1.bar_chart(shown)
tab2.dataframe(shown)
 
with st.expander("Advanced"):
    st.write("Extra options")
 
st.button("Click me", key="empty_bin_left")
st.button("Click me", key="empty_bin_right")
 