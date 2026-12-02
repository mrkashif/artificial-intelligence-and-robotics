import numpy as np
import pandas as pd

air = pd.read_csv("aqi_winter.csv")
aqi = air["aqi"].to_numpy()
print(aqi.min(), aqi.max())
print(np.sum(aqi > 150))
print(np.sum(np.abs(aqi - aqi.mean()) <= 5))
