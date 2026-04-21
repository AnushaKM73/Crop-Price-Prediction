from flask import Flask, request, jsonify
from flask_cors import CORS   # ✅ NEW

import pandas as pd
import numpy as np

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor

app = Flask(__name__)
CORS(app)   # ✅ VERY IMPORTANT (fixes your issue)

# ---------------- LOAD DATA ----------------
df = pd.read_csv("crop_price.csv")

X = df[["Crop", "Season", "Demand", "Supply"]]
y = df["Price"]

# ---------------- PREPROCESSING ----------------
preprocessor = ColumnTransformer(
    transformers=[
        ("cat", OneHotEncoder(handle_unknown="ignore"), ["Crop", "Season"]),
        ("num", "passthrough", ["Demand", "Supply"])
    ]
)

model = Pipeline(steps=[
    ("preprocessing", preprocessor),
    ("regressor", RandomForestRegressor(n_estimators=100, random_state=42))
])

# Train model
model.fit(X, y)

# ---------------- ROUTES ----------------
@app.route("/")
def home():
    return "🚀 Crop Price Prediction API is running!"

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.json

        crop = data["crop"]
        season = data["season"]
        demand = float(data["demand"])
        supply = float(data["supply"])

        input_data = pd.DataFrame([[crop, season, demand, supply]],
                                  columns=["Crop", "Season", "Demand", "Supply"])

        prediction = model.predict(input_data)

        return jsonify({
            "price": round(float(prediction[0]), 2)
        })

    except Exception as e:
        return jsonify({"error": str(e)})
@app.route("/graph-data")
def graph_data():
    try:
        return jsonify({
            "demand": df["Demand"].tolist(),
            "supply": df["Supply"].tolist(),
            "price": df["Price"].tolist()
        })
    except Exception as e:
        return jsonify({"error": str(e)})

# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)