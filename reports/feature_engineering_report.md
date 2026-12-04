# Day 5 – Feature Engineering & Preprocessing Report

## 1. Objective
To prepare the Telco Customer Churn dataset for machine-learning model development through feature engineering, target encoding, categorical encoding, numerical scaling, and train-test splitting.

## 2. Target Variable Preparation
The target variable `Churn` was converted into numerical labels:
- No = 0
- Yes = 1

The original churn distribution was preserved.

## 3. Identifier Removal
The `customerID` column was removed from the input features because it is an identifier rather than a meaningful predictive variable.

## 4. New Features Created

| Feature | Description |
|---|---|
| TenureGroup | Groups customers according to their tenure |
| AverageMonthlySpend | Calculates average historical monthly spending |
| TotalServices | Counts four subscribed customer services |

### Tenure Groups
- 0–12 Months
- 13–24 Months
- 25–48 Months
- 49–72 Months

### TotalServices
Counts subscriptions to:
- OnlineSecurity
- OnlineBackup
- DeviceProtection
- TechSupport

## 5. Categorical and Numerical Features

Categorical features were identified using Pandas data types and prepared for One-Hot Encoding.

Numerical features were prepared for standardization.

Special categories such as `No internet service` and `No phone service` were preserved.

## 6. Preprocessing Techniques

| Technique | Purpose |
|---|---|
| OneHotEncoder | Converts categorical variables into numerical features |
| StandardScaler | Standardizes numerical features |
| ColumnTransformer | Applies transformations to appropriate columns |
| train_test_split | Separates training and testing data |

The encoder and scaler were fitted only on training data to prevent data leakage.

## 7. Train-Test Split

- Training data: 80%
- Testing data: 20%
- Random state: 42
- Stratification: Enabled

## 8. Data Validation

The processed training and testing datasets were checked for:
- Missing values
- Infinite values
- Feature dimensions
- Target distribution

## 9. Conclusion

Feature engineering and preprocessing were completed successfully. The dataset is now prepared for machine-learning model development.

The processed data and fitted preprocessing transformer will be used in subsequent modeling steps. Model performance and feature usefulness will be evaluated in later stages.
