import os
import numpy as np
from tensorflow.keras.models import load_model

# -----------------------------------------
# Absolute path handling (NO path errors)
# -----------------------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "models", "risk_prediction_model.h5")

# Load trained DL model
model = load_model(MODEL_PATH)

# Risk labels
labels = ["Low", "Medium", "High"]

# -----------------------------------------
# Risk Prediction Function
# -----------------------------------------
def predictRisk(data):
    """
    Predict insurance coverage risk using DL model
    """

    X = np.array([
        [
            d["currentLimit"],
            d["recommendedLimit"],
            d["age"],
            d["income"]
        ]
        for d in data
    ], dtype=np.float32)

    predictions = model.predict(X, verbose=0)

    results = []
    for i, pred in enumerate(predictions):
        results.append({
            "coverageType": data[i]["coverageType"],
            "risk": labels[int(np.argmax(pred))]
        })

    return results
