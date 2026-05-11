import pandas as pd
import joblib
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# -----------------------
# Load model (NO MLFLOW)
# -----------------------
model = joblib.load("models/model.pkl")


class PricingRequest(BaseModel):
    day: int
    hour: int
    day_of_week: int
    is_event: int
    num_requests: int
    num_drivers: int
    zone_type_city_center: int
    zone_type_remote: int
    zone_type_residential: int
    weather_rain: int


EXPECTED_COLUMNS = [
    'day', 'hour', 'day_of_week', 'is_event',
    'num_requests', 'num_drivers',
    'zone_type_city_center', 'zone_type_remote',
    'zone_type_residential', 'weather_rain'
]


@app.get("/")
def home():
    return {"message": "Dynamic Pricing API is running"}


@app.post("/predict")
def predict(data: PricingRequest):

    df = pd.DataFrame([data.dict()])
    df = df[EXPECTED_COLUMNS]

    prediction = model.predict(df)

    return {
        "surge_multiplier": float(prediction[0])
    }