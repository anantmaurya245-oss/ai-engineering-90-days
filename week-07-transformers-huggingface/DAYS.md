# Week 7 — Transformers + Hugging Face — Day by Day

Har din: **Study** (link se padho) → **Watch** (video) → **Practice** (code) → **Assignment** → **5 questions + teach-back** → **Commit**.
Video bina code ke count nahi hota. Day complete tabhi jab code + output + 5 answers mentor review kar le.

## Day 43 (Wed 03 Feb 2027) — NLP foundations · ⏱ 2.5h
- 📖 **Study exactly:** Tokenisation, vocabulary, stemming/lemmatisation, bag-of-words, TF-IDF, Naive Bayes/logistic text baseline.
- 🔗 **Where to study:** [Harvard CS50 AI with Python via freeCodeCamp](https://www.freecodecamp.org/news/harvard-cs50s-ai-python-course) — Language section
- 🎬 **Watch:** [StatQuest — ML playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) me aaj ke topic ka video + [Krish Naik (Hindi)](https://www.youtube.com/@krishnaik06)
- ✍️ **Practice:** Build TF-IDF sentiment/topic classifier; inspect top features.
- 🛠️ **Assignment:** Compare accuracy vs majority baseline; error examples.
- 🎯 **Expected outcome:** Classic NLP baseline before transformers.
- ✅ **Commit:** `Day 43: NLP foundations` + notes in `notes/` + README daily log update

## Day 44 (Thu 04 Feb 2027) — Embeddings & sequence models · ⏱ 3h
- 📖 **Study exactly:** Word embeddings, cosine similarity, RNN/LSTM/GRU, hidden state, vanishing gradients, sequence limits.
- 🔗 **Where to study:** [Andrew Ng — Deep Learning Specialization](https://www.deeplearning.ai/specializations/deep-learning) — Course 5: Sequence Models
- 🎬 **Watch:** [3Blue1Brown — Transformers/LLM](https://www.3blue1brown.com/lessons/gpt/) + [Hugging Face Course](https://huggingface.co/docs/course/chapter1/1.md) — aaj ke topic wala chapter/section
- ✍️ **Practice:** Train small embedding classifier; nearest-neighbour word demo.
- 🛠️ **Assignment:** Explain why RNNs struggle with long context.
- 🎯 **Expected outcome:** You know what transformers replaced and why.
- ✅ **Commit:** `Day 44: Embeddings & sequence models` + notes in `notes/` + README daily log update

## Day 45 (Fri 05 Feb 2027) — Attention mechanism · ⏱ 3h
- 📖 **Study exactly:** Query/Key/Value, scaled dot-product, masks, multi-head attention, positional information.
- 🔗 **Where to study:** [3Blue1Brown — Attention in transformers](https://www.3blue1brown.com/lessons/attention/) — full lesson
- 🎬 **Watch:** [3Blue1Brown — Transformers/LLM](https://www.3blue1brown.com/lessons/gpt/) + [Hugging Face Course](https://huggingface.co/docs/course/chapter1/1.md) — aaj ke topic wala chapter/section
- ✍️ **Practice:** Implement single-head self-attention in NumPy/PyTorch with shapes.
- 🛠️ **Assignment:** Hand-worked 3-token attention example.
- 🎯 **Expected outcome:** Attention maths is concrete, not slogan.
- ✅ **Commit:** `Day 45: Attention mechanism` + notes in `notes/` + README daily log update

## Day 46 (Sat 06 Feb 2027) — Transformers & BERT vs GPT · ⏱ 2.5h
- 📖 **Study exactly:** Encoder/decoder, residual + LayerNorm, pretraining, fine-tuning, autoregressive generation, context window.
- 🔗 **Where to study:** [3Blue1Brown — Transformers, the tech behind LLMs](https://www.3blue1brown.com/lessons/gpt/) — full lesson
- 🎬 **Watch:** [3Blue1Brown — Transformers/LLM](https://www.3blue1brown.com/lessons/gpt/) + [Hugging Face Course](https://huggingface.co/docs/course/chapter1/1.md) — aaj ke topic wala chapter/section
- ✍️ **Practice:** Trace one sentence through tokenizer → embeddings → blocks → logits.
- 🛠️ **Assignment:** Comparison table: BERT, GPT, T5-style encoder-decoder.
- 🎯 **Expected outcome:** Transformer architecture is interview-explainable.
- ✅ **Commit:** `Day 46: Transformers & BERT vs GPT` + notes in `notes/` + README daily log update

## Day 47 (Sun 07 Feb 2027) — Hugging Face ecosystem · ⏱ 2.5h
- 📖 **Study exactly:** Hub, pipelines, tokenizers, AutoModel, model cards, datasets, Spaces, licences and model selection.
- 🔗 **Where to study:** [Hugging Face LLM Course, Chapter 1](https://huggingface.co/docs/course/chapter1/1.md) — Chapter 1
- 🎬 **Watch:** [3Blue1Brown — Transformers/LLM](https://www.3blue1brown.com/lessons/gpt/) + [Hugging Face Course](https://huggingface.co/docs/course/chapter1/1.md) — aaj ke topic wala chapter/section
- ✍️ **Practice:** Run sentiment, summarisation and zero-shot pipelines; inspect tokens.
- 🛠️ **Assignment:** Model-selection note: size, licence, language, latency, risk.
- 🎯 **Expected outcome:** You can use pretrained models responsibly.
- ✅ **Commit:** `Day 47: Hugging Face ecosystem` + notes in `notes/` + README daily log update

## Day 48 (Mon 08 Feb 2027) — Fine-tune a transformer · ⏱ 3.5h
- 📖 **Study exactly:** Dataset splits, tokenisation, Trainer/training loop, metrics, overfitting, saving and loading.
- 🔗 **Where to study:** [Hugging Face LLM Course, Chapter 1](https://huggingface.co/docs/course/chapter1/1.md) — Chapters 2–3 from course navigation
- 🎬 **Watch:** [3Blue1Brown — Transformers/LLM](https://www.3blue1brown.com/lessons/gpt/) + [Hugging Face Course](https://huggingface.co/docs/course/chapter1/1.md) — aaj ke topic wala chapter/section
- ✍️ **Practice:** Fine-tune DistilBERT-style model on a small text dataset.
- 🛠️ **Assignment:** Compare TF-IDF baseline vs transformer honestly.
- 🎯 **Expected outcome:** You have end-to-end transformer fine-tuning experience.
- ✅ **Commit:** `Day 48: Fine-tune a transformer` + notes in `notes/` + README daily log update

## Day 49 (Tue 09 Feb 2027) — WEEK 7 ASSESSMENT · ⏱ 2h
- 📖 **Study exactly:** NLP, attention, transformers, Hugging Face.
- 🔗 **Where to study:** [3Blue1Brown — Attention in transformers](https://www.3blue1brown.com/lessons/attention/) — revise; hf — weak sections
- 🎬 **Watch:** [3Blue1Brown — Transformers/LLM](https://www.3blue1brown.com/lessons/gpt/) + [Hugging Face Course](https://huggingface.co/docs/course/chapter1/1.md) — aaj ke topic wala chapter/section
- ✍️ **Practice:** Theory + coding assessment /100; explain attention on a whiteboard/note.
- 🛠️ **Assignment:** Repair gaps; add transformer interview Q&A to notes.
- 🎯 **Expected outcome:** GenAI foundation is solid.
- ✅ **Commit:** `Day 49: WEEK 7 ASSESSMENT` + notes in `notes/` + README daily log update
