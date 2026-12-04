# Dataset Requirements

## Project
ChurnGuard AI – Customer Churn Prediction & Retention System

## Dataset Requirements

1. The dataset must contain customer-level records.
2. It must include a clearly defined churn target variable.
3. It should contain customer demographics or account information.
4. It should include subscription or contract details.
5. It should include billing or payment information.
6. It should include customer usage or service interaction information.
7. It should have sufficient records for training and testing.
8. It should be suitable for classification using machine learning.

## Target Variable

Churn:
- 1 or Yes: Customer has churned.
- 0 or No: Customer has not churned.

## Dataset Evaluation Criteria

- Number of records
- Number of features
- Missing values
- Duplicate records
- Class distribution
- Feature relevance
- Data quality

## Selected Dataset

Dataset Name: IBM Telco Customer Churn

Source: Kaggle

File Name: WA_Fn-UseC_-Telco-Customer-Churn.csv

Dataset Shape:
- Total Records: 7,043
- Total Columns: 21
- Input Features: 20
- Target Variable: Churn

Target Classes:
- Yes: Customer churned
- No: Customer did not churn

Initial Observations:
1. Dataset loaded successfully using Pandas.
2. CustomerID is an identifier.
3. TotalCharges requires numeric validation.
4. Categorical encoding will be required.
5. Missing values, duplicates, and class distribution require further investigation.

## Initial Data Quality Assessment

### Dataset Quality
- Missing Values: 0
- Duplicate Rows: 0
- Total Records: 7,043
- Total Columns: 21

### Churn Distribution

| Churn Status | Customers | Percentage |
|---|---:|---:|
| No | 5,174 | 73.46% |
| Yes | 1,869 | 26.54% |

### Key Findings

1. No missing values were detected.
2. No duplicate records were detected.
3. The dataset contains moderate class imbalance.
4. Churned customers represent 26.54% of the dataset.
5. Recall, Precision and F1-score will be important
   evaluation metrics.

### Next Steps
- Validate data types.
- Investigate TotalCharges.
- Perform exploratory data analysis.

## TotalCharges Investigation

### Finding
- TotalCharges data type: String
- Non-numeric values detected: 11
- All 11 records have blank TotalCharges values.
- All 11 records have tenure = 0.
- All 11 records have Churn = No.

### Interpretation
These records appear to represent newly joined customers
who have not accumulated any total charges.

### Cleaning Decision
- Preserve all 11 customer records.
- Convert blank TotalCharges values to missing values.
- Replace missing TotalCharges values with 0.
- Convert TotalCharges into a numeric data type.

### Reason
Deleting valid customer records could result in
unnecessary information loss.


## Data Cleaning and Validation

### Cleaning Operations
1. Loaded the original CSV using Pandas.
2. Created a separate copy of the dataset.
3. Identified 11 blank TotalCharges values.
4. Converted blank strings into missing values.
5. Converted TotalCharges into float64.
6. Replaced missing TotalCharges values with 0.
7. Saved the cleaned dataset.

### Processed Dataset
File: data/processed/cleaned_telco_churn.csv

### Final Validation Results

| Validation | Result |
|---|---:|
| Records | 7,043 |
| Columns | 21 |
| Missing Values | 0 |
| Duplicate Rows | 0 |
| TotalCharges Data Type | float64 |
| Churn - No | 5,174 |
| Churn - Yes | 1,869 |

### Conclusion
The cleaned dataset passed all validation checks.
All customer records were preserved, and the original
raw dataset remains unchanged.