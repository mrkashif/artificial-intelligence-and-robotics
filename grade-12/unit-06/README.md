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
| [`practice-06.ipynb`](practice-06.ipynb) | Practice challenges with hints, built on this unit's programs | Use the green practice button in the Practice section below, or open it in Jupyter |
| [`margalla_grids.npz`](margalla_grids.npz) | Data the programs open by name | Keep it in the same folder as the program |
| [`nullah_gauge.csv`](nullah_gauge.csv) | Data the programs open by name | Keep it in the same folder as the program |
| [`nullah_season3.csv`](nullah_season3.csv) | New data for the practice notebook, not in the book | Keep it in the same folder as the notebook |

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
| [`nullah_season3.csv`](nullah_season3.csv) | Table, 92 rows | 2 KB | `season`, `day`, `rain_mm`, `upstream_rain_mm`, `level_cm`, `road_closed` | Practice notebook |

The data in this book is made up for teaching. It is shaped like the real thing, but it is not real readings.

> [!TIP]
> **Lab programs** marked "you find out" have no printed output on purpose. Run them and see what happens.

## Practice

<a href="https://colab.research.google.com/github/mrkashif/artificial-intelligence-and-robotics/blob/main/grade-12/unit-06/practice-06.ipynb"><img src="https://img.shields.io/badge/Open%20the%20practice%20notebook%20in%20Colab-16A34A?style=for-the-badge&logo=googlecolab&logoColor=white" alt="Open the practice notebook in Colab"></a>

Short challenges built on this unit's programs. Run the setup cell first: it rebuilds what the book's programs made. Open a hint only when you are stuck. Your teacher has the answers.

| # | Type | Challenge | What you do |
|---|---|---|---|
| 1 | <img src="https://img.shields.io/badge/%F0%9F%94%AE%20Predict-2563EB?style=flat-square" alt="🔮 Predict"> | **Counting the numbers by hand** | The book's network has 13 numbers to learn. If the hidden layer had 4 cells instead of 3, how many would it have? |
| 2 | <img src="https://img.shields.io/badge/%F0%9F%94%A7%20Change-7C3AED?style=flat-square" alt="🔧 Change"> | **A more careful cut-off** | The book closes the road when the network's output is above 0.5. |
| 3 | <img src="https://img.shields.io/badge/%F0%9F%90%9E%20Fix-DC2626?style=flat-square" alt="🐞 Fix"> | **The forgotten step** | This code tests the network on the third monsoon, but more than half the days come out as "close the road". |
| 4 | <img src="https://img.shields.io/badge/%F0%9F%94%AE%20Predict-2563EB?style=flat-square" alt="🔮 Predict"> | **A smaller frame sorter** | The book's frame sorter uses 8 sliding windows and has 1,259 numbers. |

## Common mistakes

<details>
<summary>Training takes a long time</summary>

In Colab, choose Runtime, then Change runtime type. A normal CPU is enough for this unit.

</details>

<details>
<summary>Your numbers differ slightly from the book</summary>

Neural networks start from random numbers. `keras.utils.set_random_seed` makes runs repeat on one computer, but other versions can differ a little.

</details>

<details>
<summary>Every prediction is the same</summary>

Check that new data is scaled exactly like the training data, here divided by 10.

</details>

<details>
<summary><code>ModuleNotFoundError: No module named &#x27;keras&#x27;</code></summary>

Install TensorFlow with `pip install -r requirements.txt`, or use Colab, where it is already installed.

</details>


---

<p align="center"><a href="../unit-05/#readme">Previous: Unit 5</a> &nbsp;·&nbsp; <a href="../README.md"><b>Grade XII</b></a> &nbsp;·&nbsp; <a href="../unit-07/#readme">Next: Unit 7</a></p>
