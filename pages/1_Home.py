import streamlit as st

st.title("🏠 Home")

st.header("AI-Based Disease Prediction System")

st.write("""
This project predicts whether a patient is at risk of diabetes using
Machine Learning.

It is developed as a BCA Final Year Project under the Artificial Intelligence specialization.
""")

st.subheader("🎯 Project Objectives")

st.markdown("""
- Predict diabetes using Machine Learning.
- Help in early disease detection.
- Analyze healthcare data.
- Improve decision making.
""")

st.subheader("🛠 Technologies Used")

col1, col2 = st.columns(2)

with col1:
    st.success("""
    - Python
    - Pandas
    - NumPy
    - Scikit-learn
    """)

with col2:
    st.info("""
    - Streamlit
    - Matplotlib
    - Joblib
    - Machine Learning
    """)

st.subheader("⚙ Workflow")

st.markdown("""
1. Load Dataset
2. Clean Data
3. Data Analysis
4. Train Machine Learning Model
5. Predict Disease
6. Display Result
""")
