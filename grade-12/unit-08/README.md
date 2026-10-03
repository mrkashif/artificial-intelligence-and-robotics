<p align="center">
  <img src="../../assets/banners/grade-12-unit-08.svg" alt="Grade XII, Unit 8: Language AI: NLP and LLMs" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Unit-8-0B1F3A?style=flat-square" alt="Unit 8">
  <img src="https://img.shields.io/badge/Area%20D-Machine%20Learning%20and%20AI%20Algorithms-EA580C?style=flat-square" alt="Area D Machine Learning and AI Algorithms">
  <img src="https://img.shields.io/badge/Pages-125%20to%20140-0E7C7B?style=flat-square" alt="Pages 125 to 140">
  <img src="https://img.shields.io/badge/Programs-7-7C3AED?style=flat-square" alt="Programs 7">
  <a href="https://colab.research.google.com/github/mrkashif/artificial-intelligence-and-robotics/blob/main/grade-12/unit-08/unit-08.ipynb"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"></a>
</p>

<p align="center"><b>Author:</b> Muhammad Kashif, MS CS, PhD AI (In Progress)</p>

---

## About this unit

Language AI from the ground up: tokens, a bag of words, reading the mood of a sentence, why Urdu tokenises differently, and guessing the next word.

## Files in this folder

| File | What it is | How to use it |
|---|---|---|
| [`unit-08.ipynb`](unit-08.ipynb) | Notebook with every program in book order, and the output the book prints under each one | Press **Open in Colab** above, or open it in Jupyter |
| [`unit-08.py`](unit-08.py) | The same programs as one plain Python file, with the book's output as comments | Open it in Thonny or IDLE and press Run |
| [`practice-08.ipynb`](practice-08.ipynb) | Practice challenges with hints, built on this unit's programs | Use the green practice button in the Practice section below, or open it in Jupyter |

> [!IMPORTANT]
> Run the programs in order, from top to bottom. Later programs use what earlier ones made.

## Programs in this unit

| # | Page | Section | Starts with | Libraries it brings in | Output in the book |
|---|---|---|---|---|---|
| 1 | 126 | Text Into Tokens | <code>from nltk.tokenize import word_tokenize</code> | `NLTK` | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| | 127 | A Bag of Words | <code>counts[w] = counts.get(w, 0) + 1</code> | Part of the next program | Shown as a single line |
| 2 | 127 | A Bag of Words | <code>from collections import Counter</code> | `collections`, `NLTK` | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 3 | 128 | Reading the Mood | <code>from nltk.tokenize import word_tokenize</code> | `NLTK` | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 4 | 129 | Why Urdu Tokenises Differently | <code>from nltk.tokenize import word_tokenize</code> | `NLTK` | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 5 | 129 | Why Urdu Tokenises Differently | <code>from collections import Counter</code> | `collections` | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 6 | 130 | From Counting to Guessing | <code>from collections import Counter</code> | `collections` | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |
| 7 | 130 | From Counting to Guessing | <code>word = &quot;the&quot;</code> | Uses what earlier programs made | <img src="https://img.shields.io/badge/printed-2EA44F?style=flat-square" alt="printed"> |

> [!NOTE]
> **Teacher setup, once.** The book asks the teacher to download three NLTK word lists, `punkt_tab`, `stopwords` and `wordnet`, before the lab. The first cell of the notebook and the top of the Python file do this.

> [!NOTE]
> One line in this unit is printed on its own to explain an idea. It is kept as text in the notebook, because it only runs inside the longer program that follows it.

## Practice

<a href="https://colab.research.google.com/github/mrkashif/artificial-intelligence-and-robotics/blob/main/grade-12/unit-08/practice-08.ipynb"><img src="https://img.shields.io/badge/Open%20the%20practice%20notebook%20in%20Colab-16A34A?style=for-the-badge&logo=googlecolab&logoColor=white" alt="Open the practice notebook in Colab"></a>

Short challenges built on this unit's programs. Run the setup cell first: it rebuilds what the book's programs made. Open a hint only when you are stuck. Your teacher has the answers.

| # | Type | Challenge | What you do |
|---|---|---|---|
| 1 | <img src="https://img.shields.io/badge/%F0%9F%94%AE%20Predict-2563EB?style=flat-square" alt="🔮 Predict"> | **Splitting a message** | Before you run, write the tokens you expect from this message. |
| 2 | <img src="https://img.shields.io/badge/%F0%9F%90%9E%20Fix-DC2626?style=flat-square" alt="🐞 Fix"> | **"Not clean" is not good** | The book's mood counter scores "The canteen is not clean." as +1. |
| 3 | <img src="https://img.shields.io/badge/%F0%9F%94%A7%20Change-7C3AED?style=flat-square" alt="🔧 Change"> | **One spelling for one word** | The book counted 7 different tokens in three Roman Urdu messages that all mean the same thing. |
| 4 | <img src="https://img.shields.io/badge/%F0%9F%9A%80%20Extend-16A34A?style=flat-square" alt="🚀 Extend"> | **A next-word guesser of your own** | Build the book's next-word table from the notices below, then let it write five words starting from "the". |

## Common mistakes

<details>
<summary><code>LookupError: Resource punkt_tab not found</code></summary>

Run the setup cell. It downloads the three word lists the book asks the teacher to download once.

</details>

<details>
<summary>Every word counted twice, as "The" and "the"</summary>

Lower-case the words first with `.lower()`.

</details>

<details>
<summary><code>KeyError</code> in the next-word guesser</summary>

The word has nothing after it in the text, for example the last word. Give it a longer text, or stop when the word is missing.

</details>


---

<p align="center"><a href="../unit-07/#readme">Previous: Unit 7</a> &nbsp;·&nbsp; <a href="../README.md"><b>Grade XII</b></a> &nbsp;·&nbsp; <a href="../unit-09/#readme">Next: Unit 9</a></p>
