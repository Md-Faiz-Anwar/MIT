import streamlit as st 


st.title("Kindly add city and age ")
age = st.slider("Select your age", 1,100)
city = st.selectbox("Select your city", ["delhi", "mumbai", "patna", "chennai"])

if st.button("Submit"):
    st.write("Age", age)
    st.write("City", city)