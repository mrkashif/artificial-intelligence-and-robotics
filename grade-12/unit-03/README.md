<p align="center">
  <img src="../../assets/banners/grade-12-unit-03.svg" alt="Grade XII, Unit 3: AI for Humanity" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Unit-3-0B1F3A?style=flat-square" alt="Unit 3">
  <img src="https://img.shields.io/badge/Area%20B-Practical%20Applications-16A34A?style=flat-square" alt="Area B Practical Applications">
  <img src="https://img.shields.io/badge/Pages-27%20to%2040-0E7C7B?style=flat-square" alt="Pages 27 to 40">
  <img src="https://img.shields.io/badge/Programs-1-7C3AED?style=flat-square" alt="Programs 1">
  <a href="https://colab.research.google.com/github/mrkashif/artificial-intelligence-and-robotics/blob/main/grade-12/unit-03/unit-03.ipynb"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"></a>
</p>

<p align="center"><b>Author:</b> Muhammad Kashif, MS CS, PhD AI (In Progress)</p>

---

## About this unit

AI for forecasting and early warning, assistive devices and research. One program moves the warning limit on the nullah gauge data and counts what changes.

## Files in this folder

| File | What it is | How to use it |
|---|---|---|
| [`unit-03.ipynb`](unit-03.ipynb) | Notebook with every program in book order, and the output the book prints under each one | Press **Open in Colab** above, or open it in Jupyter |
| [`unit-03.py`](unit-03.py) | The same programs as one plain Python file, with the book's output as comments | Open it in Thonny or IDLE and press Run |
| [`practice-03.ipynb`](practice-03.ipynb) | Practice challenges with hints, built on this unit's programs | Use the green practice button in the Practice section below, or open it in Jupyter |
| [`nullah_gauge.csv`](nullah_gauge.csv) | Data the programs open by name | Keep it in the same folder as the program |
| [`nullah_season3.csv`](nullah_season3.csv) | New data for the practice notebook, not in the book | Keep it in the same folder as the notebook |

> [!IMPORTANT]
> Run the programs in order, from top to bottom. Later programs use what earlier ones made.

## Programs in this unit

| # | Page | Section | Starts with | Libraries it brings in | Output in the book |
|---|---|---|---|---|---|
| 1 | 31 | Moving the Limit | <code>import pandas as pd</code> | `pandas` | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |

## Data files

| File | Kind | Size | Contents | Opened on page |
|---|---|---|---|---|
| [`nullah_gauge.csv`](nullah_gauge.csv) | Table, 184 rows | 3 KB | `season`, `day`, `rain_mm`, `upstream_rain_mm`, `level_cm`, `road_closed` | 31 |
| [`nullah_season3.csv`](nullah_season3.csv) | Table, 92 rows | 2 KB | `season`, `day`, `rain_mm`, `upstream_rain_mm`, `level_cm`, `road_closed` | Practice notebook |

The data in this book is made up for teaching. It is shaped like the real thing, but it is not real readings.


## Practice

<a href="https://colab.research.google.com/github/mrkashif/artificial-intelligence-and-robotics/blob/main/grade-12/unit-03/practice-03.ipynb"><img src="https://img.shields.io/badge/Open%20the%20practice%20notebook%20in%20Colab-16A34A?style=for-the-badge&logo=googlecolab&logoColor=white" alt="Open the practice notebook in Colab"></a>

Short challenges built on this unit's programs. Run the setup cell first: it rebuilds what the book's programs made. Open a hint only when you are stuck. Your teacher has the answers.

| # | Type | Challenge | What you do |
|---|---|---|---|
| 1 | <img src="https://img.shields.io/badge/%F0%9F%94%AE%20Predict-2563EB?style=flat-square" alt="🔮 Predict"> | **A limit between the book's** | The book tried limits of 35, 25 and 15 mm. Before you run the cell, write down whether a limit of 20 mm will catch more floods than 25 mm, and whether it will raise more false alarms. |
| 2 | <img src="https://img.shields.io/badge/%F0%9F%94%A7%20Change-7C3AED?style=flat-square" alt="🔧 Change"> | **The highest limit that misses nothing** | At 15 mm the book's rule missed no floods, but it raised 25 false alarms. |
| 3 | <img src="https://img.shields.io/badge/%F0%9F%9A%80%20Extend-16A34A?style=flat-square" alt="🚀 Extend"> | **Putting a price on mistakes** | Suppose a missed flood is ten times worse than a false alarm. |
| 4 | <img src="https://img.shields.io/badge/%F0%9F%86%95%20New%20data-EA580C?style=flat-square" alt="🆕 New data"> | **A third monsoon** | `nullah_season3.csv` is a monsoon the book never showed. |

## Common mistakes

<details>
<summary><code>FileNotFoundError: nullah_gauge.csv</code></summary>

The data file must sit in the same folder as the program. In Colab, run the first cell, which fetches it.

</details>

<details>
<summary><code>~</code> gives strange numbers</summary>

Use `~` only on a True/False column, such as `~flood`. On a number column it flips the bits instead.

</details>

<details>
<summary><code>and</code> or <code>or</code> gives "truth value of a Series is ambiguous"</summary>

With pandas columns use `&` and `|`, and put each comparison in brackets.

</details>


---

<p align="center"><a href="../unit-02/#readme">Previous: Unit 2</a> &nbsp;·&nbsp; <a href="../README.md"><b>Grade XII</b></a> &nbsp;·&nbsp; <a href="../unit-04/#readme">Next: Unit 4</a></p>
