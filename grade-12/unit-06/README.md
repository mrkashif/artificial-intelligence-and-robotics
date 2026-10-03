<p align="center">
  <img src="../../assets/banners/grade-12-unit-06.svg" alt="Grade XII, Unit 6: Deep Learning Frameworks" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Unit-6-0B1F3A?style=flat-square" alt="Unit 6">
  <img src="https://img.shields.io/badge/Area%20C-Programming%20and%20Logical%20Thinking-7C3AED?style=flat-square" alt="Area C Programming and Logical Thinking">
  <img src="https://img.shields.io/badge/Pages-79%20to%20104-0E7C7B?style=flat-square" alt="Pages 79 to 104">
  <img src="https://img.shields.io/badge/Programs-14-7C3AED?style=flat-square" alt="Programs 14">
  <a href="https://colab.research.google.com/github/mrkashif/artificial-intelligence-and-robotics/blob/main/grade-12/unit-06/unit-06.ipynb"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"></a>
</p>

<p align="center"><b>Author:</b> Muhammad Kashif, MS CS, PhD AI (In Progress)</p>

---

## About this unit

Deep learning with TensorFlow and Keras. A small network learns the crossing from the gauge data, early stopping finds the right moment to stop, and a convolutional network sorts Margalla camera-trap frames.

## Files in this folder

| File | What it is | How to use it |
|---|---|---|
| [`unit-06.ipynb`](unit-06.ipynb) | Notebook with every program in book order, and the output the book prints under each one | Press **Open in Colab** above, or open it in Jupyter |
| [`unit-06.py`](unit-06.py) | The same programs as one plain Python file, with the book's output as comments | Open it in Thonny or IDLE and press Run |
| [`margalla_grids.npz`](margalla_grids.npz) | Data the programs open by name | Keep it in the same folder as the program |
| [`nullah_gauge.csv`](nullah_gauge.csv) | Data the programs open by name | Keep it in the same folder as the program |

> [!IMPORTANT]
> Run the programs in order, from top to bottom. Later programs use what earlier ones made.

## Programs in this unit

| # | Page | Section | Starts with | Libraries it brings in | Output in the book |
|---|---|---|---|---|---|
| 1 | 81 | Two Frameworks, One Idea | <code>import tensorflow as tf</code> | `TensorFlow`, `Keras` | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 2 | 82 | The Nullah Gauge, Again | <code>import numpy as np</code> | `NumPy`, `pandas`, `Keras` | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 3 | 83 | Three Rows, Thirteen Numbers | <code>keras.utils.set_random_seed(5)       # t...</code> | Uses what earlier programs made | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 4 | 84 | Nudge and Check, in One Line | <code>model.compile(metrics=[&quot;accuracy&quot;], loss...</code> | Uses what earlier programs made | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 5 | 86 | Season 2: The Test | <code>p = model.predict(X_test, verbose=0).rav...</code> | Uses what earlier programs made | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 6 | 87 | Reading the Gates Keras Set | <code>w1, b1, w2, b2 = model.get_weights()</code> | Uses what earlier programs made | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 7 | 90 | Bigger Is Not Better | <code>def make_big():</code> | Uses what earlier programs made | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 8 | 91 | Stop at the Bottom of the Curve | <code>keras.utils.set_random_seed(4)</code> | Uses what earlier programs made | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 9 | 92 | From a Table to a Picture | <code>d = np.load(&quot;margalla_grids.npz&quot;)</code> | Uses what earlier programs made | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 10 | 93 | A Network That Slides | <code>X_train, y_train = X[:400], y[:400]</code> | Uses what earlier programs made | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 11 | 94 | Training the Frame Sorter | <code>cnn.compile(metrics=[&quot;accuracy&quot;], optimi...</code> | Uses what earlier programs made | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 12 | 95 | Two Hundred Right, Then Dawn | <code>said = cnn.predict(X_test, verbose=0).ar...</code> | Uses what earlier programs made | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 13 | 96 | Hand It Over | <code>cnn.save(&quot;frame_sorter.keras&quot;)</code> | Uses what earlier programs made | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 14 | 100 | Lab Time, continued | <code>X_more = np.concatenate([X_train, np.cli...</code> | Uses what earlier programs made | <img src="https://img.shields.io/badge/you%20find%20out-EA580C?style=flat-square" alt="you find out"> |

## Data files

| File | Kind | Size | Contents | Opened on page |
|---|---|---|---|---|
| [`margalla_grids.npz`](margalla_grids.npz) | NumPy arrays | 121 KB | `X` 600×16×16, `y` 600 | 92 |
| [`nullah_gauge.csv`](nullah_gauge.csv) | Table, 184 rows | 3 KB | `season`, `day`, `rain_mm`, `upstream_rain_mm`, `level_cm`, `road_closed` | 82 |

The data in this book is made up for teaching. It is shaped like the real thing, but it is not real readings.

> [!TIP]
> **Lab programs** marked "you find out" have no printed output on purpose. Run them and see what happens.

---

<p align="center"><a href="../unit-05/#readme">Previous: Unit 5</a> &nbsp;·&nbsp; <a href="../README.md"><b>Grade XII</b></a> &nbsp;·&nbsp; <a href="../unit-07/#readme">Next: Unit 7</a></p>
