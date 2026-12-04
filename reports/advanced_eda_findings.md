# ChurnGuard AI – Day 4: Advanced EDA Findings

## 1. Customer Tenure Analysis

Customers were divided into four tenure groups:

| Tenure Group | Churn Rate |
|---|---:|
| 0–12 Months | 47.44% |
| 13–24 Months | 28.71% |
| 25–48 Months | 20.39% |
| 49–72 Months | 9.51% |

**Finding:** New customers have the highest churn rate. Churn generally decreases as customer tenure increases.

## 2. Contract Type and Tenure Analysis

Month-to-month customers consistently showed higher churn across all tenure groups.

The highest observed churn rate was 51.35% among month-to-month customers in the 0–12 month tenure group.

**Finding:** Contract type and tenure are important candidate churn predictors.

## 3. Customer Service Usage Analysis

| Service | Without Service | With Service |
|---|---:|---:|
| OnlineSecurity | 41.77% | 14.61% |
| OnlineBackup | 39.93% | 21.53% |
| DeviceProtection | 39.13% | 22.50% |
| TechSupport | 41.64% | 15.17% |
| StreamingTV | 33.52% | 30.07% |
| StreamingMovies | 33.68% | 29.94% |

**Finding:** Customers without OnlineSecurity and TechSupport have substantially higher churn rates.

## 4. Demographic Analysis

| Feature | Group | Churn Rate |
|---|---|---:|
| Gender | Female | 26.92% |
| Gender | Male | 26.16% |
| SeniorCitizen | Yes | 41.68% |
| SeniorCitizen | No | 23.61% |
| Partner | No | 32.96% |
| Partner | Yes | 19.66% |
| Dependents | No | 31.28% |
| Dependents | Yes | 15.45% |

**Finding:** SeniorCitizen, Partner and Dependents show noticeable churn differences. Gender shows relatively little difference.

## 5. Combined Feature Analysis

The combination of Contract Type and OnlineSecurity revealed:

- Month-to-month customers without OnlineSecurity: 51.05% churn.
- Month-to-month customers with OnlineSecurity: 29.58% churn.
- Two-year customers generally showed the lowest churn rates.

**Finding:** Combining customer characteristics can reveal additional patterns useful for retention analysis.

## 6. Candidate Churn Indicators

The following features will be considered during model development:

- Contract
- Tenure
- OnlineSecurity
- TechSupport
- PaymentMethod
- SeniorCitizen
- Partner
- Dependents
- MonthlyCharges

These are candidate predictors identified through exploratory analysis, not a confirmed feature-importance ranking.

## 7. Business Recommendations

1. Strengthen onboarding and engagement for new customers.
2. Investigate retention strategies for month-to-month customers.
3. Review customer experiences involving OnlineSecurity and TechSupport.
4. Investigate the higher churn observed among electronic check users.
5. Consider additional support for customer groups with higher observed churn.

## 8. Conclusion

Advanced EDA identified several customer characteristics and service patterns associated with churn. These findings will guide feature engineering, model development and customer retention analysis in ChurnGuard AI.

**Note:** Exploratory associations do not establish causation. Model validation is required before using these features for operational decisions.