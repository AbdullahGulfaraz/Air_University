import pandas as pd
from sklearn.neighbors import KNeighborsClassifier

df = pd.DataFrame({
    "speed": [2, 3, 4, 5, 6, 7, 8],
    "strength": [3, 4, 5, 6, 5, 5, 5],
    "level": ["Beginner", "Beginner", "Beginner", "Beginner", "Advanced", "Advanced", "Beginner"]
})
new_player = pd.DataFrame({"speed": [9], "strength": [5]})

# (a) Select features X and target y
X = df[["speed", "strength"]]
y = df["level"]

# (b) Train KNN with K = 1 and predict
knn1 = KNeighborsClassifier(n_neighbors=1)
knn1.fit(X, y)
pred1 = knn1.predict(new_player)[0]

# (c) Train KNN with K = 3 and predict
knn3 = KNeighborsClassifier(n_neighbors=3)
knn3.fit(X, y)
pred3 = knn3.predict(new_player)[0]

# (d) Print predictions and explain why they differ
print("K = 1:", pred1)
print("K = 3:", pred3)
# Results differ because K=1 checks only the single nearest neighbor (speed=8, Beginner),
# while K=3 takes a majority vote among the 3 closest neighbors (one Beginner and two Advanced).

knn5 = KNeighborsClassifier(n_neighbors=5)
knn5.fit(X, y)
pred5 = knn5.predict(new_player)[0]
print("K = 5:", pred5)