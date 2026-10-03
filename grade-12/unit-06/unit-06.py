# Artificial Intelligence and Robotics, Grade XII
# Unit 6: Deep Learning Frameworks
#
# Every program from this unit, in book order.
# Keep this file in the same folder as the data files beside it, then run it.

# ---- Page 81: Two Frameworks, One Idea ----
import tensorflow as tf
import keras
print(tf.__version__, keras.__version__)

# The book prints:
#   2.21.0 3.15.1

# ---- Page 82: The Nullah Gauge, Again ----
import numpy as np
import pandas as pd
import keras
g = pd.read_csv("nullah_gauge.csv")
train = g[g["season"] == 1]          # the first monsoon
test = g[g["season"] == 2]           # the second, kept sealed
cols = ["rain_mm", "upstream_rain_mm"]
X_train = train[cols].values / 10    # 25.6 mm becomes 2.56
y_train = train["road_closed"].values
X_test = test[cols].values / 10
y_test = test["road_closed"].values
print(X_train.shape, y_train.sum(), y_test.sum())
print("never close:", (y_train == 0).sum(), (y_test == 0).sum())

# The book prints:
#   (92, 2) 12 10
#   never close: 80 82

# ---- Page 83: Three Rows, Thirteen Numbers ----
keras.utils.set_random_seed(5)       # the same start every run
model = keras.Sequential()
model.add(keras.Input(shape=(2,)))                      # two inputs
model.add(keras.layers.Dense(3, activation="relu"))     # three hidden
model.add(keras.layers.Dense(1, activation="sigmoid"))  # one output
print(model.count_params())

# The book prints:
#   13

# ---- Page 84: Nudge and Check, in One Line ----
model.compile(metrics=["accuracy"], loss="binary_crossentropy",
              optimizer=keras.optimizers.Adam(0.05))
h = model.fit(X_train, y_train, epochs=200, batch_size=92, verbose=0)
loss, acc = h.history["loss"], h.history["accuracy"]
for e in range(19, len(loss), 20):   # every 20th epoch
    print(e + 1, round(loss[e], 3), round(acc[e], 3))

# The book prints:
#   20 0.459 0.87
#   40 0.304 0.957
#   60 0.223 0.946
#   80 0.179 0.978
#   100 0.155 0.967
#   120 0.138 0.978
#   140 0.128 0.978
#   160 0.122 0.967
#   180 0.118 0.978
#   200 0.116 0.978

# ---- Page 86: Season 2: The Test ----
p = model.predict(X_test, verbose=0).ravel()
said = (p > 0.5).astype(int)          # 1 means close
print("right:", (said == y_test).sum(), "of", len(y_test))
print("missed closures:", ((said == 0) & (y_test == 1)).sum())
print("false closures:", ((said == 1) & (y_test == 0)).sum())

# The book prints:
#   right: 87 of 92
#   missed closures: 4
#   false closures: 1

# ---- Page 87: Reading the Gates Keras Set ----
w1, b1, w2, b2 = model.get_weights()
print(w1.round(2))                   # gates: rain, then upstream
print(b1.round(2))                   # the three hidden biases
print(w2.round(2).ravel(), b2.round(2))   # output gates, bias

# The book prints:
#   [[ 0.54 -0.71 -0.79]
#    [ 1.21 -0.34 -0.07]]
#   [-2.34 -0.12 -0.6 ]
#   [ 2.57 -0.19  0.23] [-3.64]

# ---- Page 90: Bigger Is Not Better ----
def make_big():
    m = keras.Sequential()
    m.add(keras.Input(shape=(2,)))
    m.add(keras.layers.Dense(32, activation="relu"))
    m.add(keras.layers.Dense(32, activation="relu"))
    m.add(keras.layers.Dense(1, activation="sigmoid"))
    m.compile(metrics=["accuracy"], loss="binary_crossentropy",
              optimizer=keras.optimizers.Adam(0.01))
    return m

keras.utils.set_random_seed(4)
big = make_big()
print(big.count_params())
h = big.fit(X_train, y_train, epochs=400, batch_size=92,
            validation_split=0.25, verbose=0)
loss, val = h.history["loss"], h.history["val_loss"]
for e in [10, 20, 30, 50, 100, 200, 300, 400]:
    print(e, round(loss[e - 1], 3), round(val[e - 1], 3))
said = (big.predict(X_test, verbose=0).ravel() > 0.5).astype(int)
print("right:", (said == y_test).sum(), "of", len(y_test))

# The book prints:
#   1185
#   10 0.416 0.454
#   20 0.142 0.212
#   30 0.116 0.203
#   50 0.103 0.201
#   100 0.064 0.26
#   200 0.034 0.929
#   300 0.025 1.675
#   400 0.021 2.438
#   right: 85 of 92

# ---- Page 91: Stop at the Bottom of the Curve ----
keras.utils.set_random_seed(4)
big = make_big()
stop = keras.callbacks.EarlyStopping(monitor="val_loss",
            patience=20, restore_best_weights=True)
h = big.fit(X_train, y_train, epochs=400, batch_size=92,
            validation_split=0.25, callbacks=[stop], verbose=0)
print("stopped after", len(h.history["loss"]), "epochs")
print("best epoch:", np.argmin(h.history["val_loss"]) + 1)
said = (big.predict(X_test, verbose=0).ravel() > 0.5).astype(int)
print("right:", (said == y_test).sum(), "of", len(y_test))

# The book prints:
#   stopped after 61 epochs
#   best epoch: 41
#   right: 87 of 92

# ---- Page 92: From a Table to a Picture ----
d = np.load("margalla_grids.npz")
labels = d["y"]
names = ["leopard", "boar", "empty"]
y = np.zeros(600, dtype=int)          # leopard is 0
y[labels == "boar"] = 1
y[labels == "empty"] = 2
X = d["X"].reshape(600, 16, 16, 1) / 255   # 0 black, 1 white
print(d["X"].shape, np.bincount(y))
print(d["X"][0, 8, :6])               # frame 0, row 8, six pixels

# The book prints:
#   (600, 16, 16) [162 213 225]
#   [ 38  38 144 154 152 154]

# ---- Page 93: A Network That Slides ----
X_train, y_train = X[:400], y[:400]
X_test, y_test = X[400:], y[400:]
keras.utils.set_random_seed(4)
cnn = keras.Sequential()
cnn.add(keras.Input(shape=(16, 16, 1)))
cnn.add(keras.layers.Conv2D(8, 3, activation="relu"))  # 8 windows
cnn.add(keras.layers.MaxPooling2D(2))        # keep the strongest
cnn.add(keras.layers.Flatten())              # one long row
cnn.add(keras.layers.Dense(3, activation="softmax"))   # 3 labels
print(cnn.count_params())

# The book prints:
#   1259

# ---- Page 94: Training the Frame Sorter ----
cnn.compile(metrics=["accuracy"], optimizer="adam",
            loss="sparse_categorical_crossentropy")
h = cnn.fit(X_train, y_train, epochs=12, batch_size=32,
            validation_split=0.2, verbose=0)
H = h.history
for e in range(1, 12, 2):
    print(e + 1, round(H["loss"][e], 3), round(H["accuracy"][e], 3),
          round(H["val_loss"][e], 3), round(H["val_accuracy"][e], 3))

# The book prints:
#   2 1.001 0.438 0.964 0.587
#   4 0.856 0.716 0.819 0.875
#   6 0.671 1.0 0.641 0.988
#   8 0.505 1.0 0.493 1.0
#   10 0.384 1.0 0.385 1.0
#   12 0.296 1.0 0.303 1.0

# ---- Page 95: Two Hundred Right, Then Dawn ----
said = cnn.predict(X_test, verbose=0).argmax(axis=1)
print("right:", (said == y_test).sum(), "of", len(y_test))
dawn = np.clip(X_test + 0.2, 0, 1)   # every pixel a little brighter
said = cnn.predict(dawn, verbose=0).argmax(axis=1)
print("right at dawn:", (said == y_test).sum(), "of", len(y_test))
for i in range(3):
    mine = said[y_test == i]
    print(names[i], (mine == 0).sum(), (mine == 1).sum(), (mine == 2).sum())

# The book prints:
#   right: 200 of 200
#   right at dawn: 171 of 200
#   leopard 57 0 0
#   boar 0 32 29
#   empty 0 0 82

# ---- Page 96: Hand It Over ----
cnn.save("frame_sorter.keras")
sorter = keras.models.load_model("frame_sorter.keras")
probs = sorter.predict(X_test[:3], verbose=0)
print(probs.round(2))                # leopard, boar, empty
print("said:", [names[i] for i in probs.argmax(axis=1)])
print("true:", [names[i] for i in y_test[:3]])

# The book prints:
#   [[0.88 0.1  0.02]
#    [0.01 0.7  0.29]
#    [0.01 0.72 0.27]]
#   said: ['leopard', 'boar', 'boar']
#   true: ['leopard', 'boar', 'boar']

# ---- Page 100: Lab Time, continued ----
X_more = np.concatenate([X_train, np.clip(X_train + 0.2, 0, 1)])
y_more = np.concatenate([y_train, y_train])
