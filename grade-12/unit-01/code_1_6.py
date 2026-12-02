# gauge.py: loads the gauge log for the programs of this unit
import pandas as pd

three = ["rain_mm", "upstream_rain_mm", "upstream_yday_mm"]

def load():
    gauge = pd.read_csv("nullah_gauge.csv")
    up = gauge.groupby("season")["upstream_rain_mm"]
    gauge["upstream_yday_mm"] = up.shift(1).fillna(0)
    train = gauge[gauge["season"] == 1]
    test = gauge[gauge["season"] == 2]
    return train, test

def arrays():
    train, test = load()
    cols = ["rain_mm", "upstream_rain_mm"]
    X_train = train[cols].values / 10
    X_test = test[cols].values / 10
    y_train = train["road_closed"].values
    y_test = test["road_closed"].values
    return X_train, y_train, X_test, y_test
