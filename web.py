import streamlit as st

# Streamlit app title
st.title("Remainder Calculator")

# Input fields
a = st.number_input("Enter the numerator (a):", value=0)
b = st.number_input("Enter the denominator (b):", value=1)

# Compute button
if st.button("Calculate Remainder"):
    if b == 0:
        st.error("Denominator cannot be zero.")
    else:
        c = a - int(a / b) * b
        st.success(f"The remainder is: {c}")
