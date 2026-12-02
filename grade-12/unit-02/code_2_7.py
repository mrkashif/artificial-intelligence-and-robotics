import pandas as pd

frames = pd.read_csv("margalla_frames.csv")
print(frames.shape)
print(frames.head(3))
print(frames.isna().sum().sum())
print(frames["label"].value_counts())
