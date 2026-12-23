# Four projects — full build briefs

## Project 1 — ML Prediction Application (Days 27–30)
**Problem:** Predict a meaningful tabular outcome (student performance risk, churn, or house price) and explain the prediction.  
**Features:** validated input form, prediction + probability/interval, top contributing factors, model card, error analysis.  
**Tech:** Python, Pandas, scikit-learn Pipeline, Streamlit; FastAPI wrapper added Day 74.  
**Architecture:** raw data → cleaning/EDA notebook → `train.py` → saved pipeline + metrics.json → Streamlit app.  
**Folder:** `projects/01-ml-prediction-app/{data,notebooks,src,app.py,train.py,tests,README.md,requirements.txt}`  
**Milestones:** problem/metric/baseline → model comparison with CV → final pipeline → app → README/demo.  
**Testing:** input validation, pipeline predict on raw rows, metric reproducibility, invalid-input handling.  
**Deployment:** Streamlit Community Cloud/HF Spaces if free tier permits; otherwise verified local run + deploy instructions.  
**README must contain:** problem, data source, metric, baseline vs final, architecture, run steps, limitations, future work.  
**GitHub:** branch `project-01-ml-app`, small commits per milestone, PR into main.

## Project 2 — Deep Learning Image Classification (Days 40–42, improved Day 58)
**Problem:** Classify images in one narrow useful domain with top-k probabilities and failure warnings.  
**Features:** image upload, preprocessing parity, top-3 predictions, confidence display, error gallery.  
**Tech:** PyTorch, torchvision transfer learning, Streamlit/Gradio, HF Spaces.  
**Architecture:** dataset audit → train/val/test split → augmentation → CNN/transfer model → checkpoint → inference app.  
**Folder:** `projects/02-image-classifier/{data,src,train.py,app.py,tests,README.md,requirements.txt}`  
**Milestones:** dataset integrity → baseline → transfer model → evaluation/confusion matrix → app/deploy.  
**Testing:** corrupt/blank/huge images, preprocessing shape checks, deterministic eval mode.  
**Deployment:** HF Spaces preferred for DL demo; document cold-start/model-size limits.  
**README:** dataset licence, split method, metrics per class, failure modes, demo link/GIF.  
**GitHub:** branch `project-02-image-classifier`; never commit large datasets/weights without Git LFS/release plan.

## Project 3 — AI PDF Chatbot with RAG (Days 68–72)
**Problem:** Answer questions from uploaded PDFs with page-level citations and refuse when evidence is absent.  
**Features:** multi-PDF upload, chunking, embeddings, Chroma persistence, chat, citations, unanswerable-question refusal, eval set.  
**Tech:** PyPDF, sentence-transformers, Chroma, LangChain or LlamaIndex (chosen Day 66), Streamlit, LLM API/local model.  
**Architecture:** PDF → parse → chunk+metadata → embeddings → vector DB → retriever/rerank → grounded prompt → cited answer.  
**Folder:** `projects/03-pdf-rag-chatbot/{src,app.py,eval,tests,README.md,requirements.txt}`  
**Milestones:** ingestion → QA+citations → hidden-question checkpoint → evaluation/UI → deploy.  
**Testing:** scanned/corrupt PDF, empty query, unanswerable questions, citation correctness, privacy of uploads.  
**Deployment:** Streamlit/HF Spaces with secrets in platform settings; warn users not to upload sensitive PDFs to public demos.  
**README:** architecture diagram, chunking choices, eval results, hallucination controls, limitations.  
**GitHub:** branch `project-03-rag-chatbot`; sample PDFs only if licence permits.

## Project 4 — Advanced AI Agent Capstone (Days 79–84, polished to Day 90)
**Problem:** AI Research & Study Agent that answers from documents, plans study tasks, calculates, cites sources, and asks approval before external actions.  
**Features:** LangGraph workflow, RAG tool, calculator, planner, memory, structured outputs, approval node, FastAPI backend, Streamlit UI, Docker, logs/evals.  
**Tech:** LangChain/LangGraph, Chroma, FastAPI, Streamlit, Docker, pytest, GitHub Actions.  
**Architecture:** UI → FastAPI → agent graph (planner → tools → reviewer → approval) → RAG/vector DB + tools → cited response.  
**Folder:** `projects/04-ai-agent-capstone/{src,api,app.py,tests,Dockerfile,docker-compose.yml,README.md,requirements.txt}`  
**Milestones:** PRD/threat model → backend agent → UI/API → Docker/deploy → monitoring/CI → final demo.  
**Testing:** tool argument validation, routing, approval gate, API tests, eval tasks, failure/timeout handling.  
**Deployment:** Dockerised API + Streamlit front end on a free/low-cost host if available; health check + runbook required.  
**README:** problem, architecture, tool permissions, safety/approval design, eval results, demo, limitations, roadmap.  
**GitHub:** branch `project-04-capstone`; tag `v1.0` on Day 90 only after final demo is verified.
