import pickle
import numpy as np
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# 1. Initialize FastAPI App
app = FastAPI(
    title="Predictive Analytics API",
    description="Production API for Customer Churn Prediction",
    version="1.0.0"
)

# 2. Define the expected Input Data Schema using Pydantic
class CustomerData(BaseModel):
    credit_score: int
    age: int
    tenure: int
    balance: float
    num_of_products: int
    has_cr_card: int  # 1 for Yes, 0 for No
    is_active_member: int  # 1 for Yes, 0 for No
    estimated_salary: float

# 3. Load ML Model and Scaler on Startup
# Note: Ensure you save these files from your training notebook using pickle
try:
    with open("model.pkl", "rb") as model_file:
        model = pickle.load(model_file)
    with open("scaler.pkl", "rb") as scaler_file:
        scaler = pickle.load(scaler_file)
except FileNotFoundError:
    print("Warning: model.pkl or scaler.pkl missing. Run training notebook first.")
    model = None
    scaler = None

@app.get("/")
def home():
    return {"status": "API is online", "project": "Cognevance Level 3 Analytics"}

@app.post("/predict")
def predict_churn(data: CustomerData):
    if not model or not scaler:
        raise HTTPException(status_code=500, detail="Model files not loaded on server.")
    
    try:
        # Convert input Pydantic data into a structured numpy array
        raw_features = np.array([[
            data.credit_score, data.age, data.tenure, data.balance,
            data.num_of_products, data.has_cr_card, data.is_active_member, data.estimated_salary
        ]])
        
        # Scale features exactly how it was done during model training
        scaled_features = scaler.transform(raw_features)
        
        # Generate prediction and probability
        prediction = int(model.predict(scaled_features)[0])
        probability = float(model.predict_proba(scaled_features)[0][1])
        
        return {
            "churn_prediction": prediction,
            "churn_probability": round(probability * 100, 2),
            "risk_status": "High Risk" if probability > 0.5 else "Low Risk"
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))