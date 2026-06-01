import streamlit as st
import numpy as np
import joblib

# Load Model
model = joblib.load("knn_model.pkl")
scaler = joblib.load("scaler.pkl")

st.set_page_config(
    page_title="Breast Cancer Prediction",
    layout="wide"
)

st.title("Breast Cancer Prediction System")
st.write("Machine Learning using KNN Algorithm")
st.title("Breast Cancer Prediction Dashboard")
st.sidebar.header("Enter Patient Details")

features = []

feature_names = [
    'radius_mean',
    'texture_mean',
    'perimeter_mean',
    'area_mean',
    'smoothness_mean',
    'compactness_mean',
    'concavity_mean',
    'concave points_mean',
    'symmetry_mean',
    'fractal_dimension_mean',
    'radius_se',
    'texture_se',
    'perimeter_se',
    'area_se',
    'smoothness_se',
    'compactness_se',
    'concavity_se',
    'concave points_se',
    'symmetry_se',
    'fractal_dimension_se',
    'radius_worst',
    'texture_worst',
    'perimeter_worst',
    'area_worst',
    'smoothness_worst',
    'compactness_worst',
    'concavity_worst',
    'concave points_worst',
    'symmetry_worst',
    'fractal_dimension_worst'
]

for feature in feature_names:
    value = st.sidebar.number_input(
        feature,
        value=0.0,
        format="%.4f"
    )
    features.append(value)

if st.button("Predict Cancer"):

    data = np.array(features).reshape(1,-1)

    data = scaler.transform(data)

    prediction = model.predict(data)[0]

    probability = model.predict_proba(data)[0]

    st.subheader("Prediction Result")

    if prediction == 1:
        st.error("Malignant Tumor Detected")
    else:
        st.success("Benign Tumor Detected")

    st.write(f"Probability Benign : {probability[0]:.4f}")
    st.write(f"Probability Malignant : {probability[1]:.4f}")