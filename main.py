
from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

# Create FastAPI application
app = FastAPI(title="Iris Flower Prediction API")

# Load trained ML model
model = joblib.load("iris_model.pkl")

species = ["Setosa", "Versicolor", "Virginica"]

# Define input structure
class FlowerData(BaseModel):
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float

# Home endpoint
@app.get("/")
def home():
    return {"message": "Welcome to Iris Prediction API"}

# Prediction endpoint
@app.post("/predict")
def predict(data: FlowerData):

    input_data = pd.DataFrame(
        [[  data.sepal_length,
            data.sepal_width,
            data.petal_length,
            data.petal_width
        ]],
        columns=[
            "sepal length (cm)",
            "sepal width (cm)",
            "petal length (cm)",
            "petal width (cm)"
        ]
    )

    prediction = model.predict(input_data)
    probabilities = model.predict_proba(input_data)[0]

    return {
        "predicted_species": species[int(prediction[0])],
        "confidence": round(float(max(probabilities)) * 100, 2)
    }
