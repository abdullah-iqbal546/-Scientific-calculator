import streamlit as st
import numpy as np

st.set_page_config(page_title="Scientific Calculator", page_icon="🧮", layout="centered")

st.title("🧮 Scientific Calculator")

# Input
num = st.number_input("Enter a number", value=0.0)

# Choose operation
operation = st.selectbox(
    "Select operation",
    ["Addition", "Subtraction", "Multiplication", "Division",
     "Sine", "Cosine", "Tangent", "Square Root", "Logarithm (base e)"]
)

# Second input needed only for arithmetic
if operation in ["Addition", "Subtraction", "Multiplication", "Division"]:
    num2 = st.number_input("Enter second number", value=0.0)

# Perform calculation
if operation == "Addition":
    st.success(f"Result = {num + num2}")
elif operation == "Subtraction":
    st.success(f"Result = {num - num2}")
elif operation == "Multiplication":
    st.success(f"Result = {num * num2}")
elif operation == "Division":
    if num2 != 0:
        st.success(f"Result = {num / num2}")
    else:
        st.error("Division by zero is not allowed")
elif operation == "Sine":
    st.success(f"Result = {np.sin(np.radians(num)):.4f}")
elif operation == "Cosine":
    st.success(f"Result = {np.cos(np.radians(num)):.4f}")
elif operation == "Tangent":
    st.success(f"Result = {np.tan(np.radians(num)):.4f}")
elif operation == "Square Root":
    if num >= 0:
        st.success(f"Result = {np.sqrt(num):.4f}")
    else:
        st.error("Square root of negative number is not defined")
elif operation == "Logarithm (base e)":
    if num > 0:
        st.success(f"Result = {np.log(num):.4f}")
    else:
        st.error("Logarithm is only defined for positive numbers")
