# ChurnGuard AI – System Architecture Documentation

## 1. Overview

ChurnGuard AI follows a modular machine learning application architecture.

The system separates data processing, model development, prediction logic, business recommendations, API services, and user interface components.

## 2. High-Level Architecture

```text
                 CUSTOMER DATA
                       |
                       v
              DATA PREPROCESSING
                       |
                       v
               FEATURE ENGINEERING
                       |
                       v
              TRAINED RANDOM FOREST
                       |
                       v
               MODEL PREDICTION
                       |
             +---------+---------+
             |                   |
             v                   v
       RISK CLASSIFICATION   CHURN PROBABILITY
             |                   |
             +---------+---------+
                       |
                       v
             RETENTION RECOMMENDATIONS
                       |
                +------+------+
                |             |
                v             v
           STREAMLIT       FASTAPI
          WEB APP         REST API
                |             |
                v             v
             CUSTOMER      API CLIENT
              / USER
```

## 3. Main System Components

### 3.1 Data Layer

The IBM Telco Customer Churn dataset provides historical customer information.

The data includes:

- Customer demographics.
- Subscription details.
- Contract information.
- Payment methods.
- Billing information.
- Churn status.

Raw and processed datasets are stored under the `data/` directory.

### 3.2 Machine Learning Layer

The machine learning pipeline performs:

1. Data preprocessing.
2. Categorical encoding.
3. Numerical scaling.
4. Feature transformation.
5. Random Forest classification.

The final trained pipeline is saved as:

`models/final_churn_model.joblib`

### 3.3 Prediction Layer

The file `src/predict.py` is responsible for:

- Loading the trained model.
- Generating engineered features.
- Calculating churn probability.
- Applying the selected classification threshold.
- Assigning a risk category.

Selected threshold: 0.4536.

### 3.4 Recommendation Layer

The file `src/recommendations.py` generates retention recommendations based on:

- Customer risk category.
- Contract type.
- Online Security subscription.
- Technical Support subscription.
- Payment method.
- Customer tenure.

The recommendation engine uses predefined business rules.

### 3.5 API Layer

The FastAPI application is implemented in:

`src/api.py`

Available endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | API welcome message |
| GET | `/health` | API health check |
| POST | `/predict` | Customer churn prediction |

Pydantic validates incoming customer information.

### 3.6 Presentation Layer

The Streamlit application is implemented in:

`app.py`

It provides:

- Customer input forms.
- Churn probability display.
- Prediction labels.
- Risk classification.
- Probability visualization.
- Retention recommendations.

## 4. Customer Prediction Workflow

1. The user enters customer information.
2. The application collects customer attributes.
3. The prediction module constructs a customer DataFrame.
4. Engineered features are generated.
5. The trained Random Forest pipeline calculates churn probability.
6. The selected threshold determines the binary prediction.
7. The probability determines the risk category.
8. The recommendation module generates retention actions.
9. The application displays the results.

## 5. Technology Architecture

| Layer | Technology |
|---|---|
| Programming Language | Python |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Model Storage | Joblib |
| API Framework | FastAPI |
| API Server | Uvicorn |
| Input Validation | Pydantic |
| Web Interface | Streamlit |
| Automated Testing | Pytest |
| Version Control | Git and GitHub |

## 6. Model and Application Integration

Both FastAPI and Streamlit reuse the same prediction and recommendation modules.

This design avoids duplicating the machine learning logic and helps maintain consistent prediction behavior across both interfaces.

## 7. Deployment Architecture

### Local Development

Streamlit:

`http://localhost:8501`

FastAPI:

`http://127.0.0.1:8000`

Swagger API documentation:

`http://127.0.0.1:8000/docs`

### Production Considerations

Before production deployment, the system should include:

- Secure API access.
- Structured logging.
- Input and output monitoring.
- Model version management.
- Error monitoring.
- Model performance monitoring.
- Appropriate cloud infrastructure.

## 8. Conclusion

ChurnGuard AI demonstrates a modular end-to-end machine learning architecture.

It connects historical data analysis, predictive modeling, risk classification, recommendation generation, and application interfaces into one reusable system.