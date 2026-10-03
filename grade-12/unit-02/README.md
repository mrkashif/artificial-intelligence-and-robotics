<p align="center">
  <img src="../../assets/banners/grade-12-unit-02.svg" alt="Grade XII, Unit 2: Safety, Alignment and the Next Decade" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Unit-2-0B1F3A?style=flat-square" alt="Unit 2">
  <img src="https://img.shields.io/badge/Area%20A-Fundamentals%20of%20AI%20and%20Robotics-2563EB?style=flat-square" alt="Area A Fundamentals of AI and Robotics">
  <img src="https://img.shields.io/badge/Pages-17%20to%2026-0E7C7B?style=flat-square" alt="Pages 17 to 26">
  <img src="https://img.shields.io/badge/Explore-beyond%20the%20book-0D9488?style=flat-square" alt="Explore beyond the book">
</p>

<p align="center"><b>Author:</b> Muhammad Kashif, MS CS, PhD AI (In Progress)</p>

---

## About this unit

What it means for AI to be safe and to do what people intend, and what the next ten years may bring.

> [!NOTE]
> The book has no programs in this unit. The **Explore** notebook below turns the unit's main ideas into code you can run. It goes beyond the book, it is optional, and it uses only what you met in Grades XI and XII.

## Explore: beyond the book

<a href="https://colab.research.google.com/github/mrkashif/artificial-intelligence-and-robotics/blob/main/grade-12/unit-02/explore-02.ipynb"><img src="https://img.shields.io/badge/Open%20the%20Explore%20notebook%20in%20Colab-0D9488?style=for-the-badge&logo=googlecolab&logoColor=white" alt="Open the Explore notebook in Colab"></a>

See the gap between what a machine is told and what its makers meant, then build the unit's fail-safe gate for the nullah crossing, test it on its hardest cases, and give a person a stop button.

| File | What it is | How to use it |
|---|---|---|
| [`explore-02.ipynb`](explore-02.ipynb) | A guided walk-through: every step is working code with a short explanation, then tasks to try | Press the button above, or open it in Jupyter, and run the cells in order |
| [`nullah_gauge.csv`](nullah_gauge.csv) | The gauge data from Units 3 to 6 | Keep it in the same folder as the notebook |

### What you will do

1. **Told, not meant.** A feed has eight videos to choose from.
2. **A better objective, checked.** The unit asks you to rewrite an objective so it comes closer to what was meant, and to say how you would check it.
3. **A gate that fails safe.** At the crossing, a gauge measures the water.
4. **A stormy season with a dying gauge.** Now run both gates through season 2.
5. **Test it on the hardest cases.** Testing means trying the system, before anyone uses it, on the cases where it is most likely to fail.
6. **Oversight: a person who can stop it.** Oversight means a named person watches the system and can stop it.

### Try it yourself

| # | Task | What you do |
|---|---|---|
| 1 | **The Breaker's fourth failure** | In the unit's lab, the Breaker invents a failure the design has not met. |
| 2 | **Rewrite another objective** | A quiz app is told: "make the number of questions answered as high as possible." Its makers meant: "help students learn." Write the feed's `top3` idea for quizzes: each quiz below has questions answered and a learning score. |

Open a hint in the notebook only when you are stuck. Your teacher has the answers.

## Common mistakes

<details>
<summary><code>AssertionError</code> in Step 5</summary>

One test failed. The message tells you which reading and what the gate gave. Fix the gate, not the test, unless the test itself is wrong.

</details>

<details>
<summary>Step 4 gives different numbers on another computer</summary>

It should not: `random.seed(9)` picks the same silent days every time. Check that you ran Step 3 first.

</details>

<details>
<summary><code>TypeError: &#x27;&gt;=&#x27; not supported between NoneType and int</code></summary>

Check for `None` before comparing the reading with a number.

</details>


---

<p align="center"><a href="../unit-01/#readme">Previous: Unit 1</a> &nbsp;·&nbsp; <a href="../README.md"><b>Grade XII</b></a> &nbsp;·&nbsp; <a href="../unit-03/#readme">Next: Unit 3</a></p>
