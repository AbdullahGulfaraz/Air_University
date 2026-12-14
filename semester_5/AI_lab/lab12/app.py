# Part 2: Use the trained model in a Flask web application.
from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)
model = joblib.load("C:/Users/HH Traders/Desktop/FSD Lab/air_university/semester_5/AI_lab/lab12/model/model.joblib")

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    error = ""

    if request.method == "POST":
        try:
            hours = float(request.form.get("hours", ""))
            attendance = float(request.form.get("attendance", ""))

            if 0 <= hours <= 10 and 0 <= attendance <= 100:
                student = pd.DataFrame({
                    "hours": [hours], "attendance": [attendance]
                })
                result = model.predict(student)[0]
            else:
                error = "Enter hours (0-10) and attendance (0-100)."
        except ValueError:
            error = "Enter valid numbers."

    return render_template("index.html", result=result, error=error)

if __name__ == "__main__":
    app.run()
