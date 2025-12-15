import streamlit as st
st.form("user registration form")
name=st.text_input("enter name")
email=st.text_input("enter mail")
age=st.number_input("enter age",step=1)
sub=st.button("sub")
if sub:
    if email != "":
        st.write("submitted")
    else:
        st.write("error")