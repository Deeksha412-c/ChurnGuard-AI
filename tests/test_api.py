
from fastapi.testclient import TestClient

from src.api import app


client = TestClient(app)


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


def test_home_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "Running"


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
    assert response.json()["model"] == "Loaded"


def test_prediction_endpoint():
    response = client.post(
        "/predict",
        json=sample_customer()
    )

    assert response.status_code == 200

    result = response.json()

    assert "customer_prediction" in result
    assert "retention_recommendations" in result

    assert result["customer_prediction"]["risk_category"] in [
        "Low", "Medium", "High"
    ]


def test_invalid_tenure():
    customer = sample_customer()
    customer["tenure"] = 100

    response = client.post(
        "/predict",
        json=customer
    )

    assert response.status_code == 422
