import os
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

# 1. Load the expanded dataset
df = pd.DataFrame({
    "sweetness": [2, 3, 3, 4, 4, 5, 3, 4, 6, 7, 7, 8,
                  8, 9, 6, 7, 5, 6, 7, 8, 8, 9, 7, 6],
    "sourness":  [9, 8, 7, 8, 7, 6, 9, 6, 3, 2, 3, 2,
                  1, 1, 4, 3, 4, 3, 2, 3, 2, 1, 4, 2],
    "weight_g":  [85, 90, 100, 110, 95, 105, 115, 120,
                  140, 150, 155, 160, 170, 180, 135, 145,
                  170, 190, 200, 210, 220, 230, 195, 185],
    "fruit":     ["Lemon"] * 8 + ["Orange"] * 8 + ["Apple"] * 8
})

# 2. Separate features and target
X = df[["sweetness", "sourness", "weight_g"]]
y = df["fruit"]

# 3. Split dataset (test_size=0.25, random_state=42, stratify=y)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

# 4. Train Decision Tree Classifier
model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X_train, y_train)

# 5. Evaluate model
y_pred = model.predict(X_test)
accuracy_pct = accuracy_score(y_test, y_pred) * 100

labels_order = ["Apple", "Lemon", "Orange"]
cm = confusion_matrix(y_test, y_pred, labels=labels_order)

print(f"Test Accuracy: {accuracy_pct:.2f}%")
print("\nConfusion Matrix (Order: Apple, Lemon, Orange):")
print(pd.DataFrame(cm, index=labels_order, columns=labels_order))

# 6. Create model folder if needed and save artifact dictionary
os.makedirs("model", exist_ok=True)
artifact = {
    "model": model,
    "accuracy": round(accuracy_pct, 2)
}
joblib.dump(artifact, os.path.join("model", "model.joblib"))
print("\nSaved model and accuracy to model/model.joblib")