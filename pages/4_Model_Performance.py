import streamlit as st
import pandas as pd

st.title("📈 Model Performance")

results = pd.DataFrame({
    "Model": [
        "Logistic Regression",
        "Decision Tree",
        "Random Forest",
        "KNN",
        "SVM",
        "Naive Bayes"
    ],
    "Accuracy": [
        75.32,
        71.43,
        73.38,
        72.08,
        74.68,
        75.32
    ]
})

st.dataframe(results, use_container_width=True)

st.bar_chart(results.set_index("Model"))
