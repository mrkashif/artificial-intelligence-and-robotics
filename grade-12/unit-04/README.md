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
| [`practice-04.ipynb`](practice-04.ipynb) | Practice challenges with hints, built on this unit's programs | Use the green practice button in the Practice section below, or open it in Jupyter |
| [`nullah_gauge.csv`](nullah_gauge.csv) | Data the programs open by name | Keep it in the same folder as the program |
| [`nullah_season3.csv`](nullah_season3.csv) | New data for the practice notebook, not in the book | Keep it in the same folder as the notebook |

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
| [`nullah_season3.csv`](nullah_season3.csv) | Table, 92 rows | 2 KB | `season`, `day`, `rain_mm`, `upstream_rain_mm`, `level_cm`, `road_closed` | Practice notebook |

The data in this book is made up for teaching. It is shaped like the real thing, but it is not real readings.


## Practice

<a href="https://colab.research.google.com/github/mrkashif/artificial-intelligence-and-robotics/blob/main/grade-12/unit-04/practice-04.ipynb"><img src="https://img.shields.io/badge/Open%20the%20practice%20notebook%20in%20Colab-16A34A?style=for-the-badge&logo=googlecolab&logoColor=white" alt="Open the practice notebook in Colab"></a>

Short challenges built on this unit's programs. Run the setup cell first: it rebuilds what the book's programs made. Open a hint only when you are stuck. Your teacher has the answers.

| # | Type | Challenge | What you do |
|---|---|---|---|
| 1 | <img src="https://img.shields.io/badge/%F0%9F%94%AE%20Predict-2563EB?style=flat-square" alt="🔮 Predict"> | **Which check wins?** | Before you run, write what the board shows for each of these three days. |
| 2 | <img src="https://img.shields.io/badge/%F0%9F%90%9E%20Fix-DC2626?style=flat-square" alt="🐞 Fix"> | **The board that ignored the warden** | A classmate rewrote the board, and now it says AMBER on a day the warden closed the road. |
| 3 | <img src="https://img.shields.io/badge/%F0%9F%9A%80%20Extend-16A34A?style=flat-square" alt="🚀 Extend"> | **Water already over the road** | Add a third input, `level_cm`, with a default of `None`. |
| 4 | <img src="https://img.shields.io/badge/%F0%9F%86%95%20New%20data-EA580C?style=flat-square" alt="🆕 New data"> | **Does the 19 mm rule survive a third monsoon?** | The 19 mm rule came from season 1 and was tested on season 2. |

## Common mistakes

<details>
<summary>The board never says RED</summary>

Check the order of the `if` lines. The function stops at the first one that is true.

</details>

<details>
<summary><code>TypeError: &#x27;&gt;=&#x27; not supported between NoneType and float</code></summary>

Check `upstream_mm is None` before you compare it with a number.

</details>

<details>
<summary>A rule that looks perfect</summary>

Did you find the limit and test it on the same season? Find it on season 1 and test it on season 2.

</details>


---

<p align="center"><a href="../unit-03/#readme">Previous: Unit 3</a> &nbsp;·&nbsp; <a href="../README.md"><b>Grade XII</b></a> &nbsp;·&nbsp; <a href="../unit-05/#readme">Next: Unit 5</a></p>
