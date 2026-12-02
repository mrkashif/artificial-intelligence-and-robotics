import keras
keras.utils.set_random_seed(5)
model = keras.Sequential()
model.add(keras.Input(shape=(2,)))
model.add(keras.layers.Dense(3, activation="relu"))
model.add(keras.layers.Dense(1, activation="sigmoid"))
print(model.count_params())
for w in model.get_weights():
    print(w.shape)
