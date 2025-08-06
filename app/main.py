from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import joblib

# Load the trained model
model = joblib.load("model/model.pkl")

# Create FastAPI app
app = FastAPI()

# Define expected input format
class InputData(BaseModel):
    data: List[float]  # This ensures it's a list of numbers

# Define prediction endpoint
@app.post("/predict")
def predict(input: InputData):
    prediction = model.predict([input.data])
    return {"prediction": int(prediction[0])}
