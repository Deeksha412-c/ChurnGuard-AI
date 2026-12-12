
# ChurnGuard AI – Deployment Preparation

## 1. Overview

Day 10 focused on preparing the trained customer churn prediction model for application deployment.

The existing Random Forest pipeline was integrated into a reusable prediction module.

## 2. Model Integration

Model file:
- models/final_churn_model.joblib

Prediction module:
- src/predict.py

The model was successfully loaded using Joblib.

Expected input features: 22.

## 3. Feature Engineering

Three engineered features are generated automatically:

1. TenureGroup
2. AverageMonthlySpend
3. TotalServices

These features follow the same logic used during model development.

## 4. Prediction Logic

The system generates:

- Churn probability
- Binary churn prediction
- Prediction label
- Customer risk category

Selected classification threshold: 0.4536.

Risk categories:

- Low: Probability below 30%
- Medium: Probability from 30% to below 60%
- High: Probability of 60% or above

## 5. Retention Recommendation Engine

The recommendation engine considers:

- Predicted customer risk
- Contract type
- Online Security subscription
- Tech Support subscription
- Payment method
- Customer tenure

It generates actionable retention recommendations.

## 6. Automated Testing

Test file:
- tests/test_prediction.py

Test results:

- Feature engineering: PASSED
- Prediction output: PASSED
- Recommendation generation: PASSED

Total tests: 3
Passed: 3
Failed: 0

## 7. Technology Stack

- Python
- Pandas
- Scikit-learn
- Joblib
- Pytest

## 8. Next Steps

- Develop a FastAPI prediction endpoint.
- Build a Streamlit customer interface.
- Integrate prediction and recommendation modules.
- Test the complete application.
