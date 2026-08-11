import pandas as pd

df = pd.read_csv("dataset/Training.csv")

print("First 5 rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDisease Count:")
print(df["prognosis"].value_counts())