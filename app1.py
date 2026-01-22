import streamlit as st 


st.title("few more feature is ready")

next=st.text_input("Enter your name:")
st.write(f"Hello,{next}!")

if st.button("Submit"):
    st.write("Name ", next)
    