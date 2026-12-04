# Day 7 – Baseline Model Development Report

## 1. Objective

The objective of Day 7 was to develop and evaluate baseline machine-learning classification models for customer churn prediction.

Three algorithms were implemented:
- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier

## 2. Dataset Information

- Dataset: IBM Telco Customer Churn
- Total records: 7,043
- Original columns: 21
- Target variable: Churn
- Input features: 22, including the three engineered features
- Training split: 80%
- Testing split: 20%
- Random state: 42
- Stratification: Enabled

## 3. Feature Engineering

The following engineered features were included:

1. TenureGroup
2. AverageMonthlySpend
3. TotalServices

The customerID identifier was excluded from the model inputs.

## 4. Data Preprocessing

The following preprocessing methods were applied:

| Method | Purpose |
|---|---|
| OneHotEncoder | Encode categorical features |
| StandardScaler | Standardize numerical features |
| ColumnTransformer | Apply transformations to feature groups |
| Pipeline | Combine preprocessing and model training |

The preprocessing transformations were fitted only on training data.

## 5. Models Developed

### 5.1 Logistic Regression
A linear classification algorithm used as the first baseline model.

### 5.2 Decision Tree Classifier
A tree-based classification algorithm that learns decision rules from customer features.

### 5.3 Random Forest Classifier
An ensemble model that combines multiple decision trees to improve predictive performance.

Class weights were balanced to account for the unequal distribution of churn and non-churn customers.

## 6. Model Evaluation

The models were evaluated using:

- Accuracy
- Precision
- Recall
- F1-score
- ROC-AUC

### Model Comparison

| Model | Accuracy | Precision | Recall | F1-score | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | [0.7331] | [0.4983] | [0.7914] | [0.6116] | [0.8420] |
| Decision Tree | [0.7360] | [0.5017] | [0.7888] | [0.6133] | [0.8065] |
| Random Forest | [0.7622] | [0.5363] | [0.7701] | [0.6323] | [0.8418] |

## 7. Confusion Matrix Analysis

Confusion matrices were generated for all three models.

The analysis considered:
- True Positives
- True Negatives
- False Positives
- False Negatives

False Negatives are particularly important because they represent customers who churned but were incorrectly predicted to stay.

## 8. ROC Curve Analysis

ROC curves were plotted to compare the ability of the three models to distinguish churned customers from retained customers.

The ROC-AUC scores were recorded for all models.

## 9. Best Baseline Model

**Model selected for further investigation:** [Actual model name]

**Reason for selection:**

[Explain the observed Recall, Precision, F1-score and ROC-AUC. Consider the trade-off between detecting churners and generating false alarms.]

This is a provisional selection based on the baseline comparison.

## 10. Model Saving

The following trained pipelines were saved using Joblib:

- logistic_regression.joblib
- decision_tree.joblib
- random_forest.joblib

Each saved pipeline includes its fitted preprocessing transformer and classifier.

## 11. Key Findings

[Add three to five observations based on the actual model results.]

## 12. Limitations

- Baseline models have not yet undergone systematic hyperparameter tuning.
- The default classification threshold of 0.5 was used.
- Model performance may improve through threshold optimization and cross-validation.
- The test set should remain reserved for final evaluation rather than repeated model selection.

## 13. Conclusion

Day 7 successfully established three baseline churn prediction models.

The models were evaluated using classification metrics, confusion matrices and ROC curves. Their trained pipelines and evaluation results were saved for subsequent model optimization.

Further validation and tuning will be performed in the next development stage.