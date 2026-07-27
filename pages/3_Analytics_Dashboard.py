import streamlit as st
from PIL import Image
import os

st.title("📊 Analytics Dashboard")

st.write("Data Analysis and Visualizations")

plots = [
    ("Diabetes Distribution", "images/plots/diabetes_distribution.png"),
    ("Age Distribution", "images/plots/age_distribution.png"),
    ("Glucose Distribution", "images/plots/glucose_distribution.png"),
    ("BMI Distribution", "images/plots/bmi_distribution.png"),
    ("Correlation Heatmap", "images/plots/correlation_heatmap.png"),
]

for title, path in plots:
    st.subheader(title)
    if os.path.exists(path):
        image = Image.open(path)
        st.image(image, use_container_width=True)
    else:
        st.warning(f"{path} not found.")
