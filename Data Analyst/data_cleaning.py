
import pandas as pd

# Load dataset
df = pd.read_csv("Mall_Customers.csv")

print("Original Dataset Shape:", df.shape)

# 1. Handle missing values
df = df.dropna()

# 2. Remove duplicate records
df = df.drop_duplicates()

# 3. Standardize column names
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
    .str.replace(r"[^\w]", "", regex=True)
)

# 4. Standardize gender values
df["gender"] = df["gender"].str.strip().str.title()

# 5. Check and convert data types
df["customerid"] = df["customerid"].astype(int)
df["age"] = df["age"].astype(int)
df["annual_income_k"] = df["annual_income_k"].astype(int)
df["spending_score_1100"] = df["spending_score_1100"].astype(int)

# 6. Save cleaned dataset
df.to_csv("Mall_Customers_Cleaned.csv", index=False)

# 7. Display cleaned data
print("\n--- Cleaned Dataset ---")
print(df.head())

print("\n--- Final Dataset Information ---")
print(df.info())

print("\n--- Final Missing Values ---")
print(df.isnull().sum())

print("\nCleaned dataset saved successfully!")

# 8. Verify cleaned dataset
cleaned_df = pd.read_csv("Mall_Customers_Cleaned.csv")

print("\n--- Final Data Quality Check ---")
print("Total Rows:", cleaned_df.shape[0])
print("Total Columns:", cleaned_df.shape[1])
print("Missing Values:", cleaned_df.isnull().sum().sum())
print("Duplicate Rows:", cleaned_df.duplicated().sum())

print("\n--- Final Column Names ---")
print(cleaned_df.columns.tolist())