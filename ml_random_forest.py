import os
import pandas as pd
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load preprocessed data
X_train = pd.read_csv(os.path.join(BASE_DIR, "X_train.csv"))
X_test = pd.read_csv(os.path.join(BASE_DIR, "X_test.csv"))

y_train = pd.read_csv(os.path.join(BASE_DIR, "y_train.csv"))["prognosis"]
y_test = pd.read_csv(os.path.join(BASE_DIR, "y_test.csv"))["prognosis"]

# Create Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Train model
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)

print("================================")
print("Random Forest Results")
print("================================")

print("Accuracy:", accuracy)
print("Accuracy (%):", accuracy * 100)

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# Save model
joblib.dump(model, os.path.join(BASE_DIR, "random_forest.pkl"))

print("\nRandom Forest model saved successfully!")