# Week 8 — LLMs, prompting, fine-tuning concepts — Day by Day

Har din: **Study** (link se padho) → **Watch** (video) → **Practice** (code) → **Assignment** → **5 questions + teach-back** → **Commit**.
Video bina code ke count nahi hota. Day complete tabhi jab code + output + 5 answers mentor review kar le.

## Day 50 (Wed 10 Feb 2027) — LLM fundamentals · ⏱ 2.5h
- 📖 **Study exactly:** Pretraining, instruction tuning, RLHF/DPO idea, tokens, context, temperature/top-p, hallucinations, evals.
- 🔗 **Where to study:** [3Blue1Brown — Large Language Models explained briefly](https://www.3blue1brown.com/lessons/mini-llm/) — full lesson
- 🎬 **Watch:** [3Blue1Brown — Transformers/LLM](https://www.3blue1brown.com/lessons/gpt/) + [Hugging Face Course](https://huggingface.co/docs/course/chapter1/1.md) — aaj ke topic wala chapter/section
- ✍️ **Practice:** Tokenise Hindi/English/code samples; test temperature effects via an available free/local model.
- 🛠️ **Assignment:** LLM limits note: 8 failure modes + mitigations.
- 🎯 **Expected outcome:** You know what LLMs are and are not.
- ✅ **Commit:** `Day 50: LLM fundamentals` + notes in `notes/` + README daily log update

## Day 51 (Thu 11 Feb 2027) — Prompt engineering that is engineering · ⏱ 2.5h
- 📖 **Study exactly:** Role/task/context/format, few-shot, chain-of-thought caution, structured JSON, prompt versioning, prompt evaluation set.
- 🔗 **Where to study:** [Andrew Ng — Deep Learning Specialization](https://www.deeplearning.ai/specializations/deep-learning) — use DeepLearning.AI short-course catalogue from specialization page; mentor lab
- 🎬 **Watch:** [3Blue1Brown — Transformers/LLM](https://www.3blue1brown.com/lessons/gpt/) + [Hugging Face Course](https://huggingface.co/docs/course/chapter1/1.md) — aaj ke topic wala chapter/section
- ✍️ **Practice:** Build 20-case prompt eval set; compare 3 prompt versions.
- 🛠️ **Assignment:** Prompt changelog with scores, not vibes.
- 🎯 **Expected outcome:** Prompts are tested artefacts.
- ✅ **Commit:** `Day 51: Prompt engineering that is engineering` + notes in `notes/` + README daily log update

## Day 52 (Fri 12 Feb 2027) — LLM APIs & local models · ⏱ 3h
- 📖 **Study exactly:** Chat completions, streaming, retries, timeouts, cost/latency, secrets, local Ollama/HF option, privacy.
- 🔗 **Where to study:** [LangChain Python Quickstart](https://docs.langchain.com/oss/python/langchain/quickstart) — Quickstart model setup concepts
- 🎬 **Watch:** [3Blue1Brown — Transformers/LLM](https://www.3blue1brown.com/lessons/gpt/) + [Hugging Face Course](https://huggingface.co/docs/course/chapter1/1.md) — aaj ke topic wala chapter/section
- ✍️ **Practice:** Build a CLI chatbot with streaming, error handling and token/cost log.
- 🛠️ **Assignment:** README: hosted vs local trade-offs for your use case.
- 🎯 **Expected outcome:** You can integrate an LLM safely.
- ✅ **Commit:** `Day 52: LLM APIs & local models` + notes in `notes/` + README daily log update

## Day 53 (Sat 13 Feb 2027) — Generative AI beyond text · ⏱ 2.5h
- 📖 **Study exactly:** Diffusion intuition, image generation, speech-to-text/text-to-speech, multimodal models, evaluation and misuse risks.
- 🔗 **Where to study:** [Hugging Face LLM Course, Chapter 1](https://huggingface.co/docs/course/chapter1/1.md) — course chapters on demos/multimodal from navigation
- 🎬 **Watch:** [3Blue1Brown — Transformers/LLM](https://www.3blue1brown.com/lessons/gpt/) + [Hugging Face Course](https://huggingface.co/docs/course/chapter1/1.md) — aaj ke topic wala chapter/section
- ✍️ **Practice:** Build one small multimodal demo: image caption or speech transcript.
- 🛠️ **Assignment:** Risk note: consent, deepfakes, copyright, disclosure.
- 🎯 **Expected outcome:** GenAI breadth without shallow tool tourism.
- ✅ **Commit:** `Day 53: Generative AI beyond text` + notes in `notes/` + README daily log update

## Day 54 (Sun 14 Feb 2027) — Fine-tuning LLMs: LoRA/QLoRA · ⏱ 3h
- 📖 **Study exactly:** Full FT vs adapters, rank/alpha, quantisation, dataset quality, catastrophic forgetting, when RAG beats FT.
- 🔗 **Where to study:** [Hugging Face LLM Course, Chapter 1](https://huggingface.co/docs/course/chapter1/1.md) — advanced fine-tuning chapters from course navigation
- 🎬 **Watch:** [3Blue1Brown — Transformers/LLM](https://www.3blue1brown.com/lessons/gpt/) + [Hugging Face Course](https://huggingface.co/docs/course/chapter1/1.md) — aaj ke topic wala chapter/section
- ✍️ **Practice:** Prepare a tiny instruction dataset and training config; run only if compute permits.
- 🛠️ **Assignment:** Decision memo: prompt vs RAG vs fine-tune for 3 scenarios.
- 🎯 **Expected outcome:** You will not fine-tune by default.
- ✅ **Commit:** `Day 54: Fine-tuning LLMs: LoRA/QLoRA` + notes in `notes/` + README daily log update

## Day 55 (Mon 15 Feb 2027) — Embeddings & semantic search bridge · ⏱ 2.5h
- 📖 **Study exactly:** Sentence embeddings, cosine vs dot, normalisation, nearest neighbours, keyword vs semantic search, hybrid idea.
- 🔗 **Where to study:** [Chroma + Streamlit integration docs](https://docs.trychroma.com/integrations/frameworks/streamlit) — integration docs concepts; mentor embedding lab
- 🎬 **Watch:** [3Blue1Brown — Transformers/LLM](https://www.3blue1brown.com/lessons/gpt/) + [Hugging Face Course](https://huggingface.co/docs/course/chapter1/1.md) — aaj ke topic wala chapter/section
- ✍️ **Practice:** Embed 100 notes, build semantic search, compare keyword results.
- 🛠️ **Assignment:** Retrieval test set: 15 queries with expected docs.
- 🎯 **Expected outcome:** RAG Month 3 now has its core primitive.
- ✅ **Commit:** `Day 55: Embeddings & semantic search bridge` + notes in `notes/` + README daily log update

## Day 56 (Tue 16 Feb 2027) — WEEK 8 ASSESSMENT · ⏱ 2h
- 📖 **Study exactly:** LLMs, prompting, APIs, GenAI, LoRA, embeddings.
- 🔗 **Where to study:** [3Blue1Brown — Large Language Models explained briefly](https://www.3blue1brown.com/lessons/mini-llm/) — revise; langchain — quickstart
- 🎬 **Watch:** [3Blue1Brown — Transformers/LLM](https://www.3blue1brown.com/lessons/gpt/) + [Hugging Face Course](https://huggingface.co/docs/course/chapter1/1.md) — aaj ke topic wala chapter/section
- ✍️ **Practice:** Assessment /100 + prompt-eval and semantic-search review.
- 🛠️ **Assignment:** Fix weak areas; freeze Month 2 demo scope.
- 🎯 **Expected outcome:** GenAI skills checked before RAG build.
- ✅ **Commit:** `Day 56: WEEK 8 ASSESSMENT` + notes in `notes/` + README daily log update
