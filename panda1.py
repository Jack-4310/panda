
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

try:
    df = pd.read_csv('iris.csv')
    print("Dataset loaded successfully.")
except FileNotFoundError:
    print("Error: File not found.")
    exit()
print("First 5 rows:")
print(df.head())
# Explore structure
print("\nDataset info:")
print(df.info())

print("\nMissing values per column:")
print(df.isnull().sum())

df_cleaned = df.dropna()

