# Day 6 – Feature Selection & Statistical Analysis Report

## 1. Objective
To identify useful predictive features, analyze relationships between variables, detect redundancy, and prepare candidate features for customer churn prediction.

## 2. Dataset
- Dataset: IBM Telco Customer Churn
- Original records: 7,043
- Original columns: 21
- Target variable: Churn
- Training/testing split: 80:20

## 3. Feature Engineering
The following additional features were created:
- TenureGroup
- AverageMonthlySpend
- TotalServices

## 4. Correlation Analysis
Pearson correlation was used to investigate relationships between numerical features.

**Highly correlated feature pairs:**

[Insert actual results from high_correlation_pairs.csv]

## 5. Numerical Statistical Analysis
The Mann–Whitney U test was used to compare numerical feature distributions between churned and retained customers.

**Significant numerical features (p < 0.05):**

[Insert actual results]

## 6. Categorical Statistical Analysis
The Chi-Square Test of Independence and Cramér's V were used to evaluate categorical feature associations with churn.

**Significant categorical features (p < 0.05):**

[Insert actual results]

## 7. Random Forest Feature Importance
A Random Forest classifier with 300 estimators was trained on the training dataset for preliminary feature ranking.

**Top 10 features:**

[Insert actual top 10 features and importance scores]

## 8. Feature Selection Comparison
Statistical significance, feature importance, correlation, and business relevance were considered together to identify preliminary candidate features.

**Preliminary candidate features:**

[Insert actual results]

## 9. Key Findings
[Write three to five observations based on your actual analysis.]

## 10. Conclusion
Day 6 completed the initial feature-selection and statistical-analysis process. The results provide a preliminary feature shortlist for subsequent model development.

Final feature selection will be validated using model performance and appropriate evaluation techniques.