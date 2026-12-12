
import streamlit as st

from src.predict import predict_churn
from src.recommendations import generate_recommendations


# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="ChurnGuard AI",
    page_icon="📊",
    layout="wide"
)


# --------------------------------------------------
# Application Header
# --------------------------------------------------

st.title("📊 ChurnGuard AI")
st.subheader("Customer Churn Prediction & Retention System")

st.write(
    "Analyze customer information, predict churn risk, "
    "and generate actionable retention recommendations."
)

st.divider()


# --------------------------------------------------
# Customer Input Form
# --------------------------------------------------

st.header("Customer Information")

with st.form("customer_form"):

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Personal Information")

        gender = st.selectbox(
            "Gender",
            ["Male", "Female"]
        )

        senior_citizen = st.selectbox(
            "Senior Citizen",
            [0, 1],
            format_func=lambda x: "Yes" if x == 1 else "No"
        )

        partner = st.selectbox(
            "Has Partner?",
            ["Yes", "No"]
        )

        dependents = st.selectbox(
            "Has Dependents?",
            ["Yes", "No"]
        )

        tenure = st.slider(
            "Tenure (Months)",
            min_value=0,
            max_value=72,
            value=12
        )

    with col2:

        st.subheader("Billing Information")

        contract = st.selectbox(
            "Contract",
            ["Month-to-month", "One year", "Two year"]
        )

        paperless_billing = st.selectbox(
            "Paperless Billing",
            ["Yes", "No"]
        )

        payment_method = st.selectbox(
            "Payment Method",
            [
                "Electronic check",
                "Mailed check",
                "Bank transfer (automatic)",
                "Credit card (automatic)"
            ]
        )

        monthly_charges = st.number_input(
            "Monthly Charges",
            min_value=0.0,
            value=60.0,
            step=1.0
        )

        total_charges = st.number_input(
            "Total Charges",
            min_value=0.0,
            value=720.0,
            step=10.0
        )

    st.divider()

    st.subheader("Subscribed Services")

    col3, col4 = st.columns(2)

    with col3:

        phone_service = st.selectbox(
            "Phone Service",
            ["Yes", "No"]
        )

        multiple_lines = st.selectbox(
            "Multiple Lines",
            ["Yes", "No", "No phone service"]
        )

        internet_service = st.selectbox(
            "Internet Service",
            ["DSL", "Fiber optic", "No"]
        )

        online_security = st.selectbox(
            "Online Security",
            ["Yes", "No", "No internet service"]
        )

        online_backup = st.selectbox(
            "Online Backup",
            ["Yes", "No", "No internet service"]
        )

    with col4:

        device_protection = st.selectbox(
            "Device Protection",
            ["Yes", "No", "No internet service"]
        )

        tech_support = st.selectbox(
            "Tech Support",
            ["Yes", "No", "No internet service"]
        )

        streaming_tv = st.selectbox(
            "Streaming TV",
            ["Yes", "No", "No internet service"]
        )

        streaming_movies = st.selectbox(
            "Streaming Movies",
            ["Yes", "No", "No internet service"]
        )

    submitted = st.form_submit_button(
        "Predict Customer Churn",
        type="primary",
        use_container_width=True
    )


# --------------------------------------------------
# Prediction and Recommendations
# --------------------------------------------------

if submitted:

    customer_data = {
        "gender": gender,
        "SeniorCitizen": senior_citizen,
        "Partner": partner,
        "Dependents": dependents,
        "tenure": tenure,
        "PhoneService": phone_service,
        "MultipleLines": multiple_lines,
        "InternetService": internet_service,
        "OnlineSecurity": online_security,
        "OnlineBackup": online_backup,
        "DeviceProtection": device_protection,
        "TechSupport": tech_support,
        "StreamingTV": streaming_tv,
        "StreamingMovies": streaming_movies,
        "Contract": contract,
        "PaperlessBilling": paperless_billing,
        "PaymentMethod": payment_method,
        "MonthlyCharges": monthly_charges,
        "TotalCharges": total_charges
    }

    try:

        prediction = predict_churn(customer_data)

        recommendations = generate_recommendations(
            customer_data,
            prediction
        )

        st.divider()
        st.header("Prediction Results")

        col5, col6, col7 = st.columns(3)

        with col5:
            st.metric(
                "Churn Probability",
                f"{prediction['churn_probability'] * 100:.2f}%"
            )

        with col6:
            st.metric(
                "Prediction",
                prediction["prediction_label"]
            )

        with col7:
            st.metric(
                "Risk Category",
                prediction["risk_category"]
            )

        probability = prediction["churn_probability"]

        st.write("### Churn Probability Indicator")

        st.progress(probability)

        if prediction["risk_category"] == "High":
            st.error("High Risk: Immediate retention attention recommended.")

        elif prediction["risk_category"] == "Medium":
            st.warning("Medium Risk: Proactive customer engagement recommended.")

        else:
            st.success("Low Risk: Continue regular customer engagement.")

        st.subheader("Retention Recommendations")

        for recommendation in recommendations:
            st.write(f"• {recommendation}")

    except Exception as error:

        st.error(f"Prediction failed: {error}")


# --------------------------------------------------
# Footer
# --------------------------------------------------

st.divider()

st.caption(
    "ChurnGuard AI | Machine Learning Capstone Project"
)
