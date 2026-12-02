# Code 4.4: Test which columns keep every group at 3 or more
import pandas as pd

survey = pd.read_csv("club_survey.csv")

def smallest_group(columns):
    return survey.groupby(columns).size().min()

choices = [["age", "sector", "section"], ["age", "section"],
           ["age", "sector"], ["sector"], ["section"]]
for columns in choices:
    size = smallest_group(columns)
    if size >= 3:
        print(columns, size, "Pass")
    else:
        print(columns, size, "Too small")
