<p align="center">
  <img src="../../assets/banners/grade-12-unit-05.svg" alt="Grade XII, Unit 5: Classical ML in Practice" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Unit-5-0B1F3A?style=flat-square" alt="Unit 5">
  <img src="https://img.shields.io/badge/Area%20C-Programming%20and%20Logical%20Thinking-7C3AED?style=flat-square" alt="Area C Programming and Logical Thinking">
  <img src="https://img.shields.io/badge/Pages-53%20to%2078-0E7C7B?style=flat-square" alt="Pages 53 to 78">
  <img src="https://img.shields.io/badge/Programs-19-7C3AED?style=flat-square" alt="Programs 19">
  <a href="https://colab.research.google.com/github/mrkashif/artificial-intelligence-and-robotics/blob/main/grade-12/unit-05/unit-05.ipynb"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"></a>
</p>

<p align="center"><b>Author:</b> Muhammad Kashif, MS CS, PhD AI (In Progress)</p>

---

## About this unit

Classical machine learning on two monsoons of nullah gauge data: a baseline first, then linear regression, a decision tree, cross-validation, the confusion matrix, scaling, a pipeline, a check in SciPy, and a model card the program writes itself.

## Files in this folder

| File | What it is | How to use it |
|---|---|---|
| [`unit-05.ipynb`](unit-05.ipynb) | Notebook with every program in book order, and the output the book prints under each one | Press **Open in Colab** above, or open it in Jupyter |
| [`unit-05.py`](unit-05.py) | The same programs as one plain Python file, with the book's output as comments | Open it in Thonny or IDLE and press Run |
| [`practice-05.ipynb`](practice-05.ipynb) | Practice challenges with hints, built on this unit's programs | Use the green practice button in the Practice section below, or open it in Jupyter |
| [`nullah_gauge.csv`](nullah_gauge.csv) | Data the programs open by name | Keep it in the same folder as the program |
| [`nullah_season3.csv`](nullah_season3.csv) | New data for the practice notebook, not in the book | Keep it in the same folder as the notebook |

> [!IMPORTANT]
> Run the programs in order, from top to bottom. Later programs use what earlier ones made.

## Programs in this unit

| # | Page | Section | Starts with | Libraries it brings in | Output in the book |
|---|---|---|---|---|---|
| 1 | 55 | The Gauge Series | <code>import pandas as pd</code> | `pandas` | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 2 | 56 | Split by Season, Not by Chance | <code>train = gauge[gauge[&quot;season&quot;] == 1]</code> | Uses what earlier programs made | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 3 | 57 | The Baseline Comes First | <code>from sklearn.metrics import mean_absolut...</code> | `scikit-learn` | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 4 | 58 | A Line from Rain to Level | <code>from sklearn.linear_model import LinearR...</code> | `scikit-learn` | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 5 | 59 | Two Inputs, and a Score Called R² | <code>from sklearn.metrics import r2_score</code> | `scikit-learn` | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 6 | 60 | Where the Line Misses | <code>miss = (test[&quot;level_cm&quot;] - guess2).round()</code> | Uses what earlier programs made | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 7 | 61 | Yesterday's Rain Upstream | <code>up = gauge.groupby(&quot;season&quot;)[&quot;upstream_r...</code> | Uses what earlier programs made | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 8 | 62 | A Tree for the Crossing | <code>from sklearn.tree import DecisionTreeCla...</code> | `scikit-learn` | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 9 | 63 | Choosing the Depth Without Peeking | <code>from sklearn.model_selection import cros...</code> | `scikit-learn` | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 10 | 64 | The Matrix, Printed by the Program | <code>from sklearn.metrics import confusion_ma...</code> | `scikit-learn` | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 11 | 64 | The Matrix, Printed by the Program | <code>from sklearn.metrics import precision_sc...</code> | `scikit-learn` | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 12 | 65 | Reading the Misses | <code>missed = test[(test[&quot;road_closed&quot;] == 1)...</code> | Uses what earlier programs made | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 13 | 66 | Catching More Closures | <code>seen = line3.predict(train[three])</code> | Uses what earlier programs made | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 14 | 67 | Feature Scaling | <code>level = gauge.groupby(&quot;season&quot;)[&quot;level_c...</code> | `scikit-learn` | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 15 | 68 | One Pipeline | <code>from sklearn.pipeline import Pipeline</code> | `scikit-learn` | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 16 | 68 | One Pipeline | <code>s = cross_val_score(pipe, train[mix], tr...</code> | Uses what earlier programs made | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 17 | 69 | Is the Gain Real? One Check in SciPy | <code>from scipy import stats</code> | `SciPy` | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 18 | 70 | The Program Writes the Card | <code>def model_card(cm, mae_cm, r2, near, low...</code> | Uses what earlier programs made | <img src="https://img.shields.io/badge/no%20output-lightgrey?style=flat-square" alt="no output"> |
| 19 | 70 | The Program Writes the Card | <code>cm = confusion_matrix(test[&quot;road_closed&quot;...</code> | Uses what earlier programs made | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |

## Data files

| File | Kind | Size | Contents | Opened on page |
|---|---|---|---|---|
| [`nullah_gauge.csv`](nullah_gauge.csv) | Table, 184 rows | 3 KB | `season`, `day`, `rain_mm`, `upstream_rain_mm`, `level_cm`, `road_closed` | 55 |
| [`nullah_season3.csv`](nullah_season3.csv) | Table, 92 rows | 2 KB | `season`, `day`, `rain_mm`, `upstream_rain_mm`, `level_cm`, `road_closed` | Practice notebook |

The data in this book is made up for teaching. It is shaped like the real thing, but it is not real readings.


## Practice

<a href="https://colab.research.google.com/github/mrkashif/artificial-intelligence-and-robotics/blob/main/grade-12/unit-05/practice-05.ipynb"><img src="https://img.shields.io/badge/Open%20the%20practice%20notebook%20in%20Colab-16A34A?style=for-the-badge&logo=googlecolab&logoColor=white" alt="Open the practice notebook in Colab"></a>

Short challenges built on this unit's programs. Run the setup cell first: it rebuilds what the book's programs made. Open a hint only when you are stuck. Your teacher has the answers.

| # | Type | Challenge | What you do |
|---|---|---|---|
| 1 | <img src="https://img.shields.io/badge/%F0%9F%94%AE%20Predict-2563EB?style=flat-square" alt="🔮 Predict"> | **The one-question tree** | A tree of depth 1 asks only one question. Before you run, guess which of the three inputs it will ask about, and roughly what limit it will use. |
| 2 | <img src="https://img.shields.io/badge/%F0%9F%94%A7%20Change-7C3AED?style=flat-square" alt="🔧 Change"> | **Moving the warning line** | The book warns when the predicted level is 90 cm or more. |
| 3 | <img src="https://img.shields.io/badge/%F0%9F%90%9E%20Fix-DC2626?style=flat-square" alt="🐞 Fix"> | **A score that is too good** | A classmate reports a much better score than the book's 5.8 cm. |
| 4 | <img src="https://img.shields.io/badge/%F0%9F%86%95%20New%20data-EA580C?style=flat-square" alt="🆕 New data"> | **The line meets a third monsoon** | Load `nullah_season3.csv`. Add yesterday's upstream rain exactly as the book did. |
| 5 | <img src="https://img.shields.io/badge/%F0%9F%9A%80%20Extend-16A34A?style=flat-square" alt="🚀 Extend"> | **Warnings on the new season** | Using your predictions for season 3, warn at 90 cm as the book does. |

## Common mistakes

<details>
<summary><code>KeyError: &#x27;upstream_yday_mm&#x27;</code></summary>

This column is made by a program on page 61. Run the programs in order, or add the column again.

</details>

<details>
<summary><code>ValueError: Expected 2D array</code></summary>

Give scikit-learn a table, not a single column: `train[["rain_mm"]]` with two pairs of brackets.

</details>

<details>
<summary>A score far better than the book's</summary>

Check that the model never saw the test season. Train on season 1, test on season 2.

</details>

<details>
<summary>Different numbers from the book</summary>

Check your library versions against `requirements.txt`. The idea stays the same.

</details>


---

<p align="center"><a href="../unit-04/#readme">Previous: Unit 4</a> &nbsp;·&nbsp; <a href="../README.md"><b>Grade XII</b></a> &nbsp;·&nbsp; <a href="../unit-06/#readme">Next: Unit 6</a></p>
