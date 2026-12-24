import streamlit as st
 
st.title("Household Waste Tracker")
st.write("This app tracks how much waste our household produces.")
st.write("Use your resources mindfully.")
 

st.write("1. Collect the waste")
st.write("2. Sort it into bins")
st.write("3. Take it out")
 

name = st.text_input("Your name")
if st.button("Scan now"):
    st.write("Scanning...", name)
kg = st.slider("Bin weight (kg)", 0, 50, 10)
st.write("Bin weight:", kg, "kg")
 

if "count" not in st.session_state:
    st.session_state.count = 0
if st.button("Add one"):
    st.session_state.count += 1
st.write("Total:", st.session_state.count)
 
if "bags_left" not in st.session_state:
    st.session_state.bags_left = 10
if st.button("Take one bag out") and st.session_state.bags_left > 0:
    st.session_state.bags_left -= 1
st.write("Bags left:", st.session_state.bags_left)

member = st.text_input("Household member")
if "bags" not in st.session_state:
    st.session_state.bags = 0
if st.button("Add a bag"):
    st.session_state.bags += 1
st.write("Member:", member)
st.write("Bags added:", st.session_state.bags)