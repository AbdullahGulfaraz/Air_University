import os
import joblib
import pandas as pd
from flask import Flask, render_template, request

app = Flask(__name__)

# Load saved model and accuracy
MODEL_PATH = os.path.join("model", "model.joblib")
artifact = joblib.load(MODEL_PATH)
model = artifact["model"]
model_accuracy = artifact["accuracy"]


@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    error = None
    entered_values = None

    if request.method == "POST":
        try:
            sweetness = float(request.form.get("sweetness", ""))
            sourness = float(request.form.get("sourness", ""))
            weight_g = float(request.form.get("weight_g", ""))

            # Server-side Python validation
            if not (0 <= sweetness <= 10):
                error = "Invalid input: Sweetness must be between 0 and 10."
            elif not (0 <= sourness <= 10):
                error = "Invalid input: Sourness must be between 0 and 10."
            elif not (50 <= weight_g <= 300):
                error = "Invalid input: Weight must be between 50 and 300 grams."
            else:
                input_df = pd.DataFrame([{
                    "sweetness": sweetness,
                    "sourness": sourness,
                    "weight_g": weight_g
                }])
                prediction = model.predict(input_df)[0]
                entered_values = {
                    "sweetness": sweetness,
                    "sourness": sourness,
                    "weight_g": weight_g
                }

        except ValueError:
            error = "Invalid input: Please enter valid numeric values for all fields."

    return render_template(
        "index.html",
        prediction=prediction,
        accuracy=model_accuracy,
        entered_values=entered_values,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)