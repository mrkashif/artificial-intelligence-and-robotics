from scipy import stats
from sklearn.linear_model import LinearRegression
from gauge import load, three
train, test = load()
two = ["rain_mm", "upstream_rain_mm"]
line2 = LinearRegression().fit(train[two], train["level_cm"])
line3 = LinearRegression().fit(train[three], train["level_cm"])
err2 = (test["level_cm"] - line2.predict(test[two])).abs()
err3 = (test["level_cm"] - line3.predict(test[three])).abs()
print(round(err2.mean(), 1), round(err3.mean(), 1))
print((err3 < err2).sum(), (err3 > err2).sum())
check = stats.ttest_rel(err2, err3)
print(round(check.statistic, 2), round(check.pvalue, 4))
