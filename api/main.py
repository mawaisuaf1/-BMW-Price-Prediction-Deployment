
from pathlib import Path

import joblib
import pandas as pd

from fastapi import FastAPI
from pydantic import BaseModel


# =====================================
# 1. FastAPI Application
# =====================================

app = FastAPI(
    title="BMW Price Prediction API",
    description="API for predicting BMW vehicle prices",
    version="1.0.0"
)


# =====================================
# 2. Load Trained Model
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "BMW_model.joblib"

model = joblib.load(MODEL_PATH)


# =====================================
# 3. Input Data Schema
# =====================================

class BMWInput(BaseModel):

    model: str
    year: int
    engine_size: float
    horsepower: int
    fuel_type: str
    transmission: str
    drivetrain: str
    mileage_km: int
    fuel_consumption_l_per_100km: float
    co2_emissions_g_km: float
    doors: int
    seats: int
    body_type: str
    color: str
    owner_count: int
    accident_history: str
    service_history: str
    country_sold: str


# =====================================
# 4. Health Check Endpoint
# =====================================

@app.get("/")
def home():

    return {
        "message": "BMW Price Prediction API is running"
    }


# =====================================
# 5. Prediction Endpoint
# =====================================

@app.post("/predict")
def predict_price(data: BMWInput):

    input_data = pd.DataFrame(
        [data.dict()]
    )

    prediction = model.predict(input_data)

    return {
        "predicted_price_usd": float(prediction[0])
    }
