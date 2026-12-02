import keras
from gauge import arrays
X_train, y_train, X_test, y_test = arrays()
keras.utils.set_random_seed(5)
model = keras.Sequential()
model.add(keras.Input(shape=(2,)))
model.add(keras.layers.Dense(3, activation="relu"))
model.add(keras.layers.Dense(1, activation="sigmoid"))
model.compile(loss="binary_crossentropy",
              optimizer=keras.optimizers.Adam(0.05))
h = model.fit(X_train, y_train, epochs=200, batch_size=92, verbose=0)
for e in [1, 20, 40, 100, 200]:
    print(e, round(h.history["loss"][e - 1], 3))
said = (model.predict(X_test, verbose=0).ravel() > 0.5).astype(int)
print("right:", (said == y_test).sum(), "of", len(y_test))
model.save("gauge_net.keras")
