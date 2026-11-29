# Experiment 8: Data Cleaning and EDA
# Using Pandas and Matplotlib
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
#from google.colab import files
# Upload CSV file
#uploaded = files.upload()
df = pd.read_csv("experiment_8_student_performance.csv")
print("----- ORIGINAL DATASET -----")
print(df.head())
print("\nDataset Shape:", df.shape)
print("\n----- MISSING VALUES -----")
print(df.isnull().sum())
print("\nDuplicate Records:", df.duplicated().sum())
# Handle missing numerical values
num_cols = df.select_dtypes(include=np.number).columns
for col in num_cols:
 df[col] = df[col].fillna(df[col].median())