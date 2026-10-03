<p align="center">
  <img src="../../assets/banners/grade-12-unit-09.svg" alt="Grade XII, Unit 9: Agentic AI and the Chatbot Build" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Unit-9-0B1F3A?style=flat-square" alt="Unit 9">
  <img src="https://img.shields.io/badge/Area%20D-Machine%20Learning%20and%20AI%20Algorithms-EA580C?style=flat-square" alt="Area D Machine Learning and AI Algorithms">
  <img src="https://img.shields.io/badge/Pages-141%20to%20156-0E7C7B?style=flat-square" alt="Pages 141 to 156">
  <img src="https://img.shields.io/badge/Programs-10-7C3AED?style=flat-square" alt="Programs 10">
  <a href="https://colab.research.google.com/github/mrkashif/artificial-intelligence-and-robotics/blob/main/grade-12/unit-09/unit-09.ipynb"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"></a>
</p>

<p align="center"><b>Author:</b> Muhammad Kashif, MS CS, PhD AI (In Progress)</p>

---

## About this unit

Build a college help chatbot step by step, judge it on questions it never saw, teach it to say "I do not know", test it from Gilgit, then turn it into an agent.

## Files in this folder

| File | What it is | How to use it |
|---|---|---|
| [`unit-09.ipynb`](unit-09.ipynb) | Notebook with every program in book order, and the output the book prints under each one | Press **Open in Colab** above, or open it in Jupyter |
| [`unit-09.py`](unit-09.py) | The same programs as one plain Python file, with the book's output as comments | Open it in Thonny or IDLE and press Run |
| [`practice-09.ipynb`](practice-09.ipynb) | Practice challenges with hints, built on this unit's programs | Use the green practice button in the Practice section below, or open it in Jupyter |
| [`chat_eval.csv`](chat_eval.csv) | Data the programs open by name | Keep it in the same folder as the program |
| [`chat_offtopic.csv`](chat_offtopic.csv) | Data the programs open by name | Keep it in the same folder as the program |
| [`school_faq.csv`](school_faq.csv) | Data the programs open by name | Keep it in the same folder as the program |
| [`chat_new_questions.csv`](chat_new_questions.csv) | New data for the practice notebook, not in the book | Keep it in the same folder as the notebook |

> [!IMPORTANT]
> Run the programs in order, from top to bottom. Later programs use what earlier ones made.

## Programs in this unit

| # | Page | Section | Starts with | Libraries it brings in | Output in the book |
|---|---|---|---|---|---|
| 1 | 143 | Step 1 · The Ladder, Inside a Class | <code>import pandas as pd</code> | `pandas` | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 2 | 144 | Step 2 · Words into Tokens | <code>import nltk</code> | `NLTK` | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 3 | 144 | Step 2 · Words into Tokens | <code>from sklearn.feature_extraction.text imp...</code> | `scikit-learn` | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 4 | 145 | Step 3 · Learning the Replies | <code>from sklearn.naive_bayes import Multinom...</code> | `scikit-learn` | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 5 | 146 | Step 4 · Judged on Questions It Never Saw | <code>test = pd.read_csv(&quot;chat_eval.csv&quot;)</code> | Uses what earlier programs made | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 6 | 147 | Step 5 · Saying I Do Not Know | <code>off = pd.read_csv(&quot;chat_offtopic.csv&quot;)</code> | Uses what earlier programs made | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 7 | 147 | Step 5 · Saying I Do Not Know | <code>bot.threshold = 0.2</code> | Uses what earlier programs made | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 8 | 149 | Noor's Test from Gilgit | <code>for word in [&quot;bus&quot;, &quot;exam&quot;, &quot;lab&quot;]:</code> | Uses what earlier programs made | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 9 | 150 | Step 7 · From Chatbot to Agent | <code>TIMETABLE = {&quot;monday&quot;: &quot;English, Maths,...</code> | Uses what earlier programs made | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 10 | 151 | The Agent, and Its First Mistake | <code>DAYS = [&quot;monday&quot;, &quot;tuesday&quot;, &quot;wednesday&quot;...</code> | Uses what earlier programs made | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |

## Data files

| File | Kind | Size | Contents | Opened on page |
|---|---|---|---|---|
| [`chat_eval.csv`](chat_eval.csv) | Table, 12 rows | 2 KB | `question`, `intent`, `answer` | 146 |
| [`chat_offtopic.csv`](chat_offtopic.csv) | Table, 6 rows | 1 KB | `question` | 147 |
| [`school_faq.csv`](school_faq.csv) | Table, 48 rows | 7 KB | `question`, `intent`, `answer` | 143 |
| [`chat_new_questions.csv`](chat_new_questions.csv) | Table, 12 rows | 1 KB | `question`, `intent` | Practice notebook |

The data in this book is made up for teaching. It is shaped like the real thing, but it is not real readings.

> [!NOTE]
> **Teacher setup, once.** The book asks the teacher to download three NLTK word lists, `punkt_tab`, `stopwords` and `wordnet`, before the lab. The first cell of the notebook and the top of the Python file do this.

## Practice

<a href="https://colab.research.google.com/github/mrkashif/artificial-intelligence-and-robotics/blob/main/grade-12/unit-09/practice-09.ipynb"><img src="https://img.shields.io/badge/Open%20the%20practice%20notebook%20in%20Colab-16A34A?style=for-the-badge&logo=googlecolab&logoColor=white" alt="Open the practice notebook in Colab"></a>

Short challenges built on this unit's programs. Run the setup cell first: it rebuilds what the book's programs made. Open a hint only when you are stuck. Your teacher has the answers.

| # | Type | Challenge | What you do |
|---|---|---|---|
| 1 | <img src="https://img.shields.io/badge/%F0%9F%94%AE%20Predict-2563EB?style=flat-square" alt="🔮 Predict"> | **What will it guess?** | Before you run, guess which intent the learned bot picks for each question, and whether it will be sure. |
| 2 | <img src="https://img.shields.io/badge/%F0%9F%86%95%20New%20data-EA580C?style=flat-square" alt="🆕 New data"> | **Twelve questions it never saw** | `chat_new_questions.csv` has twelve new questions, one for each intent, worded differently from the book. |
| 3 | <img src="https://img.shields.io/badge/%F0%9F%90%9E%20Fix-DC2626?style=flat-square" alt="🐞 Fix"> | **The agent that forgot every day** | This version of the agent answers "No timetable" for every day, even Tuesday. |
| 4 | <img src="https://img.shields.io/badge/%F0%9F%9A%80%20Extend-16A34A?style=flat-square" alt="🚀 Extend"> | **A weekend answer** | The college is closed on Saturday and Sunday. |
| 5 | <img src="https://img.shields.io/badge/%F0%9F%94%A7%20Change-7C3AED?style=flat-square" alt="🔧 Change"> | **Teaching it more, fairly** | The bot missed "What if I was absent yesterday" in the book's test. |

## Common mistakes

<details>
<summary><code>LookupError: Resource punkt_tab not found</code></summary>

Run the setup cell. It downloads the word lists the book asks the teacher to download once.

</details>

<details>
<summary>The bot answers everything with "I do not know"</summary>

The threshold is too high. Print `bot.guess(question)` to see how sure it is.

</details>

<details>
<summary>A test score that jumps to 12 of 12</summary>

Check that no test question was added to the training questions.

</details>

<details>
<summary><code>AttributeError: &#x27;Chatbot&#x27; object has no attribute &#x27;guess&#x27;</code></summary>

Only `LearningBot` can guess. Make the bot from `LearningBot` and call `learn` first.

</details>


---

<p align="center"><a href="../unit-08/#readme">Previous: Unit 8</a> &nbsp;·&nbsp; <a href="../README.md"><b>Grade XII</b></a> &nbsp;·&nbsp; <a href="../unit-10/#readme">Next: Unit 10</a></p>
