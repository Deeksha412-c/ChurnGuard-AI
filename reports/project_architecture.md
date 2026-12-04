
# ChurnGuard AI
## Project Architecture and Workflow

### 1. Architecture Overview

ChurnGuard AI follows an end-to-end machine learning architecture that transforms raw customer data into actionable churn predictions.

### 2. Workflow Components

1. Data Collection
   - Obtain customer churn dataset.
   - Store raw customer records.

2. Data Cleaning and Validation
   - Check missing values.
   - Identify duplicate records.
   - Validate data types.

3. Exploratory Data Analysis
   - Analyze customer characteristics.
   - Identify churn patterns.
   - Generate visualizations.

4. Data Preprocessing
   - Handle categorical variables.
   - Scale numerical features where required.
   - Perform feature engineering.

5. Model Development
   - Train classification algorithms.
   - Compare model performance.
   - Tune hyperparameters.

6. Model Evaluation
   - Evaluate precision, recall and F1-score.
   - Analyze confusion matrix.
   - Evaluate ROC-AUC.

7. Model Persistence
   - Save the trained model.
   - Save the preprocessing pipeline.

8. API Development
   - Build prediction endpoints using FastAPI.
   - Validate incoming customer data.

9. Web Application
   - Build a Streamlit interface.
   - Display churn probability and risk category.
   - Display retention recommendations.

### 3. Technology Stack

Python, Pandas, NumPy, Matplotlib, Seaborn,
Scikit-learn, Joblib, FastAPI, Streamlit,
Pytest and GitHub.

### 4. Expected Output

A functional machine learning application that
predicts customer churn and supports business
retention decisions.
