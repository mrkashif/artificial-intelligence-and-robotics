# Artificial Intelligence and Robotics, Grade XII
# Unit 5: Classical ML in Practice
#
# Every program from this unit, in book order.
# Keep this file in the same folder as the data files beside it, then run it.

# ---- Page 55: The Gauge Series ----
import pandas as pd
gauge = pd.read_csv("nullah_gauge.csv")
print(gauge.shape)
print(gauge.head(3))

# The book prints:
#   (184, 6)
#      season  day  rain_mm  upstream_rain_mm  level_cm  road_closed
#   0       1    1     25.6              25.3        96            0
#   1       1    2     10.3              14.4        70            0
#   2       1    3      0.0               0.0        42            0

# ---- Page 56: Split by Season, Not by Chance ----
train = gauge[gauge["season"] == 1]
test = gauge[gauge["season"] == 2]
print(len(train), len(test))
print(train["road_closed"].sum(), test["road_closed"].sum())

# The book prints:
#   92 92
#   12 10

# ---- Page 57: The Baseline Comes First ----
from sklearn.metrics import mean_absolute_error
average = train["level_cm"].mean()
guess0 = [average] * len(test)
print(round(average, 1))
print(round(mean_absolute_error(test["level_cm"], guess0), 1))

# The book prints:
#   55.6
#   24.6

# ---- Page 58: A Line from Rain to Level ----
from sklearn.linear_model import LinearRegression
line1 = LinearRegression()
line1.fit(train[["rain_mm"]], train["level_cm"])
print(round(line1.coef_[0], 2), round(line1.intercept_, 1))
guess1 = line1.predict(test[["rain_mm"]])
print(round(mean_absolute_error(test["level_cm"], guess1), 1))

# The book prints:
#   2.0 42.2
#   17.4

# ---- Page 59: Two Inputs, and a Score Called R² ----
from sklearn.metrics import r2_score
two = ["rain_mm", "upstream_rain_mm"]
line2 = LinearRegression().fit(train[two], train["level_cm"])
print(line2.coef_.round(2), round(line2.intercept_, 1))
guess2 = line2.predict(test[two])
print(round(mean_absolute_error(test["level_cm"], guess2), 1))
print(round(r2_score(test["level_cm"], guess1), 2))
print(round(r2_score(test["level_cm"], guess2), 2))

# The book prints:
#   [1.09 1.93] 32.9
#   8.4
#   0.32
#   0.87

# ---- Page 60: Where the Line Misses ----
miss = (test["level_cm"] - guess2).round()
view = test[["day", "rain_mm", "upstream_rain_mm", "level_cm"]]
view = view.assign(miss=miss)
worst = view.sort_values("miss", key=abs, ascending=False)
print(worst.head(4).to_string(index=False))

# The book prints:
#    day  rain_mm  upstream_rain_mm  level_cm  miss
#     49      0.0               0.0        81  48.0
#     47      9.5               6.4        83  27.0
#      9     35.2              18.7       132  25.0
#     25      0.0               0.0        57  24.0

# ---- Page 61: Yesterday's Rain Upstream ----
up = gauge.groupby("season")["upstream_rain_mm"]
gauge["upstream_yday_mm"] = up.shift(1).fillna(0)
train = gauge[gauge["season"] == 1]
test = gauge[gauge["season"] == 2]
three = two + ["upstream_yday_mm"]
line3 = LinearRegression().fit(train[three], train["level_cm"])
print(line3.coef_.round(2), round(line3.intercept_, 1))
guess3 = line3.predict(test[three])
print(round(mean_absolute_error(test["level_cm"], guess3), 1))
print(round(r2_score(test["level_cm"], guess3), 2))

# The book prints:
#   [1.14 1.88 0.68] 27.6
#   5.8
#   0.95

# ---- Page 62: A Tree for the Crossing ----
from sklearn.tree import DecisionTreeClassifier, export_text
tree = DecisionTreeClassifier(max_depth=2, random_state=0)
tree.fit(train[three], train["road_closed"])
print(export_text(tree, feature_names=three))

# The book prints:
#   |--- upstream_rain_mm <= 26.00
#   |   |--- rain_mm <= 36.45
#   |   |   |--- class: 0
#   |   |--- rain_mm >  36.45
#   |   |   |--- class: 1
#   |--- upstream_rain_mm >  26.00
#   |   |--- class: 1

# ---- Page 63: Choosing the Depth Without Peeking ----
from sklearn.model_selection import cross_val_score
for depth in [1, 2, 3, None]:
    t = DecisionTreeClassifier(max_depth=depth, random_state=0)
    s = cross_val_score(t, train[three], train["road_closed"],
                        cv=5, scoring="recall")
    print(depth, s.round(2), round(s.mean(), 2))

# The book prints:
#   1 [0.67 0.67 1.   0.5  0.5 ] 0.67
#   2 [1.   0.33 1.   1.   1.  ] 0.87
#   3 [1.   0.33 1.   1.   1.  ] 0.87
#   None [1.   0.33 1.   1.   1.  ] 0.87

# ---- Page 64: The Matrix, Printed by the Program ----
from sklearn.metrics import confusion_matrix
said = tree.predict(test[three])
print(confusion_matrix(test["road_closed"], said, labels=[1, 0]))

# The book prints:
#   [[ 5  5]
#    [ 3 79]]

# ---- Page 64: The Matrix, Printed by the Program ----
from sklearn.metrics import precision_score, recall_score
print(round(precision_score(test["road_closed"], said), 3))
print(round(recall_score(test["road_closed"], said), 3))

# The book prints:
#   0.625
#   0.5

# ---- Page 65: Reading the Misses ----
missed = test[(test["road_closed"] == 1) & (said == 0)]
cols = ["day", "rain_mm", "upstream_rain_mm",
        "upstream_yday_mm", "level_cm"]
print(missed[cols].to_string(index=False))

# The book prints:
#    day  rain_mm  upstream_rain_mm  upstream_yday_mm  level_cm
#      9     35.2              18.7              41.3       132
#     11      0.0               0.0               0.0        28
#     21     23.6              19.3               0.0       100
#     43      0.0               0.0              14.9        32
#     88      0.0              19.2               0.0        62

# ---- Page 66: Catching More Closures ----
seen = line3.predict(train[three])
print(round(mean_absolute_error(train["level_cm"], seen), 1))
warn = (guess3 >= 90).astype(int)
print(confusion_matrix(test["road_closed"], warn, labels=[1, 0]))
print(round(precision_score(test["road_closed"], warn), 3))
print(round(recall_score(test["road_closed"], warn), 3))

# The book prints:
#   4.7
#   [[ 7  3]
#    [ 4 78]]
#   0.636
#   0.7

# ---- Page 67: Feature Scaling ----
level = gauge.groupby("season")["level_cm"]
gauge["level_yday_cm"] = level.shift(1).fillna(average)
train = gauge[gauge["season"] == 1]
test = gauge[gauge["season"] == 2]
mix = ["rain_mm", "upstream_rain_mm", "level_yday_cm"]
print(train[mix].std().round(1).tolist())
from sklearn.neighbors import KNeighborsClassifier
knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(train[mix], train["road_closed"])
said1 = knn.predict(test[mix])
print(confusion_matrix(test["road_closed"], said1, labels=[1, 0]))

# The book prints:
#   [11.2, 10.9, 30.4]
#   [[ 3  7]
#    [ 0 82]]

# ---- Page 68: One Pipeline ----
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
pipe = Pipeline([("scale", StandardScaler()),
                 ("knn", KNeighborsClassifier(n_neighbors=5))])
pipe.fit(train[mix], train["road_closed"])
said2 = pipe.predict(test[mix])
print(confusion_matrix(test["road_closed"], said2, labels=[1, 0]))
print(pipe.named_steps["scale"].mean_.round(1).tolist())

# The book prints:
#   [[ 5  5]
#    [ 1 81]]
#   [6.7, 8.0, 55.3]

# ---- Page 68: One Pipeline ----
s = cross_val_score(pipe, train[mix], train["road_closed"],
                    cv=5, scoring="recall")
print(s.round(2), round(s.mean(), 2))

# The book prints:
#   [1.   0.33 0.   1.   1.  ] 0.67

# ---- Page 69: Is the Gain Real? One Check in SciPy ----
from scipy import stats
err2 = (test["level_cm"] - guess2).abs()
err3 = (test["level_cm"] - guess3).abs()
print(round(err2.mean(), 1), round(err3.mean(), 1))
print((err3 < err2).sum(), (err3 > err2).sum())
check = stats.ttest_rel(err2, err3)
print(round(check.statistic, 2), round(check.pvalue, 4))

# The book prints:
#   8.4 5.8
#   60 32
#   3.55 0.0006

# ---- Page 70: The Program Writes the Card ----
def model_card(cm, mae_cm, r2, near, low, n):
    caught, missed, alarms = cm[0][0], cm[0][1], cm[1][0]
    lines = [
        "MODEL CARD: crossing warning, version 1",
        "What it is for: warn that the crossing may need closing",
        "What it learned from: season 1, 92 days, three rain inputs",
        "What it was tested on: season 2, 92 days it never saw",
        f"How it scored: level off by {mae_cm:.1f} cm on average;",
        f"  R2 {r2:.2f}; caught {caught} of {caught + missed} closures",
        f"  with {alarms} false alarms",
        f"Where it fails: {missed} closures missed; {low} had low water",
        f"How sure to be: within 10 cm on {near} of {n} test days",
        "Who answers for it: _______________ (a person signs)"]
    return "\n".join(lines)

# ---- Page 70: The Program Writes the Card ----
cm = confusion_matrix(test["road_closed"], warn, labels=[1, 0])
near = int((err3 <= 10).sum())
low = int(((test["road_closed"] == 1) & (warn == 0)
           & (test["level_cm"] < 100)).sum())
r2 = r2_score(test["level_cm"], guess3)
card = model_card(cm, err3.mean(), r2, near, low, len(test))
print(card)
with open("model_card.txt", "w") as f:
    f.write(card)

# The book prints:
#   MODEL CARD: crossing warning, version 1
#   What it is for: warn that the crossing may need closing
#   What it learned from: season 1, 92 days, three rain inputs
#   What it was tested on: season 2, 92 days it never saw
#   How it scored: level off by 5.8 cm on average;
#     R2 0.95; caught 7 of 10 closures
#     with 4 false alarms
#   Where it fails: 3 closures missed; 3 had low water
#   How sure to be: within 10 cm on 79 of 92 test days
#   Who answers for it: _______________ (a person signs)
