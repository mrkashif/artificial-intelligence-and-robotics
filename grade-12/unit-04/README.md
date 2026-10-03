<p align="center">
  <img src="../../assets/banners/grade-12-unit-04.svg" alt="Grade XII, Unit 4: Capstone: Build for Your Community" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Unit-4-0B1F3A?style=flat-square" alt="Unit 4">
  <img src="https://img.shields.io/badge/Area%20B-Practical%20Applications-16A34A?style=flat-square" alt="Area B Practical Applications">
  <img src="https://img.shields.io/badge/Pages-41%20to%2052-0E7C7B?style=flat-square" alt="Pages 41 to 52">
  <img src="https://img.shields.io/badge/Programs-3-7C3AED?style=flat-square" alt="Programs 3">
  <a href="https://colab.research.google.com/github/mrkashif/artificial-intelligence-and-robotics/blob/main/grade-12/unit-04/unit-04.ipynb"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"></a>
</p>

<p align="center"><b>Author:</b> Muhammad Kashif, MS CS, PhD AI (In Progress)</p>

---

## About this unit

Build something for your own street, school or sector. The worked example turns the nullah gauge data into a rule and a warning board.

## Files in this folder

| File | What it is | How to use it |
|---|---|---|
| [`unit-04.ipynb`](unit-04.ipynb) | Notebook with every program in book order, and the output the book prints under each one | Press **Open in Colab** above, or open it in Jupyter |
| [`unit-04.py`](unit-04.py) | The same programs as one plain Python file, with the book's output as comments | Open it in Thonny or IDLE and press Run |
| [`nullah_gauge.csv`](nullah_gauge.csv) | Data the programs open by name | Keep it in the same folder as the program |

> [!IMPORTANT]
> Run the programs in order, from top to bottom. Later programs use what earlier ones made.

## Programs in this unit

| # | Page | Section | Starts with | Libraries it brings in | Output in the book |
|---|---|---|---|---|---|
| 1 | 44 | Stage 3 · A Rule From the Data | <code>import pandas as pd</code> | `pandas` | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 2 | 44 | Stage 3 · A Rule From the Data | <code>test = log[log[&quot;season&quot;] == 2]</code> | Uses what earlier programs made | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 3 | 48 | Lab Time | <code>def board(upstream_mm, warden_closed):</code> | Uses what earlier programs made | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |

## Data files

| File | Kind | Size | Contents | Opened on page |
|---|---|---|---|---|
| [`nullah_gauge.csv`](nullah_gauge.csv) | Table, 184 rows | 3 KB | `season`, `day`, `rain_mm`, `upstream_rain_mm`, `level_cm`, `road_closed` | 44 |

The data in this book is made up for teaching. It is shaped like the real thing, but it is not real readings.


---

<p align="center"><a href="../unit-03/#readme">Previous: Unit 3</a> &nbsp;·&nbsp; <a href="../README.md"><b>Grade XII</b></a> &nbsp;·&nbsp; <a href="../unit-05/#readme">Next: Unit 5</a></p>
