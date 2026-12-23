# Week 9 — Embeddings, vector DB, RAG start — Day by Day

Har din: **Study** (link se padho) → **Watch** (video) → **Practice** (code) → **Assignment** → **5 questions + teach-back** → **Commit**.
Video bina code ke count nahi hota. Day complete tabhi jab code + output + 5 answers mentor review kar le.

## Day 57 (Wed 17 Feb 2027) — GenAI mini-app integration · ⏱ 3h
- 📖 **Study exactly:** Combine classifier/summariser/QA into one clean app with input validation, logs and fallbacks.
- 🔗 **Where to study:** [Streamlit Get Started](https://docs.streamlit.io/get-started) — fundamentals from Get Started
- 🎬 **Watch:** [CodeWithHarry (Hindi)](https://www.youtube.com/@CodeWithHarry) / [Krish Naik (Hindi)](https://www.youtube.com/@krishnaik06) — aaj ke topic ka section, phir turant code
- ✍️ **Practice:** Ship a small GenAI utility app locally with tests for non-LLM logic.
- 🛠️ **Assignment:** Demo script: 2-minute walkthrough + limitations.
- 🎯 **Expected outcome:** You can productise a model, not just call it.
- ✅ **Commit:** `Day 57: GenAI mini-app integration` + notes in `notes/` + README daily log update

## Day 58 (Thu 18 Feb 2027) — Deep learning error analysis & revision · ⏱ 3h
- 📖 **Study exactly:** Bias/variance in DL, data quality, augmentation, calibration, test-time behaviour, interview theory.
- 🔗 **Where to study:** [Full Stack Deep Learning 2022](https://fullstackdeeplearning.com/course/2022/) — Lecture 1 + troubleshooting/testing lectures from 2022 schedule
- 🎬 **Watch:** [3Blue1Brown — Neural Networks / attention intuition](https://www.3blue1brown.com/lessons/attention/) + PyTorch official tutorials — aaj ke topic wala part
- ✍️ **Practice:** Revisit Project 2 errors; improve one thing and measure.
- 🛠️ **Assignment:** DL interview sheet: 25 questions answered in your words.
- 🎯 **Expected outcome:** Project 2 improves from evidence.
- ✅ **Commit:** `Day 58: Deep learning error analysis & revision` + notes in `notes/` + README daily log update

## Day 59 (Fri 19 Feb 2027) — Month 2 portfolio checkpoint · ⏱ 2.5h
- 📖 **Study exactly:** README polish, demo links, model cards, screenshots, repo hygiene, commit history cleanup.
- 🔗 **Where to study:** [Made With ML](https://madewithml.com/) — documentation/project lessons
- 🎬 **Watch:** [CodeWithHarry (Hindi)](https://www.youtube.com/@CodeWithHarry) / [Krish Naik (Hindi)](https://www.youtube.com/@krishnaik06) — aaj ke topic ka section, phir turant code
- ✍️ **Practice:** Mentor audits Projects 1–2 as a recruiter would.
- 🛠️ **Assignment:** Fix top 5 portfolio issues; update profile README draft.
- 🎯 **Expected outcome:** Two projects are presentable.
- ✅ **Commit:** `Day 59: Month 2 portfolio checkpoint` + notes in `notes/` + README daily log update

## Day 60 (Sat 20 Feb 2027) — MONTH 2 MILESTONE DEMO · ⏱ 2.5h
- 📖 **Study exactly:** Live demo: ML app, DL app, transformer/GenAI mini-app; explain architecture and failures.
- 🔗 **Where to study:** [Andrew Ng — Deep Learning Specialization](https://www.deeplearning.ai/specializations/deep-learning) — only targeted revision
- 🎬 **Watch:** [3Blue1Brown — Transformers/LLM](https://www.3blue1brown.com/lessons/gpt/) + [Hugging Face Course](https://huggingface.co/docs/course/chapter1/1.md) — aaj ke topic wala chapter/section
- ✍️ **Practice:** Mock interview: 45 min theory + 45 min project defence.
- 🛠️ **Assignment:** Write Month 3 capstone shortlist and skill gaps.
- 🎯 **Expected outcome:** You can defend Month 1–2 work out loud.
- ✅ **Commit:** `Day 60: MONTH 2 MILESTONE DEMO` + notes in `notes/` + README daily log update

## Day 61 (Sun 21 Feb 2027) — Embeddings deep dive · ⏱ 2.5h
- 📖 **Study exactly:** Embedding models, dimensions, pooling, multilingual/Hindi-English, chunk vs query embeddings, evaluation.
- 🔗 **Where to study:** [Hugging Face LLM Course, Chapter 1](https://huggingface.co/docs/course/chapter1/1.md) — course/model hub concepts; mentor lab
- 🎬 **Watch:** [3Blue1Brown — Transformers/LLM](https://www.3blue1brown.com/lessons/gpt/) + [Hugging Face Course](https://huggingface.co/docs/course/chapter1/1.md) — aaj ke topic wala chapter/section
- ✍️ **Practice:** Benchmark 2 embedding models on your retrieval test set.
- 🛠️ **Assignment:** Embedding choice memo with latency/size/quality.
- 🎯 **Expected outcome:** Retrieval quality starts with embedding choice.
- ✅ **Commit:** `Day 61: Embeddings deep dive` + notes in `notes/` + README daily log update

## Day 62 (Mon 22 Feb 2027) — Document ingestion & chunking · ⏱ 3h
- 📖 **Study exactly:** PDF parsing, OCR limits, cleaning, chunk size/overlap, metadata, page numbers, deduplication.
- 🔗 **Where to study:** [LlamaIndex Python Framework](https://developers.llamaindex.ai/python/framework/) — framework docs: data/connectors concepts
- 🎬 **Watch:** [3Blue1Brown — Transformers/LLM](https://www.3blue1brown.com/lessons/gpt/) + [Hugging Face Course](https://huggingface.co/docs/course/chapter1/1.md) — aaj ke topic wala chapter/section
- ✍️ **Practice:** Parse PDFs into chunks with source/page metadata; inspect failures.
- 🛠️ **Assignment:** Chunking experiment: 3 strategies compared manually.
- 🎯 **Expected outcome:** Garbage chunks in, garbage answers out — avoided.
- ✅ **Commit:** `Day 62: Document ingestion & chunking` + notes in `notes/` + README daily log update

## Day 63 (Tue 23 Feb 2027) — Vector databases · ⏱ 2.5h
- 📖 **Study exactly:** Chroma, FAISS, Pinecone concept, ANN indexes HNSW/IVF intuition, filters, persistence, updates/deletes.
- 🔗 **Where to study:** [Chroma + Streamlit integration docs](https://docs.trychroma.com/integrations/frameworks/streamlit) — docs; compare FAISS concept with mentor
- 🎬 **Watch:** [3Blue1Brown — Transformers/LLM](https://www.3blue1brown.com/lessons/gpt/) + [Hugging Face Course](https://huggingface.co/docs/course/chapter1/1.md) — aaj ke topic wala chapter/section
- ✍️ **Practice:** Build persistent Chroma index; add metadata filters and delete/update test.
- 🛠️ **Assignment:** Vector DB comparison table for student-scale projects.
- 🎯 **Expected outcome:** You can store and query embeddings properly.
- ✅ **Commit:** `Day 63: Vector databases` + notes in `notes/` + README daily log update
