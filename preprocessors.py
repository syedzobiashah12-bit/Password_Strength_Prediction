import pandas as pd

data = pd.read_csv("Dataset/Password_data.csv")

print("FIRST 5 ROWS")
print(data.head())

print("\nDATASET SHAPE")
print(data.shape)

print("\nCOLUMN NAMES")
print(data.columns)

print("\nMISSING VALUES")
print(data.isnull().sum())

print("\nSTRENGTH DISTRIBUTION")
print(data["strength"].value_counts())
