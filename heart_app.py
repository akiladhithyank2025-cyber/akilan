import streamlit as st
import numpy as np

# Title
st.title("Heart Disease Prediction System")

# Description
st.write("Enter patient details for heart disease prediction")

# Input fields
age = st.number_input("Age", min_value=1, max_value=120, value=45)
bp = st.number_input("Blood Pressure", min_value=50, max_value=250, value=120)
cholesterol = st.number_input("Cholesterol Level", min_value=100, max_value=600, value=200)
heart_rate = st.number_input("Heart Rate", min_value=40, max_value=200, value=80)

# Predict button
if st.button("Predict"):

    # Dummy prediction logic
    prediction = np.random.choice([
        "Heart Disease Detected",
        "No Heart Disease Detected"
    ])

    # Display result
    st.subheader("Prediction Result")
    st.success(prediction)
