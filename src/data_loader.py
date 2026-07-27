import pandas as pd

# Load dataset
data = pd.read_csv("datasets/raw/diabetes.csv")

# Display first 5 rows
print("First 5 Rows:")
print(data.head())

# Dataset information
print("\nDataset Info:")
print(data.info())

# Shape of dataset
print("\nDataset Shape:")
print(data.shape)

# Check missing values
print("\nMissing Values:")
print(data.isnull().sum())
