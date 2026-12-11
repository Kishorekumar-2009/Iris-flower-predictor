# UpStart Project 05 - Streamlit ML Web App

import streamlit as st
import joblib
import numpy as np

# Load trained model
model = joblib.load("iris_model.pkl")

# Flower names
flower_names = [
    "Setosa",
    "Versicolor",
    "Virginica"
]

# Page configuration
st.set_page_config(
    page_title="Iris Flower Predictor",
    page_icon="🌸",
    layout="centered"
)

# App heading
st.title("🌸 Iris Flower Prediction App")

st.write(
    "Enter flower measurements below "
    "to predict the Iris flower category."
)

st.divider()

# User input sliders
st.subheader("Flower Measurements")

sepal_length = st.slider(
    "Sepal Length (cm)", 4.0, 8.0, 5.1
)

sepal_width = st.slider(
    "Sepal Width (cm)", 2.0, 4.5, 3.5
)

petal_length = st.slider(
    "Petal Length (cm)", 1.0, 7.0, 1.4
)

petal_width = st.slider(
    "Petal Width (cm)", 0.1, 2.5, 0.2
)

# Prediction button
if st.button("Predict Flower", type="primary"):

    input_data = np.array([[
        sepal_length,
        sepal_width,
        petal_length,
        petal_width
    ]])

    prediction = model.predict(input_data)

    predicted_flower = flower_names[prediction[0]]

    st.success("Prediction completed!")

    st.subheader("Prediction Result")

    st.write("Predicted Flower:")

    st.title(predicted_flower)

    st.balloons()

st.divider()

st.caption("Developed using Python, Scikit-learn and Streamlit.")