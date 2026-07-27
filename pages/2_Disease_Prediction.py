import streamlit as st
import pandas as pd
import joblib
from database.database import save_prediction
from datetime import datetime
from utils.pdf_generator import generate_pdf

# Load trained model and scaler
model = joblib.load("models/trained_models/diabetes_model.pkl")
scaler = joblib.load("models/scalers/scaler.pkl")

st.title("🩺 Diabetes Disease Prediction")

st.write("Enter the patient's health information below.")

col1, col2 = st.columns(2)

with col1:
    pregnancies = st.number_input("Pregnancies", 0, 20, 1)
    glucose = st.number_input("Glucose", 0, 300, 120)
    blood_pressure = st.number_input("Blood Pressure", 0, 200, 70)
    skin_thickness = st.number_input("Skin Thickness", 0, 100, 20)

with col2:
    insulin = st.number_input("Insulin", 0, 900, 79)
    bmi = st.number_input("BMI", 0.0, 70.0, 25.0)
    dpf = st.number_input("Diabetes Pedigree Function", 0.0, 3.0, 0.5)
    patient_name = st.text_input("Patient Name")
    age = st.number_input("Age", 1, 120, 30)

if st.button("🔍 Predict"):

    try:
        input_data = pd.DataFrame([[
            pregnancies,
            glucose,
            blood_pressure,
            skin_thickness,
            insulin,
            bmi,
            dpf,
            age
        ]], columns=[
            "Pregnancies",
            "Glucose",
            "BloodPressure",
            "SkinThickness",
            "Insulin",
            "BMI",
            "DiabetesPedigreeFunction",
            "Age"
        ])

        input_scaled = scaler.transform(input_data)

        prediction = model.predict(input_scaled)[0]
        probability = model.predict_proba(input_scaled)[0]

        prediction_text = "Diabetes" if prediction == 1 else "No Diabetes"

        st.success("✅ Prediction Completed")

        save_prediction(
            patient_name,
            age,
            glucose,
            bmi,
            prediction_text,
            round(probability[1] * 100, 2),
            datetime.now().strftime("%d-%m-%Y %H:%M")
        )

        pdf_file = generate_pdf(
            patient_name,
            age,
            prediction_text,
            probability[1] * 100
        )

        with open(pdf_file, "rb") as file:
            st.download_button(
                "📄 Download PDF Report",
                file,
                file_name=pdf_file,
                mime="application/pdf"
            )

        st.divider()

        st.subheader("Prediction Result")

        if prediction == 1:
            st.error("⚠️ High Risk of Diabetes")
        else:
            st.success("✅ No Diabetes Detected")

        st.metric(
            "Diabetes Probability",
            f"{probability[1]*100:.2f}%"
        )

        st.metric(
            "No Diabetes Probability",
            f"{probability[0]*100:.2f}%"
        )

        st.divider()

        st.subheader("Health Recommendation")

        if prediction == 1:
            st.warning("""
• Consult a doctor.

• Maintain a healthy diet.

• Exercise regularly.

• Monitor blood sugar.

• Schedule medical tests.
""")
        else:
            st.success("""
• Continue a healthy lifestyle.

• Exercise regularly.

• Eat a balanced diet.

• Get regular health checkups.
""")

    except Exception as e:
        st.error("❌ Error Occurred")
        st.exception(e)