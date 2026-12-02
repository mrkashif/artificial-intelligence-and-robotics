import pandas as pd
from sklearn.preprocessing import StandardScaler

places = pd.read_csv("kp_places.csv")
columns = ["jan_temp_c", "jul_temp_c", "rain_mm"]
mean = places[columns].mean()
spread = places[columns].std(ddof=0)
by_hand = (places[columns] - mean) / spread
print("Means:", mean.round(1).tolist())
print("Peshawar by hand:", by_hand.iloc[0].round(1).tolist())
scaled = StandardScaler().fit_transform(places[columns])
print("Peshawar, scikit-learn:", scaled[0].round(1))
print("Kalam, scikit-learn:", scaled[11].round(1))
