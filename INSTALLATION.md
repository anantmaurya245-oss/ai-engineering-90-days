# Installation checklist

Do not install everything on Day 1. Install in stages so setup never eats study time.

## Day 1–3 essentials
- [ ] Python 3.11+ (`python --version`)
- [ ] VS Code + Python extension
- [ ] Git (`git --version`) configured with your GitHub name/email
- [ ] Virtual environment per project: `python -m venv .venv`
- [ ] Jupyter or VS Code notebooks
- [ ] Month 1 packages: `pip install numpy pandas matplotlib scikit-learn pytest streamlit`

## Month 2 additions
- [ ] PyTorch (CPU is enough to start; use Colab/Kaggle GPU for heavier training)
- [ ] `pip install torch torchvision transformers datasets accelerate`
- [ ] Hugging Face account (only when publishing models/spaces)
- [ ] Kaggle account for datasets/GPU notebooks

## Month 3 additions
- [ ] `pip install fastapi uvicorn pydantic chromadb sentence-transformers langchain llama-index python-dotenv`
- [ ] Docker Desktop (only in Docker week, Day 82)
- [ ] API keys stored in `.env`, never committed; `.env` must be in `.gitignore`
- [ ] Optional local LLM via Ollama if laptop RAM permits

## Verify environment
```bash
python scripts/check_env.py
```
