import streamlit as st
st.title("calculater")
num1=st.number_input("enter the number 1",step=1)
num2=st.number_input("enter the number 2",step=1)
se=st.selectbox("select the operation ",["+","-","*","/"])
if se=="+":
    re=num1+num2
elif se =="-":
    re=num1-num2
elif se =="*":
    re=num1*num2
elif se =="/":
    re=num1/num2
else:
 st.write("error")
st.write(re)
