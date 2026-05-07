import streamlit as st

st.set_page_config(page_title="BMI Calculator", page_icon="⚕️")

st.title("⚕️ BMI Calculator")

height = st.number_input("Enter Height (in meters)", min_value=0.0, format="%.2f")
weight = st.number_input("Enter Weight (in kg)", min_value=0.0, format="%.2f")

if st.button("Calculate BMI"):

    if height > 0:

        bmi = weight / (height ** 2)

        st.success(f"Your BMI is: {bmi:.2f}")

        if bmi < 18.5:
            category = "Underweight"

        elif bmi < 25:
            category = "Normal Weight"

        elif bmi < 30:
            category = "Overweight"

        else:
            category = "Obese"

        st.info(f"Category: {category}")

    else:
        st.error("Please enter valid height")