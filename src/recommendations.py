
def generate_recommendations(customer_data, prediction):
    """Generate business recommendations for a customer."""

    recommendations = []

    risk = prediction["risk_category"]

    if risk == "High":
        recommendations.append(
            "Prioritize this customer for immediate retention outreach."
        )
    elif risk == "Medium":
        recommendations.append(
            "Schedule a proactive customer satisfaction follow-up."
        )
    else:
        recommendations.append(
            "Continue regular customer engagement and monitoring."
        )

    if customer_data["Contract"] == "Month-to-month":
        recommendations.append(
            "Offer a suitable one-year or two-year contract incentive."
        )

    if customer_data["OnlineSecurity"] == "No":
        recommendations.append(
            "Consider offering an Online Security service package."
        )

    if customer_data["TechSupport"] == "No":
        recommendations.append(
            "Promote a suitable technical support package."
        )

    if customer_data["PaymentMethod"] == "Electronic check":
        recommendations.append(
            "Consider offering automatic payment options."
        )

    if customer_data["tenure"] <= 12:
        recommendations.append(
            "Provide additional onboarding support for this new customer."
        )

    return recommendations
