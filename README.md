# Disease Prediction System Using Symptoms

An AI-powered web application built with **Flask**, **Pandas**, and **Scikit-Learn** (Random Forest Classifier) to predict diseases based on selected user symptoms.

---

## 🚀 Quick Start Instructions

### For Windows Users (1-Click Setup)
1. Install Python (3.9+) from [python.org](https://www.python.org/downloads/). **Make sure to check "Add Python to PATH" during installation.**
2. Double-click **`run_windows.bat`**.
3. The script will automatically create a Python environment, install required packages, launch Flask, and open your web browser to `http://127.0.0.1:5000/`.

### For macOS / Linux Users
1. Open terminal in this folder.
2. Run:
   ```bash
   ./run_mac.sh
   ```
   *(or `python3 app.py` after creating virtual environment)*

---

## 📁 Project Structure

```
Disease Prediction Using Symptoms/
├── app.py                       # Main Flask web application
├── run_windows.bat              # 1-Click launcher script for Windows
├── run_mac.sh                   # 1-Click launcher script for macOS/Linux
├── HOW_TO_RUN_ON_WINDOWS.txt    # Plain text guide for Windows users
├── requirements.txt             # Python dependencies
├── .gitignore                   # Excludes platform-specific venv & cache files
├── random_forest.pkl            # Trained Random Forest model
├── label_encoder.pkl            # Label encoder for disease names
├── symptoms.pkl                 # Feature symptom list
├── dataset/                     # Training and testing raw datasets
│   ├── Training.csv
│   └── Testing.csv
├── templates/
│   └── index.html               # Web UI template
├── preprocessing.py             # Data cleaning and encoding script
├── ml_random_forest.py          # Model training script (Random Forest)
├── ml_decision_tree.py          # Model training script (Decision Tree)
└── save_features.py             # Feature list exporter
```

---

## 📦 Sharing / Zipping Instructions

When sharing this project folder with a friend on Windows:
1. Delete the local `venv` folder if it exists (or simply compress the folder — `venv/` is excluded by `.gitignore`).
2. Zip the project folder.
3. Send the `.zip` file to your friend!
