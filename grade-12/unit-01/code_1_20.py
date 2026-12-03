import keras
from gauge import load, arrays
model = keras.models.load_model("gauge_net.keras")
train, test = load()
X_train, y_train, X_test, y_test = arrays()
p = model.predict(X_test, verbose=0).ravel()
warn = test.assign(confidence=p.round(2))
warn = warn[warn["confidence"] > 0.5]
warn = warn[["day", "rain_mm", "upstream_rain_mm", "confidence"]]
warn.to_csv("warnings.csv", index=False)
print(len(warn), "warning days written to warnings.csv")
print(warn.head(3).to_string(index=False))
