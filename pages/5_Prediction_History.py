import streamlit as st
import pandas as pd
from database.database import get_predictions

st.title("📜 Prediction History")

records = get_predictions()

if records:

    df = pd.DataFrame(records, columns=[
        "ID",
        "Patient Name",
        "Age",
        "Glucose",
        "BMI",
        "Prediction",
        "Probability (%)",
        "Date"
    ])

    st.dataframe(df, use_container_width=True)

else:
    st.info("No prediction history available.")
