# Week 10 — Project 3 PDF chatbot + FastAPI — Day by Day

Har din: **Study** (link se padho) → **Watch** (video) → **Practice** (code) → **Assignment** → **5 questions + teach-back** → **Commit**.
Video bina code ke count nahi hota. Day complete tabhi jab code + output + 5 answers mentor review kar le.

## Day 64 (Wed 24 Feb 2027) — RAG architecture · ⏱ 3h
- 📖 **Study exactly:** Retrieve → rerank → prompt → generate → cite; top-k, context budget, refusal when evidence is weak.
- 🔗 **Where to study:** [LlamaIndex Python Framework](https://developers.llamaindex.ai/python/framework/) — RAG/framework overview
- 🎬 **Watch:** [3Blue1Brown — Transformers/LLM](https://www.3blue1brown.com/lessons/gpt/) + [Hugging Face Course](https://huggingface.co/docs/course/chapter1/1.md) — aaj ke topic wala chapter/section
- ✍️ **Practice:** Build RAG without a framework first: retrieve, prompt, answer, citations.
- 🛠️ **Assignment:** RAG failure log: retrieval miss vs generation error.
- 🎯 **Expected outcome:** You understand RAG before hiding it in a framework.
- ✅ **Commit:** `Day 64: RAG architecture` + notes in `notes/` + README daily log update

## Day 65 (Thu 25 Feb 2027) — LangChain for RAG · ⏱ 3h
- 📖 **Study exactly:** Models, prompts, retrievers, chains/agents, structured output, tracing, version-change caution.
- 🔗 **Where to study:** [LangChain Python Quickstart](https://docs.langchain.com/oss/python/langchain/quickstart) — Quickstart + RAG docs from navigation
- 🎬 **Watch:** [3Blue1Brown — Transformers/LLM](https://www.3blue1brown.com/lessons/gpt/) + [Hugging Face Course](https://huggingface.co/docs/course/chapter1/1.md) — aaj ke topic wala chapter/section
- ✍️ **Practice:** Rebuild Day 64 RAG in LangChain; compare code and control.
- 🛠️ **Assignment:** Notes: what LangChain helped, what it obscured.
- 🎯 **Expected outcome:** Framework use is deliberate.
- ✅ **Commit:** `Day 65: LangChain for RAG` + notes in `notes/` + README daily log update

## Day 66 (Fri 26 Feb 2027) — LlamaIndex comparison · ⏱ 3h
- 📖 **Study exactly:** Readers, indexes, query/chat engines, nodes, retrievers, evaluation; choose main stack.
- 🔗 **Where to study:** [LlamaIndex Python Framework](https://developers.llamaindex.ai/python/framework/) — Python Framework docs
- 🎬 **Watch:** [3Blue1Brown — Transformers/LLM](https://www.3blue1brown.com/lessons/gpt/) + [Hugging Face Course](https://huggingface.co/docs/course/chapter1/1.md) — aaj ke topic wala chapter/section
- ✍️ **Practice:** Rebuild a mini RAG in LlamaIndex; benchmark same questions.
- 🛠️ **Assignment:** Stack decision memo: LangChain vs LlamaIndex for Project 3.
- 🎯 **Expected outcome:** You can justify tool choice in interviews.
- ✅ **Commit:** `Day 66: LlamaIndex comparison` + notes in `notes/` + README daily log update

## Day 67 (Sat 27 Feb 2027) — WEEK 9 ASSESSMENT · ⏱ 2h
- 📖 **Study exactly:** Embeddings, chunking, vector DBs, RAG, frameworks.
- 🔗 **Where to study:** [LangChain Python Quickstart](https://docs.langchain.com/oss/python/langchain/quickstart) — quickstart; llamaindex — framework
- 🎬 **Watch:** [3Blue1Brown — Transformers/LLM](https://www.3blue1brown.com/lessons/gpt/) + [Hugging Face Course](https://huggingface.co/docs/course/chapter1/1.md) — aaj ke topic wala chapter/section
- ✍️ **Practice:** Assessment /100: build mini-RAG under time + theory.
- 🛠️ **Assignment:** Fix retrieval weak spots before Project 3.
- 🎯 **Expected outcome:** RAG core verified.
- ✅ **Commit:** `Day 67: WEEK 9 ASSESSMENT` + notes in `notes/` + README daily log update

## Day 68 (Sun 28 Feb 2027) — PROJECT 3 — PDF chatbot ingestion · ⏱ 3.5h
- 📖 **Study exactly:** Upload PDFs, parse, chunk, embed, persist, show sources/pages, handle scanned/corrupt files.
- 🔗 **Where to study:** [Chroma + Streamlit integration docs](https://docs.trychroma.com/integrations/frameworks/streamlit) — Streamlit integration tutorial
- 🎬 **Watch:** [3Blue1Brown — Transformers/LLM](https://www.3blue1brown.com/lessons/gpt/) + [Hugging Face Course](https://huggingface.co/docs/course/chapter1/1.md) — aaj ke topic wala chapter/section
- ✍️ **Practice:** Build ingestion pipeline with progress and error states.
- 🛠️ **Assignment:** Project README v1 + architecture diagram.
- 🎯 **Expected outcome:** Project 3 data pipeline works.
- ✅ **Commit:** `Day 68: PROJECT 3 — PDF chatbot ingestion` + notes in `notes/` + README daily log update

## Day 69 (Mon 01 Mar 2027) — PROJECT 3 — QA with citations · ⏱ 3.5h
- 📖 **Study exactly:** Chat history, retrieval, answer grounding, citations, 'not in document' refusal, follow-up questions.
- 🔗 **Where to study:** [LangChain Python Quickstart](https://docs.langchain.com/oss/python/langchain/quickstart) — Quickstart agent/tool concepts
- 🎬 **Watch:** [CodeWithHarry (Hindi)](https://www.youtube.com/@CodeWithHarry) / [Krish Naik (Hindi)](https://www.youtube.com/@krishnaik06) — aaj ke topic ka section, phir turant code
- ✍️ **Practice:** Implement QA chain with cited chunks and refusal tests.
- 🛠️ **Assignment:** Test set: 25 questions incl. unanswerable ones.
- 🎯 **Expected outcome:** Answers are grounded and checkable.
- ✅ **Commit:** `Day 69: PROJECT 3 — QA with citations` + notes in `notes/` + README daily log update

## Day 70 (Tue 02 Mar 2027) — WEEK 10 ASSESSMENT + Project 3 checkpoint · ⏱ 2h
- 📖 **Study exactly:** RAG evaluation, citation quality, hallucination control.
- 🔗 **Where to study:** [LlamaIndex Python Framework](https://developers.llamaindex.ai/python/framework/) — evaluation concepts from docs navigation
- 🎬 **Watch:** [3Blue1Brown — Transformers/LLM](https://www.3blue1brown.com/lessons/gpt/) + [Hugging Face Course](https://huggingface.co/docs/course/chapter1/1.md) — aaj ke topic wala chapter/section
- ✍️ **Practice:** Mentor runs hidden questions; score /100 for week + project checkpoint.
- 🛠️ **Assignment:** Fix top retrieval/generation failures.
- 🎯 **Expected outcome:** Project 3 is tested like a product.
- ✅ **Commit:** `Day 70: WEEK 10 ASSESSMENT + Project 3 checkpoint` + notes in `notes/` + README daily log update
