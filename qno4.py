import streamlit as st
import pandas as pd

s = st.sidebar.selectbox("", ["Dashboard", "Data_Viewer", "Settings"])

if s == "Dashboard":
    st.text_input("enter your name")
    st.text_input("enter your place")
    co1,co2= st.columns([2,2])
    
elif s == "Data_Viewer":
    st.title("Data Viewer")
    a = st.file_uploader("Upload a CSV file", type=["csv"])
    if a is not None:
        df = pd.read_csv(a)
        st.dataframe(df)

elif s == "Settings":
    st.write ("setting")