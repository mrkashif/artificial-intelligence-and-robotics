<p align="center">
  <img src="../../assets/banners/grade-12-unit-01.svg" alt="Grade XII, Unit 1: Intelligent Systems End-to-End" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Unit-1-0B1F3A?style=flat-square" alt="Unit 1">
  <img src="https://img.shields.io/badge/Area%20A-Fundamentals%20of%20AI%20and%20Robotics-2563EB?style=flat-square" alt="Area A Fundamentals of AI and Robotics">
  <img src="https://img.shields.io/badge/Pages-7%20to%2016-0E7C7B?style=flat-square" alt="Pages 7 to 16">
  <img src="https://img.shields.io/badge/Explore-beyond%20the%20book-0D9488?style=flat-square" alt="Explore beyond the book">
</p>

<p align="center"><b>Author:</b> Muhammad Kashif, MS CS, PhD AI (In Progress)</p>

---

## About this unit

Follow an intelligent system from end to end: the metro control room, a warehouse, and the planned city itself.

> [!NOTE]
> The book has no programs in this unit. The **Explore** notebook below turns the unit's main ideas into code you can run. It goes beyond the book, it is optional, and it uses only what you met in Grades XI and XII.

## Explore: beyond the book

<a href="https://colab.research.google.com/github/mrkashif/artificial-intelligence-and-robotics/blob/main/grade-12/unit-01/explore-01.ipynb"><img src="https://img.shields.io/badge/Open%20the%20Explore%20notebook%20in%20Colab-0D9488?style=for-the-badge&logo=googlecolab&logoColor=white" alt="Open the Explore notebook in Colab"></a>

Build a whole intelligent system for the nullah crossing, with all four parts from the unit: Sense, Reason, Act and Learn. Then find the person, break the sensor, and evaluate it with the unit's five questions.

| File | What it is | How to use it |
|---|---|---|
| [`explore-01.ipynb`](explore-01.ipynb) | A guided walk-through: every step is working code with a short explanation, then tasks to try | Press the button above, or open it in Jupyter, and run the cells in order |
| [`nullah_gauge.csv`](nullah_gauge.csv) | The gauge data from Units 3 to 6 | Keep it in the same folder as the notebook |

### What you will do

1. **Sense.** The sensor is the gauge.
2. **Reason.** Reason is where something must be guessed, so this is where AI would sit.
3. **Act.** Act changes something in the world.
4. **Learn, and close the loop.** After each day, the system checks what really happened.
5. **Find the person.** Unit 1 says: four parts, and a person somewhere.
6. **Break one layer.** Unit 1 says a wrong sensor fools a perfect model.

### Try it yourself

| # | Task | What you do |
|---|---|---|
| 1 | **Change what the system learns** | Make a miss count less: lower the limit by 1 instead of 2 after a missed flood. |
| 2 | **Evaluate, not admire** | Answer the unit's five questions about the system you built, one line each. |

Open a hint in the notebook only when you are stuck. Your teacher has the answers.

## Common mistakes

<details>
<summary><code>NameError: name &#x27;limit&#x27; is not defined</code></summary>

Run the cells in order. Step 4 makes `limit`, and later steps use it.

</details>

<details>
<summary>The numbers change each time you run Step 4 again</summary>

Step 4 starts from a limit of 35 each time, so it should not. If you changed `limit` by hand in another cell, run the notebook again from the top.

</details>

<details>
<summary><code>FileNotFoundError: nullah_gauge.csv</code></summary>

Run the first cell in Colab, or keep the data file beside the notebook.

</details>


---

<p align="center"><a href="../README.md"><b>Grade XII</b></a> &nbsp;·&nbsp; <a href="../unit-02/#readme">Next: Unit 2</a></p>
