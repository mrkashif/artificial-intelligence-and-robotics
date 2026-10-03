<p align="center">
  <img src="../../assets/banners/grade-12-unit-11.svg" alt="Grade XII, Unit 11: Governance and Professional Identity" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Unit-11-0B1F3A?style=flat-square" alt="Unit 11">
  <img src="https://img.shields.io/badge/Area%20F-Ethics%2C%20Laws%20and%20Careers-0D9488?style=flat-square" alt="Area F Ethics, Laws and Careers">
  <img src="https://img.shields.io/badge/Pages-179%20to%20204-0E7C7B?style=flat-square" alt="Pages 179 to 204">
  <img src="https://img.shields.io/badge/Explore-beyond%20the%20book-0D9488?style=flat-square" alt="Explore beyond the book">
</p>

<p align="center"><b>Author:</b> Muhammad Kashif, MS CS, PhD AI (In Progress)</p>

---

## About this unit

Governance of AI and professional identity: who decides what a machine may do, and what we owe each other when it fails.

> [!NOTE]
> The book has no programs in this unit. The **Explore** notebook below turns the unit's main ideas into code you can run. It goes beyond the book, it is optional, and it uses only what you met in Grades XI and XII.

## Explore: beyond the book

<a href="https://colab.research.google.com/github/mrkashif/artificial-intelligence-and-robotics/blob/main/grade-12/unit-11/explore-11.ipynb"><img src="https://img.shields.io/badge/Open%20the%20Explore%20notebook%20in%20Colab-0D9488?style=for-the-badge&logo=googlecolab&logoColor=white" alt="Open the Explore notebook in Colab"></a>

Audit two systems before you trust them: a shift planner like the unit's case, and a CV ranker that learns an unfair past. See why deleting one column does not fix it, then test it on groups as the unit's rule asks.

| File | What it is | How to use it |
|---|---|---|
| [`explore-11.ipynb`](explore-11.ipynb) | A guided walk-through: every step is working code with a short explanation, then tasks to try | Press the button above, or open it in Jupyter, and run the cells in order |

### What you will do

1. **The shift planner, as it was first built.** Hatchium AI builds a shift planner for a parcel warehouse: twelve workers, sixty late shifts to give out.
2. **Add the override and a fair rule.** In the unit's case, the supervisor had no way to change a shift by hand.
3. **A CV ranker that learns the past.** Now 400 past applicants.
4. **Delete the column. Is it fixed?** The dossier's engineers made certain words stop counting.
5. **Test it on groups.** The unit's example rule says every hiring model must be tested on groups of applicants before launch.

### Try it yourself

| # | Task | What you do |
|---|---|---|
| 1 | **Your recommendation, with conditions** | Datamatics, a company in Islamabad, wants to buy the ranker from Step 4. |
| 2 | **Train it on fair decisions** | Suppose past decisions had been fair, based on skill alone. |
| 3 | **Five questions of your own** | The unit asks you to write a code of no more than five questions. |

Open a hint in the notebook only when you are stuck. Your teacher has the answers.

## Common mistakes

<details>
<summary>Different numbers from a classmate</summary>

The random seeds make every run the same. If yours differ, run the notebook again from the top, in order.

</details>

<details>
<summary><code>ConvergenceWarning</code> from scikit-learn</summary>

A warning, not an error. The model still trained. You can ignore it here.

</details>

<details>
<summary>"The model is fair now, I removed the column"</summary>

Run Step 5. Fairness is shown by a test on groups, not by which columns you removed.

</details>


---

<p align="center"><a href="../unit-10/#readme">Previous: Unit 10</a> &nbsp;·&nbsp; <a href="../README.md"><b>Grade XII</b></a></p>
