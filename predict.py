import pickle
import pandas as pd
import json
import sys

# ---------------- LOAD MODEL ----------------
MODEL_PATH = "ltv_xgb_model.pkl"

with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

# ---------------- CORE FUNCTION ----------------
def predict_ltv_two_month(features: dict) -> dict:
    FEATURE_COLUMNS = [
        "device_tier",
        "device_recency",
        "avg_intent",
        "avg_person_score",
        "sum_purchases",
        "sum_order_items",
        "sum_is_engaged",
        "avg_session_duration_sec"
    ]

    X = pd.DataFrame(
        [[features.get(col, 0) for col in FEATURE_COLUMNS]],
        columns=FEATURE_COLUMNS
    )

    X = X.apply(pd.to_numeric, errors="coerce").fillna(0)

    # 🔥 KEY FIX IS HERE
    prediction = float(model.predict(X, validate_features=False)[0])

    return {
        "predicted_ltv_two_month": round(prediction, 2)
    }

# ---------------- ENTRY POINT ----------------
if __name__ == "__main__":
    try:
        features = json.loads(sys.argv[1])
        result = predict_ltv_two_month(features)
        print(json.dumps(result))
    except Exception as e:
        print(json.dumps({"error": str(e)}))
