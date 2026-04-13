# Save as app.py

import pandas as pd
import streamlit as st
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier

# Page setup
st.set_page_config(page_title="Disease Prediction", layout="centered")
st.title("Disease Prediction from Symptoms")
st.write("Enter patient details to predict possible disease")

# Cache data and model so it loads only once
@st.cache_resource
def load_model():
    # Load dataset
    df = pd.read_csv(r"C:\Users\Robert\Documents\Downloads\OneDrive\Desktop\ML DEMO\Healthcare.csv")

    # Drop Patient_ID if exists
    if "Patient_ID" in df.columns:
        df = df.drop("Patient_ID", axis=1)

    # Encoders
    le_gender = LabelEncoder()
    le_symptoms = LabelEncoder()
    le_disease = LabelEncoder()

    # Encode categorical columns
    df["Gender"] = le_gender.fit_transform(df["Gender"])
    df["Symptoms"] = le_symptoms.fit_transform(df["Symptoms"])
    df["Disease"] = le_disease.fit_transform(df["Disease"])

    # Features and target
    X = df[["Age", "Gender", "Symptoms", "Symptom_Count"]]
    y = df["Disease"]

    # Train model
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Faster model settings
    model = RandomForestClassifier(
        n_estimators=50,   # fewer trees = faster
        max_depth=10,      # limit depth
        random_state=42
    )

    model.fit(X_train, y_train)

    return model, le_gender, le_symptoms, le_disease

# Load cached model
model, le_gender, le_symptoms, le_disease = load_model()

# User Input
st.subheader("Patient Details")

age = st.number_input("Enter Age", min_value=1, max_value=100, value=25)

gender_input = st.selectbox("Select Gender", le_gender.classes_)
symptom_input = st.selectbox("Select Symptom", le_symptoms.classes_)
symptom_count = st.number_input("Symptom Count", min_value=1, max_value=10, value=2)

# Prediction
if st.button("Predict Disease"):
    gender_encoded = le_gender.transform([gender_input])[0]
    symptom_encoded = le_symptoms.transform([symptom_input])[0]

    sample = [[age, gender_encoded, symptom_encoded, symptom_count]]

    prediction = model.predict(sample)
    result = le_disease.inverse_transform(prediction)

    st.success(f"Predicted Disease: {result[0]}")