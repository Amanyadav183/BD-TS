from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
import joblib
import numpy as np
from sklearn.preprocessing import LabelEncoder
from backend.schemas import EligibilityRequest, EligibilityResponse, DemandResponse

app = FastAPI(
    title="ML-Based Blood Donation System",
    description="Eligibility Prediction and Demand Forecasting APIs",
    version="1.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # allow frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.get("/")
def root():
    return {"message": "Blood Donation ML API is running"}


# -------------------------
# Load Eligibility Model
# -------------------------
model = joblib.load("ml/eligibility_model.pkl")

gender_encoder = LabelEncoder()
gender_encoder.fit(["Male", "Female"])

# -------------------------
# Eligibility Prediction API
# -------------------------
@app.post("/predict-eligibility", response_model=EligibilityResponse)
def predict_eligibility(request: EligibilityRequest):
    gender_encoded = gender_encoder.transform([request.gender])[0]

    features = np.array([[
        request.age,
        gender_encoded,
        request.donation_count,
        request.days_since_last_donation
    ]])

    prediction = model.predict(features)[0]

    return EligibilityResponse(eligible=int(prediction))

# -------------------------
# Demand Forecasting API
# -------------------------
@app.get("/forecast-demand", response_model=DemandResponse)
def forecast_demand():
    # Simple average-based forecast (same logic as ML script)
    base_demand = 20
    seasonal_adjustment = np.random.uniform(-3, 3)

    forecast = base_demand + seasonal_adjustment
    forecast = max(forecast, 0)

    return DemandResponse(forecasted_demand=round(forecast, 2))
