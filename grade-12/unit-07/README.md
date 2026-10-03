<p align="center">
  <img src="../../assets/banners/grade-12-unit-07.svg" alt="Grade XII, Unit 7: Vision and Data Science" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Unit-7-0B1F3A?style=flat-square" alt="Unit 7">
  <img src="https://img.shields.io/badge/Area%20D-Machine%20Learning%20and%20AI%20Algorithms-EA580C?style=flat-square" alt="Area D Machine Learning and AI Algorithms">
  <img src="https://img.shields.io/badge/Pages-105%20to%20124-0E7C7B?style=flat-square" alt="Pages 105 to 124">
  <img src="https://img.shields.io/badge/Programs-9-7C3AED?style=flat-square" alt="Programs 9">
  <a href="https://colab.research.google.com/github/mrkashif/artificial-intelligence-and-robotics/blob/main/grade-12/unit-07/unit-07.ipynb"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"></a>
</p>

<p align="center"><b>Author:</b> Muhammad Kashif, MS CS, PhD AI (In Progress)</p>

---

## About this unit

Computer vision with OpenCV: greyscale, thresholds, edges and kernels. Then a full data science workflow on a winter of air-quality readings, from question to chart to decision.

## Files in this folder

| File | What it is | How to use it |
|---|---|---|
| [`unit-07.ipynb`](unit-07.ipynb) | Notebook with every program in book order, and the output the book prints under each one | Press **Open in Colab** above, or open it in Jupyter |
| [`unit-07.py`](unit-07.py) | The same programs as one plain Python file, with the book's output as comments | Open it in Thonny or IDLE and press Run |
| [`practice-07.ipynb`](practice-07.ipynb) | Practice challenges with hints, built on this unit's programs | Use the green practice button in the Practice section below, or open it in Jupyter |
| [`aqi_winter.csv`](aqi_winter.csv) | Data the programs open by name | Keep it in the same folder as the program |
| [`margalla_frames.csv`](margalla_frames.csv) | Data the programs open by name | Keep it in the same folder as the program |
| [`margalla_grids.npz`](margalla_grids.npz) | Data the programs open by name | Keep it in the same folder as the program |
| [`aqi_next_winter.csv`](aqi_next_winter.csv) | New data for the practice notebook, not in the book | Keep it in the same folder as the notebook |

> [!IMPORTANT]
> Run the programs in order, from top to bottom. Later programs use what earlier ones made.

## Programs in this unit

| # | Page | Section | Starts with | Libraries it brings in | Output in the book |
|---|---|---|---|---|---|
| 1 | 108 | Load, Grey, Threshold | <code>import numpy as np</code> | `NumPy`, `cv` | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 2 | 109 | Finding Edges | <code>edges = cv2.Canny(grey, 100, 200)</code> | Uses what earlier programs made | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 3 | 111 | The Same Kernel in OpenCV | <code>k = np.array([[-1, -1, -1],</code> | Uses what earlier programs made | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 4 | 115 | Question, Data, Clean, Explore | <code>import pandas as pd</code> | `pandas` | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 5 | 116 | Chart, Then Decision | <code>import seaborn as sns</code> | `seaborn`, `matplotlib` | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 6 | 117 | Winter Air in Numbers | <code>import numpy as np</code> | `NumPy`, `pandas` | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 7 | 118 | What a Mean Hides | <code>import matplotlib.pyplot as plt</code> | `matplotlib` | <img src="https://img.shields.io/badge/no%20output-lightgrey?style=flat-square" alt="no output"> |
| 8 | 120 | Lab Time | <code>calm = air[&quot;wind_kmh&quot;] &lt; 5</code> | Uses what earlier programs made | <img src="https://img.shields.io/badge/you%20find%20out-EA580C?style=flat-square" alt="you find out"> |
| 9 | 121 | Checkpoint: Unit 7 | <code>print(air[air[&quot;aqi&quot;] &gt; 150][&quot;month&quot;].val...</code> | Uses what earlier programs made | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |

## Data files

| File | Kind | Size | Contents | Opened on page |
|---|---|---|---|---|
| [`aqi_winter.csv`](aqi_winter.csv) | Table, 120 rows | 2 KB | `day`, `month`, `wind_kmh`, `aqi` | 117 |
| [`margalla_frames.csv`](margalla_frames.csv) | Table, 300 rows | 7 KB | `frame_id`, `hour`, `temp_c`, `trigger_ms`, `label` | 115 |
| [`margalla_grids.npz`](margalla_grids.npz) | NumPy arrays | 121 KB | `X` 600×16×16, `y` 600 | 108 |
| [`aqi_next_winter.csv`](aqi_next_winter.csv) | Table, 120 rows | 2 KB | `day`, `month`, `wind_kmh`, `aqi` | Practice notebook |

The data in this book is made up for teaching. It is shaped like the real thing, but it is not real readings.

> [!TIP]
> **Lab programs** marked "you find out" have no printed output on purpose. Run them and see what happens.

## Practice

<a href="https://colab.research.google.com/github/mrkashif/artificial-intelligence-and-robotics/blob/main/grade-12/unit-07/practice-07.ipynb"><img src="https://img.shields.io/badge/Open%20the%20practice%20notebook%20in%20Colab-16A34A?style=for-the-badge&logo=googlecolab&logoColor=white" alt="Open the practice notebook in Colab"></a>

Short challenges built on this unit's programs. Run the setup cell first: it rebuilds what the book's programs made. Open a hint only when you are stuck. Your teacher has the answers.

| # | Type | Challenge | What you do |
|---|---|---|---|
| 1 | <img src="https://img.shields.io/badge/%F0%9F%94%AE%20Predict-2563EB?style=flat-square" alt="🔮 Predict"> | **A stricter threshold** | The book kept pixels brighter than 100 and counted 38 white ones. |
| 2 | <img src="https://img.shields.io/badge/%F0%9F%94%A7%20Change-7C3AED?style=flat-square" alt="🔧 Change"> | **Turning the kernel on its side** | The book's kernel finds edges that run across the picture. |
| 3 | <img src="https://img.shields.io/badge/%F0%9F%90%9E%20Fix-DC2626?style=flat-square" alt="🐞 Fix"> | **The months in the wrong order** | This prints the monthly averages, but the months come out as Dec, Feb, Jan, Nov. |
| 4 | <img src="https://img.shields.io/badge/%F0%9F%86%95%20New%20data-EA580C?style=flat-square" alt="🆕 New data"> | **The next winter** | `aqi_next_winter.csv` is the following winter. |
| 5 | <img src="https://img.shields.io/badge/%F0%9F%9A%80%20Extend-16A34A?style=flat-square" alt="🚀 Extend"> | **Calm days, a second time** | The book's lab compared calm days, with wind under 5 km/h, against windy days. |

## Common mistakes

<details>
<summary><code>cv2.imread</code> returns <code>None</code></summary>

The file name is wrong or the file is in another folder. OpenCV does not raise an error, it just gives `None`.

</details>

<details>
<summary><code>ModuleNotFoundError: No module named &#x27;cv2&#x27;</code></summary>

The package is called `opencv-python-headless`. Install it with `pip install -r requirements.txt`.

</details>

<details>
<summary>The chart file is empty or overlaps the last one</summary>

Call `plt.figure()` before each new chart, and `plt.savefig` before `plt.show`.

</details>


---

<p align="center"><a href="../unit-06/#readme">Previous: Unit 6</a> &nbsp;·&nbsp; <a href="../README.md"><b>Grade XII</b></a> &nbsp;·&nbsp; <a href="../unit-08/#readme">Next: Unit 8</a></p>
