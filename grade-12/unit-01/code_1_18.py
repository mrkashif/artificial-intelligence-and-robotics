import keras
import matplotlib.pyplot as plt
from gauge import arrays
X_train, y_train, X_test, y_test = arrays()
keras.utils.set_random_seed(4)
big = keras.Sequential()
big.add(keras.Input(shape=(2,)))
big.add(keras.layers.Dense(32, activation="relu"))
big.add(keras.layers.Dense(32, activation="relu"))
big.add(keras.layers.Dense(1, activation="sigmoid"))
big.compile(loss="binary_crossentropy",
            optimizer=keras.optimizers.Adam(0.01))
h = big.fit(X_train, y_train, epochs=400, batch_size=92,
            validation_split=0.25, verbose=0)
loss, val = h.history["loss"], h.history["val_loss"]
for e in [10, 40, 100, 200, 400]:
    print(e, round(loss[e - 1], 3), round(val[e - 1], 3))
plt.plot(loss, label="training")
plt.plot(val, label="validation")
plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.legend()
plt.show()
