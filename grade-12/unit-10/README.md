<p align="center">
  <img src="../../assets/banners/grade-12-unit-10.svg" alt="Grade XII, Unit 10: Extreme Robotics" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Unit-10-0B1F3A?style=flat-square" alt="Unit 10">
  <img src="https://img.shields.io/badge/Area%20E-Robotic%20Components-DC2626?style=flat-square" alt="Area E Robotic Components">
  <img src="https://img.shields.io/badge/Pages-157%20to%20178-0E7C7B?style=flat-square" alt="Pages 157 to 178">
  <img src="https://img.shields.io/badge/Programs-1-7C3AED?style=flat-square" alt="Programs 1">
  <a href="https://colab.research.google.com/github/mrkashif/artificial-intelligence-and-robotics/blob/main/grade-12/unit-10/unit-10.ipynb"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"></a>
</p>

<p align="center"><b>Author:</b> Muhammad Kashif, MS CS, PhD AI (In Progress)</p>

---

## About this unit

Robots in extreme places: monsoon crossings, fire watch, collapsed structures and other planets. One program shows what learning adds to a robot, and what it cannot.

## Files in this folder

| File | What it is | How to use it |
|---|---|---|
| [`unit-10.ipynb`](unit-10.ipynb) | Notebook with every program in book order, and the output the book prints under each one | Press **Open in Colab** above, or open it in Jupyter |
| [`unit-10.py`](unit-10.py) | The same programs as one plain Python file, with the book's output as comments | Open it in Thonny or IDLE and press Run |
| [`practice-10.ipynb`](practice-10.ipynb) | Practice challenges with hints, built on this unit's programs | Use the green practice button in the Practice section below, or open it in Jupyter |

> [!IMPORTANT]
> Run the programs in order, from top to bottom. Later programs use what earlier ones made.

## Programs in this unit

| # | Page | Section | Starts with | Libraries it brings in | Output in the book |
|---|---|---|---|---|---|
| 1 | 175 | What Learning Adds, and What It Cannot | <code>from sklearn.neighbors import KNeighbors...</code> | `scikit-learn` | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |


## Practice

<a href="https://colab.research.google.com/github/mrkashif/artificial-intelligence-and-robotics/blob/main/grade-12/unit-10/practice-10.ipynb"><img src="https://img.shields.io/badge/Open%20the%20practice%20notebook%20in%20Colab-16A34A?style=for-the-badge&logo=googlecolab&logoColor=white" alt="Open the practice notebook in Colab"></a>

Short challenges built on this unit's programs. Run the setup cell first: it rebuilds what the book's programs made. Open a hint only when you are stuck. Your teacher has the answers.

| # | Type | Challenge | What you do |
|---|---|---|---|
| 1 | <img src="https://img.shields.io/badge/%F0%9F%94%AE%20Predict-2563EB?style=flat-square" alt="🔮 Predict"> | **Your own nearest square** | Each square has two numbers: brightness from 0 to 9, then roughness from 0 to 9. |
| 2 | <img src="https://img.shields.io/badge/%F0%9F%94%A7%20Change-7C3AED?style=flat-square" alt="🔧 Change"> | **Asking three neighbours** | The book asks only the single nearest square. |
| 3 | <img src="https://img.shields.io/badge/%F0%9F%9A%80%20Extend-16A34A?style=flat-square" alt="🚀 Extend"> | **Three more squares crossed** | Umar's rover crosses three more squares and feels the slip. |

## Common mistakes

<details>
<summary><code>ValueError: Expected 2D array</code></summary>

Give `predict` a list of squares, even for one square: `[[4, 5]]`, with two pairs of brackets.

</details>

<details>
<summary>A different answer from your hand count</summary>

Check the distance rule. The book uses `metric="manhattan"`, which adds the two differences.

</details>


---

<p align="center"><a href="../unit-09/#readme">Previous: Unit 9</a> &nbsp;·&nbsp; <a href="../README.md"><b>Grade XII</b></a> &nbsp;·&nbsp; <a href="../unit-11/#readme">Next: Unit 11</a></p>
