# Week 4 — Evaluation, tuning + Project 1 — Day by Day

Har din: **Study** (link se padho) → **Watch** (video) → **Practice** (code) → **Assignment** → **5 questions + teach-back** → **Commit**.
Video bina code ke count nahi hota. Day complete tabhi jab code + output + 5 answers mentor review kar le.

## Day 22 (Wed 13 Jan 2027) — Feature engineering · ⏱ 3h
- 📖 **Study exactly:** Numeric transforms, binning, dates, text length/counts, interactions, target encoding risks.
- 🔗 **Where to study:** [Kaggle Learn](https://www.kaggle.com/learn) — Intermediate Machine Learning: categorical variables, pipelines, leakage
- 🎬 **Watch:** [StatQuest — ML playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) me aaj ke topic ka video + [Krish Naik (Hindi)](https://www.youtube.com/@krishnaik06)
- ✍️ **Practice:** Engineer 10 features and prove/disprove value with validation.
- 🛠️ **Assignment:** Feature dictionary: definition, leakage risk, expected effect.
- 🎯 **Expected outcome:** Features are designed, not guessed.
- ✅ **Commit:** `Day 22: Feature engineering` + notes in `notes/` + README daily log update

## Day 23 (Thu 14 Jan 2027) — Pipelines & preprocessing · ⏱ 2.5h
- 📖 **Study exactly:** ColumnTransformer, imputers, encoders, scalers, Pipeline, preventing leakage in CV.
- 🔗 **Where to study:** [scikit-learn Getting Started](https://scikit-learn.org/1.5/getting_started.html) — Getting Started: Pipelines section
- 🎬 **Watch:** [3Blue1Brown — Transformers/LLM](https://www.3blue1brown.com/lessons/gpt/) + [Hugging Face Course](https://huggingface.co/docs/course/chapter1/1.md) — aaj ke topic wala chapter/section
- ✍️ **Practice:** Build one pipeline handling numeric + categorical + missing data.
- 🛠️ **Assignment:** Save/load pipeline and predict on unseen raw rows.
- 🎯 **Expected outcome:** Your preprocessing travels with the model.
- ✅ **Commit:** `Day 23: Pipelines & preprocessing` + notes in `notes/` + README daily log update

## Day 24 (Fri 15 Jan 2027) — Model evaluation deep dive · ⏱ 2.5h
- 📖 **Study exactly:** Confusion matrix, precision/recall/F1, ROC-AUC, PR-AUC, calibration, regression metrics.
- 🔗 **Where to study:** [StatQuest Machine Learning playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) — Confusion Matrix, Sensitivity/Specificity, ROC and AUC
- 🎬 **Watch:** [StatQuest — ML playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) me aaj ke topic ka video + [Krish Naik (Hindi)](https://www.youtube.com/@krishnaik06)
- ✍️ **Practice:** Evaluate one classifier at 5 thresholds; plot ROC/PR curves.
- 🛠️ **Assignment:** Choose a threshold for a stated business cost scenario.
- 🎯 **Expected outcome:** Accuracy alone will never fool you again.
- ✅ **Commit:** `Day 24: Model evaluation deep dive` + notes in `notes/` + README daily log update

## Day 25 (Sat 16 Jan 2027) — Cross-validation & tuning · ⏱ 3h
- 📖 **Study exactly:** K-fold, stratified, group/time splits, Grid/Random search, nested CV idea, reproducibility seeds.
- 🔗 **Where to study:** [scikit-learn Getting Started](https://scikit-learn.org/1.5/getting_started.html) — Getting Started: model evaluation + parameter searches
- 🎬 **Watch:** [StatQuest — ML playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) me aaj ke topic ka video + [Krish Naik (Hindi)](https://www.youtube.com/@krishnaik06)
- ✍️ **Practice:** RandomizedSearchCV on a pipeline; report mean ± std.
- 🛠️ **Assignment:** Compare tuning gain vs baseline; check for test-set peeking.
- 🎯 **Expected outcome:** Tuning is systematic and honest.
- ✅ **Commit:** `Day 25: Cross-validation & tuning` + notes in `notes/` + README daily log update

## Day 26 (Sun 17 Jan 2027) — Imbalanced data, errors & explainability · ⏱ 3h
- 📖 **Study exactly:** Class weights, resampling risks, thresholding, permutation importance, partial dependence, SHAP concept.
- 🔗 **Where to study:** [Kaggle Learn](https://www.kaggle.com/learn) — Intermediate ML: data leakage + ML Explainability course
- 🎬 **Watch:** [StatQuest — ML playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) me aaj ke topic ka video + [Krish Naik (Hindi)](https://www.youtube.com/@krishnaik06)
- ✍️ **Practice:** Handle a 95:5 dataset three ways and compare PR-AUC/recall.
- 🛠️ **Assignment:** Write model card: intended use, limits, failure groups.
- 🎯 **Expected outcome:** You can defend a model professionally.
- ✅ **Commit:** `Day 26: Imbalanced data, errors & explainability` + notes in `notes/` + README daily log update

## Day 27 (Mon 18 Jan 2027) — PROJECT 1 — problem, data, baseline · ⏱ 3h
- 📖 **Study exactly:** Student performance / churn / house-price style prediction app; define target, metric, leakage rules, EDA, dummy baseline.
- 🔗 **Where to study:** [Full Stack Deep Learning 2022](https://fullstackdeeplearning.com/course/2022/) — Lecture 1: Course Vision and When to Use ML
- 🎬 **Watch:** [StatQuest — ML playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) me aaj ke topic ka video + [Krish Naik (Hindi)](https://www.youtube.com/@krishnaik06)
- ✍️ **Practice:** Create project repo folder, data dictionary, EDA notebook, baseline.
- 🛠️ **Assignment:** Project README v1: problem, data, metric, baseline result.
- 🎯 **Expected outcome:** Project 1 has a real problem and honest baseline.
- ✅ **Commit:** `Day 27: PROJECT 1 — problem, data, baseline` + notes in `notes/` + README daily log update

## Day 28 (Tue 19 Jan 2027) — WEEK 4 ASSESSMENT + Project 1 checkpoint · ⏱ 2h
- 📖 **Study exactly:** Feature engineering, pipelines, evaluation, tuning, project design.
- 🔗 **Where to study:** [scikit-learn Getting Started](https://scikit-learn.org/1.5/getting_started.html) — revise pipelines/evaluation
- 🎬 **Watch:** [StatQuest — ML playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) me aaj ke topic ka video + [Krish Naik (Hindi)](https://www.youtube.com/@krishnaik06)
- ✍️ **Practice:** Assessment /100 + mentor reviews Project 1 design before modelling.
- 🛠️ **Assignment:** Fix design flaws before building further.
- 🎯 **Expected outcome:** No pretty app on a broken ML design.
- ✅ **Commit:** `Day 28: WEEK 4 ASSESSMENT + Project 1 checkpoint` + notes in `notes/` + README daily log update
