import tensorflow as tf
import torch
from gauge import load
train, test = load()
cols = ["rain_mm", "upstream_rain_mm"]
print(tf.constant(96.0).shape, tf.constant([25.6, 25.3]).shape)
print(tf.constant(train[cols].values).shape)
t = torch.tensor(train[cols].values)
print(t.shape, t.dtype)
t = t.float()
print(t[0], t.dtype)
