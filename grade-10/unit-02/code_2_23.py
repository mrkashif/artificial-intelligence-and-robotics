import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

places = pd.read_csv("kp_places.csv")
columns = ["jan_temp_c", "jul_temp_c", "rain_mm"]
scaler = StandardScaler()
scaled = scaler.fit_transform(places[columns])
model = KMeans(n_clusters=4, n_init=10, random_state=0)
places["group"] = model.fit_predict(scaled)
for g in range(4):
    names = places[places["group"] == g]["place"]
    print(g, ", ".join(names))
quetta = pd.read_csv("quetta_place.csv")
print("Quetta: group", model.predict(scaler.transform(quetta[columns]))[0])
