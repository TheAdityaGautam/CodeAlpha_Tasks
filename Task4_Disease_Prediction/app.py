import streamlit as st
import pandas as pd
from PIL import Image
st.set_page_config(
    page_title="Diabetes Prediction",
    page_icon="🩺",
    layout="centered"
)
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

# Title

st.title("🩺 Diabetes Prediction System")
st.image("doctor.png", use_container_width=True)

# Sidebar

st.sidebar.header("About")

st.sidebar.write(
    "This project predicts whether a person is diabetic or not using Machine Learning."
)

st.sidebar.markdown("---")

st.sidebar.markdown(
    """
    <div style="text-align:center">

    <h3>Developed by</h3>

    <h2 style="margin-bottom:0px;">
    Aditya Gautam
    </h2>

    <p style="color:gray; margin-top:0px;">
    Machine Learning Developer
    </p>

    </div>
    """,
    unsafe_allow_html=True
)

st.sidebar.markdown("---")

st.sidebar.markdown("## 🌐 Connect With Me")

st.sidebar.markdown(
    """
    <p align="center">

    <a href="mailto:adityagautam7281@gmail.com">
        <img src="https://img.shields.io/badge/Gmail-D14836?style=for-the-badge&logo=gmail&logoColor=white">
    </a>

    <a href="https://linkedin.com/in/aditya-gautam-3ba60b335" target="_blank">
        <img src="https://img.shields.io/badge/LinkedIn-Aditya%20Gautam-blue?style=for-the-badge&logo=linkedin">
    </a>

    <a href="https://github.com/TheAdityaGautam" target="_blank">
        <img src="https://img.shields.io/badge/GitHub-Profile-black?style=for-the-badge&logo=github">
    </a>

    </p>
    """,
    unsafe_allow_html=True
)

# Main text

st.write("AI-based system to predict diabetes using Machine Learning.")

# Loading dataset
diabetes = pd.read_csv("diabetes.csv")

# Features and target
X = diabetes.drop("Outcome", axis=1)
y = diabetes["Outcome"]

# Splitting data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size = 0.2, random_state = 42
)

# Scaling
scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Training model
model = LogisticRegression(max_iter = 1000)

model.fit(X_train_scaled, y_train)

# User Inputs
pregnancies = st.number_input("Pregnancies")
glucose = st.number_input("Glucose")
blood_pressure = st.number_input("Blood Pressure")
skin_thickness = st.number_input("Skin Thickness")
insulin = st.number_input("Insulin")
bmi = st.number_input("BMI")
dpf = st.number_input("Diabetes Pedigree Function")
age = st.number_input("Age")

# Prediction Button

if st.button("Predict"):

    # Creating DataFrame
    patient_data = pd.DataFrame(
        [[
            pregnancies,
            glucose,
            blood_pressure,
            skin_thickness,
            insulin,
            bmi,
            dpf,
            age
        ]],
        columns=X.columns
    )

    # Scaling input
    patient_data_scaled = scaler.transform(patient_data)

    # Prediction
    prediction = model.predict(patient_data_scaled)

    # Result
    if prediction[0] == 1:
        st.error("The person is Diabetic")
    else:
        st.success("The person is Not Diabetic")
        st.balloons()