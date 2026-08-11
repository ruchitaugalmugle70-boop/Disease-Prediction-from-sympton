import os
import pandas as pd
import joblib
from sklearn.preprocessing import LabelEncoder

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load datasets
train = pd.read_csv(os.path.join(BASE_DIR, "dataset", "Training.csv"))
test = pd.read_csv(os.path.join(BASE_DIR, "dataset", "Testing.csv"))

print("Original Training Shape:", train.shape)
print("Original Testing Shape:", test.shape)

# Remove unnecessary empty columns
train = train.drop(columns=["Unnamed: 133"], errors="ignore")
test = test.drop(columns=["Unnamed: 133"], errors="ignore")

# Separate features and target
X_train = train.drop("prognosis", axis=1)
y_train = train["prognosis"]

X_test = test.drop("prognosis", axis=1)
y_test = test["prognosis"]

# Encode disease names into numbers
encoder = LabelEncoder()

y_train = encoder.fit_transform(y_train)
y_test = encoder.transform(y_test)

print("\nAfter Preprocessing:")
print("X_train:", X_train.shape)
print("X_test:", X_test.shape)

print("\nNumber of symptoms:", X_train.shape[1])
print("Number of diseases:", len(encoder.classes_))

print("\nDisease Classes:")
print(encoder.classes_)

# Save cleaned datasets
X_train.to_csv(os.path.join(BASE_DIR, "X_train.csv"), index=False)
X_test.to_csv(os.path.join(BASE_DIR, "X_test.csv"), index=False)

pd.DataFrame({"prognosis": y_train}).to_csv(
    os.path.join(BASE_DIR, "y_train.csv"),
    index=False
)

pd.DataFrame({"prognosis": y_test}).to_csv(
    os.path.join(BASE_DIR, "y_test.csv"),
    index=False
)

# Save label encoder
joblib.dump(encoder, os.path.join(BASE_DIR, "label_encoder.pkl"))

print("\nPreprocessing completed successfully!")