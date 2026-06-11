
import streamlit as st
import joblib
import pandas as pd

# Load trained model
model = joblib.load("models/calorie_model.pkl")

st.title("💪 AI Personalized Fitness Planner")

name = st.text_input("Enter Your Name")

age = st.number_input("Age", min_value=10, max_value=100)

height = st.number_input("Height (cm)", min_value=100, max_value=250)

weight = st.number_input("Weight (kg)", min_value=20, max_value=200)

goal = st.selectbox(
    "Select Your Fitness Goal",
    ["Weight Loss", "Weight Gain", "Maintain Weight"]
)

if st.button("Predict Calories"):

    data = pd.DataFrame({
        "Age": [age],
        "Height": [height],
        "Weight": [weight]
    })

    prediction = model.predict(data)

    st.success(f"Estimated Calories Burned: {prediction[0]:.2f}")

    # BMI Calculation
    bmi = weight / ((height / 100) ** 2)

    st.write(f"Your BMI: {bmi:.2f}")

    if bmi < 18.5:
        st.info("Underweight")
    elif bmi < 25:
        st.success("Normal Weight")
    elif bmi < 30:
        st.warning("Overweight")
    else:
        st.error("Obese")

    # Diet Recommendation
    st.subheader("🥗 Diet Recommendation")

    if goal == "Weight Loss":
        st.write("""
        • High protein diet
        • More fruits and vegetables
        • Drink plenty of water
        • Avoid sugary drinks
        """)

    elif goal == "Weight Gain":
        st.write("""
        • Increase protein intake
        • Eat healthy nuts
        • Drink milk regularly
        • Increase calorie intake
        """)

    else:
        st.write("""
        • Balanced diet
        • Eat vegetables daily
        • Stay hydrated
        • Regular exercise
        """)

    # Workout Recommendation
    st.subheader("🏋️ Workout Recommendation")

    if goal == "Weight Loss":
        st.write("""
        • 30 minutes jogging
        • 10,000 steps daily
        • Cycling
        • Cardio workouts
        """)

    elif goal == "Weight Gain":
        st.write("""
        • Strength training
        • Weight lifting
        • High protein diet
        • Proper sleep
        """)

    else:
        st.write("""
        • Daily walking
        • Yoga
        • Light jogging
        • Balanced fitness routine
        """)