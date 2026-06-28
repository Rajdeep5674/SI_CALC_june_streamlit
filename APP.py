# Interest = (principal * rate * time) / 100
import streamlit as st

st.title("Simple Interest Calculator")

principal = st.number_input(
    "Please enter your principal amount:",
    min_value=0.0,
    step=100.0
)

rate = st.number_input(
    "Please enter your rate of interest (%):",
    min_value=0.0,
    step=0.5
)

year = st.number_input(
    "Please enter time in year:",
    min_value=0,
    step=1
)

month = st.number_input(
    "Please enter time in month:",
    min_value=0,
    max_value=11,
    step=1
)

if st.button("Calculate Interest"):
    time = year + (month / 12)

    interest = (principal * rate * time) / 100
    maturity_amount = principal + interest

    st.success(f"Your simple interest is ₹{interest:.2f}")
    st.info(f"Maturity amount would be ₹{maturity_amount:.2f}")