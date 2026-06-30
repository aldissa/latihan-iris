import streamlit as st

st.title("Data Mahasiswa")
nama = st.text_input(
    "masukkan nama"
)

st.write("nama: ", nama)