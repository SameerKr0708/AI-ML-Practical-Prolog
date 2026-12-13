# AI & ML Practicals

Lab experiments for the **Introduction to Artificial Intelligence & Machine Learning** course (Units 1 to 4), written in **SWI-Prolog** and **Python**.

## Contents

| Unit | Topic | Experiments | Language |
|------|-------|-------------|----------|
| 1 | Introduction to AI and Intelligent Agents | Exp 1 - 6 | Prolog |
| 2 | Problem Solving and Searching | Exp 7 - 12 | Prolog |
| 3 | Knowledge Representation and Reasoning | Exp 13 - 18 | Prolog / Python |
| 4 | Fundamentals of Machine Learning | Exp 19 - 24 | Python |

## How to run

**Prolog files**

1. Install [SWI-Prolog](https://www.swi-prolog.org).
2. Run a file:
   ```
   swipl -s exp01_knowledge_base.pl
   ```
3. A demo runs automatically when the file loads. After that you stay at the `?-` prompt, so you can type your own queries (for example `?- enrolled(amit, ai).`).

**Python files** (Python 3, no extra libraries needed)

```
python exp19_burglary_alarm_bayesian_network.py
```

---

## Unit 1: Introduction to AI and Intelligent Agents

| Exp | File | Description |
|-----|------|-------------|
| 1 | `exp01_knowledge_base.pl` | Simple knowledge base using facts, predicates, clauses and goals (Student-Course database) |
| 2 | `exp02_arithmetic_factorial_fibonacci.pl` | Arithmetic operations, factorial and Fibonacci series using recursion |
| 3 | `exp03_list_operations.pl` | Append, reverse, member search and list length |
| 4 | `exp04_timetable_database.pl` | College timetable knowledge base with queries on faculty, subjects and classrooms |
| 5 | `exp05_student_performance.pl` | Classify students as topper, average or fail using rule-based reasoning |
| 6 | `exp06_route_recommendation.pl` | Route recommendation system using city connections and inference rules |

## Unit 2: Problem Solving and Searching

| Exp | File | Description |
|-----|------|-------------|
| 7 | `exp07_bfs.pl` | Breadth-First Search to find the shortest path in a graph |
| 8 | `exp08_dfs.pl` | Depth-First Search to explore state-space trees and graphs |
| 9 | `exp09_hill_climbing.pl` | Hill Climbing for a numerical optimization problem |
| 10 | `exp10_blocks_world.pl` | Blocks World representation and validation of stacking configurations |
| 10 | `exp10_expert_system_fault_diagnosis.pl` | Rule-based expert system for fault diagnosis (car trouble) |
| 11 | `exp11_water_jug.pl` | Water Jug problem using state-space search, displaying the sequence of states |
| 12 | `exp12_tictactoe_adversarial.pl` | 3x3 Tic-Tac-Toe game-playing agent using Minimax |

## Unit 3: Knowledge Representation and Reasoning

| Exp | File | Language | Description |
|-----|------|----------|-------------|
| 13 | `exp13_disease_diagnosis_expert_system.pl` | Prolog | Rule-based expert system for disease diagnosis using IF-THEN rules |
| 13 | `exp13_blocks_world.py` | Python | Classic Blocks World: on, clear, on_table and validity checks for stacking states |
| 14 | `exp14_course_advisory_expert_system.pl` | Prolog | University course advisory expert system that recommends electives from interests and skills |
| 15 | `exp15_resolution_unification.pl` | Prolog | Unification examples and a resolution-refutation theorem prover in first-order logic |
| 16 | `exp16_backward_chaining.pl` | Prolog | Backward chaining (goal-driven reasoning) on an animal-identification rule base |
| 16 | `exp16_forward_chaining_semantic_network.pl` | Prolog | Semantic network with forward chaining to infer new facts |
| 17 | `exp17_prior_conditional_posterior.py` | Python | Prior, conditional and posterior probabilities |
| 17 | `exp17_legal_eligibility_checker.pl` | Prolog | Legal eligibility checker for voting, driving and employment using rules |
| 18 | `exp18_bayes_diagnostic.py` | Python | Bayes' theorem for diagnostic decision-making |

## Unit 4: Fundamentals of Machine Learning

| Exp | File | Description |
|-----|------|-------------|
| 19 | `exp19_burglary_alarm_bayesian_network.py` | Burglary-Alarm Bayesian network: joint probabilities and inference |
| 20 | `exp20_confidence_factors.py` | Uncertain reasoning using confidence (certainty) factors |
| 21 | `exp21_naive_bayes_classifier.py` | Naive Bayes classifier for a small dataset (Play Tennis) |
| 22 | `exp22_weather_prediction.py` | Weather prediction from humidity and temperature using probabilistic reasoning |
| 23 | `exp23_exam_performance_prediction.py` | Student exam performance prediction from attendance and internal marks |
| 24 | `exp24_iris_data_labeling.py` | Data labeling and categorization on an Iris dataset sample (writes `iris_labeled.csv`) |

---

## Notes

- In the lab sheet the title and description of some experiments do not match (Exp 10, 11, 12, 13, 16 and 17), so both versions are included where needed.
- The medical, legal and other datasets are small sample data for learning. They are not real advice.
- Distances in Exp 6 are approximate sample values.

## Author

**Sameer Kumar**
B.Tech CSE (AI & ML), IBM - Rungta International Skills University
