import pandas as pd
from pathlib import Path

# Define file paths
raw_path = Path("C:\\Users\\HP\\OneDrive\\文档\\GitHub\\internship\\week_12\\ChurnGuard-AI\\\\data\\\\raw\\\\WA_Fn-UseC_-Telco-Customer-Churn.csv")
processed_path = Path("C:\\Users\\HP\\OneDrive\\文档\\GitHub\\internship\\week_12\\ChurnGuard-AI\\\\data\\\\processed\\\\cleaned_telco_churn.csv")

# Load original dataset
df = pd.read_csv(raw_path)

print("Original Dataset Shape:", df.shape)

# Create a separate copy
cleaned_df = df.copy()

# Convert blank strings into missing values
cleaned_df["TotalCharges"] = (
    cleaned_df["TotalCharges"].str.strip().replace("", pd.NA)
)

# Convert TotalCharges into numeric format
cleaned_df["TotalCharges"] = pd.to_numeric(
    cleaned_df["TotalCharges"],
    errors="coerce"
)

# Fill missing TotalCharges with 0
cleaned_df["TotalCharges"] = cleaned_df["TotalCharges"].fillna(0)

# Verify data type
print("\nTotalCharges Data Type:")
print(cleaned_df["TotalCharges"].dtype)

# Verify missing values
print("\nMissing TotalCharges Values:")
print(cleaned_df["TotalCharges"].isnull().sum())

# Verify zero-tenure records
print("\nZero Tenure Records:")
print(
    cleaned_df.loc[
        cleaned_df["tenure"] == 0,
        ["customerID", "tenure", "TotalCharges"]
    ]
)

# Save processed dataset
processed_path.parent.mkdir(parents=True, exist_ok=True)
cleaned_df.to_csv(processed_path, index=False)

print("\nCleaned Dataset Shape:", cleaned_df.shape)
print("\nCleaned dataset saved successfully!")


# Reload cleaned dataset for validation
verified_df = pd.read_csv(processed_path)

print("\n========== FINAL VALIDATION ==========")

print("\nDataset Shape:")
print(verified_df.shape)

print("\nMissing Values:")
print(verified_df.isnull().sum().sum())

print("\nDuplicate Rows:")
print(verified_df.duplicated().sum())

print("\nTotalCharges Data Type:")
print(verified_df["TotalCharges"].dtype)

print("\nChurn Distribution:")
print(verified_df["Churn"].value_counts())

print("\nValidation Completed!")