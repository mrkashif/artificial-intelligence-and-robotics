<p align="center">
  <img src="../../assets/banners/grade-12-unit-02.svg" alt="Grade XII, Unit 2: Computer Vision, Data Science, Language AI and Agents" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Grade-XII-0B1F3A?style=flat-square" alt="Grade XII">
  <img src="https://img.shields.io/badge/Unit-2-0B1F3A?style=flat-square" alt="Unit 2">
  <img src="https://img.shields.io/badge/Area%20D-Machine%20Learning%20and%20AI%20Algorithms-EA580C?style=flat-square" alt="Area D Machine Learning and AI Algorithms">
  <img src="https://img.shields.io/badge/Programs-30-7C3AED?style=flat-square" alt="Programs 30">
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.12">
</p>

<p align="center"><b>Author:</b> Muhammad Kashif, MS CS, PhD AI (In Progress)</p>

---

# Unit 2: Computer Vision, Data Science, Language AI and Agents

## Learning outcomes

- [SLO: AI-12-D-01] Analyze differences between computer vision and human vision (e.g. Open CV etc).
- [SLO: AI-12-D-02] Analyze the role of Data Science in AI and Robotics.
- [SLO: AI-12-D-03] Apply data analysis through Python (e.g. Pandas, Numpy, Matplotib, seaborn etc).
- [SLO: AI-12-D-04] Explain NLP, LLMs, and Agentic AI.
- [SLO: AI-12-D-05] Acknowledge applications of NLP, LLMs, and Agentic AI.
- [SLO: AI-12-D-06] Analyze the role of Agentic AI in intelligent systems.
- [SLO: AI-12-D-07] Design and develop a chatbot using machine learning models (e.g. nltk etc.).

## How to run

1. Download the program file you want from the table below.
2. Download the files listed under "Other files" into the same folder.
3. Install the packages these programs use, once. In Thonny, open Tools, then Manage packages, and install: `matplotlib`, `nltk`, `numpy`, `opencv-python`, `pandas`, `scikit-learn`, `seaborn`.
4. Open the program in Thonny.
5. Press F5 to run it.

To see every program of the unit in one place, open [`unit-02.ipynb`](unit-02.ipynb) in Jupyter.

## Programs in this unit

| Code | Title | File |
|---|---|---|
| 2.1 | Load a camera-trap frame and make it grey | [`code_2_1.py`](code_2_1.py) |
| 2.2 | A threshold of 100 on the whole frame | [`code_2_2.py`](code_2_2.py) |
| 2.3 | Kernel K worked on nine pixels with NumPy | [`code_2_3.py`](code_2_3.py) |
| 2.4 | Kernel K on every pixel with cv2.filter2D() | [`code_2_4.py`](code_2_4.py) |
| 2.5 | Find the edges of the leopard with cv2.Canny() | [`code_2_5.py`](code_2_5.py) |
| 2.6 | Test the bright-pixel rule on all 600 frames | [`code_2_6.py`](code_2_6.py) |
| 2.7 | Load and check the frames log | [`code_2_7.py`](code_2_7.py) |
| 2.8 | Count the animal frames for each hour | [`code_2_8.py`](code_2_8.py) |
| 2.9 | Load the air file and find the mean and the median | [`code_2_9.py`](code_2_9.py) |
| 2.10 | The mean AQI of each month | [`code_2_10.py`](code_2_10.py) |
| 2.11 | Count days with NumPy | [`code_2_11.py`](code_2_11.py) |
| 2.12 | A line chart of the whole winter | [`code_2_12.py`](code_2_12.py) |
| 2.13 | Compare calm and windy days with a box plot | [`code_2_13.py`](code_2_13.py) |
| 2.14 | Split a notice into tokens | [`code_2_14.py`](code_2_14.py) |
| 2.15 | A bag of words with and without stop words | [`code_2_15.py`](code_2_15.py) |
| 2.16 | A next-word counter that writes a sentence | [`code_2_16.py`](code_2_16.py) |
| 2.17 | A next-word counter with a memory of two words | [`code_2_17.py`](code_2_17.py) |
| 2.18 | Score the mood of four reviews | [`code_2_18.py`](code_2_18.py) |
| 2.19 | A mood scorer that understands not | [`code_2_19.py`](code_2_19.py) |
| 2.20 | A timetable agent with a goal, a plan and a tool | [`code_2_20.py`](code_2_20.py) |
| 2.21 | An agent that drafts a lab booking and asks a person | [`code_2_21.py`](code_2_21.py) |
| 2.22 | The module rulebot.py, a rule-based chatbot class | [`code_2_22.py`](code_2_22.py) |
| 2.23 | The module cleanwords.py, which cleans a question into tokens | [`code_2_23.py`](code_2_23.py) |
| 2.24 | Turn the FAQ into a table of word counts | [`code_2_24.py`](code_2_24.py) |
| 2.25 | The module learnbot.py, a chatbot that learns its intents | [`code_2_25.py`](code_2_25.py) |
| 2.26 | Look at the learned guesses | [`code_2_26.py`](code_2_26.py) |
| 2.27 | Score the two bots on new questions | [`code_2_27.py`](code_2_27.py) |
| 2.28 | Try four thresholds | [`code_2_28.py`](code_2_28.py) |
| 2.29 | The completion gate for the College Helper | [`code_2_29.py`](code_2_29.py) |
| 2.30 | An agent that uses the timetable as a tool | [`code_2_30.py`](code_2_30.py) |

## Other files

Keep these in the same folder as the programs.

| File |
|---|
| [`aqi_winter.csv`](aqi_winter.csv) |
| [`arm_log.csv`](arm_log.csv) |
| [`calm_days.png`](calm_days.png) |
| [`chat_eval.csv`](chat_eval.csv) |
| [`chat_offtopic.csv`](chat_offtopic.csv) |
| [`cleanwords.py`](cleanwords.py) |
| [`edges0.png`](edges0.png) |
| [`frame0.png`](frame0.png) |
| [`frames_by_hour.png`](frames_by_hour.png) |
| [`learnbot.py`](learnbot.py) |
| [`margalla_frames.csv`](margalla_frames.csv) |
| [`margalla_grids.npz`](margalla_grids.npz) |
| [`mask0.png`](mask0.png) |
| [`rulebot.py`](rulebot.py) |
| [`school_faq.csv`](school_faq.csv) |
| [`winter_air.png`](winter_air.png) |

---

<p align="center"><a href="../unit-01/#readme">Previous: Unit 1</a> &nbsp;·&nbsp; <a href="../README.md"><b>Grade XII</b></a> &nbsp;·&nbsp; <a href="../unit-03/#readme">Next: Unit 3</a></p>
