import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

reading = pd.DataFrame({
    "books": [0, 1, 1, 2, 4, 5, 5, 6, 1, 0, 3, 4],
    "minutes": [5, 10, 15, 20, 45, 50, 40, 60, 10, 0, 30, 35]})
scaled = StandardScaler().fit_transform(reading)
model = KMeans(n_clusters=2, n_init=10, random_state=0)
reading["group"] = model.fit_predict(scaled)
for g in [0, 1]:
    members = reading[reading["group"] == g]
    print("Group", g, "has", len(members), "students. Books:",
          members["books"].mean().round(1), "Minutes:",
          members["minutes"].mean().round(1))
