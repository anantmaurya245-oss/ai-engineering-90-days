# AI Engineering — 90-Day Roadmap

**Learner:** Yugank Maurya (Yug), BSc Data Science Hons  
**Start:** 23 December 2026 · **Day 90:** 22 March 2027  
**Load:** 2–3.5 hours/day. Assessment days are lighter. Minimum viable day = 45 minutes: one concept + one exercise + commit.  
**Rule:** No passive-video days. Every day ends with code, notes, 5 assessment answers, and a GitHub commit.

## How this fits your existing sprint
Yug's decision (23 Dec 2026): run this track IN PARALLEL with the 60-days-data-science sprint. Vacation mode ~6–7h/day total, college mode ~4–4.5h/day. Overlap topics become harder revision + teach-back, never re-watching. Full schedule in PARALLEL-PLAN.md.

## Honest outcome
90 days will not make you a senior AI Engineer or a research scientist. Done properly, it can make you a credible AI/ML intern candidate: ML + PyTorch + transformers + RAG + agents + APIs + Docker + 4 documented projects. Depth in one capstone beats 20 tutorial clones.

## Daily mentor loop
1. Mentor teaches the concept with an example.
2. You code the exercise before seeing a solution; hints first.
3. You submit code/output + 5 answers.
4. Mentor reviews, scores, and only then marks the day complete.
5. You commit notes/code with the suggested message.

## Weekly assessment rubric (/100)
Theory 25 · Coding 35 · Project/GitHub quality 25 · Explanation/communication 15.  
Below 60 = repair day before new heavy topic. 60–74 = proceed with targeted revision. 75+ = proceed.


## Month 1 — Machine Learning

### Day 1 — Wed 23 Dec 2026 · Advanced Python for AI I
- **Study exactly:** Functions, type hints, dataclasses, pathlib, comprehensions, generators; no Python-from-zero revision.
- **Resource:** [Python Tutorial (official)](https://docs.python.org/release/3.13.0/tutorial/index.html) — Classes, Data Structures, Input/Output
- **Coding exercise:** Refactor a messy data-cleaning script into typed functions + a dataclass.
- **Assignment:** Build `exercises/day01_student_analytics.py`: read CSV-like records, validate, summarise by group.
- **GitHub task:** Add `daily/day-01.md` + code/notebook for today; commit `Day 1: Advanced Python for AI I`. Push only after tests/output are checked.
- **Expected outcome:** You write clean, reusable Python suitable for ML code.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 1 is marked complete.

### Day 2 — Thu 24 Dec 2026 · Advanced Python for AI II + testing
- **Study exactly:** OOP, exceptions, modules/packages, virtual environments, logging, pytest basics.
- **Resource:** [Python Tutorial (official)](https://docs.python.org/release/3.13.0/tutorial/index.html) — Errors and Exceptions, Classes, Virtual Environments
- **Coding exercise:** Write 8 pytest tests for Day 1 code, including invalid-input cases.
- **Assignment:** Create a small package layout with `src/`, `tests/`, README run commands.
- **GitHub task:** Add `daily/day-02.md` + code/notebook for today; commit `Day 2: Advanced Python for AI II + testing`. Push only after tests/output are checked.
- **Expected outcome:** Your code is testable and organised like an engineering project.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 2 is marked complete.

### Day 3 — Fri 25 Dec 2026 · Git & GitHub professional workflow
- **Study exactly:** Clone, branch, commit, push, pull request, merge, resolve a simple conflict, .gitignore, README.
- **Resource:** [GitHub Skills: Introduction to GitHub](https://github.com/skills/introduction-to-github) — full Introduction to GitHub exercise
- **Coding exercise:** Create branch `day-03-git-practice`, commit notes, open and merge a PR.
- **Assignment:** Write your Git cheat-sheet from memory and verify each command.
- **GitHub task:** Add `daily/day-03.md` + code/notebook for today; commit `Day 3: Git & GitHub professional workflow`. Push only after tests/output are checked.
- **Expected outcome:** You can publish work safely without dumping everything on main.
- **Estimated time:** 2h
- **Mentor check:** 5 questions on today's topic + code review before Day 3 is marked complete.

### Day 4 — Sat 26 Dec 2026 · NumPy for ML
- **Study exactly:** ndarray, dtype, shape, broadcasting, vectorisation, boolean masks, axis reductions, matrix multiplication.
- **Resource:** [Kaggle Learn](https://www.kaggle.com/learn) — mentor NumPy lab; Kaggle Learn catalogue for supporting practice
- **Coding exercise:** Implement mean, standardisation, cosine similarity and linear prediction without loops.
- **Assignment:** Notebook: compare loop vs vectorised timing on 1M numbers.
- **GitHub task:** Add `daily/day-04.md` + code/notebook for today; commit `Day 4: NumPy for ML`. Push only after tests/output are checked.
- **Expected outcome:** You think in arrays and shapes, the language of ML/DL.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 4 is marked complete.

### Day 5 — Sun 27 Dec 2026 · Pandas beyond basics
- **Study exactly:** loc/iloc, groupby, merge/join, pivot, missing values, duplicates, dates, string methods, memory dtypes.
- **Resource:** [Kaggle Learn](https://www.kaggle.com/learn) — Pandas course, lessons 1–6 selectively
- **Coding exercise:** Clean a messy orders dataset and answer 10 business questions.
- **Assignment:** Produce a reproducible cleaning notebook with before/after checks.
- **GitHub task:** Add `daily/day-05.md` + code/notebook for today; commit `Day 5: Pandas beyond basics`. Push only after tests/output are checked.
- **Expected outcome:** You can turn raw tabular data into model-ready data.
- **Estimated time:** 3h
- **Mentor check:** 5 questions on today's topic + code review before Day 5 is marked complete.

### Day 6 — Mon 28 Dec 2026 · EDA, visualisation & SQL refresh
- **Study exactly:** Distributions, outliers, correlation vs causation, target leakage clues; SQL joins, GROUP BY, CTE, window functions.
- **Resource:** [Kaggle Learn](https://www.kaggle.com/learn) — Data Visualization + Intro to SQL
- **Coding exercise:** Create 6 charts that each answer a written question; solve 5 SQL queries.
- **Assignment:** Write a 1-page EDA findings note: insight, evidence, limitation.
- **GitHub task:** Add `daily/day-06.md` + code/notebook for today; commit `Day 6: EDA, visualisation & SQL refresh`. Push only after tests/output are checked.
- **Expected outcome:** You explore data with questions, not random charts.
- **Estimated time:** 3h
- **Mentor check:** 5 questions on today's topic + code review before Day 6 is marked complete.

### Day 7 — Tue 29 Dec 2026 · WEEK 1 ASSESSMENT
- **Study exactly:** Closed-book review of Python, Git, NumPy, Pandas, EDA, SQL.
- **Resource:** [StatQuest video index](https://statquest.org/video_index.html) — revise only weak topics from video index
- **Coding exercise:** 90-min coding test + GitHub review; mentor scores /100.
- **Assignment:** Fix every failed item and write weak-area plan for Week 2.
- **GitHub task:** Add `daily/day-07.md` + code/notebook for today; commit `Day 7: WEEK 1 ASSESSMENT`. Push only after tests/output are checked.
- **Expected outcome:** Baseline score and exact gaps are known.
- **Estimated time:** 2h
- **Mentor check:** 5 questions on today's topic + code review before Day 7 is marked complete.

### Day 8 — Wed 30 Dec 2026 · Linear algebra I
- **Study exactly:** Vectors, dot product, norm, matrices as transformations, matrix multiplication, transpose, inverse intuition.
- **Resource:** [StatQuest Machine Learning playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) — Matrices For Linear Models (find exact title in playlist)
- **Coding exercise:** Implement dot, norm, cosine, matrix multiply in NumPy; verify shapes.
- **Assignment:** Notebook explaining one ML example: prediction = Xw + b.
- **GitHub task:** Add `daily/day-08.md` + code/notebook for today; commit `Day 8: Linear algebra I`. Push only after tests/output are checked.
- **Expected outcome:** Matrix shapes stop being mysterious.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 8 is marked complete.

### Day 9 — Thu 31 Dec 2026 · Linear algebra II + calculus for ML
- **Study exactly:** Eigenvalues/vectors intuition, SVD/PCA preview, derivatives, partial derivatives, gradient, chain rule.
- **Resource:** [StatQuest video index](https://statquest.org/video_index.html) — Chain Rule + Gradient Descent titles in video index
- **Coding exercise:** Numerically estimate gradients; implement gradient descent for y=wx+b.
- **Assignment:** Plot loss vs w and mark the minimum; explain learning rate.
- **GitHub task:** Add `daily/day-09.md` + code/notebook for today; commit `Day 9: Linear algebra II + calculus for ML`. Push only after tests/output are checked.
- **Expected outcome:** You understand why models learn by moving downhill.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 9 is marked complete.

### Day 10 — Fri 01 Jan 2027 · Probability for ML
- **Study exactly:** Random variables, conditional probability, Bayes theorem, Bernoulli/binomial/normal, expectation, variance.
- **Resource:** [StatQuest video index](https://statquest.org/video_index.html) — Probability vs Likelihood + Normal Distribution titles
- **Coding exercise:** Simulate coin/dice and a medical-test Bayes problem in Python.
- **Assignment:** Write Bayes explanation with a real spam-filter example.
- **GitHub task:** Add `daily/day-10.md` + code/notebook for today; commit `Day 10: Probability for ML`. Push only after tests/output are checked.
- **Expected outcome:** You can reason about uncertainty and class probabilities.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 10 is marked complete.

### Day 11 — Sat 02 Jan 2027 · Statistics for ML
- **Study exactly:** Sampling, standard error, confidence intervals, hypothesis tests, p-values correctly, A/B test basics.
- **Resource:** [StatQuest video index](https://statquest.org/video_index.html) — p-values, Confidence Intervals titles
- **Coding exercise:** Bootstrap a mean and run a simple A/B test simulation.
- **Assignment:** Interpret results in plain English without claiming proof.
- **GitHub task:** Add `daily/day-11.md` + code/notebook for today; commit `Day 11: Statistics for ML`. Push only after tests/output are checked.
- **Expected outcome:** You avoid the most common statistics interview traps.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 11 is marked complete.

### Day 12 — Sun 03 Jan 2027 · ML workflow & evaluation mindset
- **Study exactly:** Supervised/unsupervised, train/validation/test, leakage, under/overfitting, bias-variance, baselines.
- **Resource:** [Andrew Ng — Machine Learning Specialization](https://www.deeplearning.ai/specializations/machine-learning) — Course 1, Week 1 + model evaluation lectures (audit/free parts where available)
- **Coding exercise:** Split data correctly and deliberately create leakage, then fix it.
- **Assignment:** Make a leakage checklist for every future project.
- **GitHub task:** Add `daily/day-12.md` + code/notebook for today; commit `Day 12: ML workflow & evaluation mindset`. Push only after tests/output are checked.
- **Expected outcome:** You judge models honestly instead of chasing train accuracy.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 12 is marked complete.

### Day 13 — Mon 04 Jan 2027 · Linear regression
- **Study exactly:** Least squares, MSE/MAE/R², coefficients, assumptions, gradient descent vs closed form, scaling.
- **Resource:** [StatQuest Machine Learning playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) — Linear Regression, R-squared, Gradient Descent
- **Coding exercise:** Implement linear regression from scratch with NumPy, then sklearn.
- **Assignment:** Compare scratch vs sklearn coefficients and errors.
- **GitHub task:** Add `daily/day-13.md` + code/notebook for today; commit `Day 13: Linear regression`. Push only after tests/output are checked.
- **Expected outcome:** You can explain and code your first real model.
- **Estimated time:** 3h
- **Mentor check:** 5 questions on today's topic + code review before Day 13 is marked complete.

### Day 14 — Tue 05 Jan 2027 · WEEK 2 ASSESSMENT
- **Study exactly:** Math, probability, statistics, ML workflow, linear regression.
- **Resource:** [Andrew Ng — Machine Learning Specialization](https://www.deeplearning.ai/specializations/machine-learning) — revise weak lectures only
- **Coding exercise:** Timed theory + coding test; GitHub review; score /100.
- **Assignment:** Repair weak areas; update formula sheet from memory.
- **GitHub task:** Add `daily/day-14.md` + code/notebook for today; commit `Day 14: WEEK 2 ASSESSMENT`. Push only after tests/output are checked.
- **Expected outcome:** Math foundation is checked, not assumed.
- **Estimated time:** 2h
- **Mentor check:** 5 questions on today's topic + code review before Day 14 is marked complete.

### Day 15 — Wed 06 Jan 2027 · Logistic regression
- **Study exactly:** Sigmoid, log loss, decision threshold, odds, coefficients, multiclass softmax preview.
- **Resource:** [StatQuest Machine Learning playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) — Logistic Regression + Details Pt 1–2
- **Coding exercise:** Implement sigmoid/log-loss; train sklearn logistic model.
- **Assignment:** Threshold analysis: precision/recall trade-off table.
- **GitHub task:** Add `daily/day-15.md` + code/notebook for today; commit `Day 15: Logistic regression`. Push only after tests/output are checked.
- **Expected outcome:** Classification probabilities and thresholds are clear.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 15 is marked complete.

### Day 16 — Thu 07 Jan 2027 · Regularisation & scaling
- **Study exactly:** L1/L2, Ridge, Lasso, ElasticNet, standardisation, normalisation, polynomial features.
- **Resource:** [StatQuest Machine Learning playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) — Regularization Part 1 Ridge, Part 2 Lasso
- **Coding exercise:** Compare Ridge/Lasso across alpha values with validation data.
- **Assignment:** Explain which model you would ship and why.
- **GitHub task:** Add `daily/day-16.md` + code/notebook for today; commit `Day 16: Regularisation & scaling`. Push only after tests/output are checked.
- **Expected outcome:** You control overfitting deliberately.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 16 is marked complete.

### Day 17 — Fri 08 Jan 2027 · Decision trees
- **Study exactly:** Entropy/Gini, splits, depth, pruning, regression trees, interpretability, instability.
- **Resource:** [StatQuest Machine Learning playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) — Decision and Classification Trees, Regression Trees
- **Coding exercise:** Train trees at depths 2/4/8/None and compare validation scores.
- **Assignment:** Export/read one tree and write its decision rules.
- **GitHub task:** Add `daily/day-17.md` + code/notebook for today; commit `Day 17: Decision trees`. Push only after tests/output are checked.
- **Expected outcome:** You can explain a tree to a non-technical person.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 17 is marked complete.

### Day 18 — Sat 09 Jan 2027 · Random forests & boosting
- **Study exactly:** Bagging, feature randomness, OOB, feature importance limits, gradient boosting/XGBoost idea.
- **Resource:** [StatQuest Machine Learning playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) — Random Forests Part 1–2, Gradient Boost, XGBoost
- **Coding exercise:** Benchmark forest vs boosting-style model; tune only 3 parameters.
- **Assignment:** Error analysis on 20 wrong predictions.
- **GitHub task:** Add `daily/day-18.md` + code/notebook for today; commit `Day 18: Random forests & boosting`. Push only after tests/output are checked.
- **Expected outcome:** Ensembles become tools, not magic.
- **Estimated time:** 3h
- **Mentor check:** 5 questions on today's topic + code review before Day 18 is marked complete.

### Day 19 — Sun 10 Jan 2027 · KNN, SVM & Naive Bayes
- **Study exactly:** Distance metrics, margins/kernels intuition, Bayes classifier, when each works/fails.
- **Resource:** [StatQuest Machine Learning playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) — K-nearest neighbors, Naive Bayes, SVM titles
- **Coding exercise:** Benchmark all three on the same split with scaling where needed.
- **Assignment:** Write a model-selection table: data size, speed, interpretability.
- **GitHub task:** Add `daily/day-19.md` + code/notebook for today; commit `Day 19: KNN, SVM & Naive Bayes`. Push only after tests/output are checked.
- **Expected outcome:** You choose algorithms by problem shape.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 19 is marked complete.

### Day 20 — Mon 11 Jan 2027 · Clustering & PCA
- **Study exactly:** K-Means, elbow/silhouette, hierarchical, DBSCAN, PCA variance and reconstruction.
- **Resource:** [StatQuest Machine Learning playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) — K-means, Hierarchical, DBSCAN, PCA titles
- **Coding exercise:** Cluster customers; run PCA and plot explained variance.
- **Assignment:** Profile each cluster in business language; warn about false segments.
- **GitHub task:** Add `daily/day-20.md` + code/notebook for today; commit `Day 20: Clustering & PCA`. Push only after tests/output are checked.
- **Expected outcome:** Unsupervised learning is practical, not just pretty plots.
- **Estimated time:** 3h
- **Mentor check:** 5 questions on today's topic + code review before Day 20 is marked complete.

### Day 21 — Tue 12 Jan 2027 · WEEK 3 ASSESSMENT
- **Study exactly:** Classification, trees, ensembles, clustering, PCA.
- **Resource:** [StatQuest Machine Learning playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) — weak titles only
- **Coding exercise:** Coding test: build and compare 3 models under time; score /100.
- **Assignment:** Fix failures and write interview answers for 10 ML questions.
- **GitHub task:** Add `daily/day-21.md` + code/notebook for today; commit `Day 21: WEEK 3 ASSESSMENT`. Push only after tests/output are checked.
- **Expected outcome:** Core ML algorithms are interview-ready at basics level.
- **Estimated time:** 2h
- **Mentor check:** 5 questions on today's topic + code review before Day 21 is marked complete.

### Day 22 — Wed 13 Jan 2027 · Feature engineering
- **Study exactly:** Numeric transforms, binning, dates, text length/counts, interactions, target encoding risks.
- **Resource:** [Kaggle Learn](https://www.kaggle.com/learn) — Intermediate Machine Learning: categorical variables, pipelines, leakage
- **Coding exercise:** Engineer 10 features and prove/disprove value with validation.
- **Assignment:** Feature dictionary: definition, leakage risk, expected effect.
- **GitHub task:** Add `daily/day-22.md` + code/notebook for today; commit `Day 22: Feature engineering`. Push only after tests/output are checked.
- **Expected outcome:** Features are designed, not guessed.
- **Estimated time:** 3h
- **Mentor check:** 5 questions on today's topic + code review before Day 22 is marked complete.

### Day 23 — Thu 14 Jan 2027 · Pipelines & preprocessing
- **Study exactly:** ColumnTransformer, imputers, encoders, scalers, Pipeline, preventing leakage in CV.
- **Resource:** [scikit-learn Getting Started](https://scikit-learn.org/1.5/getting_started.html) — Getting Started: Pipelines section
- **Coding exercise:** Build one pipeline handling numeric + categorical + missing data.
- **Assignment:** Save/load pipeline and predict on unseen raw rows.
- **GitHub task:** Add `daily/day-23.md` + code/notebook for today; commit `Day 23: Pipelines & preprocessing`. Push only after tests/output are checked.
- **Expected outcome:** Your preprocessing travels with the model.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 23 is marked complete.

### Day 24 — Fri 15 Jan 2027 · Model evaluation deep dive
- **Study exactly:** Confusion matrix, precision/recall/F1, ROC-AUC, PR-AUC, calibration, regression metrics.
- **Resource:** [StatQuest Machine Learning playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) — Confusion Matrix, Sensitivity/Specificity, ROC and AUC
- **Coding exercise:** Evaluate one classifier at 5 thresholds; plot ROC/PR curves.
- **Assignment:** Choose a threshold for a stated business cost scenario.
- **GitHub task:** Add `daily/day-24.md` + code/notebook for today; commit `Day 24: Model evaluation deep dive`. Push only after tests/output are checked.
- **Expected outcome:** Accuracy alone will never fool you again.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 24 is marked complete.

### Day 25 — Sat 16 Jan 2027 · Cross-validation & tuning
- **Study exactly:** K-fold, stratified, group/time splits, Grid/Random search, nested CV idea, reproducibility seeds.
- **Resource:** [scikit-learn Getting Started](https://scikit-learn.org/1.5/getting_started.html) — Getting Started: model evaluation + parameter searches
- **Coding exercise:** RandomizedSearchCV on a pipeline; report mean ± std.
- **Assignment:** Compare tuning gain vs baseline; check for test-set peeking.
- **GitHub task:** Add `daily/day-25.md` + code/notebook for today; commit `Day 25: Cross-validation & tuning`. Push only after tests/output are checked.
- **Expected outcome:** Tuning is systematic and honest.
- **Estimated time:** 3h
- **Mentor check:** 5 questions on today's topic + code review before Day 25 is marked complete.

### Day 26 — Sun 17 Jan 2027 · Imbalanced data, errors & explainability
- **Study exactly:** Class weights, resampling risks, thresholding, permutation importance, partial dependence, SHAP concept.
- **Resource:** [Kaggle Learn](https://www.kaggle.com/learn) — Intermediate ML: data leakage + ML Explainability course
- **Coding exercise:** Handle a 95:5 dataset three ways and compare PR-AUC/recall.
- **Assignment:** Write model card: intended use, limits, failure groups.
- **GitHub task:** Add `daily/day-26.md` + code/notebook for today; commit `Day 26: Imbalanced data, errors & explainability`. Push only after tests/output are checked.
- **Expected outcome:** You can defend a model professionally.
- **Estimated time:** 3h
- **Mentor check:** 5 questions on today's topic + code review before Day 26 is marked complete.

### Day 27 — Mon 18 Jan 2027 · PROJECT 1 — problem, data, baseline
- **Study exactly:** Student performance / churn / house-price style prediction app; define target, metric, leakage rules, EDA, dummy baseline.
- **Resource:** [Full Stack Deep Learning 2022](https://fullstackdeeplearning.com/course/2022/) — Lecture 1: Course Vision and When to Use ML
- **Coding exercise:** Create project repo folder, data dictionary, EDA notebook, baseline.
- **Assignment:** Project README v1: problem, data, metric, baseline result.
- **GitHub task:** Add `daily/day-27.md` + code/notebook for today; commit `Day 27: PROJECT 1 — problem, data, baseline`. Push only after tests/output are checked.
- **Expected outcome:** Project 1 has a real problem and honest baseline.
- **Estimated time:** 3h
- **Mentor check:** 5 questions on today's topic + code review before Day 27 is marked complete.

### Day 28 — Tue 19 Jan 2027 · WEEK 4 ASSESSMENT + Project 1 checkpoint
- **Study exactly:** Feature engineering, pipelines, evaluation, tuning, project design.
- **Resource:** [scikit-learn Getting Started](https://scikit-learn.org/1.5/getting_started.html) — revise pipelines/evaluation
- **Coding exercise:** Assessment /100 + mentor reviews Project 1 design before modelling.
- **Assignment:** Fix design flaws before building further.
- **GitHub task:** Add `daily/day-28.md` + code/notebook for today; commit `Day 28: WEEK 4 ASSESSMENT + Project 1 checkpoint`. Push only after tests/output are checked.
- **Expected outcome:** No pretty app on a broken ML design.
- **Estimated time:** 2h
- **Mentor check:** 5 questions on today's topic + code review before Day 28 is marked complete.

### Day 29 — Wed 20 Jan 2027 · PROJECT 1 — model building
- **Study exactly:** Compare linear/logistic, tree, forest, boosting; CV, tuning, error analysis, final test once.
- **Resource:** [Made With ML](https://madewithml.com/) — project structure/testing lessons from homepage
- **Coding exercise:** Train final pipeline, save artifact + metrics JSON.
- **Assignment:** Model card + reproducibility script `train.py`.
- **GitHub task:** Add `daily/day-29.md` + code/notebook for today; commit `Day 29: PROJECT 1 — model building`. Push only after tests/output are checked.
- **Expected outcome:** A defensible final model exists.
- **Estimated time:** 3.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 29 is marked complete.

### Day 30 — Thu 21 Jan 2027 · PROJECT 1 — app & publish
- **Study exactly:** Streamlit input form, prediction + explanation, validation, README screenshots/GIF, deploy if free tier permits.
- **Resource:** [Streamlit Get Started](https://docs.streamlit.io/get-started) — Get Started + fundamentals
- **Coding exercise:** Build and test app locally; handle invalid inputs.
- **Assignment:** Publish Project 1 in repo; write demo + limitations.
- **GitHub task:** Add `daily/day-30.md` + code/notebook for today; commit `Day 30: PROJECT 1 — app & publish`. Push only after tests/output are checked.
- **Expected outcome:** Month 1 ends with a working ML application.
- **Estimated time:** 3.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 30 is marked complete.


## Month 2 — Deep Learning & Generative AI

### Day 31 — Fri 22 Jan 2027 · Neural networks intuition
- **Study exactly:** Neuron, weights, bias, activations ReLU/sigmoid/tanh/softmax, layers, forward pass, parameters.
- **Resource:** [Andrew Ng — Deep Learning Specialization](https://www.deeplearning.ai/specializations/deep-learning) — Course 1 Neural Networks and Deep Learning, Modules 1–2
- **Coding exercise:** Implement a 2-layer network forward pass in NumPy.
- **Assignment:** Draw shapes for every matrix in your network.
- **GitHub task:** Add `daily/day-31.md` + code/notebook for today; commit `Day 31: Neural networks intuition`. Push only after tests/output are checked.
- **Expected outcome:** A neural net is just stacked matrix maths + nonlinearity.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 31 is marked complete.

### Day 32 — Sat 23 Jan 2027 · Loss, gradient descent & backpropagation
- **Study exactly:** MSE/cross-entropy, computational graph, chain rule, gradients, learning rate, vanishing/exploding gradients.
- **Resource:** [StatQuest video index](https://statquest.org/video_index.html) — Neural Networks / backpropagation titles in video index
- **Coding exercise:** Backprop by hand for a tiny network; verify with numerical gradients.
- **Assignment:** Write backprop explanation in your own words with one diagram.
- **GitHub task:** Add `daily/day-32.md` + code/notebook for today; commit `Day 32: Loss, gradient descent & backpropagation`. Push only after tests/output are checked.
- **Expected outcome:** Training is no longer a black box.
- **Estimated time:** 3h
- **Mentor check:** 5 questions on today's topic + code review before Day 32 is marked complete.

### Day 33 — Sun 24 Jan 2027 · PyTorch tensors & autograd
- **Study exactly:** Tensor creation, shapes, devices, operations, requires_grad, backward, no_grad, seeds.
- **Resource:** [PyTorch Neural Networks tutorial](https://docs.pytorch.org/tutorials/beginner/blitz/neural_networks_tutorial.html) — Neural Networks tutorial, tensor/autograd parts
- **Coding exercise:** Convert Day 31 NumPy network to PyTorch; check gradients.
- **Assignment:** Shape-debug notebook: 10 deliberate shape errors fixed.
- **GitHub task:** Add `daily/day-33.md` + code/notebook for today; commit `Day 33: PyTorch tensors & autograd`. Push only after tests/output are checked.
- **Expected outcome:** You can operate PyTorch tensors confidently.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 33 is marked complete.

### Day 34 — Mon 25 Jan 2027 · PyTorch training loop
- **Study exactly:** nn.Module, Dataset/DataLoader, loss, optimizer, train/eval mode, epochs, batches, checkpointing.
- **Resource:** [PyTorch Neural Networks tutorial](https://docs.pytorch.org/tutorials/beginner/blitz/neural_networks_tutorial.html) — full Neural Networks tutorial
- **Coding exercise:** Train MLP on FashionMNIST subset; log train/val loss.
- **Assignment:** Refactor training into reusable functions, not notebook spaghetti.
- **GitHub task:** Add `daily/day-34.md` + code/notebook for today; commit `Day 34: PyTorch training loop`. Push only after tests/output are checked.
- **Expected outcome:** You own the standard DL training loop.
- **Estimated time:** 3h
- **Mentor check:** 5 questions on today's topic + code review before Day 34 is marked complete.

### Day 35 — Tue 26 Jan 2027 · WEEK 5 ASSESSMENT
- **Study exactly:** NN maths, backprop, PyTorch basics, training loop.
- **Resource:** [PyTorch Neural Networks tutorial](https://docs.pytorch.org/tutorials/beginner/blitz/neural_networks_tutorial.html) — revise tutorial sections you missed
- **Coding exercise:** Timed coding test: train a small classifier from scratch; score /100.
- **Assignment:** Fix weak spots; save a clean training-loop template.
- **GitHub task:** Add `daily/day-35.md` + code/notebook for today; commit `Day 35: WEEK 5 ASSESSMENT`. Push only after tests/output are checked.
- **Expected outcome:** DL foundation verified before CNNs.
- **Estimated time:** 2h
- **Mentor check:** 5 questions on today's topic + code review before Day 35 is marked complete.

### Day 36 — Wed 27 Jan 2027 · Making DL models actually train
- **Study exactly:** Initialisation, BatchNorm, dropout, weight decay, Adam/SGD, LR schedules, early stopping, overfitting diagnosis.
- **Resource:** [Andrew Ng — Deep Learning Specialization](https://www.deeplearning.ai/specializations/deep-learning) — Course 2: Improving Deep Neural Networks
- **Coding exercise:** Ablation study: change one thing at a time, record validation score.
- **Assignment:** Training diary: symptom → cause → fix for 5 failures.
- **GitHub task:** Add `daily/day-36.md` + code/notebook for today; commit `Day 36: Making DL models actually train`. Push only after tests/output are checked.
- **Expected outcome:** You debug training like an engineer.
- **Estimated time:** 3h
- **Mentor check:** 5 questions on today's topic + code review before Day 36 is marked complete.

### Day 37 — Thu 28 Jan 2027 · CNNs
- **Study exactly:** Convolution, kernels, stride/padding, pooling, receptive field, feature maps, classic architectures.
- **Resource:** [Andrew Ng — Deep Learning Specialization](https://www.deeplearning.ai/specializations/deep-learning) — Course 4: Convolutional Neural Networks
- **Coding exercise:** Implement convolution output-shape calculator; build small CNN.
- **Assignment:** Visualise filters/feature maps for one image.
- **GitHub task:** Add `daily/day-37.md` + code/notebook for today; commit `Day 37: CNNs`. Push only after tests/output are checked.
- **Expected outcome:** You understand why CNNs fit images.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 37 is marked complete.

### Day 38 — Fri 29 Jan 2027 · Train a CNN properly
- **Study exactly:** Augmentation, normalisation, train/val/test, confusion matrix, per-class errors, checkpoint best model.
- **Resource:** [PyTorch Neural Networks tutorial](https://docs.pytorch.org/tutorials/beginner/blitz/neural_networks_tutorial.html) — Neural Networks tutorial + mentor CNN lab
- **Coding exercise:** Train CNN on CIFAR-10 subset or FashionMNIST; beat MLP baseline.
- **Assignment:** Error gallery: 20 mistakes grouped by cause.
- **GitHub task:** Add `daily/day-38.md` + code/notebook for today; commit `Day 38: Train a CNN properly`. Push only after tests/output are checked.
- **Expected outcome:** A real image model with honest evaluation.
- **Estimated time:** 3.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 38 is marked complete.

### Day 39 — Sat 30 Jan 2027 · Transfer learning
- **Study exactly:** Pretrained ResNet/EfficientNet, freeze vs fine-tune, feature extraction, domain shift, licensing of weights/data.
- **Resource:** [Hugging Face LLM Course, Chapter 1](https://huggingface.co/docs/course/chapter1/1.md) — Chapter 1 model usage concepts + PyTorch transfer workflow with mentor
- **Coding exercise:** Fine-tune a pretrained model on a small image dataset.
- **Assignment:** Compare scratch vs transfer: data, time, accuracy.
- **GitHub task:** Add `daily/day-39.md` + code/notebook for today; commit `Day 39: Transfer learning`. Push only after tests/output are checked.
- **Expected outcome:** You use pretrained models intelligently.
- **Estimated time:** 3h
- **Mentor check:** 5 questions on today's topic + code review before Day 39 is marked complete.

### Day 40 — Sun 31 Jan 2027 · PROJECT 2 — image classifier build
- **Study exactly:** Choose a useful narrow problem, dataset audit, split integrity, baseline, CNN/transfer model, evaluation.
- **Resource:** [Full Stack Deep Learning 2022](https://fullstackdeeplearning.com/course/2022/) — 2022 course data/project lectures
- **Coding exercise:** Build training script + metrics + confusion matrix.
- **Assignment:** Project README v1 with dataset source and limitations.
- **GitHub task:** Add `daily/day-40.md` + code/notebook for today; commit `Day 40: PROJECT 2 — image classifier build`. Push only after tests/output are checked.
- **Expected outcome:** Project 2 model is real and evaluated.
- **Estimated time:** 3.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 40 is marked complete.

### Day 41 — Mon 01 Feb 2027 · PROJECT 2 — app & publish
- **Study exactly:** Image upload, preprocessing parity, top-k probabilities, failure warnings, Streamlit/Gradio UI, deploy.
- **Resource:** [Streamlit Get Started](https://docs.streamlit.io/get-started) — Get Started; deploy section from docs home
- **Coding exercise:** Test app with valid, blank, wrong-type and huge images.
- **Assignment:** Publish Project 2 with demo instructions and model card.
- **GitHub task:** Add `daily/day-41.md` + code/notebook for today; commit `Day 41: PROJECT 2 — app & publish`. Push only after tests/output are checked.
- **Expected outcome:** Month 2 first half ends with a DL app.
- **Estimated time:** 3.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 41 is marked complete.

### Day 42 — Tue 02 Feb 2027 · WEEK 6 ASSESSMENT
- **Study exactly:** CNNs, transfer learning, Project 2 quality.
- **Resource:** [Andrew Ng — Deep Learning Specialization](https://www.deeplearning.ai/specializations/deep-learning) — Course 4 weak lectures
- **Coding exercise:** Assessment /100 + live Project 2 walkthrough and code review.
- **Assignment:** Fix top 3 project issues before NLP.
- **GitHub task:** Add `daily/day-42.md` + code/notebook for today; commit `Day 42: WEEK 6 ASSESSMENT`. Push only after tests/output are checked.
- **Expected outcome:** Image DL is portfolio-grade or gaps are named.
- **Estimated time:** 2h
- **Mentor check:** 5 questions on today's topic + code review before Day 42 is marked complete.

### Day 43 — Wed 03 Feb 2027 · NLP foundations
- **Study exactly:** Tokenisation, vocabulary, stemming/lemmatisation, bag-of-words, TF-IDF, Naive Bayes/logistic text baseline.
- **Resource:** [Harvard CS50 AI with Python via freeCodeCamp](https://www.freecodecamp.org/news/harvard-cs50s-ai-python-course) — Language section
- **Coding exercise:** Build TF-IDF sentiment/topic classifier; inspect top features.
- **Assignment:** Compare accuracy vs majority baseline; error examples.
- **GitHub task:** Add `daily/day-43.md` + code/notebook for today; commit `Day 43: NLP foundations`. Push only after tests/output are checked.
- **Expected outcome:** Classic NLP baseline before transformers.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 43 is marked complete.

### Day 44 — Thu 04 Feb 2027 · Embeddings & sequence models
- **Study exactly:** Word embeddings, cosine similarity, RNN/LSTM/GRU, hidden state, vanishing gradients, sequence limits.
- **Resource:** [Andrew Ng — Deep Learning Specialization](https://www.deeplearning.ai/specializations/deep-learning) — Course 5: Sequence Models
- **Coding exercise:** Train small embedding classifier; nearest-neighbour word demo.
- **Assignment:** Explain why RNNs struggle with long context.
- **GitHub task:** Add `daily/day-44.md` + code/notebook for today; commit `Day 44: Embeddings & sequence models`. Push only after tests/output are checked.
- **Expected outcome:** You know what transformers replaced and why.
- **Estimated time:** 3h
- **Mentor check:** 5 questions on today's topic + code review before Day 44 is marked complete.

### Day 45 — Fri 05 Feb 2027 · Attention mechanism
- **Study exactly:** Query/Key/Value, scaled dot-product, masks, multi-head attention, positional information.
- **Resource:** [3Blue1Brown — Attention in transformers](https://www.3blue1brown.com/lessons/attention/) — full lesson
- **Coding exercise:** Implement single-head self-attention in NumPy/PyTorch with shapes.
- **Assignment:** Hand-worked 3-token attention example.
- **GitHub task:** Add `daily/day-45.md` + code/notebook for today; commit `Day 45: Attention mechanism`. Push only after tests/output are checked.
- **Expected outcome:** Attention maths is concrete, not slogan.
- **Estimated time:** 3h
- **Mentor check:** 5 questions on today's topic + code review before Day 45 is marked complete.

### Day 46 — Sat 06 Feb 2027 · Transformers & BERT vs GPT
- **Study exactly:** Encoder/decoder, residual + LayerNorm, pretraining, fine-tuning, autoregressive generation, context window.
- **Resource:** [3Blue1Brown — Transformers, the tech behind LLMs](https://www.3blue1brown.com/lessons/gpt/) — full lesson
- **Coding exercise:** Trace one sentence through tokenizer → embeddings → blocks → logits.
- **Assignment:** Comparison table: BERT, GPT, T5-style encoder-decoder.
- **GitHub task:** Add `daily/day-46.md` + code/notebook for today; commit `Day 46: Transformers & BERT vs GPT`. Push only after tests/output are checked.
- **Expected outcome:** Transformer architecture is interview-explainable.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 46 is marked complete.

### Day 47 — Sun 07 Feb 2027 · Hugging Face ecosystem
- **Study exactly:** Hub, pipelines, tokenizers, AutoModel, model cards, datasets, Spaces, licences and model selection.
- **Resource:** [Hugging Face LLM Course, Chapter 1](https://huggingface.co/docs/course/chapter1/1.md) — Chapter 1
- **Coding exercise:** Run sentiment, summarisation and zero-shot pipelines; inspect tokens.
- **Assignment:** Model-selection note: size, licence, language, latency, risk.
- **GitHub task:** Add `daily/day-47.md` + code/notebook for today; commit `Day 47: Hugging Face ecosystem`. Push only after tests/output are checked.
- **Expected outcome:** You can use pretrained models responsibly.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 47 is marked complete.

### Day 48 — Mon 08 Feb 2027 · Fine-tune a transformer
- **Study exactly:** Dataset splits, tokenisation, Trainer/training loop, metrics, overfitting, saving and loading.
- **Resource:** [Hugging Face LLM Course, Chapter 1](https://huggingface.co/docs/course/chapter1/1.md) — Chapters 2–3 from course navigation
- **Coding exercise:** Fine-tune DistilBERT-style model on a small text dataset.
- **Assignment:** Compare TF-IDF baseline vs transformer honestly.
- **GitHub task:** Add `daily/day-48.md` + code/notebook for today; commit `Day 48: Fine-tune a transformer`. Push only after tests/output are checked.
- **Expected outcome:** You have end-to-end transformer fine-tuning experience.
- **Estimated time:** 3.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 48 is marked complete.

### Day 49 — Tue 09 Feb 2027 · WEEK 7 ASSESSMENT
- **Study exactly:** NLP, attention, transformers, Hugging Face.
- **Resource:** [3Blue1Brown — Attention in transformers](https://www.3blue1brown.com/lessons/attention/) — revise; hf — weak sections
- **Coding exercise:** Theory + coding assessment /100; explain attention on a whiteboard/note.
- **Assignment:** Repair gaps; add transformer interview Q&A to notes.
- **GitHub task:** Add `daily/day-49.md` + code/notebook for today; commit `Day 49: WEEK 7 ASSESSMENT`. Push only after tests/output are checked.
- **Expected outcome:** GenAI foundation is solid.
- **Estimated time:** 2h
- **Mentor check:** 5 questions on today's topic + code review before Day 49 is marked complete.

### Day 50 — Wed 10 Feb 2027 · LLM fundamentals
- **Study exactly:** Pretraining, instruction tuning, RLHF/DPO idea, tokens, context, temperature/top-p, hallucinations, evals.
- **Resource:** [3Blue1Brown — Large Language Models explained briefly](https://www.3blue1brown.com/lessons/mini-llm/) — full lesson
- **Coding exercise:** Tokenise Hindi/English/code samples; test temperature effects via an available free/local model.
- **Assignment:** LLM limits note: 8 failure modes + mitigations.
- **GitHub task:** Add `daily/day-50.md` + code/notebook for today; commit `Day 50: LLM fundamentals`. Push only after tests/output are checked.
- **Expected outcome:** You know what LLMs are and are not.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 50 is marked complete.

### Day 51 — Thu 11 Feb 2027 · Prompt engineering that is engineering
- **Study exactly:** Role/task/context/format, few-shot, chain-of-thought caution, structured JSON, prompt versioning, prompt evaluation set.
- **Resource:** [Andrew Ng — Deep Learning Specialization](https://www.deeplearning.ai/specializations/deep-learning) — use DeepLearning.AI short-course catalogue from specialization page; mentor lab
- **Coding exercise:** Build 20-case prompt eval set; compare 3 prompt versions.
- **Assignment:** Prompt changelog with scores, not vibes.
- **GitHub task:** Add `daily/day-51.md` + code/notebook for today; commit `Day 51: Prompt engineering that is engineering`. Push only after tests/output are checked.
- **Expected outcome:** Prompts are tested artefacts.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 51 is marked complete.

### Day 52 — Fri 12 Feb 2027 · LLM APIs & local models
- **Study exactly:** Chat completions, streaming, retries, timeouts, cost/latency, secrets, local Ollama/HF option, privacy.
- **Resource:** [LangChain Python Quickstart](https://docs.langchain.com/oss/python/langchain/quickstart) — Quickstart model setup concepts
- **Coding exercise:** Build a CLI chatbot with streaming, error handling and token/cost log.
- **Assignment:** README: hosted vs local trade-offs for your use case.
- **GitHub task:** Add `daily/day-52.md` + code/notebook for today; commit `Day 52: LLM APIs & local models`. Push only after tests/output are checked.
- **Expected outcome:** You can integrate an LLM safely.
- **Estimated time:** 3h
- **Mentor check:** 5 questions on today's topic + code review before Day 52 is marked complete.

### Day 53 — Sat 13 Feb 2027 · Generative AI beyond text
- **Study exactly:** Diffusion intuition, image generation, speech-to-text/text-to-speech, multimodal models, evaluation and misuse risks.
- **Resource:** [Hugging Face LLM Course, Chapter 1](https://huggingface.co/docs/course/chapter1/1.md) — course chapters on demos/multimodal from navigation
- **Coding exercise:** Build one small multimodal demo: image caption or speech transcript.
- **Assignment:** Risk note: consent, deepfakes, copyright, disclosure.
- **GitHub task:** Add `daily/day-53.md` + code/notebook for today; commit `Day 53: Generative AI beyond text`. Push only after tests/output are checked.
- **Expected outcome:** GenAI breadth without shallow tool tourism.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 53 is marked complete.

### Day 54 — Sun 14 Feb 2027 · Fine-tuning LLMs: LoRA/QLoRA
- **Study exactly:** Full FT vs adapters, rank/alpha, quantisation, dataset quality, catastrophic forgetting, when RAG beats FT.
- **Resource:** [Hugging Face LLM Course, Chapter 1](https://huggingface.co/docs/course/chapter1/1.md) — advanced fine-tuning chapters from course navigation
- **Coding exercise:** Prepare a tiny instruction dataset and training config; run only if compute permits.
- **Assignment:** Decision memo: prompt vs RAG vs fine-tune for 3 scenarios.
- **GitHub task:** Add `daily/day-54.md` + code/notebook for today; commit `Day 54: Fine-tuning LLMs: LoRA/QLoRA`. Push only after tests/output are checked.
- **Expected outcome:** You will not fine-tune by default.
- **Estimated time:** 3h
- **Mentor check:** 5 questions on today's topic + code review before Day 54 is marked complete.

### Day 55 — Mon 15 Feb 2027 · Embeddings & semantic search bridge
- **Study exactly:** Sentence embeddings, cosine vs dot, normalisation, nearest neighbours, keyword vs semantic search, hybrid idea.
- **Resource:** [Chroma + Streamlit integration docs](https://docs.trychroma.com/integrations/frameworks/streamlit) — integration docs concepts; mentor embedding lab
- **Coding exercise:** Embed 100 notes, build semantic search, compare keyword results.
- **Assignment:** Retrieval test set: 15 queries with expected docs.
- **GitHub task:** Add `daily/day-55.md` + code/notebook for today; commit `Day 55: Embeddings & semantic search bridge`. Push only after tests/output are checked.
- **Expected outcome:** RAG Month 3 now has its core primitive.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 55 is marked complete.

### Day 56 — Tue 16 Feb 2027 · WEEK 8 ASSESSMENT
- **Study exactly:** LLMs, prompting, APIs, GenAI, LoRA, embeddings.
- **Resource:** [3Blue1Brown — Large Language Models explained briefly](https://www.3blue1brown.com/lessons/mini-llm/) — revise; langchain — quickstart
- **Coding exercise:** Assessment /100 + prompt-eval and semantic-search review.
- **Assignment:** Fix weak areas; freeze Month 2 demo scope.
- **GitHub task:** Add `daily/day-56.md` + code/notebook for today; commit `Day 56: WEEK 8 ASSESSMENT`. Push only after tests/output are checked.
- **Expected outcome:** GenAI skills checked before RAG build.
- **Estimated time:** 2h
- **Mentor check:** 5 questions on today's topic + code review before Day 56 is marked complete.

### Day 57 — Wed 17 Feb 2027 · GenAI mini-app integration
- **Study exactly:** Combine classifier/summariser/QA into one clean app with input validation, logs and fallbacks.
- **Resource:** [Streamlit Get Started](https://docs.streamlit.io/get-started) — fundamentals from Get Started
- **Coding exercise:** Ship a small GenAI utility app locally with tests for non-LLM logic.
- **Assignment:** Demo script: 2-minute walkthrough + limitations.
- **GitHub task:** Add `daily/day-57.md` + code/notebook for today; commit `Day 57: GenAI mini-app integration`. Push only after tests/output are checked.
- **Expected outcome:** You can productise a model, not just call it.
- **Estimated time:** 3h
- **Mentor check:** 5 questions on today's topic + code review before Day 57 is marked complete.

### Day 58 — Thu 18 Feb 2027 · Deep learning error analysis & revision
- **Study exactly:** Bias/variance in DL, data quality, augmentation, calibration, test-time behaviour, interview theory.
- **Resource:** [Full Stack Deep Learning 2022](https://fullstackdeeplearning.com/course/2022/) — Lecture 1 + troubleshooting/testing lectures from 2022 schedule
- **Coding exercise:** Revisit Project 2 errors; improve one thing and measure.
- **Assignment:** DL interview sheet: 25 questions answered in your words.
- **GitHub task:** Add `daily/day-58.md` + code/notebook for today; commit `Day 58: Deep learning error analysis & revision`. Push only after tests/output are checked.
- **Expected outcome:** Project 2 improves from evidence.
- **Estimated time:** 3h
- **Mentor check:** 5 questions on today's topic + code review before Day 58 is marked complete.

### Day 59 — Fri 19 Feb 2027 · Month 2 portfolio checkpoint
- **Study exactly:** README polish, demo links, model cards, screenshots, repo hygiene, commit history cleanup.
- **Resource:** [Made With ML](https://madewithml.com/) — documentation/project lessons
- **Coding exercise:** Mentor audits Projects 1–2 as a recruiter would.
- **Assignment:** Fix top 5 portfolio issues; update profile README draft.
- **GitHub task:** Add `daily/day-59.md` + code/notebook for today; commit `Day 59: Month 2 portfolio checkpoint`. Push only after tests/output are checked.
- **Expected outcome:** Two projects are presentable.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 59 is marked complete.

### Day 60 — Sat 20 Feb 2027 · MONTH 2 MILESTONE DEMO
- **Study exactly:** Live demo: ML app, DL app, transformer/GenAI mini-app; explain architecture and failures.
- **Resource:** [Andrew Ng — Deep Learning Specialization](https://www.deeplearning.ai/specializations/deep-learning) — only targeted revision
- **Coding exercise:** Mock interview: 45 min theory + 45 min project defence.
- **Assignment:** Write Month 3 capstone shortlist and skill gaps.
- **GitHub task:** Add `daily/day-60.md` + code/notebook for today; commit `Day 60: MONTH 2 MILESTONE DEMO`. Push only after tests/output are checked.
- **Expected outcome:** You can defend Month 1–2 work out loud.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 60 is marked complete.


## Month 3 — AI Engineering

### Day 61 — Sun 21 Feb 2027 · Embeddings deep dive
- **Study exactly:** Embedding models, dimensions, pooling, multilingual/Hindi-English, chunk vs query embeddings, evaluation.
- **Resource:** [Hugging Face LLM Course, Chapter 1](https://huggingface.co/docs/course/chapter1/1.md) — course/model hub concepts; mentor lab
- **Coding exercise:** Benchmark 2 embedding models on your retrieval test set.
- **Assignment:** Embedding choice memo with latency/size/quality.
- **GitHub task:** Add `daily/day-61.md` + code/notebook for today; commit `Day 61: Embeddings deep dive`. Push only after tests/output are checked.
- **Expected outcome:** Retrieval quality starts with embedding choice.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 61 is marked complete.

### Day 62 — Mon 22 Feb 2027 · Document ingestion & chunking
- **Study exactly:** PDF parsing, OCR limits, cleaning, chunk size/overlap, metadata, page numbers, deduplication.
- **Resource:** [LlamaIndex Python Framework](https://developers.llamaindex.ai/python/framework/) — framework docs: data/connectors concepts
- **Coding exercise:** Parse PDFs into chunks with source/page metadata; inspect failures.
- **Assignment:** Chunking experiment: 3 strategies compared manually.
- **GitHub task:** Add `daily/day-62.md` + code/notebook for today; commit `Day 62: Document ingestion & chunking`. Push only after tests/output are checked.
- **Expected outcome:** Garbage chunks in, garbage answers out — avoided.
- **Estimated time:** 3h
- **Mentor check:** 5 questions on today's topic + code review before Day 62 is marked complete.

### Day 63 — Tue 23 Feb 2027 · Vector databases
- **Study exactly:** Chroma, FAISS, Pinecone concept, ANN indexes HNSW/IVF intuition, filters, persistence, updates/deletes.
- **Resource:** [Chroma + Streamlit integration docs](https://docs.trychroma.com/integrations/frameworks/streamlit) — docs; compare FAISS concept with mentor
- **Coding exercise:** Build persistent Chroma index; add metadata filters and delete/update test.
- **Assignment:** Vector DB comparison table for student-scale projects.
- **GitHub task:** Add `daily/day-63.md` + code/notebook for today; commit `Day 63: Vector databases`. Push only after tests/output are checked.
- **Expected outcome:** You can store and query embeddings properly.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 63 is marked complete.

### Day 64 — Wed 24 Feb 2027 · RAG architecture
- **Study exactly:** Retrieve → rerank → prompt → generate → cite; top-k, context budget, refusal when evidence is weak.
- **Resource:** [LlamaIndex Python Framework](https://developers.llamaindex.ai/python/framework/) — RAG/framework overview
- **Coding exercise:** Build RAG without a framework first: retrieve, prompt, answer, citations.
- **Assignment:** RAG failure log: retrieval miss vs generation error.
- **GitHub task:** Add `daily/day-64.md` + code/notebook for today; commit `Day 64: RAG architecture`. Push only after tests/output are checked.
- **Expected outcome:** You understand RAG before hiding it in a framework.
- **Estimated time:** 3h
- **Mentor check:** 5 questions on today's topic + code review before Day 64 is marked complete.

### Day 65 — Thu 25 Feb 2027 · LangChain for RAG
- **Study exactly:** Models, prompts, retrievers, chains/agents, structured output, tracing, version-change caution.
- **Resource:** [LangChain Python Quickstart](https://docs.langchain.com/oss/python/langchain/quickstart) — Quickstart + RAG docs from navigation
- **Coding exercise:** Rebuild Day 64 RAG in LangChain; compare code and control.
- **Assignment:** Notes: what LangChain helped, what it obscured.
- **GitHub task:** Add `daily/day-65.md` + code/notebook for today; commit `Day 65: LangChain for RAG`. Push only after tests/output are checked.
- **Expected outcome:** Framework use is deliberate.
- **Estimated time:** 3h
- **Mentor check:** 5 questions on today's topic + code review before Day 65 is marked complete.

### Day 66 — Fri 26 Feb 2027 · LlamaIndex comparison
- **Study exactly:** Readers, indexes, query/chat engines, nodes, retrievers, evaluation; choose main stack.
- **Resource:** [LlamaIndex Python Framework](https://developers.llamaindex.ai/python/framework/) — Python Framework docs
- **Coding exercise:** Rebuild a mini RAG in LlamaIndex; benchmark same questions.
- **Assignment:** Stack decision memo: LangChain vs LlamaIndex for Project 3.
- **GitHub task:** Add `daily/day-66.md` + code/notebook for today; commit `Day 66: LlamaIndex comparison`. Push only after tests/output are checked.
- **Expected outcome:** You can justify tool choice in interviews.
- **Estimated time:** 3h
- **Mentor check:** 5 questions on today's topic + code review before Day 66 is marked complete.

### Day 67 — Sat 27 Feb 2027 · WEEK 9 ASSESSMENT
- **Study exactly:** Embeddings, chunking, vector DBs, RAG, frameworks.
- **Resource:** [LangChain Python Quickstart](https://docs.langchain.com/oss/python/langchain/quickstart) — quickstart; llamaindex — framework
- **Coding exercise:** Assessment /100: build mini-RAG under time + theory.
- **Assignment:** Fix retrieval weak spots before Project 3.
- **GitHub task:** Add `daily/day-67.md` + code/notebook for today; commit `Day 67: WEEK 9 ASSESSMENT`. Push only after tests/output are checked.
- **Expected outcome:** RAG core verified.
- **Estimated time:** 2h
- **Mentor check:** 5 questions on today's topic + code review before Day 67 is marked complete.

### Day 68 — Sun 28 Feb 2027 · PROJECT 3 — PDF chatbot ingestion
- **Study exactly:** Upload PDFs, parse, chunk, embed, persist, show sources/pages, handle scanned/corrupt files.
- **Resource:** [Chroma + Streamlit integration docs](https://docs.trychroma.com/integrations/frameworks/streamlit) — Streamlit integration tutorial
- **Coding exercise:** Build ingestion pipeline with progress and error states.
- **Assignment:** Project README v1 + architecture diagram.
- **GitHub task:** Add `daily/day-68.md` + code/notebook for today; commit `Day 68: PROJECT 3 — PDF chatbot ingestion`. Push only after tests/output are checked.
- **Expected outcome:** Project 3 data pipeline works.
- **Estimated time:** 3.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 68 is marked complete.

### Day 69 — Mon 01 Mar 2027 · PROJECT 3 — QA with citations
- **Study exactly:** Chat history, retrieval, answer grounding, citations, 'not in document' refusal, follow-up questions.
- **Resource:** [LangChain Python Quickstart](https://docs.langchain.com/oss/python/langchain/quickstart) — Quickstart agent/tool concepts
- **Coding exercise:** Implement QA chain with cited chunks and refusal tests.
- **Assignment:** Test set: 25 questions incl. unanswerable ones.
- **GitHub task:** Add `daily/day-69.md` + code/notebook for today; commit `Day 69: PROJECT 3 — QA with citations`. Push only after tests/output are checked.
- **Expected outcome:** Answers are grounded and checkable.
- **Estimated time:** 3.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 69 is marked complete.

### Day 70 — Tue 02 Mar 2027 · WEEK 10 ASSESSMENT + Project 3 checkpoint
- **Study exactly:** RAG evaluation, citation quality, hallucination control.
- **Resource:** [LlamaIndex Python Framework](https://developers.llamaindex.ai/python/framework/) — evaluation concepts from docs navigation
- **Coding exercise:** Mentor runs hidden questions; score /100 for week + project checkpoint.
- **Assignment:** Fix top retrieval/generation failures.
- **GitHub task:** Add `daily/day-70.md` + code/notebook for today; commit `Day 70: WEEK 10 ASSESSMENT + Project 3 checkpoint`. Push only after tests/output are checked.
- **Expected outcome:** Project 3 is tested like a product.
- **Estimated time:** 2h
- **Mentor check:** 5 questions on today's topic + code review before Day 70 is marked complete.

### Day 71 — Wed 03 Mar 2027 · PROJECT 3 — evaluation & UI polish
- **Study exactly:** Faithfulness, answer relevance, context precision/recall idea, latency, Streamlit UX, sample docs.
- **Resource:** [Streamlit Get Started](https://docs.streamlit.io/get-started) — Get Started/fundamentals
- **Coding exercise:** Create eval table and improve chunk/top-k/rerank settings.
- **Assignment:** Publish Project 3 locally with demo data and limitations.
- **GitHub task:** Add `daily/day-71.md` + code/notebook for today; commit `Day 71: PROJECT 3 — evaluation & UI polish`. Push only after tests/output are checked.
- **Expected outcome:** RAG quality is measured, not claimed.
- **Estimated time:** 3h
- **Mentor check:** 5 questions on today's topic + code review before Day 71 is marked complete.

### Day 72 — Thu 04 Mar 2027 · PROJECT 3 — deploy
- **Study exactly:** Secrets, environment variables, free-tier limits, health checks, README deploy steps, privacy warning for uploads.
- **Resource:** [Streamlit Get Started](https://docs.streamlit.io/get-started) — deployment guidance from docs home
- **Coding exercise:** Deploy or produce verified deploy-ready package if free tier blocks.
- **Assignment:** Demo link or exact blocker + local run proof.
- **GitHub task:** Add `daily/day-72.md` + code/notebook for today; commit `Day 72: PROJECT 3 — deploy`. Push only after tests/output are checked.
- **Expected outcome:** Project 3 is shareable.
- **Estimated time:** 3h
- **Mentor check:** 5 questions on today's topic + code review before Day 72 is marked complete.

### Day 73 — Fri 05 Mar 2027 · FastAPI I
- **Study exactly:** Path/query/body params, Pydantic models, validation, status codes, OpenAPI docs, uvicorn.
- **Resource:** [FastAPI First Steps](https://fastapi.tiangolo.com/tutorial/first-steps/) — full First Steps
- **Coding exercise:** Build CRUD-style API for notes/tasks with validation tests.
- **Assignment:** API README with example requests/responses.
- **GitHub task:** Add `daily/day-73.md` + code/notebook for today; commit `Day 73: FastAPI I`. Push only after tests/output are checked.
- **Expected outcome:** You can build typed Python APIs.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 73 is marked complete.

### Day 74 — Sat 06 Mar 2027 · FastAPI II — serve AI models
- **Study exactly:** Model loading once, predict/chat endpoints, async caution, CORS, auth basics, rate limits, error handling.
- **Resource:** [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/) — Tutorial: request body, errors, testing sections
- **Coding exercise:** Wrap Project 1 or RAG behind FastAPI; test with TestClient.
- **Assignment:** Load/latency notes: cold start, p50 response, failure modes.
- **GitHub task:** Add `daily/day-74.md` + code/notebook for today; commit `Day 74: FastAPI II — serve AI models`. Push only after tests/output are checked.
- **Expected outcome:** AI models become services.
- **Estimated time:** 3h
- **Mentor check:** 5 questions on today's topic + code review before Day 74 is marked complete.

### Day 75 — Sun 07 Mar 2027 · AI agents fundamentals
- **Study exactly:** Agent loop, planning, memory types, reflection, autonomy limits, human approval, failure modes.
- **Resource:** [LangChain Python Quickstart](https://docs.langchain.com/oss/python/langchain/quickstart) — Quickstart agent
- **Coding exercise:** Build a deterministic mini-agent loop before using a framework.
- **Assignment:** Agent design canvas: goal, tools, memory, stop rules, risks.
- **GitHub task:** Add `daily/day-75.md` + code/notebook for today; commit `Day 75: AI agents fundamentals`. Push only after tests/output are checked.
- **Expected outcome:** Agents are controlled systems, not magic.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 75 is marked complete.

### Day 76 — Mon 08 Mar 2027 · Tool calling
- **Study exactly:** Tool schemas, argument validation, retries, timeouts, idempotency, permissions, tool-result grounding.
- **Resource:** [LangChain Python Quickstart](https://docs.langchain.com/oss/python/langchain/quickstart) — Quickstart tools section
- **Coding exercise:** Give an LLM calculator + date + document-search tools with validation.
- **Assignment:** Tool test suite: valid, invalid, malicious-ish inputs.
- **GitHub task:** Add `daily/day-76.md` + code/notebook for today; commit `Day 76: Tool calling`. Push only after tests/output are checked.
- **Expected outcome:** Tool calls are safe and testable.
- **Estimated time:** 3h
- **Mentor check:** 5 questions on today's topic + code review before Day 76 is marked complete.

### Day 77 — Tue 09 Mar 2027 · WEEK 11 ASSESSMENT
- **Study exactly:** FastAPI, agents, tool calling.
- **Resource:** [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/) — testing section; langchain — quickstart
- **Coding exercise:** Assessment /100: build API + tool agent under time.
- **Assignment:** Fix gaps; finalise capstone scope.
- **GitHub task:** Add `daily/day-77.md` + code/notebook for today; commit `Day 77: WEEK 11 ASSESSMENT`. Push only after tests/output are checked.
- **Expected outcome:** Capstone prerequisites verified.
- **Estimated time:** 2h
- **Mentor check:** 5 questions on today's topic + code review before Day 77 is marked complete.

### Day 78 — Wed 10 Mar 2027 · LangGraph & stateful agents
- **Study exactly:** State, nodes, edges, conditional routing, checkpoints, human-in-the-loop, multi-step workflows.
- **Resource:** [LangChain Python Quickstart](https://docs.langchain.com/oss/python/langchain/quickstart) — Build overview / LangGraph from docs navigation
- **Coding exercise:** Implement planner → tool → reviewer graph with approval node.
- **Assignment:** State diagram + failure/retry rules.
- **GitHub task:** Add `daily/day-78.md` + code/notebook for today; commit `Day 78: LangGraph & stateful agents`. Push only after tests/output are checked.
- **Expected outcome:** Complex agents stay inspectable.
- **Estimated time:** 3h
- **Mentor check:** 5 questions on today's topic + code review before Day 78 is marked complete.

### Day 79 — Thu 11 Mar 2027 · PROJECT 4 — capstone design
- **Study exactly:** AI Research & Study Agent: PDF RAG, calculator, task planner, source citations, approval before external actions.
- **Resource:** [Full Stack Deep Learning 2022](https://fullstackdeeplearning.com/course/2022/) — Lecture 1 project formulation
- **Coding exercise:** Write PRD, architecture, tool list, eval set, threat model.
- **Assignment:** Capstone README v1: problem, users, scope, non-goals.
- **GitHub task:** Add `daily/day-79.md` + code/notebook for today; commit `Day 79: PROJECT 4 — capstone design`. Push only after tests/output are checked.
- **Expected outcome:** Capstone is scoped to finish.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 79 is marked complete.

### Day 80 — Fri 12 Mar 2027 · PROJECT 4 — agent backend
- **Study exactly:** LangGraph workflow, RAG tool, calculator/planner tools, memory, structured outputs, logging.
- **Resource:** [LangChain Python Quickstart](https://docs.langchain.com/oss/python/langchain/quickstart) — Quickstart + agent docs
- **Coding exercise:** Build backend agent with tests for tools and routing.
- **Assignment:** Demo CLI: 5 tasks end-to-end with citations.
- **GitHub task:** Add `daily/day-80.md` + code/notebook for today; commit `Day 80: PROJECT 4 — agent backend`. Push only after tests/output are checked.
- **Expected outcome:** Capstone brain works.
- **Estimated time:** 3.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 80 is marked complete.

### Day 81 — Sat 13 Mar 2027 · PROJECT 4 — frontend + API
- **Study exactly:** Streamlit UI, FastAPI backend, streaming/status, source display, approval UI, error states.
- **Resource:** [Streamlit Get Started](https://docs.streamlit.io/get-started) — fundamentals; fastapi — tutorial
- **Coding exercise:** Connect UI → API → agent; test happy and failure paths.
- **Assignment:** Capstone demo script + screenshots.
- **GitHub task:** Add `daily/day-81.md` + code/notebook for today; commit `Day 81: PROJECT 4 — frontend + API`. Push only after tests/output are checked.
- **Expected outcome:** Capstone is usable by another person.
- **Estimated time:** 3.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 81 is marked complete.

### Day 82 — Sun 14 Mar 2027 · Docker
- **Study exactly:** Images, containers, Dockerfile, layers/cache, volumes, ports, env vars, Compose, .dockerignore.
- **Resource:** [Docker Get Started](https://docs.docker.com/get-started/) — Get Started
- **Coding exercise:** Dockerise FastAPI capstone; run from clean build.
- **Assignment:** Docker README: build/run/stop/troubleshoot.
- **GitHub task:** Add `daily/day-82.md` + code/notebook for today; commit `Day 82: Docker`. Push only after tests/output are checked.
- **Expected outcome:** Your app runs the same elsewhere.
- **Estimated time:** 3h
- **Mentor check:** 5 questions on today's topic + code review before Day 82 is marked complete.

### Day 83 — Mon 15 Mar 2027 · Deployment & production basics
- **Study exactly:** Free-tier deployment options, secrets, HTTPS, health checks, logs, rollback, cost limits, domain basics.
- **Resource:** [Docker Get Started](https://docs.docker.com/get-started/) — Get Started; streamlit — deployment guidance
- **Coding exercise:** Deploy capstone or API; verify public URL and logs.
- **Assignment:** Runbook: deploy, check health, rollback, rotate secret.
- **GitHub task:** Add `daily/day-83.md` + code/notebook for today; commit `Day 83: Deployment & production basics`. Push only after tests/output are checked.
- **Expected outcome:** You can ship and operate a demo service.
- **Estimated time:** 3h
- **Mentor check:** 5 questions on today's topic + code review before Day 83 is marked complete.

### Day 84 — Tue 16 Mar 2027 · WEEK 12 ASSESSMENT
- **Study exactly:** Agents, capstone, Docker, deployment.
- **Resource:** [Docker Get Started](https://docs.docker.com/get-started/) — revise; langchain — agent docs
- **Coding exercise:** Assessment /100 + live capstone demo and code review.
- **Assignment:** Fix top reliability issues before MLOps week.
- **GitHub task:** Add `daily/day-84.md` + code/notebook for today; commit `Day 84: WEEK 12 ASSESSMENT`. Push only after tests/output are checked.
- **Expected outcome:** Capstone survives scrutiny.
- **Estimated time:** 2h
- **Mentor check:** 5 questions on today's topic + code review before Day 84 is marked complete.

### Day 85 — Wed 17 Mar 2027 · MLOps I — experiment tracking
- **Study exactly:** MLflow concepts, params/metrics/artifacts, model registry idea, data/model versioning, reproducibility.
- **Resource:** [Made With ML](https://madewithml.com/) — MLOps lessons from homepage
- **Coding exercise:** Track Project 1 experiments; register best model version locally.
- **Assignment:** Experiment comparison table with decision.
- **GitHub task:** Add `daily/day-85.md` + code/notebook for today; commit `Day 85: MLOps I — experiment tracking`. Push only after tests/output are checked.
- **Expected outcome:** Experiments are reproducible.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 85 is marked complete.

### Day 86 — Thu 18 Mar 2027 · MLOps II — testing & CI
- **Study exactly:** pytest, lint/format, GitHub Actions, data validation, model smoke tests, pre-commit idea.
- **Resource:** [Made With ML](https://madewithml.com/) — testing/CI lessons; github — Skills
- **Coding exercise:** Add CI workflow running tests on push/PR.
- **Assignment:** Break a test deliberately, see CI fail, fix it.
- **GitHub task:** Add `daily/day-86.md` + code/notebook for today; commit `Day 86: MLOps II — testing & CI`. Push only after tests/output are checked.
- **Expected outcome:** Bad code gets caught automatically.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 86 is marked complete.

### Day 87 — Fri 19 Mar 2027 · Monitoring, drift & LLMOps
- **Study exactly:** Logs, latency, cost, feedback, data drift, concept drift, RAG/agent tracing, eval regression sets.
- **Resource:** [Full Stack Deep Learning 2022](https://fullstackdeeplearning.com/course/2022/) — 2022 lectures on deployment/monitoring from schedule
- **Coding exercise:** Add structured logs + feedback capture + eval dashboard table.
- **Assignment:** Monitoring plan: metrics, alerts, retrain triggers.
- **GitHub task:** Add `daily/day-87.md` + code/notebook for today; commit `Day 87: Monitoring, drift & LLMOps`. Push only after tests/output are checked.
- **Expected outcome:** Production behaviour is observable.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 87 is marked complete.

### Day 88 — Sat 20 Mar 2027 · Portfolio, resume & LinkedIn
- **Study exactly:** Project READMEs, demo GIFs, architecture diagrams, resume bullets with metrics, GitHub pins, LinkedIn post draft.
- **Resource:** [Made With ML](https://madewithml.com/) — project documentation lessons
- **Coding exercise:** Rewrite 4 project READMEs using problem→approach→result→limits.
- **Assignment:** Resume v1 + 2-minute pitch for each project.
- **GitHub task:** Add `daily/day-88.md` + code/notebook for today; commit `Day 88: Portfolio, resume & LinkedIn`. Push only after tests/output are checked.
- **Expected outcome:** Recruiters can verify your work fast.
- **Estimated time:** 2.5h
- **Mentor check:** 5 questions on today's topic + code review before Day 88 is marked complete.

### Day 89 — Sun 21 Mar 2027 · FINAL MOCK ASSESSMENT
- **Study exactly:** ML theory, DL, transformers, RAG/agents, coding, project defence, system design.
- **Resource:** [StatQuest Machine Learning playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) — targeted revision; also Hugging Face + LangChain docs in RESOURCES.md
- **Coding exercise:** Full mock: coding + theory + capstone defence; score /100.
- **Assignment:** Weak-area repair list for Day 90 and next 30 days.
- **GitHub task:** Add `daily/day-89.md` + code/notebook for today; commit `Day 89: FINAL MOCK ASSESSMENT`. Push only after tests/output are checked.
- **Expected outcome:** Internship readiness is measured honestly.
- **Estimated time:** 3h
- **Mentor check:** 5 questions on today's topic + code review before Day 89 is marked complete.

### Day 90 — Mon 22 Mar 2027 · DAY 90 — final demo & next 30 days
- **Study exactly:** Public portfolio audit, final demos, retrospective, application targets, next learning sprint.
- **Resource:** [Full Stack Deep Learning 2022](https://fullstackdeeplearning.com/course/2022/) — teams/project lecture for career framing
- **Coding exercise:** Record/link final demos; clean repo; tag v1.0 release.
- **Assignment:** 90-day retrospective + next-30-days application plan.
- **GitHub task:** Add `daily/day-90.md` + code/notebook for today; commit `Day 90: DAY 90 — final demo & next 30 days`. Push only after tests/output are checked.
- **Expected outcome:** You finish with proof of work, not just notes.
- **Estimated time:** 3h
- **Mentor check:** 5 questions on today's topic + code review before Day 90 is marked complete.
