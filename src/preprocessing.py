import pandas as pd

# Load dataset
data = pd.read_csv("datasets/raw/diabetes.csv")

# Columns where 0 means missing value
columns = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"]

print("===== Hidden Missing Values Before Cleaning =====")

for column in columns:
    print(f"{column}: {(data[column] == 0).sum()}")

# Replace 0 with NaN
data[columns] = data[columns].replace(0, pd.NA)

# Fill missing values with median
for column in columns:
    median = data[column].median()
    data[column] = data[column].fillna(median)

print("\n===== Hidden Missing Values After Cleaning =====")

for column in columns:
    print(f"{column}: {(data[column] == 0).sum()}")

# Save cleaned dataset
data.to_csv("datasets/processed/diabetes_cleaned.csv", index=False)

print("\nCleaned dataset saved successfully!")
