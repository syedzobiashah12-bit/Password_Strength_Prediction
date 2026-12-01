import pandas as pd

# Load only required columns
data = pd.read_csv(
    "Dataset/Password_data.csv",
    usecols=["password", "strength"],
    dtype={"password": "string"},
    low_memory=False
)

# Clean strength column
data["strength"] = pd.to_numeric(data["strength"], errors="coerce")

# Remove invalid and missing values
data = data.dropna(subset=["password", "strength"])

# Keep only valid strength labels
data = data[data["strength"].isin([0, 1, 2])]

# Remove duplicate rows
data = data.drop_duplicates()

print("CLEANED DATASET SHAPE:")
print(data.shape)

print("\nSTRENGTH DISTRIBUTION:")
print(data["strength"].value_counts())

print("\nMISSING VALUES:")
print(data.isnull().sum())

# Save cleaned data
data.to_csv("Dataset/cleaned_data.csv", index=False)

print("\nCleaned dataset saved successfully!")