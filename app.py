
import streamlit as st
import requests

# Page configuration
st.set_page_config(
    page_title="Iris Flower Prediction",
    page_icon="🌸"
)

# Application title
st.title("Iris Flower Prediction")

st.write("Enter the flower measurements below.")

# Input fields
sepal_length = st.number_input(
    "Sepal Length (cm)", value=6.5
)

sepal_width = st.number_input(
    "Sepal Width (cm)", value=3.0
)

petal_length = st.number_input(
    "Petal Length (cm)", value=5.2
)

petal_width = st.number_input(
    "Petal Width (cm)", value=2.0
)

# Prediction button
if st.button("Predict"):

    data = {
        "sepal_length": sepal_length,
        "sepal_width": sepal_width,
        "petal_length": petal_length,
        "petal_width": petal_width
    }

    try:
        response = requests.post(
            "http://api:8000/predict",
            json=data,
            timeout=30
        )

        if response.status_code == 200:

            result = response.json()

            st.success(
                f"Predicted Species: {result['predicted_species']}"
            )

            st.metric(
                "Confidence",
                f"{result['confidence']}%"
            )

        else:
            st.error("Prediction failed.")

    except requests.exceptions.RequestException as e:
        st.error(f"Unable to connect to prediction API: {e}")
