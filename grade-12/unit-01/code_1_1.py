import pandas as pd
import sklearn
import scipy
import tensorflow as tf
import torch
print(sklearn.__version__, scipy.__version__)
print(tf.__version__, torch.__version__)
gauge = pd.read_csv("nullah_gauge.csv")
print(gauge.shape)
print(gauge.head(3))
print(gauge["road_closed"].sum())
