import os
import sys
import webbrowser
from threading import Timer
from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

# Base directory for resolving relative model and data files
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# File paths
model_path = os.path.join(BASE_DIR, "random_forest.pkl")
encoder_path = os.path.join(BASE_DIR, "label_encoder.pkl")
symptoms_path = os.path.join(BASE_DIR, "symptoms.pkl")

# Load trained model, encoder, and symptoms safely
try:
    model = joblib.load(model_path)
    encoder = joblib.load(encoder_path)
    symptoms = joblib.load(symptoms_path)
except Exception as e:
    print(f"\n[ERROR] Failed to load model files from {BASE_DIR}: {e}")
    sys.exit(1)


@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    selected_symptoms = []

    if request.method == "POST":
        # Get selected symptoms from checkbox inputs
        selected_symptoms = request.form.getlist("symptoms")

        if selected_symptoms:
            # Create feature vector with 0s and 1s
            input_data = [0] * len(symptoms)
            for symptom in selected_symptoms:
                if symptom in symptoms:
                    idx = symptoms.index(symptom)
                    input_data[idx] = 1

            # Convert to pandas DataFrame with matching feature column names
            input_df = pd.DataFrame([input_data], columns=symptoms)

            # Predict disease number
            prediction_number = model.predict(input_df)[0]

            # Convert number back to human-readable disease name
            prediction = encoder.inverse_transform([prediction_number])[0]

    return render_template(
        "index.html",
        symptoms=symptoms,
        prediction=prediction,
        selected_symptoms=selected_symptoms
    )


def open_browser():
    webbrowser.open_new("http://127.0.0.1:5000/")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    print("\n" + "=" * 60)
    print(" Disease Prediction System starting...")
    print(f" Access app at: http://127.0.0.1:{port}/")
    print("=" * 60 + "\n")

    # Only open browser on local development
    if "PORT" not in os.environ and os.environ.get("WERKZEUG_RUN_MAIN") != "true":
        Timer(1.2, open_browser).start()

    app.run(host="0.0.0.0", port=port, debug=False)