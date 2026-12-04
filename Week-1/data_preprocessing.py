
# Week 1: Data Preprocessing
# Yuva Intern - Machine Learning Internship

import numpy as np
import pandas as pd

# Create a sample dataset
data = {
    "Name": ["Arun", "Priya", "Rahul", "Divya", "John"],
    "Age": [21, 22, np.nan, 23, 21],
    "Marks": [85, 90, 78, np.nan, 88],
    "Department": ["EEE", "CSE", "ECE", "EEE", "CSE"]
}

# Convert data into DataFrame
df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# Handle missing values
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())

print("\nDataset after handling missing values:")
print(df)

# Display statistical information
print("\nDataset Description:")
print(df.describe())

# Save cleaned dataset
df.to_csv("cleaned_dataset.csv", index=False)

print("\nCleaned dataset saved successfully!")
