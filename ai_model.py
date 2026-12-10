import joblib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Load trained model
model = joblib.load(BASE_DIR / "expense_model.pkl")


# Predict expense category
def predict_category(description):

    if not description.strip():
        return None, 0.0

    prediction = model.predict([description])[0]

    probabilities = model.predict_proba([description])[0]

    confidence = max(probabilities) * 100

    return prediction, round(confidence, 2)


# Test model
if __name__ == "__main__":

    description = input("Enter expense description: ")

    category, confidence = predict_category(description)

    print("Predicted Category:", category)

    print("Model Confidence:", confidence, "%")