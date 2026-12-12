
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Literal

from src.predict import predict_churn
from src.recommendations import generate_recommendations


# Initialize FastAPI application
app = FastAPI(
    title="ChurnGuard AI API",
    description="Customer Churn Prediction and Retention Recommendation API",
    version="1.0.0"
)


# Define customer input schema
class CustomerInput(BaseModel):

    gender: Literal["Male", "Female"]
    SeniorCitizen: Literal[0, 1]
    Partner: Literal["Yes", "No"]
    Dependents: Literal["Yes", "No"]

    tenure: int = Field(ge=0, le=72)

    PhoneService: Literal["Yes", "No"]
    MultipleLines: Literal["Yes", "No", "No phone service"]

    InternetService: Literal["DSL", "Fiber optic", "No"]
    OnlineSecurity: Literal["Yes", "No", "No internet service"]
    OnlineBackup: Literal["Yes", "No", "No internet service"]
    DeviceProtection: Literal["Yes", "No", "No internet service"]
    TechSupport: Literal["Yes", "No", "No internet service"]
    StreamingTV: Literal["Yes", "No", "No internet service"]
    StreamingMovies: Literal["Yes", "No", "No internet service"]

    Contract: Literal[
        "Month-to-month",
        "One year",
        "Two year"
    ]

    PaperlessBilling: Literal["Yes", "No"]

    PaymentMethod: Literal[
        "Electronic check",
        "Mailed check",
        "Bank transfer (automatic)",
        "Credit card (automatic)"
    ]

    MonthlyCharges: float = Field(ge=0)
    TotalCharges: float = Field(ge=0)


# Root endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to ChurnGuard AI API",
        "status": "Running"
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "model": "Loaded"
    }


# Customer churn prediction endpoint
@app.post("/predict")
def predict_customer_churn(customer: CustomerInput):

    try:
        customer_data = customer.model_dump()

        prediction = predict_churn(customer_data)

        recommendations = generate_recommendations(
            customer_data,
            prediction
        )

        return {
            "customer_prediction": prediction,
            "retention_recommendations": recommendations
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
