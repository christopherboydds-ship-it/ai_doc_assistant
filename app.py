import streamlit as st

st.title("AI Document Assistant")

user_input = st.text_input("Ask a question")

if user_input:
    st.write(f"You asked: {user_input}")