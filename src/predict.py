
from pathlib import Path
import joblib
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = PROJECT_ROOT / "models" / "final_churn_model.joblib"

CHURN_THRESHOLD = 0.4536

TENURE_BINS = [0, 12, 24, 48, 72]
TENURE_LABELS = [
    "0-12 Months",
    "13-24 Months",
    "25-48 Months",
    "49-72 Months"
]

SERVICE_COLUMNS = [
    "OnlineSecurity",
    "OnlineBackup",
    "DeviceProtection",
    "TechSupport"
]


def load_model():
    """Load the trained customer churn prediction pipeline."""
    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

    return joblib.load(MODEL_PATH)


model = load_model()


def engineer_features(customer_data):
    """Generate engineered features from raw customer information."""

    customer_df = pd.DataFrame([customer_data])

    tenure = customer_df["tenure"].iloc[0]
    total_charges = customer_df["TotalCharges"].iloc[0]

    # Generate tenure group
    customer_df["TenureGroup"] = pd.cut(
        customer_df["tenure"],
        bins=TENURE_BINS,
        labels=TENURE_LABELS,
        include_lowest=True
    )

    # Generate average monthly spending
    customer_df["AverageMonthlySpend"] = (
        total_charges / tenure if tenure > 0 else 0
    )

    # Count subscribed services
    customer_df["TotalServices"] = (
        customer_df[SERVICE_COLUMNS] == "Yes"
    ).sum(axis=1)

    return customer_df


def predict_churn(customer_data):
    """Predict customer churn probability and risk category."""

    customer_df = engineer_features(customer_data)

    churn_probability = model.predict_proba(customer_df)[0][1]

    churn_prediction = int(
        churn_probability >= CHURN_THRESHOLD
    )

    if churn_probability < 0.30:
        risk_category = "Low"
    elif churn_probability < 0.60:
        risk_category = "Medium"
    else:
        risk_category = "High"

    return {
        "churn_probability": round(float(churn_probability), 4),
        "churn_prediction": churn_prediction,
        "prediction_label": (
            "Likely to Churn"
            if churn_prediction == 1
            else "Likely to Stay"
        ),
        "risk_category": risk_category
    }
