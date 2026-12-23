# Week 3 — Core ML models — Day by Day

Har din: **Study** (link se padho) → **Watch** (video) → **Practice** (code) → **Assignment** → **5 questions + teach-back** → **Commit**.
Video bina code ke count nahi hota. Day complete tabhi jab code + output + 5 answers mentor review kar le.

## Day 15 (Wed 06 Jan 2027) — Logistic regression · ⏱ 2.5h
- 📖 **Study exactly:** Sigmoid, log loss, decision threshold, odds, coefficients, multiclass softmax preview.
- 🔗 **Where to study:** [StatQuest Machine Learning playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) — Logistic Regression + Details Pt 1–2
- 🎬 **Watch:** [StatQuest — ML playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) me aaj ke topic ka video + [Krish Naik (Hindi)](https://www.youtube.com/@krishnaik06)
- ✍️ **Practice:** Implement sigmoid/log-loss; train sklearn logistic model.
- 🛠️ **Assignment:** Threshold analysis: precision/recall trade-off table.
- 🎯 **Expected outcome:** Classification probabilities and thresholds are clear.
- ✅ **Commit:** `Day 15: Logistic regression` + notes in `notes/` + README daily log update

## Day 16 (Thu 07 Jan 2027) — Regularisation & scaling · ⏱ 2.5h
- 📖 **Study exactly:** L1/L2, Ridge, Lasso, ElasticNet, standardisation, normalisation, polynomial features.
- 🔗 **Where to study:** [StatQuest Machine Learning playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) — Regularization Part 1 Ridge, Part 2 Lasso
- 🎬 **Watch:** [StatQuest — ML playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) me aaj ke topic ka video + [Krish Naik (Hindi)](https://www.youtube.com/@krishnaik06)
- ✍️ **Practice:** Compare Ridge/Lasso across alpha values with validation data.
- 🛠️ **Assignment:** Explain which model you would ship and why.
- 🎯 **Expected outcome:** You control overfitting deliberately.
- ✅ **Commit:** `Day 16: Regularisation & scaling` + notes in `notes/` + README daily log update

## Day 17 (Fri 08 Jan 2027) — Decision trees · ⏱ 2.5h
- 📖 **Study exactly:** Entropy/Gini, splits, depth, pruning, regression trees, interpretability, instability.
- 🔗 **Where to study:** [StatQuest Machine Learning playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) — Decision and Classification Trees, Regression Trees
- 🎬 **Watch:** [StatQuest — ML playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) me aaj ke topic ka video + [Krish Naik (Hindi)](https://www.youtube.com/@krishnaik06)
- ✍️ **Practice:** Train trees at depths 2/4/8/None and compare validation scores.
- 🛠️ **Assignment:** Export/read one tree and write its decision rules.
- 🎯 **Expected outcome:** You can explain a tree to a non-technical person.
- ✅ **Commit:** `Day 17: Decision trees` + notes in `notes/` + README daily log update

## Day 18 (Sat 09 Jan 2027) — Random forests & boosting · ⏱ 3h
- 📖 **Study exactly:** Bagging, feature randomness, OOB, feature importance limits, gradient boosting/XGBoost idea.
- 🔗 **Where to study:** [StatQuest Machine Learning playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) — Random Forests Part 1–2, Gradient Boost, XGBoost
- 🎬 **Watch:** [3Blue1Brown — Neural Networks / attention intuition](https://www.3blue1brown.com/lessons/attention/) + PyTorch official tutorials — aaj ke topic wala part
- ✍️ **Practice:** Benchmark forest vs boosting-style model; tune only 3 parameters.
- 🛠️ **Assignment:** Error analysis on 20 wrong predictions.
- 🎯 **Expected outcome:** Ensembles become tools, not magic.
- ✅ **Commit:** `Day 18: Random forests & boosting` + notes in `notes/` + README daily log update

## Day 19 (Sun 10 Jan 2027) — KNN, SVM & Naive Bayes · ⏱ 2.5h
- 📖 **Study exactly:** Distance metrics, margins/kernels intuition, Bayes classifier, when each works/fails.
- 🔗 **Where to study:** [StatQuest Machine Learning playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) — K-nearest neighbors, Naive Bayes, SVM titles
- 🎬 **Watch:** [StatQuest — ML playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) me aaj ke topic ka video + [Krish Naik (Hindi)](https://www.youtube.com/@krishnaik06)
- ✍️ **Practice:** Benchmark all three on the same split with scaling where needed.
- 🛠️ **Assignment:** Write a model-selection table: data size, speed, interpretability.
- 🎯 **Expected outcome:** You choose algorithms by problem shape.
- ✅ **Commit:** `Day 19: KNN, SVM & Naive Bayes` + notes in `notes/` + README daily log update

## Day 20 (Mon 11 Jan 2027) — Clustering & PCA · ⏱ 3h
- 📖 **Study exactly:** K-Means, elbow/silhouette, hierarchical, DBSCAN, PCA variance and reconstruction.
- 🔗 **Where to study:** [StatQuest Machine Learning playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) — K-means, Hierarchical, DBSCAN, PCA titles
- 🎬 **Watch:** [StatQuest — ML playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) me aaj ke topic ka video + [Krish Naik (Hindi)](https://www.youtube.com/@krishnaik06)
- ✍️ **Practice:** Cluster customers; run PCA and plot explained variance.
- 🛠️ **Assignment:** Profile each cluster in business language; warn about false segments.
- 🎯 **Expected outcome:** Unsupervised learning is practical, not just pretty plots.
- ✅ **Commit:** `Day 20: Clustering & PCA` + notes in `notes/` + README daily log update

## Day 21 (Tue 12 Jan 2027) — WEEK 3 ASSESSMENT · ⏱ 2h
- 📖 **Study exactly:** Classification, trees, ensembles, clustering, PCA.
- 🔗 **Where to study:** [StatQuest Machine Learning playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) — weak titles only
- 🎬 **Watch:** [StatQuest — ML playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) me aaj ke topic ka video + [Krish Naik (Hindi)](https://www.youtube.com/@krishnaik06)
- ✍️ **Practice:** Coding test: build and compare 3 models under time; score /100.
- 🛠️ **Assignment:** Fix failures and write interview answers for 10 ML questions.
- 🎯 **Expected outcome:** Core ML algorithms are interview-ready at basics level.
- ✅ **Commit:** `Day 21: WEEK 3 ASSESSMENT` + notes in `notes/` + README daily log update
