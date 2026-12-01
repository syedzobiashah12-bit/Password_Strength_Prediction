import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Load extracted features
data = pd.read_csv("Dataset/features.csv")

# Separate input features and target
X = data.drop("strength", axis=1)
y = data["strength"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Train Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)

print("Training started...")
model.fit(X_train, y_train)

# Test model
predictions = model.predict(X_test)

print("\nMODEL ACCURACY:")
print(accuracy_score(y_test, predictions))

print("\nCLASSIFICATION REPORT:")
print(classification_report(y_test, predictions))

print("\nCONFUSION MATRIX:")
print(confusion_matrix(y_test, predictions))

# Save trained model
joblib.dump(model, "password_strength_model.pkl")

print("\nModel saved successfully!")