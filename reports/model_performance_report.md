# ChurnGuard AI – Model Performance and Evaluation Report

## 1. Introduction

This report documents the machine learning model development and evaluation process for ChurnGuard AI.

The objective is to identify customers likely to discontinue their services while maintaining a balance between precision and recall.

## 2. Dataset

- Dataset: IBM Telco Customer Churn
- Total records: 7,043
- Original features: 20 input columns and one target column
- Target variable: Churn
- Training records: 5,634
- Testing records: 1,409
- Train-test ratio: 80:20
- Random state: 42
- Stratification: Enabled

## 3. Data Preprocessing

The preprocessing workflow included:

- Conversion of TotalCharges to numeric format.
- Handling 11 blank TotalCharges values as zero.
- Removal of customerID from model inputs.
- Mapping the churn target to binary values.
- One-hot encoding of categorical features.
- Standardization of numerical features.
- Feature engineering:
  - TenureGroup
  - AverageMonthlySpend
  - TotalServices

The preprocessing pipeline was fitted on training data to prevent data leakage.

## 4. Models Evaluated

Three classification algorithms were compared:

1. Logistic Regression
2. Decision Tree
3. Random Forest

### Cross-Validation Results

Five-fold stratified cross-validation was used during model development.

| Model | Precision | Recall | F1 Score | ROC-AUC |
|---|---:|---:|---:|---:|
| Logistic Regression | 0.5199 | 0.7980 | 0.6294 | 0.8458 |
| Decision Tree | 0.5162 | 0.7759 | 0.6194 | 0.8151 |
| Random Forest | 0.5328 | 0.7686 | 0.6292 | 0.8473 |

Random Forest achieved the highest ROC-AUC, while Logistic Regression achieved the highest cross-validation recall.

Random Forest was selected for the final deployment pipeline based on its overall performance and ROC-AUC.

## 5. Hyperparameter Optimization

GridSearchCV with five-fold StratifiedKFold cross-validation was used to optimize model parameters.

The optimization considered:

- Number of estimators.
- Maximum tree depth.
- Minimum samples split.
- Minimum samples per leaf.

The selected Random Forest configuration was:

| Parameter | Value |
|---|---:|
| n_estimators | 200 |
| max_depth | 10 |
| min_samples_split | 2 |
| min_samples_leaf | 5 |

Class weighting was used to address the imbalance between churned and retained customers.

## 6. Baseline Test Performance

The selected Random Forest model was evaluated on the held-out test dataset using the default classification threshold of 0.50.

| Metric | Result |
|---|---:|
| Accuracy | 75.59% |
| Precision | 52.69% |
| Recall | 78.61% |
| F1 Score | 63.09% |
| ROC-AUC | 84.27% |

## 7. Classification Threshold Optimization

The default threshold of 0.50 was adjusted to improve churn detection.

Out-of-fold training probabilities were used to select a threshold that achieved recall of at least 80%.

The selected threshold was:

**0.4536**

This threshold provided the best F1 score among the evaluated thresholds satisfying the recall constraint.

## 8. Final Test Performance

The selected threshold was evaluated on the held-out test dataset.

| Metric | Default Threshold 0.50 | Selected Threshold 0.4536 |
|---|---:|---:|
| Accuracy | 75.59% | 74.59% |
| Precision | 52.69% | 51.35% |
| Recall | 78.61% | 81.28% |
| F1 Score | 63.09% | 62.94% |
| ROC-AUC | 84.27% | 84.27% |

The selected threshold improved recall from 78.61% to 81.28%.

## 9. Confusion Matrix Comparison

### Default Threshold: 0.50

| | Predicted Stay | Predicted Churn |
|---|---:|---:|
| Actual Stay | 771 | 264 |
| Actual Churn | 80 | 294 |

### Selected Threshold: 0.4536

| | Predicted Stay | Predicted Churn |
|---|---:|---:|
| Actual Stay | 747 | 288 |
| Actual Churn | 70 | 304 |

### Interpretation

The selected threshold:

- Detected 10 additional churners.
- Reduced false negatives from 80 to 70.
- Increased false positives from 264 to 288.
- Improved recall by approximately 2.67 percentage points.

This represents a trade-off: more churners were detected, with additional false-positive retention alerts.

## 10. Feature Importance

The top aggregated feature importance results were:

| Feature | Importance |
|---|---:|
| Contract | 0.2111 |
| tenure | 0.0865 |
| OnlineSecurity | 0.0797 |
| TotalCharges | 0.0767 |
| TenureGroup | 0.0764 |
| InternetService | 0.0676 |
| TechSupport | 0.0673 |
| AverageMonthlySpend | 0.0567 |
| MonthlyCharges | 0.0565 |
| PaymentMethod | 0.0435 |

Contract type was the most influential feature in the fitted Random Forest model.

Feature importance indicates model reliance, not causation.

## 11. Final Model Selection

The final deployed model is the optimized Random Forest pipeline.

Model artifact:

`models/final_churn_model.joblib`

Selected classification threshold:

`0.4536`

The model is integrated with the prediction module, FastAPI, and Streamlit.

## 12. Limitations

- Evaluation is based on one held-out dataset.
- Precision remains moderate, meaning some retention alerts will be false positives.
- Model performance may vary on new customer populations.
- Feature importance does not demonstrate causal effects.
- Further validation and monitoring are necessary before production use.

## 13. Conclusion

The final Random Forest model achieved 81.28% recall and 84.27% ROC-AUC on the held-out test dataset using the selected threshold.

The results demonstrate the potential of machine learning to identify customers at risk of churn and support proactive retention strategies.