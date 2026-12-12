# Day 9: Threshold Optimization and Model Explainability Report

## 1. Objective

The objective of Day 9 was to optimize the classification threshold of the Random Forest churn prediction model and understand the features contributing to its predictions.

## 2. Threshold Optimization

Out-of-fold predicted probabilities were generated using 5-fold Stratified Cross-Validation on the training dataset.

The classification threshold was selected by maximizing F1-score while maintaining a minimum recall of 80%.

- Selected threshold: **0.4536**
- Selection method: Best F1-score among thresholds with recall >= 80%.

## 3. Threshold Performance Comparison

| Metric | Default Threshold (0.50) | Selected Threshold (0.4536) |
|---|---:|---:|
| Accuracy | 0.7559 | 0.7459 |
| Precision | 0.5269 | 0.5135 |
| Recall | 0.7861 | 0.8128 |
| F1-score | 0.6309 | 0.6294 |

The selected threshold improved test recall from 78.61% to 81.28%.

Precision decreased slightly from 52.69% to 51.35%. This represents a trade-off between identifying more potential churners and generating additional false-positive alerts.

## 4. Confusion Matrix Comparison

| Metric | Default Threshold | Selected Threshold |
|---|---:|---:|
| True Negatives | 771 | 747 |
| False Positives | 264 | 288 |
| False Negatives | 80 | 70 |
| True Positives | 294 | 304 |

The selected threshold identified 10 additional churners and reduced missed churn predictions by 10, while generating 24 additional false-positive alerts.

## 5. Feature Importance Analysis

Random Forest feature importance was extracted from the trained classifier and aggregated across one-hot encoded categories.

### Top 10 Important Features

| Rank | Feature | Importance |
|---:|---|---:|
| 1 | Contract | 0.211123 |
| 2 | tenure | 0.086498 |
| 3 | OnlineSecurity | 0.079704 |
| 4 | TotalCharges | 0.076742 |
| 5 | TenureGroup | 0.076399 |
| 6 | InternetService | 0.067625 |
| 7 | TechSupport | 0.067318 |
| 8 | AverageMonthlySpend | 0.056726 |
| 9 | MonthlyCharges | 0.056455 |
| 10 | PaymentMethod | 0.043501 |

### Interpretation

- Contract type was the most important feature in the Random Forest model.
- Customer tenure and tenure group were also important.
- OnlineSecurity and TechSupport contributed substantially to predictions.
- Billing-related variables and InternetService also influenced the model.
- Demographic features such as gender, Partner, Dependents and SeniorCitizen had comparatively lower importance.

Feature importance describes the model's use of variables; it does not establish causal relationships with customer churn.

## 6. Visualizations

The following visualizations were generated:

1. Precision-Recall Curve.
2. Default and selected threshold confusion matrices.
3. Top 15 encoded feature importance.
4. Top 15 aggregated feature importance.

## 7. Output Files

Saved under `reports/threshold_analysis/`:

- `threshold_comparison.csv`
- `threshold_confusion_matrices.csv`
- `selected_threshold.csv`
- `encoded_feature_importance.csv`
- `aggregated_feature_importance.csv`
- `top_15_feature_importance.png`
- `aggregated_feature_importance.png`

## 8. Conclusion

The selected threshold of 0.4536 achieved 81.28% recall on the held-out test set, exceeding the initial 80% recall target.

The threshold adjustment increased the number of correctly identified churners while introducing additional false-positive predictions.

Contract, tenure, OnlineSecurity, TotalCharges and TenureGroup were among the most influential features.

The analysis provides a foundation for developing customer risk categories and retention recommendations in the next project stages.

**Day 9 Status: Completed.**