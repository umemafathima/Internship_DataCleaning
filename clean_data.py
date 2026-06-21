import pandas as pd

# Read dataset
df = pd.read_csv("food_coded.csv")

# Basic information
print("\nDataset Information:")
print(df.info())

print("\nShape of Dataset:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)
import pandas as pd

# Read dataset
df = pd.read_csv("food_coded.csv")

# Count missing values
print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())
print("\nMissing Values (Sorted):")
print(
    df.isnull().sum().sort_values(
        ascending=False
    )
)

# Create copy for cleaning
clean_df = df.copy()

print("\nCopy created successfully")

# Fill missing values

for column in clean_df.columns:

    if clean_df[column].dtype == "object":
        
        clean_df[column] = clean_df[column].fillna("Unknown")

    else:
        
        clean_df[column] = clean_df[column].fillna(
            clean_df[column].mean()
        )

print("\nMissing values handled")

print("\nRemaining Missing Values:")
print(clean_df.isnull().sum())

print("\nData Types After Cleaning:")
print(clean_df.dtypes)

# Convert GPA and weight to numeric

clean_df["GPA"] = pd.to_numeric(
    clean_df["GPA"],
    errors="coerce"
)

clean_df["weight"] = pd.to_numeric(
    clean_df["weight"],
    errors="coerce"
)

print("\nConverted GPA and weight")
print("\nCheck Data Types:")
print(clean_df[["GPA", "weight"]].dtypes)
# Save cleaned dataset

clean_df.to_csv(
    "food_coded_cleaned.csv",
    index=False
)

print("\nCleaned dataset saved successfully")