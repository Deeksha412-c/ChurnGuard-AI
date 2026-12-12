
from src.predict import engineer_features, predict_churn
from src.recommendations import generate_recommendations


def sample_customer():
    return {
        "gender": "Male",
        "SeniorCitizen": 0,
        "Partner": "Yes",
        "Dependents": "No",
        "tenure": 12,
        "PhoneService": "Yes",
        "MultipleLines": "No",
        "InternetService": "DSL",
        "OnlineSecurity": "Yes",
        "OnlineBackup": "No",
        "DeviceProtection": "No",
        "TechSupport": "Yes",
        "StreamingTV": "No",
        "StreamingMovies": "No",
        "Contract": "Month-to-month",
        "PaperlessBilling": "Yes",
        "PaymentMethod": "Electronic check",
        "MonthlyCharges": 60.0,
        "TotalCharges": 720.0
    }


def test_engineered_features():
    customer = sample_customer()

    result = engineer_features(customer)

    assert result["TenureGroup"].iloc[0] == "0-12 Months"
    assert result["AverageMonthlySpend"].iloc[0] == 60.0
    assert result["TotalServices"].iloc[0] == 2


def test_prediction_output():
    result = predict_churn(sample_customer())

    assert 0 <= result["churn_probability"] <= 1
    assert result["churn_prediction"] in [0, 1]
    assert result["prediction_label"] in [
        "Likely to Churn",
        "Likely to Stay"
    ]
    assert result["risk_category"] in [
        "Low",
        "Medium",
        "High"
    ]


def test_recommendations():
    customer = sample_customer()
    prediction = predict_churn(customer)

    recommendations = generate_recommendations(
        customer,
        prediction
    )

    assert isinstance(recommendations, list)
    assert len(recommendations) > 0
