import numpy as np
import keras
model = keras.models.load_model("gauge_net.keras")
days = np.array([[0.0, 41.3], [23.6, 19.3], [0.0, 0.0]])
p = model.predict(days / 10, verbose=0).ravel()
for i in range(len(days)):
    answer = "CLOSE" if p[i] > 0.5 else "open"
    print(days[i], round(float(p[i]), 2), answer)
