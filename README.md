# ChurnGuard AI – Customer Churn Prediction & Retention System

An end-to-end Machine Learning project that predicts customer churn, classifies customer risk, and generates actionable retention recommendations.

## Project Overview

Customer churn is a major challenge for subscription-based businesses. Losing existing customers can affect revenue, profitability, and long-term customer relationships.

ChurnGuard AI uses machine learning to identify customers who are likely to leave a service. It also provides risk classifications and retention recommendations to support proactive customer engagement.

## Business Objectives

- Predict whether a customer is likely to churn.
- Estimate customer churn probability.
- Classify customers into Low, Medium, and High risk categories.
- Identify factors associated with customer churn.
- Generate actionable retention recommendations.
- Provide an interactive interface for customer analysis.

## Key Features

- Customer churn prediction using Random Forest.
- Automated feature engineering.
- Classification threshold optimization.
- Low, Medium, and High risk classification.
- Automated retention recommendations.
- FastAPI REST API.
- Interactive Streamlit web application.
- Input validation using Pydantic.
- Automated testing using Pytest.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Model Persistence | Joblib |
| API Development | FastAPI, Uvicorn |
| Web Application | Streamlit |
| Validation | Pydantic |
| Testing | Pytest |
| Version Control | Git, GitHub |

## Dataset

**Dataset:** IBM Telco Customer Churn

**Source:** https://www.kaggle.com/datasets/blastchar/telco-customer-churn

Dataset characteristics:

- 7,043 customer records.
- 21 original columns.
- Binary target variable: Churn.
- 1,869 churned customers.
- 5,174 retained customers.

The dataset includes customer demographics, subscription services, contract details, billing information, and churn status.

## Machine Learning Workflow

1. Data collection and inspection.
2. Data cleaning and preprocessing.
3. Exploratory Data Analysis.
4. Advanced churn analysis.
5. Feature engineering.
6. Statistical feature selection.
7. Baseline model development.
8. Hyperparameter optimization.
9. Classification threshold optimization.
10. Model explainability.
11. Prediction pipeline development.
12. API and web application deployment.

## Model Development

Three classification algorithms were evaluated:

- Logistic Regression
- Decision Tree
- Random Forest

Random Forest was selected as the final model based on its overall performance and ROC-AUC results.

### Selected Model Performance

| Metric | Result |
|---|---:|
| Accuracy | 74.59% |
| Precision | 51.35% |
| Recall | 81.28% |
| F1 Score | 62.94% |
| ROC-AUC | 84.27% |

**Selected classification threshold:** 0.4536

The threshold was selected to improve churn detection while maintaining a balance between precision and recall.

### Confusion Matrix

| | Predicted Stay | Predicted Churn |
|---|---:|---:|
| Actual Stay | 747 | 288 |
| Actual Churn | 70 | 304 |

The selected threshold detected 304 churners while missing 70 actual churners in the held-out test set.

## Risk Classification

Customers are categorized using their predicted churn probability:

| Risk Category | Probability |
|---|---|
| Low | Below 30% |
| Medium | 30% to below 60% |
| High | 60% or above |

The risk category is separate from the binary churn prediction threshold.

## Retention Recommendations

The system generates recommendations based on predicted risk and customer characteristics.

Examples:

- Prioritize high-risk customers for retention outreach.
- Offer suitable long-term contract incentives.
- Promote Online Security and Technical Support services.
- Encourage automatic payment options.
- Provide additional onboarding support to new customers.

## Application Architecture

ChurnGuard AI provides two interfaces:

**Streamlit Web Application**
- Accepts customer information.
- Displays churn probability and risk category.
- Shows retention recommendations.

**FastAPI REST API**
- Exposes prediction endpoints.
- Validates customer input.
- Returns prediction and recommendation results.

Both interfaces reuse the same trained machine learning pipeline.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Deeksha412-c/ChurnGuard-AI.git
cd ChurnGuard-AI
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Run the Streamlit application

```bash
python -m streamlit run app.py
```

Open:

http://localhost:8501

### 4. Run the FastAPI application

```bash
python -m uvicorn src.api:app --reload
```

Open the Swagger interface:

http://127.0.0.1:8000/docs

### 5. Run automated tests

```bash
python -m pytest tests/ -v
```

## Project Structure

```text
ChurnGuard-AI/
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│
├── src/
│   ├── api.py
│   ├── predict.py
│   ├── recommendations.py
│   ├── clean_dataset.py
│   └── inspect_dataset.py
│
├── models/
│   ├── final_churn_model.joblib
│   └── day8_optimized/
│
├── reports/
│   ├── screenshots/
│   ├── project_charter.md
│   ├── advanced_eda_findings.md
│   ├── feature_engineering_report.md
│   ├── model_optimization_report.md
│   ├── model_explainability_report.md
│   ├── deployment_preparation.md
│   ├── api_documentation.md
│   └── streamlit_documentation.md
│
└── tests/
    ├── test_prediction.py
    └── test_api.py
```

## Testing

The project currently includes seven automated tests covering:

- Prediction feature engineering.
- Prediction output.
- Retention recommendations.
- API home endpoint.
- API health endpoint.
- API prediction endpoint.
- Invalid customer input validation.

Latest recorded test result: **7 passed, 0 failed**.

## Limitations

- The model was trained using a single Telco customer churn dataset.
- Prediction quality may vary on data from other businesses.
- Feature importance does not establish causation.
- Retention recommendations are rule-based rather than generated from measured intervention outcomes.
- Model performance should be monitored and validated before real-world business deployment.

## Future Enhancements

- Add batch customer prediction.
- Develop interactive churn analytics dashboards.
- Add customer segmentation.
- Improve recommendation personalization.
- Implement model monitoring and retraining.
- Deploy the application to a cloud platform.
- Integrate with real customer relationship management systems.

## Author

**Deeksha Kandluru**

MCA | Machine Learning & Data Analytics Project

GitHub: https://github.com/Deeksha412-c

---

*ChurnGuard AI – Turning Customer Data into Retention Insights.*