import os
import pandas as pd
import joblib

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

X_train = pd.read_csv(os.path.join(BASE_DIR, "X_train.csv"))

symptoms = list(X_train.columns)

joblib.dump(symptoms, os.path.join(BASE_DIR, "symptoms.pkl"))

print("Number of symptoms:", len(symptoms))
print("\nSymptoms saved successfully!")

print("\nFirst 10 symptoms:")
print(symptoms[:10])