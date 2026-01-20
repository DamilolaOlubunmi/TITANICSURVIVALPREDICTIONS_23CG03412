from flask import Flask, render_template, request
import numpy as np
import joblib
import os

app = Flask(__name__)

# Load model and scaler
model = joblib.load("model/titanic_survival_model.pkl")
scaler = joblib.load("model/scaler.pkl")

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None

    if request.method == "POST":
        pclass = int(request.form["pclass"])
        sex = request.form["sex"]
        age = float(request.form["age"])
        fare = float(request.form["fare"])
        embarked = request.form["embarked"]

        # Encoding
        sex = 1 if sex == "male" else 0
        embarked_map = {"C": 0, "Q": 1, "S": 2}
        embarked = embarked_map[embarked]

        # Prepare input
        input_data = np.array([[pclass, sex, age, fare, embarked]])
        input_scaled = scaler.transform(input_data)

        result = model.predict(input_scaled)[0]
        prediction = "Survived" if result == 1 else "Did Not Survive"

    return render_template("index.html", prediction=prediction)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
