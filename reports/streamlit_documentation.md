# ChurnGuard AI – Streamlit Application Documentation

## 1. Overview

ChurnGuard AI is an interactive customer churn prediction and retention recommendation application developed using Streamlit.

The application allows users to enter customer information and receive machine-learning-based churn predictions.

## 2. Technology Stack

- Python
- Streamlit
- Pandas
- Scikit-learn
- Joblib

## 3. Application Features

- Customer information input form.
- Customer service and billing details.
- Churn probability prediction.
- Likely to Stay / Likely to Churn classification.
- Low, Medium, and High risk categories.
- Visual churn probability indicator.
- Automated retention recommendations.

## 4. Model Integration

The application integrates the trained Random Forest model through:

- `src/predict.py`
- `src/recommendations.py`

Selected classification threshold: 0.4536.

The application reuses the existing feature engineering and prediction pipeline.

## 5. Running the Application

Run the following command from the project root:

```powershell
python -m streamlit run app.py
```

Local application URL:

http://localhost:8501

## 6. Testing Results

| Test Scenario | Churn Probability | Risk Category |
|---|---:|---|
| Original customer | 43.15% | Medium |
| Higher-risk customer | 71.13% | High |
| Lower-risk customer | 7.61% | Low |
| Zero-tenure customer | 68.82% | High |

All four scenarios generated valid predictions and retention recommendations.

## 7. Error Handling

The application includes exception handling around the prediction process.

The zero-tenure scenario was tested successfully without division-by-zero errors.

## 8. Future Improvements

- Add customer ID and batch prediction support.
- Add interactive churn analytics dashboards.
- Improve visual design and user experience.
- Prepare cloud deployment.
