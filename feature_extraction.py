import pandas as pd
import re

# Load cleaned dataset
data = pd.read_csv("Dataset/cleaned_data.csv")

# Extract numerical features
def extract_features(password):
    password = str(password)

    return {
        "length": len(password),
        "uppercase": sum(c.isupper() for c in password),
        "lowercase": sum(c.islower() for c in password),
        "digits": sum(c.isdigit() for c in password),
        "special_chars": sum(not c.isalnum() for c in password)
    }

features = data["password"].apply(extract_features)

feature_data = pd.DataFrame(features.tolist())
feature_data["strength"] = data["strength"].values

# Save extracted features
feature_data.to_csv("Dataset/features.csv", index=False)

print("FEATURE EXTRACTION COMPLETED!")
print(feature_data.head())
print("\nFeatures dataset shape:", feature_data.shape)