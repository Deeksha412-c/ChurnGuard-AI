# ChurnGuard AI – Business Problem and Solution Report

## 1. Executive Summary

Customer churn is a significant challenge for subscription-based businesses. Identifying customers who are likely to discontinue services can help businesses take preventive action and improve customer retention.

ChurnGuard AI is a machine learning-based customer churn prediction and retention recommendation system. It analyzes customer demographics, subscription information, service usage, and billing characteristics to estimate churn probability.

The system combines predictive analytics with actionable business recommendations through a FastAPI REST API and an interactive Streamlit application.

## 2. Business Problem

Subscription-based businesses often face difficulty identifying customers who may discontinue their services.

Traditional retention approaches may rely on customer complaints or cancellation requests. By that stage, the opportunity to prevent churn may already be limited.

Businesses need a proactive approach that can:

- Identify customers at risk of leaving.
- Understand characteristics associated with churn.
- Prioritize retention efforts.
- Support data-driven customer engagement.

## 3. Project Objectives

The primary objectives are:

1. Analyze historical customer churn data.
2. Identify customer characteristics associated with churn.
3. Develop a machine learning classification model.
4. Estimate individual customer churn probability.
5. Categorize customers according to risk.
6. Generate practical retention recommendations.
7. Provide an accessible interface for predictions.

## 4. Dataset Overview

The project uses the IBM Telco Customer Churn dataset.

| Attribute | Description |
|---|---|
| Total records | 7,043 |
| Original columns | 21 |
| Churned customers | 1,869 |
| Retained customers | 5,174 |
| Target variable | Churn |

The dataset contains demographic information, customer tenure, contract type, subscribed services, payment methods, and billing information.

## 5. Exploratory Data Analysis Findings

The analysis identified several important relationships:

### Contract Type

Month-to-month customers had a churn rate of approximately 42.71%, compared with 11.27% for one-year contracts and 2.83% for two-year contracts.

### Customer Tenure

Customers with shorter tenure were more likely to churn.

| Tenure Group | Churn Rate |
|---|---:|
| 0–12 months | 47.44% |
| 13–24 months | 28.71% |
| 25–48 months | 20.39% |
| 49–72 months | 9.51% |

### Internet Service

Fiber optic customers had a churn rate of approximately 41.89%, compared with 18.96% for DSL customers.

### Additional Observations

- Electronic check users had the highest churn rate among payment methods.
- Customers without Online Security or Tech Support showed higher churn rates.
- Senior citizens had a higher observed churn rate than non-senior customers.

These are associations in the dataset, not proof of causal relationships.

## 6. Proposed Solution

ChurnGuard AI provides an end-to-end predictive solution.

### Data Processing

Customer data is cleaned, transformed, and prepared for machine learning.

### Predictive Modeling

A Random Forest classifier estimates the probability that a customer will churn.

### Risk Classification

Customers are classified into:

- Low Risk
- Medium Risk
- High Risk

### Retention Recommendations

The system generates rule-based recommendations based on predicted risk and customer characteristics.

### Application Interface

Streamlit provides an interactive web application, while FastAPI exposes prediction functionality through REST endpoints.

## 7. Model Performance

The selected Random Forest model was evaluated on a held-out test dataset.

| Metric | Result |
|---|---:|
| Accuracy | 74.59% |
| Precision | 51.35% |
| Recall | 81.28% |
| F1 Score | 62.94% |
| ROC-AUC | 84.27% |

The selected threshold of 0.4536 prioritizes detecting churners while balancing precision and recall.

## 8. Business Value

Potential business benefits include:

- Earlier identification of customers at risk.
- Better prioritization of retention campaigns.
- More targeted customer engagement.
- Improved use of customer analytics.
- A repeatable framework for churn monitoring.

Actual improvements in retention and revenue would need to be measured through real-world deployment and controlled retention experiments.

## 9. Limitations

- The model is trained on one historical telecom dataset.
- Predictions may not generalize to other industries.
- Recommendations are based on predefined business rules.
- Model outputs are estimates, not guarantees.
- The project has not established actual financial savings or churn reduction.

## 10. Conclusion

ChurnGuard AI demonstrates how machine learning can support proactive customer retention.

By combining data analysis, predictive modeling, risk classification, and recommendation generation, the project provides a practical foundation for data-driven customer churn management.