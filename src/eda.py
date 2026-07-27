import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create plots folder if it doesn't exist
os.makedirs("images/plots", exist_ok=True)

# Load cleaned dataset
data = pd.read_csv("datasets/processed/diabetes_cleaned.csv")

# -----------------------------
# 1. Diabetes Count Plot
# -----------------------------
plt.figure(figsize=(6,4))
sns.countplot(x="Outcome", data=data)
plt.title("Diabetes Distribution")
plt.savefig("images/plots/diabetes_distribution.png")
plt.close()

# -----------------------------
# 2. Age Distribution
# -----------------------------
plt.figure(figsize=(6,4))
sns.histplot(data["Age"], bins=20, kde=True)
plt.title("Age Distribution")
plt.savefig("images/plots/age_distribution.png")
plt.close()

# -----------------------------
# 3. Glucose Distribution
# -----------------------------
plt.figure(figsize=(6,4))
sns.histplot(data["Glucose"], bins=20, kde=True)
plt.title("Glucose Distribution")
plt.savefig("images/plots/glucose_distribution.png")
plt.close()

# -----------------------------
# 4. BMI Distribution
# -----------------------------
plt.figure(figsize=(6,4))
sns.histplot(data["BMI"], bins=20, kde=True)
plt.title("BMI Distribution")
plt.savefig("images/plots/bmi_distribution.png")
plt.close()

# -----------------------------
# 5. Correlation Heatmap
# -----------------------------
plt.figure(figsize=(10,8))
sns.heatmap(data.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.savefig("images/plots/correlation_heatmap.png")
plt.close()

print("EDA Completed Successfully!")
print("Graphs saved in images/plots/")
