import streamlit as st 


st.title("Basic Calculator")

num1 = st.number_input("Enter 1st number: ")
num2 = st.number_input("Enter 2nd number: ")

operation = st.selectbox("Choose Operations ", ["add", "sub", "mul", "div"])

if st.button("Calculate"):
    if operation == "add":
        st.write(num1+num2)
    
    elif operation == "sub":
        st.write(num1-num2)

    elif operation == "mul":
        st.write(num1*num2)

    elif operation == "div":
        st.write(num1/num2)

    else:
        st.write("Error")