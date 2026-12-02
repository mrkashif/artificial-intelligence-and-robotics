from sklearn.neighbors import KNeighborsClassifier

X = [[5, 8], [4, 7], [6, 6], [8, 2], [9, 3], [7, 1], [2, 2], [1, 3], [3, 1]]
y = ["firm"] * 3 + ["loose"] * 3 + ["trap"] * 3
knn = KNeighborsClassifier(n_neighbors=1, metric="manhattan")
knn.fit(X, y)
print(knn.predict([[5, 6], [9, 4], [2, 7]]))

test = [[5, 7], [8, 2], [2, 2], [7, 2], [3, 3], [6, 7]]
truth = ["firm", "loose", "trap", "trap", "firm", "firm"]
print(knn.predict(test))
print(round(knn.score(test, truth), 2))
