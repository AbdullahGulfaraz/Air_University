# Part 1: Train and evaluate a Decision Tree Classifier.
import os
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.metrics import accuracy_score

# Fictional student records for classroom practice.
df = pd.DataFrame({
    "hours": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 3, 4, 5, 6, 7, 8],
    "attendance": [50, 80, 65, 90, 75, 60, 85, 65,
                   95, 80, 95, 55, 60, 90, 75, 95],
    "result": ["Fail", "Fail", "Fail", "Fail", "Pass", "Fail",
               "Pass", "Fail", "Pass", "Pass", "Fail", "Fail",
               "Fail", "Pass", "Pass", "Pass"]
})

# Select the input features and target class.
X = df[["hours", "attendance"]]
y = df["result"]

# Split into 75% training data and 25% testing data.
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)
print("Training:", X_train.shape)
print("Testing:", X_test.shape)

# Train the tree using only the training set.
model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X_train, y_train)

# Test the model on unseen records.
y_pred = model.predict(X_test)
print("Actual:", y_test.tolist())
print("Predicted:", y_pred.tolist())
print(f"Accuracy: {accuracy_score(y_test, y_pred) * 100:.2f}%")

# Display the learned decision rules.
print(export_text(model, feature_names=["hours", "attendance"]))

# Try one new student before building the web application.
student = pd.DataFrame({"hours": [7], "attendance": [80]})
print("New student:", model.predict(student)[0])

# Create the model folder and save the trained classifier.
os.makedirs("model", exist_ok=True)
joblib.dump(model, "D:/codes/AI_Lab_VB_Fall_26/Week_12/model/model.joblib")
print("Model saved as model/model.joblib")
