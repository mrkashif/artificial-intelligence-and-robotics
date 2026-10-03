# Artificial Intelligence and Robotics, Grade XII
# Unit 7: Vision and Data Science
#
# Every program from this unit, in book order.
# Keep this file in the same folder as the data files beside it, then run it.

# ---- Page 108: Load, Grey, Threshold ----
import numpy as np
import cv2

data = np.load("margalla_grids.npz")
cv2.imwrite("frame0.png", data["X"][0])   # save frame 0 as a file

img = cv2.imread("frame0.png")            # load it like any photo
print(img.shape)
grey = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
print(grey.shape)
print(grey[5, 2:10])

limit, mask = cv2.threshold(grey, 100, 255, cv2.THRESH_BINARY)
print(mask[6, 2:10])
print(cv2.countNonZero(mask))

# The book prints:
#   (16, 16, 3)
#   (16, 16)
#   [142 164 136 154 133 152 162 146]
#   [  0 255 255 255 255 255 255 255]
#   38

# ---- Page 109: Finding Edges ----
edges = cv2.Canny(grey, 100, 200)
print(cv2.countNonZero(edges))
print((edges[4:10] > 0).astype(int))

# The book prints:
#   28
#   [[0 0 0 1 1 0 0 1 1 1 1 1 0 0 0 0]
#    [0 0 1 0 0 1 1 0 0 0 0 0 1 0 0 0]
#    [0 0 1 0 0 0 0 0 0 0 0 0 1 0 0 0]
#    [0 0 1 0 0 0 0 0 0 0 0 0 1 0 0 0]
#    [0 0 1 0 0 1 1 1 1 1 1 1 1 0 0 0]
#    [0 0 0 1 1 0 0 1 0 0 0 0 1 0 0 0]]

# ---- Page 111: The Same Kernel in OpenCV ----
k = np.array([[-1, -1, -1],
              [ 0,  0,  0],
              [ 1,  1,  1]])
out = cv2.filter2D(grey, cv2.CV_32F, k)
print(out[3:9, 3:9].astype(int))

# The book prints:
#   [[  29   10   13   24   49   35]
#    [ 346  357  324  333  332  337]
#    [ 236  335  353  353  321  302]
#    [   1  -11   17  -68  -78  -85]
#    [  87    8  -93  -90  -75  -52]
#    [-320 -320 -309 -255 -253 -270]]

# ---- Page 115: Question, Data, Clean, Explore ----
import pandas as pd

frames = pd.read_csv("margalla_frames.csv")
print(frames.shape)
print(frames.isna().sum().sum())
print(frames["label"].value_counts())
cols = ["hour", "temp_c", "trigger_ms"]
print(frames.groupby("label")[cols].mean().round(1))

# The book prints:
#   (300, 5)
#   0
#   label
#   empty      157
#   boar        89
#   leopard     54
#   Name: count, dtype: int64
#            hour  temp_c  trigger_ms
#   label
#   boar     13.3    17.5       470.6
#   empty    11.2    17.5       481.7
#   leopard  11.7    13.2       486.8

# ---- Page 116: Chart, Then Decision ----
import seaborn as sns
import matplotlib.pyplot as plt

animals = frames[frames["label"] != "empty"]
sns.countplot(data=animals, x="hour", hue="label", order=range(24))
plt.title("Animal frames by hour (fictional data)")
plt.savefig("frames_by_hour.png")

daytime = animals[(animals["hour"] >= 8) & (animals["hour"] <= 17)]
print(len(animals), len(daytime))

# The book prints:
#   143 0

# ---- Page 117: Winter Air in Numbers ----
import numpy as np
import pandas as pd

air = pd.read_csv("aqi_winter.csv")
print(round(air["aqi"].mean(), 1), air["aqi"].median())
print(air.groupby("month", sort=False)["aqi"].mean().round(1))

aqi = air["aqi"].to_numpy()
print(aqi.min(), aqi.max())
print(np.sum(aqi > 150), np.sum(np.abs(aqi - aqi.mean()) <= 5))

# The book prints:
#   100.6 102.0
#   month
#   Nov     84.0
#   Dec    120.6
#   Jan    115.5
#   Feb     79.9
#   Name: aqi, dtype: float64
#   42 162
#   4 14

# ---- Page 118: What a Mean Hides ----
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 3))
plt.plot(air["day"], air["aqi"], color="grey")
plt.axhline(air["aqi"].mean(), color="black", linestyle="--")
plt.title("Winter air, 120 days (fictional data)")
plt.xlabel("Day of winter, 1 November to 28 February")
plt.ylabel("AQI")
plt.tight_layout()                        # keep the labels inside the picture
plt.savefig("winter_air.png")

# ---- Page 120: Lab Time ----
calm = air["wind_kmh"] < 5
print(air.groupby(calm)["aqi"].agg(["mean", "count"]).round(1))
plt.figure()
sns.boxplot(x=calm, y=air["aqi"])
plt.title("AQI on calm and windy days (fictional data)")
plt.xlabel("Calm day: wind under 5 km/h")
plt.savefig("calm_days.png")

# ---- Page 121: Checkpoint: Unit 7 ----
print(air[air["aqi"] > 150]["month"].value_counts())

# The book prints:
#   month
#   Jan    3
#   Dec    1
#   Name: count, dtype: int64
