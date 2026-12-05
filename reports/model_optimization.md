# Day 8: Model Optimization & Hyperparameter Tuning

## 1. Objective

The objective of Day 8 was to optimize the baseline machine learning models developed on Day 7 using hyperparameter tuning and cross-validation.

The primary objective was to improve churn detection while maintaining a reasonable balance between precision and recall.

## 2. Dataset and Methodology

- Dataset: IBM Telco Customer Churn
- Total records: 7,043
- Training records: 5,634
- Testing records: 1,409
- Train-test split: 80:20
- Random state: 42
- Stratification: Enabled
- Cross-validation: 5-fold StratifiedKFold

The test dataset was kept separate during hyperparameter tuning to evaluate model generalization.

## 3. Models Optimized

Three classification algorithms were optimized:

1. Logistic Regression
2. Random Forest
3. Decision Tree

GridSearchCV was used with recall as the refitting metric.

## 4. Hyperparameter Tuning Results

### Logistic Regression

Best parameters:
- C: 10
- Class weight: balanced
- Penalty: l1
- Solver: liblinear

Best cross-validation recall: 79.80%

### Random Forest

Best parameters:
- Number of estimators: 200
- Maximum depth: 10
- Minimum samples split: 2
- Minimum samples leaf: 5

Best cross-validation recall: 76.86%

### Decision Tree

Best parameters:
- Maximum depth: 3
- Minimum samples split: 2
- Minimum samples leaf: 2

Best cross-validation recall: 77.59%

## 5. Optimized Cross-Validation Comparison

| Model | Precision | Recall | F1 | ROC-AUC |
|---|---:|---:|---:|---:|
| Logistic Regression | 0.5199 | 0.7980 | 0.6294 | 0.8458 |
| Random Forest | 0.5328 | 0.7686 | 0.6292 | 0.8473 |
| Decision Tree | 0.5162 | 0.7759 | 0.6194 | 0.8151 |

## 6. Final Test-Set Evaluation

| Model | Accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Random Forest | 0.7559 | 0.5269 | 0.7861 | 0.6309 | 0.8427 |
| Logistic Regression | 0.7324 | 0.4975 | 0.7834 | 0.6085 | 0.8411 |
| Decision Tree | 0.7459 | 0.5140 | 0.7834 | 0.6208 | 0.8144 |

## 7. Confusion Matrix Analysis

| Model | TN | FP | FN | TP |
|---|---:|---:|---:|---:|
| Logistic Regression | 739 | 296 | 81 | 293 |
| Random Forest | 771 | 264 | 80 | 294 |
| Decision Tree | 758 | 277 | 81 | 293 |

Random Forest correctly identified 294 out of 374 customers who actually churned.

It produced 80 false negatives and 264 false positives.

## 8. Final Model Selection

Random Forest was selected as the final candidate based on its test-set performance.

Reasons:

- Highest test precision among the three models.
- Highest test recall.
- Highest test F1-score.
- Highest test ROC-AUC.
- Lowest false-negative count.
- Lowest false-positive count.

The model achieved 78.61% recall, which is close to the initial target of 80%, but does not fully meet it.

## 9. Model Saving

The optimized models were saved using Joblib.

Final selected model:

`models/final_churn_model.joblib`

The model was successfully loaded and tested with sample predictions.

## 10. Key Learnings

- Hyperparameter tuning helps improve model performance.
- Stratified cross-validation provides a more reliable performance estimate.
- Recall is important in customer churn prediction because missed churners represent potential lost customers.
- Precision matters because unnecessary retention campaigns can increase business costs.
- Test-set evaluation provides an independent assessment of generalization.
- A model should be selected using multiple metrics and business requirements rather than accuracy alone.

## 11. Conclusion

Day 8 successfully completed model optimization, hyperparameter tuning, cross-validation comparison, final test evaluation, confusion matrix analysis, and final candidate selection.

Random Forest was selected as the strongest candidate for the ChurnGuard AI customer churn prediction system.

Further improvements may include classification threshold analysis, model explainability, and deployment preparation.