
import streamlit as st
import requests

st.title("📘 DSA RAG Assistant")

query = st.text_input("Ask DSA Question")

if st.button("Ask"):
    response = requests.post(
        "http://127.0.0.1:8000/ask",
        params={"query": query}
    )
    st.write(response.json()["answer"])