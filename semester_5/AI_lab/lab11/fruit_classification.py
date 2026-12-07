import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

df = pd.DataFrame({
    "sweetness": [2, 3, 3, 4, 4, 5, 6, 7, 7, 8, 8, 9],
    "sourness": [9, 8, 7, 8, 7, 6, 3, 2, 3, 2, 1, 1],
    "fruit": ["Lemon"] * 6 + ["Orange"] * 6
})

# (a) Select features X and target y
X = df[["sweetness", "sourness"]]
y = df["fruit"]

# (b) Split data with stratify and print shapes
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)
print("train:", X_train.shape, "test:", X_test.shape)

# (c) Train KNN classifier with n_neighbors=3
knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(X_train, y_train)

# (d) Print actual, predicted, and accuracy percentage
y_pred = knn.predict(X_test)
accuracy = accuracy_score(y_test, y_pred) * 100
print("Actual:", list(y_test))
print("Predicted:", list(y_pred))
print(f"Accuracy: {accuracy:.2f}%")

# (e) Predict class of new fruit
new_fruit = pd.DataFrame({"sweetness": [8], "sourness": [3]})
predicted_fruit = knn.predict(new_fruit)[0]
print("Predicted fruit:", predicted_fruit)