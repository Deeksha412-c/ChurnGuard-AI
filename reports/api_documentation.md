
# ChurnGuard AI – FastAPI Documentation

## 1. Overview

ChurnGuard AI provides a REST API for predicting customer churn and generating retention recommendations.

The API is developed using FastAPI and integrates the trained Random Forest model.

## 2. Technology Stack

- Python
- FastAPI
- Uvicorn
- Pydantic
- Scikit-learn
- Joblib
- HTTPX
- Pytest

## 3. API Endpoints

### GET /

Returns the API welcome message and status.

### GET /health

Checks whether the API is running and the ML model is loaded.

### POST /predict

Accepts customer information and returns:

- Churn probability
- Churn prediction
- Prediction label
- Risk category
- Retention recommendations

## 4. Input Validation

Pydantic validates customer information.

Examples:

- Tenure must be between 0 and 72 months.
- Contract must be a supported contract category.
- Payment method must be a supported payment category.
- MonthlyCharges and TotalCharges must be non-negative.

Invalid requests return HTTP 422.

## 5. Model Integration

The API uses:

models/final_churn_model.joblib

Selected classification threshold: 0.4536.

The prediction module generates engineered features automatically.

## 6. Running the API

Start the development server:

python -m uvicorn src.api:app --reload

Local API:

http://127.0.0.1:8000

Swagger documentation:

http://127.0.0.1:8000/docs

## 7. Automated Testing

Test files:

- tests/test_prediction.py
- tests/test_api.py

Command:

python -m pytest tests/ -v

Results:

- Total tests: 7
- Passed: 7
- Failed: 0

## 8. Future Improvements

- Build a Streamlit user interface.
- Add structured API logging.
- Improve error handling.
- Prepare production deployment configuration.
