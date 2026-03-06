import streamlit as st
import json
import os

st.title("Debug Dashboard")
st.write("Hello from Debug Dashboard")

STATE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "system_state.json")
st.write(f"Reading from: {STATE_FILE}")

if os.path.exists(STATE_FILE):
    st.write("File exists!")
    try:
        with open(STATE_FILE, "r") as f:
            data = json.load(f)
            st.write("Data loaded:", data)
    except Exception as e:
        st.error(f"Error reading file: {e}")
else:
    st.error("File does not exist!")
