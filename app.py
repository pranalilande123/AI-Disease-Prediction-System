import streamlit as st

st.set_page_config(
    page_title="AI Disease Prediction System",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

def load_css():
    with open("assets/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

st.sidebar.title("🩺 AI Disease Prediction")
st.sidebar.write("Healthcare AI Project")
st.sidebar.markdown("---")

st.title("🩺 AI Disease Prediction System")

st.markdown("""
# Welcome 👋

Welcome to the **AI-Based Disease Prediction System**.

Use the **sidebar** to navigate through different pages.

### Available Modules

- 🏠 Home
- 🩺 Disease Prediction
- 📊 Analytics Dashboard
- 📈 Model Performance
- 📜 Prediction History
- 👨‍💻 About Project
""")