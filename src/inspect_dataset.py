import pandas as pd
from pathlib import Path

# Define dataset path
file_path = Path("C:\\Users\\HP\\OneDrive\\文档\\GitHub\\internship\\week_12\\ChurnGuard-AI\\data\\raw\\WA_Fn-UseC_-Telco-Customer-Churn.csv")

# Check whether the file exists
if file_path.exists():

    print("Dataset found successfully!")

    # Load dataset
    df = pd.read_csv(file_path)

    # Display basic information
    print("\nDataset Shape:")
    print(df.shape)

    print("\nFirst 5 Rows:")
    print(df.head())

    print("\nColumn Names:")
    print(df.columns.tolist())

    # 1. Check missing values
    print("\nMissing Values:")
    print(df.isnull().sum())

    # 2. Check duplicate records
    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

    # 3. Check churn distribution
    print("\nChurn Distribution:")
    print(df["Churn"].value_counts())

    # 4. Check churn percentages
    print("\nChurn Percentage:")
    print(
        df["Churn"].value_counts(normalize=True) * 100
    )

    # 5. Inspect data types
    print("\nColumn Data Types:")
    print(df.dtypes)

    # 6. Inspect TotalCharges specifically
    print("\nTotalCharges Data Type:")
    print(df["TotalCharges"].dtype)

    # 7. Display TotalCharges information
    print("\nTotalCharges Sample Values:")
    print(df["TotalCharges"].head(10).tolist())

    # 8. Check non-numeric TotalCharges values
    numeric_charges = pd.to_numeric(
    df["TotalCharges"],
    errors="coerce"
    )

    print("\nNon-Numeric TotalCharges Count:")
    print(numeric_charges.isnull().sum())

    # Identify non-numeric TotalCharges records

    numeric_charges = pd.to_numeric(
        df["TotalCharges"],
        errors="coerce"
    )

    invalid_charges = df[numeric_charges.isnull()]

    print("\nInvalid TotalCharges Records:")

    print(
        invalid_charges[
            ["customerID", "tenure", "TotalCharges", "Churn"]
        ]
    )

    print("\nNumber of Invalid Records:")
    print(len(invalid_charges))

else:
    print("Dataset not found. Check the file path.")